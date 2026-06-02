#!/usr/bin/env python3
"""
ArkhamDB Card Index Builder
Build optimized indexes for fast card queries and deck building.

Index Structure:
- master_index.json: All cards with precomputed fields
- by_investigator/: Cards available for each investigator
- by_cycle/: Cards available in each cycle
- by_faction/: Cards by faction
"""

import json
import os
import sys
import time
from pathlib import Path
from datetime import datetime

# Paths
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
CARDS_DIR = DATA_DIR / "cards"
INDEXES_DIR = DATA_DIR / "indexes"
PACKS_FILE = DATA_DIR / "packs.json"

# Cycle mapping
CYCLE_MAP = {
    'core': 1, 'rcore': 1, 'core_2026': 1,
    'dwl': 2, 'dwlp': 2, 'dwlc': 2, 'tmm': 2, 'tece': 2, 'bota': 2, 'uau': 2, 'wda': 2, 'litas': 2,
    'ptc': 3, 'ptcp': 3, 'ptcc': 3, 'eotp': 3, 'tuo': 3, 'apot': 3, 'tpm': 3, 'bsr': 3, 'dca': 3,
    'tfa': 4, 'tfap': 4, 'tfac': 4, 'tof': 4, 'tbb': 4, 'hote': 4, 'tcoa': 4, 'tdoy': 4, 'sha': 4,
    'tcu': 5, 'tcup': 5, 'tcuc': 5, 'tsn': 5, 'wos': 5, 'fgg': 5, 'uad': 5, 'icc': 5, 'bbt': 5,
    'tde': 6, 'tdep': 6, 'tdec': 6, 'sfk': 6, 'tsh': 6, 'dsm': 6, 'pnr': 6, 'wgd': 6, 'woc': 6,
    'tic': 7, 'ticp': 7, 'ticc': 7, 'itd': 7, 'def': 7, 'hhg': 7, 'lif': 7, 'lod': 7, 'itm': 7,
    'eoep': 8, 'eoec': 8,
    'tskp': 9, 'tskc': 9,
    'fhvp': 10, 'fhvc': 10,
    'tdcp': 11, 'tdcc': 11,
    # Return to... (original cycle + 1, because Return to cards are only available in the Return to campaign)
    'rtnotz': 2,  # Return to Night of the Zealot (Core + 1)
    'rtdwl': 3,   # Return to Dunwich Legacy (Cycle 2 + 1)
    'rtptc': 4,   # Return to Path to Carcosa (Cycle 3 + 1)
    'rttfa': 5,   # Return to Forgotten Age (Cycle 4 + 1)
    'rttcu': 6,   # Return to Circle Undone (Cycle 5 + 1)
    # Standalone
    'cotr': 70, 'coh': 70, 'lol': 70, 'guardians': 70, 'hotel': 70, 'blob': 70, 'wog': 70, 'mtt': 70, 'fof': 70, 'blbe': 70, 'tmg': 70, 'film_fatale': 70,
    # Promo
    'promo': 80, 'books': 80, 'hoth': 80, 'iotv': 80, 'tdor': 80, 'tftbw': 80, 'tdg': 80, 'bob': 80, 'dre': 80,
    # Investigator Decks
    'nat': 60, 'har': 60, 'win': 60, 'jac': 60, 'ste': 60,
    # Read or Die
    'rod': 90, 'aon': 90, 'bad': 90, 'btb': 90, 'rtr': 90, 'otr': 90, 'ltr': 90, 'ptr': 90, 'rop': 90, 'hfa': 90, 'pap': 90, 'aof': 90, 'enc': 90,
}

def log(message, level='INFO'):
    """Log message with timestamp."""
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    print(f"[{timestamp}] [{level}] {message}")

def load_all_cards():
    """Load all cards from JSON files."""
    all_cards = []
    errors = []
    
    log(f"Loading cards from {CARDS_DIR}...")
    
    for json_file in CARDS_DIR.glob('*.json'):
        pack_code = json_file.stem
        try:
            with open(json_file, 'r', encoding='utf-8') as f:
                cards = json.load(f)
                for card in cards:
                    card['_pack_code'] = pack_code
                    card['_cycle'] = CYCLE_MAP.get(pack_code, 99)
                    all_cards.append(card)
        except Exception as e:
            errors.append(f"{pack_code}: {str(e)}")
    
    log(f"Loaded {len(all_cards)} cards from {len(all_cards) - len(errors)} packs")
    if errors:
        log(f"Errors: {len(errors)}", 'WARNING')
        for err in errors[:5]:
            log(f"  - {err}", 'WARNING')
    
    return all_cards

def get_investigator_code(card):
    """Extract investigator code from card."""
    if card.get('type_code') != 'investigator':
        return None
    
    # Use card code as investigator code
    return card.get('code', '').lower()

def get_deck_options(card):
    """Extract deck building options from investigator card."""
    return card.get('deck_options', [])

def get_factions(card):
    """Get factions for a card."""
    faction = card.get('faction_code', 'neutral')
    if faction:
        return [faction]
    return ['neutral']

def build_master_index(cards):
    """Build master index with precomputed fields."""
    log("Building master index...")
    
    master = []
    for card in cards:
        # Create optimized card entry
        entry = {
            'code': card.get('code'),
            'name': card.get('name'),
            'type_code': card.get('type_code'),
            'type_name': card.get('type_name'),
            'faction_code': card.get('faction_code'),
            'faction_name': card.get('faction_name'),
            'pack_code': card.get('_pack_code'),
            'cycle': card.get('_cycle'),
            'xp': card.get('xp'),  # XP level (0-5), renamed from 'level' for clarity
            'cost': card.get('cost'),  # Resource cost
            'text': card.get('text', ''),
            'traits': card.get('traits', ''),
            'encounter_code': card.get('encounter_code'),  # Encounter code (for filtering scenario cards)
        }
        
        # Add investigator-specific fields
        if card.get('type_code') == 'investigator':
            entry['deck_options'] = card.get('deck_options', [])
            entry['deck_requirements'] = card.get('deck_requirements', {})
        
        master.append(entry)
    
    log(f"Master index built with {len(master)} cards")
    return master

def build_investigator_indexes(cards, master):
    """Build indexes for each investigator."""
    log("Building investigator indexes...")
    
    investigators = [c for c in cards if c.get('type_code') == 'investigator']
    log(f"Found {len(investigators)} investigators")
    
    inv_indexes = {}
    for inv in investigators:
        inv_code = inv.get('code', '').lower()
        inv_name = inv.get('name', 'Unknown')
        deck_options = inv.get('deck_options', [])
        
        # Get available factions and levels
        available_factions = set()
        available_levels = {}
        
        for opt in deck_options:
            factions = opt.get('faction', [])
            level = opt.get('level', {})
            for faction in factions:
                available_factions.add(faction)
                available_levels[faction] = level
        
        # Filter cards for this investigator
        compatible_cards = []
        for card in master:
            # Skip investigator cards (except self)
            if card.get('type_code') == 'investigator':
                if card.get('code') == inv.get('code'):
                    compatible_cards.append(card)
                continue
            
            # Check faction
            card_faction = card.get('faction_code', 'neutral')
            if card_faction not in available_factions and card_faction != 'neutral':
                continue
            
            # Check level (xp)
            max_level = available_levels.get(card_faction, {}).get('max', 5)
            card_xp = card.get('xp') if card.get('xp') is not None else 0
            if card_xp > max_level:
                continue
            
            compatible_cards.append(card)
        
        inv_indexes[inv_code] = {
            'investigator_code': inv_code,
            'investigator_name': inv_name,
            'available_factions': list(available_factions),
            'available_levels': available_levels,
            'card_count': len(compatible_cards),
            'cards': compatible_cards
        }
    
    log(f"Built indexes for {len(inv_indexes)} investigators")
    return inv_indexes

def build_cycle_indexes(cards, master):
    """Build indexes for each cycle."""
    log("Building cycle indexes...")
    
    cycle_indexes = {}
    for cycle_num in range(1, 12):
        # Get all cards from this cycle and previous cycles
        cycle_cards = [c for c in master if c.get('cycle', 99) <= cycle_num]
        
        cycle_indexes[f'cycle_{cycle_num}'] = {
            'cycle': cycle_num,
            'card_count': len(cycle_cards),
            'cards': cycle_cards
        }
    
    log(f"Built indexes for {len(cycle_indexes)} cycles")
    return cycle_indexes

def build_faction_indexes(cards, master):
    """Build indexes for each faction."""
    log("Building faction indexes...")
    
    factions = ['guardian', 'seeker', 'rogue', 'mystic', 'survivor', 'neutral']
    faction_indexes = {}
    
    for faction in factions:
        faction_cards = [c for c in master if c.get('faction_code') == faction]
        faction_indexes[faction] = {
            'faction': faction,
            'card_count': len(faction_cards),
            'cards': faction_cards
        }
    
    log(f"Built indexes for {len(faction_indexes)} factions")
    return faction_indexes

def save_indexes(inv_indexes, cycle_indexes, faction_indexes, master):
    """Save all indexes to files."""
    log("Saving indexes...")
    
    # Create directories
    INDEXES_DIR.mkdir(parents=True, exist_ok=True)
    (INDEXES_DIR / 'by_investigator').mkdir(exist_ok=True)
    (INDEXES_DIR / 'by_cycle').mkdir(exist_ok=True)
    (INDEXES_DIR / 'by_faction').mkdir(exist_ok=True)
    
    # Save master index
    master_file = INDEXES_DIR / 'master_index.json'
    with open(master_file, 'w', encoding='utf-8') as f:
        json.dump(master, f, indent=2, ensure_ascii=False)
    log(f"Saved master index: {len(master)} cards")
    
    # Save investigator indexes
    for inv_code, data in inv_indexes.items():
        inv_file = INDEXES_DIR / 'by_investigator' / f'{inv_code}.json'
        with open(inv_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    log(f"Saved {len(inv_indexes)} investigator indexes")
    
    # Save cycle indexes
    for cycle_name, data in cycle_indexes.items():
        cycle_file = INDEXES_DIR / 'by_cycle' / f'{cycle_name}.json'
        with open(cycle_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    log(f"Saved {len(cycle_indexes)} cycle indexes")
    
    # Save faction indexes
    for faction, data in faction_indexes.items():
        faction_file = INDEXES_DIR / 'by_faction' / f'{faction}.json'
        with open(faction_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    log(f"Saved {len(faction_indexes)} faction indexes")

def validate_indexes(inv_indexes, cycle_indexes, faction_indexes, master):
    """Validate index integrity."""
    log("Validating indexes...", 'INFO')
    
    errors = []
    warnings = []
    
    # Check master index
    if len(master) == 0:
        errors.append("Master index is empty")
    
    # Check investigator indexes
    for inv_code, data in inv_indexes.items():
        if data['card_count'] == 0:
            warnings.append(f"Investigator {inv_code} has 0 compatible cards")
    
    # Check cycle indexes
    prev_count = 0
    for i in range(1, 12):
        cycle_name = f'cycle_{i}'
        if cycle_name in cycle_indexes:
            count = cycle_indexes[cycle_name]['card_count']
            if count < prev_count:
                errors.append(f"Cycle {i} has fewer cards than cycle {i-1}")
            prev_count = count
    
    # Check faction indexes
    total_faction_cards = sum(d['card_count'] for d in faction_indexes.values())
    if total_faction_cards == 0:
        warnings.append("No faction cards found")
    
    # Report results
    if errors:
        log(f"Validation FAILED: {len(errors)} errors", 'ERROR')
        for err in errors[:5]:
            log(f"  - {err}", 'ERROR')
        return False
    
    if warnings:
        log(f"Validation PASSED with warnings: {len(warnings)}", 'WARNING')
        for warn in warnings[:5]:
            log(f"  - {warn}", 'WARNING')
    else:
        log("Validation PASSED", 'SUCCESS')
    
    return True

def main():
    """Main entry point."""
    start_time = time.time()
    
    log("=" * 60)
    log("🏗️  ArkhamDB Index Builder")
    log("=" * 60)
    
    # Load all cards
    cards = load_all_cards()
    if not cards:
        log("No cards loaded, aborting", 'ERROR')
        sys.exit(1)
    
    # Build master index
    master = build_master_index(cards)
    
    # Build specialized indexes
    inv_indexes = build_investigator_indexes(cards, master)
    cycle_indexes = build_cycle_indexes(cards, master)
    faction_indexes = build_faction_indexes(cards, master)
    
    # Save indexes
    save_indexes(inv_indexes, cycle_indexes, faction_indexes, master)
    
    # Validate
    if not validate_indexes(inv_indexes, cycle_indexes, faction_indexes, master):
        log("Index validation failed!", 'ERROR')
        sys.exit(1)
    
    # Summary
    elapsed = time.time() - start_time
    log("=" * 60)
    log("✅ Index build complete!")
    log(f"⏱️  Total time: {elapsed:.2f} seconds")
    log(f"📊 Total cards: {len(master)}")
    log(f"🔍 Investigator indexes: {len(inv_indexes)}")
    log(f"📅 Cycle indexes: {len(cycle_indexes)}")
    log(f"🎨 Faction indexes: {len(faction_indexes)}")
    log(f"💾 Output: {INDEXES_DIR}")
    log("=" * 60)

if __name__ == '__main__':
    main()
