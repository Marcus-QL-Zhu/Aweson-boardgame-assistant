#!/usr/bin/env python3
"""
FAQ Query System for Arkham Horror LCG Rules
Integrates card data lookup with FAQ/rule retrieval
"""

import json
import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

class FAQQueryEngine:
    """FAQ Query Engine - Card data + FAQ integration"""
    
    def __init__(self, base_dir: str = None):
        if base_dir is None:
            base_dir = Path(__file__).parent.parent
        self.base_dir = Path(base_dir)
        self.data_dir = self.base_dir / "data"
        self.cards_index = None
        self.glossary_cache = {}
        
    def load_cards_index(self) -> bool:
        """Load card index from arkhamdb-cards skill"""
        # Try to load from arkhamdb-cards skill
        cards_index_path = Path("/home/admin/.openclaw/workspace/skills/arkhamdb-cards/data/indexes/master_index.json")
        if cards_index_path.exists():
            try:
                with open(cards_index_path, 'r', encoding='utf-8') as f:
                    self.cards_index = json.load(f)
                print(f"✅ Loaded {len(self.cards_index)} cards from index")
                return True
            except Exception as e:
                print(f"❌ Error loading cards index: {e}")
                return False
        else:
            print(f"❌ Cards index not found at {cards_index_path}")
            return False
    
    def search_card_by_name(self, name: str) -> List[Dict]:
        """Search card by name (partial match)"""
        if not self.cards_index:
            return []
        
        name_lower = name.lower()
        results = []
        
        for card in self.cards_index:
            card_name = card.get('name', '').lower()
            # Exact match or partial match
            if name_lower in card_name or card_name in name_lower:
                results.append(card)
        
        return results
    
    def get_card_by_code(self, code: str) -> Optional[Dict]:
        """Get card by exact code"""
        if not self.cards_index:
            return None
        
        for card in self.cards_index:
            if card.get('code') == code:
                return card
        return None
    
    def load_glossary_file(self, letter: str) -> str:
        """Load glossary file for a letter"""
        if letter in self.glossary_cache:
            return self.glossary_cache[letter]
        
        glossary_path = self.data_dir / "glossary" / f"{letter.lower()}.md"
        if glossary_path.exists():
            try:
                with open(glossary_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                self.glossary_cache[letter] = content
                return content
            except Exception as e:
                print(f"❌ Error loading glossary {letter}: {e}")
                return ""
        return ""
    
    def search_faq_by_card_name(self, card_name: str) -> List[Dict]:
        """Search FAQ entries mentioning a card name"""
        results = []
        
        # Get first letter of card name for glossary file
        first_letter = card_name[0].lower() if card_name else 'a'
        
        # Load glossary files that might contain this card
        letters_to_check = set()
        for word in card_name.split():
            if word:
                letters_to_check.add(word[0].lower())
        letters_to_check.add(first_letter)
        
        # Also check all glossary files for FAQ entries
        glossary_dir = self.data_dir / "glossary"
        if glossary_dir.exists():
            for file in glossary_dir.glob("*.md"):
                content = self.load_glossary_file(file.stem)
                if not content:
                    continue
                
                # Search for card name in content
                card_name_lower = card_name.lower()
                if card_name_lower in content.lower():
                    # Extract relevant sections
                    sections = self._extract_faq_sections(content, card_name)
                    results.extend(sections)
        
        return results
    
    def _extract_faq_sections(self, content: str, card_name: str) -> List[Dict]:
        """Extract FAQ sections mentioning a card"""
        sections = []
        card_name_lower = card_name.lower()
        
        # Split by headers (## or ###)
        parts = re.split(r'\n##+ ', content)
        
        for part in parts:
            if card_name_lower in part.lower():
                # Check if it's an FAQ entry
                is_faq = "(Added in FAQ" in part or "(Amended in FAQ" in part
                
                # Extract title
                title_match = re.match(r'^(.+?)\n', part)
                title = title_match.group(1).strip() if title_match else "Unknown"
                
                sections.append({
                    'title': title,
                    'content': part.strip(),
                    'is_faq': is_faq,
                    'card_mentioned': card_name
                })
        
        return sections
    
    def search_rules_by_keyword(self, keyword: str) -> List[Dict]:
        """Search rules by keyword across all glossary files"""
        results = []
        keyword_lower = keyword.lower()
        
        # Check all glossary files
        glossary_dir = self.data_dir / "glossary"
        if glossary_dir.exists():
            for file in glossary_dir.glob("*.md"):
                content = self.load_glossary_file(file.stem)
                if keyword_lower in content.lower():
                    sections = self._extract_faq_sections(content, keyword)
                    results.extend(sections)
        
        return results
    
    def query(self, user_query: str) -> Dict:
        """
        Main query function - integrates card lookup + FAQ search
        
        Flow:
        1. Extract potential card names from query
        2. Search for cards in index
        3. Search FAQ for each card
        4. Search general rules
        5. Return integrated results
        """
        results = {
            'query': user_query,
            'cards_found': [],
            'faq_entries': [],
            'rule_entries': [],
            'errors': []
        }
        
        # Load cards index
        if not self.cards_index:
            if not self.load_cards_index():
                results['errors'].append("Failed to load cards index")
                return results
        
        # Step 1: Extract potential card names (capitalized words, quoted text)
        potential_cards = self._extract_card_names(user_query)
        
        # Step 2: Search for cards
        for card_name in potential_cards:
            cards = self.search_card_by_name(card_name)
            if cards:
                results['cards_found'].extend(cards)
                
                # Step 3: Search FAQ for each found card
                for card in cards[:3]:  # Limit to top 3 matches
                    faq_entries = self.search_faq_by_card_name(card.get('name', ''))
                    results['faq_entries'].extend(faq_entries)
        
        # Step 4: Search general rules
        rule_entries = self.search_rules_by_keyword(user_query)
        results['rule_entries'].extend(rule_entries)
        
        # Deduplicate
        results['cards_found'] = self._deduplicate_cards(results['cards_found'])
        results['faq_entries'] = self._deduplicate_faq(results['faq_entries'])
        
        return results
    
    def _extract_card_names(self, text: str) -> List[str]:
        """Extract potential card names from query"""
        names = []
        
        # Look for quoted text (potential card names)
        quoted = re.findall(r'"([^"]+)"', text)
        names.extend(quoted)
        
        # Look for capitalized phrases (2-4 words)
        words = text.split()
        for i in range(len(words)):
            for length in [4, 3, 2]:
                if i + length <= len(words):
                    phrase = ' '.join(words[i:i+length])
                    # Check if phrase has capitalized words
                    if any(c.isupper() for c in phrase):
                        names.append(phrase)
        
        # Remove duplicates and short words
        names = list(set([n.strip() for n in names if len(n.strip()) > 2]))
        
        return names
    
    def _deduplicate_cards(self, cards: List[Dict]) -> List[Dict]:
        """Remove duplicate cards by code"""
        seen = set()
        unique = []
        for card in cards:
            code = card.get('code')
            if code and code not in seen:
                seen.add(code)
                unique.append(card)
        return unique
    
    def _deduplicate_faq(self, entries: List[Dict]) -> List[Dict]:
        """Remove duplicate FAQ entries"""
        seen = set()
        unique = []
        for entry in entries:
            key = entry.get('title', '') + entry.get('content', '')[:50]
            if key not in seen:
                seen.add(key)
                unique.append(entry)
        return unique
    
    def format_output(self, results: Dict) -> str:
        """Format query results for display"""
        output = []
        
        output.append("=" * 60)
        output.append(f"🔍 Query: {results['query']}")
        output.append("=" * 60)
        
        # Cards found
        if results['cards_found']:
            output.append(f"\n📋 Cards Found ({len(results['cards_found'])}):")
            output.append("-" * 40)
            for card in results['cards_found'][:5]:  # Show top 5
                output.append(f"\n{card.get('name')} ({card.get('code')})")
                output.append(f"  Faction: {card.get('faction_name')}")
                output.append(f"  Type: {card.get('type_name')}")
                output.append(f"  Level: {card.get('level', 0)}")
                text = card.get('text', 'N/A')
                if text:
                    output.append(f"  Text: {text[:200]}...")
        else:
            output.append("\n❌ No cards found")
        
        # FAQ entries
        if results['faq_entries']:
            output.append(f"\n\n📖 FAQ Entries ({len(results['faq_entries'])}):")
            output.append("-" * 40)
            for entry in results['faq_entries'][:3]:  # Show top 3
                faq_badge = "[FAQ] " if entry.get('is_faq') else ""
                output.append(f"\n{faq_badge}{entry.get('title', 'Unknown')}")
                content = entry.get('content', '')
                # Show first 300 chars
                output.append(content[:300] + "..." if len(content) > 300 else content)
        else:
            output.append("\n\n❌ No FAQ entries found")
        
        # Rule entries
        if results['rule_entries']:
            output.append(f"\n\n📚 Rule Entries ({len(results['rule_entries'])}):")
            output.append("-" * 40)
            for entry in results['rule_entries'][:2]:
                output.append(f"\n{entry.get('title', 'Unknown')}")
                content = entry.get('content', '')
                output.append(content[:250] + "..." if len(content) > 250 else content)
        
        # Errors
        if results['errors']:
            output.append("\n\n⚠️ Errors:")
            for error in results['errors']:
                output.append(f"  - {error}")
        
        return '\n'.join(output)


def main():
    """Main entry point"""
    if len(sys.argv) < 2:
        print("Usage: python3 faq_query.py '<query>'")
        print("Example: python3 faq_query.py 'Daisy Walker additional action'")
        sys.exit(1)
    
    query = sys.argv[1]
    
    engine = FAQQueryEngine()
    results = engine.query(query)
    
    print(engine.format_output(results))


if __name__ == "__main__":
    main()
