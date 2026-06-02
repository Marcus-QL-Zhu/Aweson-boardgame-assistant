#!/usr/bin/env python3
"""
Arkham Horror LCG Rules Query Tool
On-demand rule lookup without loading the entire rulebook.
"""

import sys
import os
import re
import argparse
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
GLOSSARY_DIR = DATA_DIR / "glossary"
APPENDICES_DIR = DATA_DIR / "appendices"

def get_glossary_file(letter):
    """Get glossary file for a specific letter."""
    file_path = GLOSSARY_DIR / f"{letter.lower()}.md"
    if file_path.exists():
        return file_path.read_text(encoding='utf-8')
    return None

def query_term(term):
    """Query a specific glossary term."""
    term_lower = term.lower()
    first_letter = term_lower[0]
    
    # Get glossary file
    content = get_glossary_file(first_letter)
    if not content:
        return f"❌ No glossary entries found for letter '{first_letter.upper()}'"
    
    # Parse entries (looking for ## Term Name)
    entries = re.split(r'\n## ', content)
    
    # First entry is the header, skip it
    for entry in entries[1:]:
        lines = entry.strip().split('\n')
        if not lines:
            continue
        
        entry_title = lines[0].strip()
        entry_title_lower = entry_title.lower()
        
        # Check for exact match or contains
        if term_lower == entry_title_lower or term_lower in entry_title_lower:
            return f"## {entry}\n"
    
    # Try fuzzy search
    for entry in entries[1:]:
        lines = entry.strip().split('\n')
        if not lines:
            continue
        
        entry_title = lines[0].strip()
        entry_lower = entry.lower()
        
        if term_lower in entry_lower:
            return f"## {entry}\n"
    
    return f"❌ Term '{term}' not found in glossary. Try `arkham-rules list {first_letter}` to see available terms."

def query_appendix(number):
    """Query a specific appendix."""
    roman = {1: 'i', 2: 'ii', 3: 'iii', 4: 'iv'}.get(number, str(number))
    file_path = APPENDICES_DIR / f"appendix_{roman}.md"
    
    if file_path.exists():
        return file_path.read_text(encoding='utf-8')
    
    return f"❌ Appendix {roman.upper()} not found."

def show_golden_rules():
    """Show Golden Rules."""
    file_path = DATA_DIR / "golden_rules.md"
    if file_path.exists():
        return file_path.read_text(encoding='utf-8')
    return "❌ Golden Rules not found."

def show_grim_rule():
    """Show Grim Rule."""
    file_path = DATA_DIR / "grim_rule.md"
    if file_path.exists():
        return file_path.read_text(encoding='utf-8')
    return "❌ Grim Rule not found."

def show_silver_rule():
    """Show Silver Rule."""
    file_path = DATA_DIR / "silver_rule.md"
    if file_path.exists():
        return file_path.read_text(encoding='utf-8')
    return "❌ Silver Rule not found."

def show_faq_reference():
    """Show FAQ reference information."""
    file_path = DATA_DIR / "FAQ_REFERENCE.md"
    if file_path.exists():
        return file_path.read_text(encoding='utf-8')
    return "❌ FAQ Reference not found."

def list_terms(letter=None):
    """List available glossary terms."""
    if letter:
        # List terms for specific letter
        content = get_glossary_file(letter)
        if not content:
            return f"❌ No glossary entries for letter '{letter.upper()}'"
        
        # Extract term names
        terms = re.findall(r'\n## ([^\n]+)', content)
        result = f"📚 Glossary terms starting with '{letter.upper()}':\n\n"
        for term in terms:
            result += f"  • {term}\n"
        return result
    else:
        # List all available letters
        result = "📚 Available glossary sections:\n\n"
        for file in sorted(GLOSSARY_DIR.glob("*.md")):
            letter = file.stem.upper()
            content = file.read_text(encoding='utf-8')
            count = len(re.findall(r'\n## ', content))
            result += f"  • {letter}: {count} terms\n"
        return result

def search_keyword(keyword):
    """Search for keyword across all rules."""
    keyword_lower = keyword.lower()
    results = []
    
    # Search glossary files
    for file in GLOSSARY_DIR.glob("*.md"):
        content = file.read_text(encoding='utf-8')
        if keyword_lower in content.lower():
            # Find matching entries
            entries = re.split(r'\n## ', content)
            for entry in entries[1:]:
                if keyword_lower in entry.lower():
                    lines = entry.strip().split('\n')
                    if lines:
                        term = lines[0].strip()
                        # Show first paragraph as preview
                        preview = '\n'.join(lines[1:4]).strip()
                        results.append(f"📖 {term}\n   {preview[:150]}...\n")
    
    if not results:
        return f"❌ No results found for '{keyword}'"
    
    result = f"🔍 Search results for '{keyword}':\n\n"
    result += '\n'.join(results[:10])  # Limit to 10 results
    
    if len(results) > 10:
        result += f"\n... and {len(results) - 10} more results. Use `query <term>` for full entry."
    
    return result

def main():
    parser = argparse.ArgumentParser(
        description="Arkham Horror LCG Rules Reference",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s query "forced ability"    # Query specific term
  %(prog)s query action              # Query term
  %(prog)s appendix i                # Show Appendix I
  %(prog)s search attack             # Search all rules
  %(prog)s golden                    # Show Golden Rules
  %(prog)s grim                      # Show Grim Rule
  %(prog)s silver                    # Show Silver Rule
  %(prog)s faq                       # Show FAQ reference
  %(prog)s list a                    # List terms starting with 'A'
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to run')
    
    # Query command
    query_parser = subparsers.add_parser('query', help='Query a glossary term')
    query_parser.add_argument('term', help='Term to query (use quotes for multi-word)')
    
    # Appendix command
    appendix_parser = subparsers.add_parser('appendix', help='Show appendix')
    appendix_parser.add_argument('number', choices=['i', 'ii', 'iii', 'iv', '1', '2', '3', '4'],
                                help='Appendix number (i-iv or 1-4)')
    
    # Search command
    search_parser = subparsers.add_parser('search', help='Search across all rules')
    search_parser.add_argument('keyword', help='Keyword to search for')
    
    # List command
    list_parser = subparsers.add_parser('list', help='List glossary terms')
    list_parser.add_argument('letter', nargs='?', help='Filter by starting letter')
    
    # Golden/Grim/Silver rules
    subparsers.add_parser('golden', help='Show Golden Rules')
    subparsers.add_parser('grim', help='Show Grim Rule')
    subparsers.add_parser('silver', help='Show Silver Rule')
    
    # FAQ command
    subparsers.add_parser('faq', help='Show FAQ reference information')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    # Execute command
    if args.command == 'query':
        print(query_term(args.term))
    elif args.command == 'appendix':
        number = int(args.number) if args.number.isdigit() else {'i': 1, 'ii': 2, 'iii': 3, 'iv': 4}[args.number]
        print(query_appendix(number))
    elif args.command == 'search':
        print(search_keyword(args.keyword))
    elif args.command == 'list':
        print(list_terms(args.letter))
    elif args.command == 'golden':
        print(show_golden_rules())
    elif args.command == 'grim':
        print(show_grim_rule())
    elif args.command == 'silver':
        print(show_silver_rule())
    elif args.command == 'faq':
        print(show_faq_reference())

if __name__ == '__main__':
    main()
