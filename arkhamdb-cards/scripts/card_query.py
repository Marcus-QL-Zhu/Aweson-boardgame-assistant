#!/usr/bin/env python3
"""
ArkhamDB Card Query System
Fast card queries using pre-built indexes.
"""

import json
import sys
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).parent.parent
INDEXES_DIR = BASE_DIR / "data" / "indexes"

class CardQuery:
    """Fast card query system using indexes."""
    
    def __init__(self):
        self.master_index = None
        self.investigator_indexes = {}
        self.cycle_indexes = {}
        self.faction_indexes = {}
        self.load_indexes()
    
    def load_indexes(self):
        """Load all indexes into memory."""
        # Load master index
        master_file = INDEXES_DIR / "master_index.json"
        if master_file.exists():
            with open(master_file, 'r', encoding='utf-8') as f:
                self.master_index = json.load(f)
        else:
            raise FileNotFoundError("Master index not found. Run build_indexes.py first.")
        
        # Load investigator indexes
        inv_dir = INDEXES_DIR / "by_investigator"
        if inv_dir.exists():
            for inv_file in inv_dir.glob("*.json"):
                with open(inv_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.investigator_indexes[data['investigator_code']] = data
        
        # Load cycle indexes
        cycle_dir = INDEXES_DIR / "by_cycle"
        if cycle_dir.exists():
            for cycle_file in cycle_dir.glob("*.json"):
                with open(cycle_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.cycle_indexes[f"cycle_{data['cycle']}"] = data
        
        # Load faction indexes
        faction_dir = INDEXES_DIR / "by_faction"
        if faction_dir.exists():
            for faction_file in faction_dir.glob("*.json"):
                with open(faction_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.faction_indexes[data['faction']] = data
    
    def get_cards_for_investigator(self, investigator_code, max_cycle=None):
        """
        Get all cards available for an investigator.
        
        Args:
            investigator_code: Investigator card code (e.g., '01001')
            max_cycle: Maximum cycle number (None = all cycles)
        
        Returns:
            List of card dictionaries
        """
        if investigator_code not in self.investigator_indexes:
            return []
        
        inv_data = self.investigator_indexes[investigator_code]
        cards = inv_data['cards']
        
        if max_cycle:
            cards = [c for c in cards if c.get('cycle', 99) <= max_cycle]
        
        return cards
    
    def get_cards_by_cycle(self, cycle_num):
        """
        Get all cards available in a specific cycle.
        
        Args:
            cycle_num: Cycle number (1-11)
        
        Returns:
            List of card dictionaries
        """
        cycle_key = f"cycle_{cycle_num}"
        if cycle_key not in self.cycle_indexes:
            return []
        
        return self.cycle_indexes[cycle_key]['cards']
    
    def get_cards_by_faction(self, faction):
        """
        Get all cards for a specific faction.
        
        Args:
            faction: Faction code (guardian, seeker, rogue, mystic, survivor, neutral)
        
        Returns:
            List of card dictionaries
        """
        if faction not in self.faction_indexes:
            return []
        
        return self.faction_indexes[faction]['cards']
    
    def search_cards(self, query, field='name'):
        """
        Search cards by text query.
        
        Args:
            query: Search query (case-insensitive)
            field: Field to search ('name', 'text', 'traits', 'all')
        
        Returns:
            List of matching card dictionaries
        """
        query_lower = query.lower()
        results = []
        
        for card in self.master_index:
            if field == 'all':
                # Search all text fields
                searchable = f"{card.get('name', '')} {card.get('text', '')} {card.get('traits', '')}".lower()
            else:
                searchable = card.get(field, '').lower()
            
            if query_lower in searchable:
                results.append(card)
        
        return results
    
    def get_investigator_list(self):
        """Get list of all investigators."""
        return list(self.investigator_indexes.keys())
    
    def get_card_by_code(self, card_code):
        """Get a specific card by its code."""
        for card in self.master_index:
            if card.get('code') == card_code:
                return card
        return None
    
    def validate_deck(self, deck_cards, investigator_code, max_cycle=None):
        """
        Validate a deck for an investigator.
        
        Args:
            deck_cards: List of card codes in the deck
            investigator_code: Investigator card code
            max_cycle: Maximum cycle number
        
        Returns:
            Tuple of (is_valid, list of error messages)
        """
        errors = []
        
        # Get investigator data
        if investigator_code not in self.investigator_indexes:
            errors.append(f"Unknown investigator: {investigator_code}")
            return False, errors
        
        inv_data = self.investigator_indexes[investigator_code]
        available_cards = {c['code']: c for c in inv_data['cards']}
        
        # Check cycle restriction
        if max_cycle:
            available_cards = {
                code: card for code, card in available_cards.items()
                if card.get('cycle', 99) <= max_cycle
            }
        
        # Get investigator deck requirements
        deck_size = 30
        required_cards = []
        
        for inv_card in self.master_index:
            if inv_card.get('code') == investigator_code:
                deck_req = inv_card.get('deck_requirements', {})
                deck_size = deck_req.get('size', 30)
                required_cards = list(deck_req.get('card', {}).keys())
                break
        
        # Validate each card in deck
        for card_code in deck_cards:
            if card_code not in available_cards:
                errors.append(f"Card {card_code} not available for {investigator_code}")
        
        # Check deck size
        if len(deck_cards) < deck_size:
            errors.append(f"Deck too small: {len(deck_cards)} < {deck_size}")
        elif len(deck_cards) > deck_size:
            errors.append(f"Deck too large: {len(deck_cards)} > {deck_size}")
        
        # Check required cards
        for req_card in required_cards:
            if req_card not in deck_cards:
                errors.append(f"Required card missing: {req_card}")
        
        return len(errors) == 0, errors

def main():
    """Interactive query demo."""
    print("🔍 ArkhamDB Card Query System")
    print("=" * 60)
    
    query = CardQuery()
    
    print(f"✅ Loaded {len(query.master_index)} cards")
    print(f"✅ Loaded {len(query.investigator_indexes)} investigator indexes")
    print(f"✅ Loaded {len(query.cycle_indexes)} cycle indexes")
    print(f"✅ Loaded {len(query.faction_indexes)} faction indexes")
    print()
    
    # Demo queries
    print("📋 Demo Queries:")
    print("-" * 60)
    
    # Query 1: Roland Banks cards
    print("\n1. Roland Banks (01001) available cards:")
    roland_cards = query.get_cards_for_investigator('01001', max_cycle=2)
    print(f"   Cycle 2 (Dunwich): {len(roland_cards)} cards")
    
    # Query 2: Cycle 3 cards
    print("\n2. Cycle 3 (Path to Carcosa) cards:")
    cycle3_cards = query.get_cards_by_cycle(3)
    print(f"   Total: {len(cycle3_cards)} cards")
    
    # Query 3: Guardian faction
    print("\n3. Guardian faction cards:")
    guardian_cards = query.get_cards_by_faction('guardian')
    print(f"   Total: {len(guardian_cards)} cards")
    
    # Query 4: Search for weapons
    print("\n4. Search for 'weapon' in card text:")
    weapon_cards = query.search_cards('weapon', field='text')
    print(f"   Found: {len(weapon_cards)} cards")
    
    # Query 5: Validate deck
    print("\n5. Validate sample deck for Roland Banks:")
    sample_deck = ['01001']  # Just investigator for demo
    is_valid, errors = query.validate_deck(sample_deck, '01001', max_cycle=2)
    print(f"   Valid: {is_valid}")
    if errors:
        print(f"   Errors: {errors[:3]}")
    
    print("\n" + "=" * 60)
    print("✅ Query system ready!")

if __name__ == '__main__':
    main()
