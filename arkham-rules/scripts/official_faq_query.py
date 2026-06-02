#!/usr/bin/env python3
"""
Official FAQ v2.5 Query System
Searches FFG Official FAQ v2.5 content with priority enforcement

Priority Order:
1. Errata (Highest)
2. Rules and Clarification
3. Official FAQ v2.5
"""

import json
import os
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

class OfficialFAQQuery:
    """FFG Official FAQ v2.5 Query Engine"""
    
    def __init__(self, base_dir: str = None):
        if base_dir is None:
            base_dir = Path(__file__).parent.parent
        self.base_dir = Path(base_dir)
        self.data_dir = self.base_dir / "data" / "official_faq_v2.5"
        self.errata_dir = self.data_dir / "errata"
        
        # Data caches
        self.rulebook_errata = None
        self.campaign_errata = None
        self.card_errata = None
        self.rules_clarifications = None
        self.faq_v25 = None
        self.taboo_list = None
        
    def load_json(self, path: Path) -> Optional[Dict]:
        """Load JSON file"""
        if path.exists():
            try:
                with open(path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"❌ Error loading {path}: {e}")
                return None
        return None
    
    def load_all_data(self) -> bool:
        """Load all FAQ v2.5 data files"""
        loaded = False
        
        # Load Errata
        rulebook_path = self.errata_dir / "rulebook_errata.json"
        if (data := self.load_json(rulebook_path)):
            self.rulebook_errata = data
            loaded = True
            
        campaign_path = self.errata_dir / "campaign_errata.json"
        if (data := self.load_json(campaign_path)):
            self.campaign_errata = data
            loaded = True
            
        card_path = self.errata_dir / "card_errata.json"
        if (data := self.load_json(card_path)):
            self.card_errata = data
            loaded = True
            
        # Load Rules and Clarifications
        clarifications_path = self.data_dir / "rules_clarifications.json"
        if (data := self.load_json(clarifications_path)):
            self.rules_clarifications = data
            loaded = True
            
        # Load FAQ v2.5
        faq_path = self.data_dir / "faq_v2.5.json"
        if (data := self.load_json(faq_path)):
            self.faq_v25 = data
            loaded = True
            
        # Load Taboo List
        taboo_path = self.data_dir / "taboo_list.json"
        if (data := self.load_json(taboo_path)):
            self.taboo_list = data
            loaded = True
            
        return loaded
    
    def search_keywords(self, text: str, keywords: List[str]) -> bool:
        """Check if text contains any of the keywords"""
        text_lower = text.lower()
        for keyword in keywords:
            if keyword.lower() in text_lower:
                return True
        return False
    
    def search_errata(self, query: str) -> List[Dict]:
        """Search all errata entries"""
        results = []
        
        # Search Rulebook Errata (Priority 1)
        if self.rulebook_errata:
            for entry in self.rulebook_errata.get('entries', []):
                if self.search_keywords(query + " " + entry.get('section', ''), entry.get('keywords', [])):
                    entry['source_type'] = 'rulebook_errata'
                    entry['priority'] = 1
                    entry['priority_label'] = 'HIGHEST - Errata'
                    results.append(entry)
        
        # Search Campaign Errata (Priority 1)
        if self.campaign_errata:
            for entry in self.campaign_errata.get('entries', []):
                if self.search_keywords(query + " " + entry.get('section', ''), entry.get('keywords', [])):
                    entry['source_type'] = 'campaign_errata'
                    entry['priority'] = 1
                    entry['priority_label'] = 'HIGHEST - Errata'
                    results.append(entry)
        
        # Search Card Errata (Priority 1)
        if self.card_errata:
            for entry in self.card_errata.get('entries', []):
                if self.search_keywords(query + " " + entry.get('card_name', ''), entry.get('keywords', [])):
                    entry['source_type'] = 'card_errata'
                    entry['priority'] = 1
                    entry['priority_label'] = 'HIGHEST - Errata'
                    results.append(entry)
        
        return results
    
    def search_clarifications(self, query: str) -> List[Dict]:
        """Search Rules and Clarifications"""
        results = []
        
        if self.rules_clarifications:
            for entry in self.rules_clarifications.get('entries', []):
                if self.search_keywords(query + " " + entry.get('topic', ''), entry.get('keywords', [])):
                    entry['source_type'] = 'rules_clarification'
                    entry['priority'] = 2
                    entry['priority_label'] = 'HIGH - Rules and Clarification'
                    results.append(entry)
        
        return results
    
    def search_faq_v25(self, query: str) -> List[Dict]:
        """Search Official FAQ v2.5"""
        results = []
        
        if self.faq_v25:
            for entry in self.faq_v25.get('entries', []):
                if self.search_keywords(query + " " + entry.get('topic', ''), entry.get('keywords', [])):
                    entry['source_type'] = 'faq_v2.5'
                    entry['priority'] = 3
                    entry['priority_label'] = 'HIGH - Official FAQ v2.5'
                    results.append(entry)
        
        return results
    
    def search_taboo(self, query: str) -> List[Dict]:
        """Search Taboo List"""
        results = []
        
        if self.taboo_list:
            for entry in self.taboo_list.get('taboo_cards', []):
                if self.search_keywords(query + " " + entry.get('card_name', ''), entry.get('keywords', [])):
                    entry['source_type'] = 'taboo_list'
                    entry['priority'] = 1
                    entry['priority_label'] = 'HIGHEST - Taboo'
                    results.append(entry)
        
        return results
    
    def query(self, search_query: str) -> Dict:
        """
        Main query function - searches all v2.5 sources with priority
        
        Returns dict with:
        - errata: List of errata entries (Priority 1)
        - clarifications: List of clarification entries (Priority 2)
        - faq: List of FAQ entries (Priority 3)
        - taboo: List of taboo entries (Priority 1)
        - total_results: Total count
        """
        # Load data if not already loaded
        if not any([self.rulebook_errata, self.card_errata, self.rules_clarifications, self.faq_v25]):
            self.load_all_data()
        
        # Search in priority order
        errata_results = self.search_errata(search_query)
        clarification_results = self.search_clarifications(search_query)
        faq_results = self.search_faq_v25(search_query)
        taboo_results = self.search_taboo(search_query)
        
        return {
            'errata': errata_results,
            'clarifications': clarification_results,
            'faq': faq_results,
            'taboo': taboo_results,
            'total_results': len(errata_results) + len(clarification_results) + len(faq_results) + len(taboo_results),
            'source': 'FFG Official FAQ v2.5',
            'priority_enforced': True
        }
    
    def format_output(self, results: Dict) -> str:
        """Format query results for display"""
        output = []
        output.append("## 📋 FFG Official FAQ v2.5 检索结果\n")
        output.append(f"**来源**: {results['source']}")
        output.append(f"**优先级**: 已强制执行\n")
        
        if results['total_results'] == 0:
            output.append("❌ 未找到匹配的 v2.5 官方内容\n")
            return "\n".join(output)
        
        # Errata (Priority 1)
        if results['errata']:
            output.append("### ⚠️ Errata（勘误）- 最高优先级\n")
            for entry in results['errata']:
                output.append(f"**{entry.get('section', entry.get('card_name', 'Unknown'))}** ({entry.get('version_added', '')})")
                output.append(f"- **来源**: {entry.get('page_reference', entry.get('source_type', ''))}")
                output.append(f"- **类型**: {entry.get('type', '')}")
                if entry.get('original_text'):
                    output.append(f"- **原文**: {entry['original_text']}")
                output.append(f"- **修正**: {entry.get('corrected_text', 'N/A')}")
                if entry.get('notes'):
                    output.append(f"- **说明**: {entry['notes']}")
                output.append("")
        
        # Clarifications (Priority 2)
        if results['clarifications']:
            output.append("### 📚 Rules and Clarification（规则澄清）- 高优先级\n")
            for entry in results['clarifications']:
                output.append(f"**{entry.get('topic', 'Unknown')}**")
                output.append(f"- **来源**: {entry.get('official_source', '')}")
                output.append(f"- **问题**: {entry.get('question', '')}")
                output.append(f"- **回答**: {entry.get('answer', '')}")
                if entry.get('related_cards'):
                    output.append(f"- **相关卡牌**: {', '.join(entry['related_cards'])}")
                output.append("")
        
        # FAQ v2.5 (Priority 3)
        if results['faq']:
            output.append("### ❓ Official FAQ v2.5（官方 FAQ）- 高优先级\n")
            for entry in results['faq']:
                output.append(f"**{entry.get('topic', 'Unknown')}**")
                output.append(f"- **问题**: {entry.get('question', '')}")
                output.append(f"- **回答**: {entry.get('answer', '')}")
                output.append("")
        
        # Taboo List (Priority 1)
        if results['taboo']:
            output.append("### 🚫 Taboo List（禁忌列表）- 最高优先级\n")
            for entry in results['taboo']:
                output.append(f"**{entry.get('card_name', entry.get('card_code', 'Unknown'))}**")
                output.append(f"- **限制**: {entry.get('restriction', '')}")
                output.append(f"- **原因**: {entry.get('reason', '')}")
                output.append("")
        
        return "\n".join(output)


def main():
    """Main entry point"""
    if len(sys.argv) < 2:
        print("Usage: python3 official_faq_query.py <search_query>")
        print("Example: python3 official_faq_query.py 'Rod of Carnamagos'")
        sys.exit(1)
    
    query = " ".join(sys.argv[1:])
    
    engine = OfficialFAQQuery()
    
    if not engine.load_all_data():
        print("⚠️ 警告：未能加载所有 v2.5 数据文件")
        print("请确保数据文件存在于 data/official_faq_v2.5/ 目录中")
    
    results = engine.query(query)
    print(engine.format_output(results))
    
    # Return exit code based on results
    sys.exit(0 if results['total_results'] > 0 else 1)


if __name__ == "__main__":
    main()
