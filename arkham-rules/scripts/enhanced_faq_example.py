#!/usr/bin/env python3
"""
Arkham Rules - Enhanced FAQ Query Example

Demonstrates how to integrate Web FAQ query with local rules.
Web FAQ has highest priority.

Usage:
    python3 scripts/enhanced_faq_example.py <card_code>
    python3 scripts/enhanced_faq_example.py 10050
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.web_faq_query import query_web_faq


def enhanced_rule_query(card_code: str, card_name: str = None) -> str:
    """
    Enhanced rule query with Web FAQ priority.
    
    Flow:
    1. Query Web FAQ (highest priority)
    2. Query local FAQ (fallback)
    3. Query base rules (fallback)
    
    Args:
        card_code: Card code (e.g., "10050")
        card_name: Optional card name for context
    
    Returns:
        Formatted rule explanation
    """
    output = []
    
    # Step 1: Query Web FAQ (highest priority)
    output.append("## 🌐 Web FAQ (Latest)")
    output.append("")
    web_faq = query_web_faq(card_code, include_comments=False)
    output.append(web_faq)
    output.append("")
    
    # Step 2: Query local FAQ (if exists)
    output.append("## 📚 Local FAQ (Cached)")
    output.append("")
    output.append("*Check local glossary/*.md files*")
    output.append("")
    
    # Step 3: Base rules reference
    output.append("## 📖 Base Rules Reference")
    output.append("")
    output.append("*Consult golden/grim/silver rules if needed*")
    output.append("")
    
    # Priority note
    output.append("---")
    output.append("")
    output.append("**Note:** Web FAQ has highest priority. If there's a conflict,")
    output.append("follow the Web FAQ explanation.")
    output.append("")
    
    return "\n".join(output)


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/enhanced_faq_example.py <card_code>")
        print("Example: python3 scripts/enhanced_faq_example.py 10050")
        sys.exit(1)
    
    card_code = sys.argv[1]
    result = enhanced_rule_query(card_code)
    print(result)


if __name__ == "__main__":
    main()
