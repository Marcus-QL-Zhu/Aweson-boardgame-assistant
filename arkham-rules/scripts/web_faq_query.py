#!/usr/bin/env python3
"""
ArkhamDB Web FAQ Query Script

Fetch latest FAQ from ArkhamDB card pages.
Web FAQ has higher priority than local rules.

Usage:
    python3 scripts/web_faq_query.py <card_code>
    python3 scripts/web_faq_query.py 10050
    python3 scripts/web_faq_query.py 01001
"""

import sys
import re
import json
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

try:
    import requests
except ImportError:
    print("❌ Missing dependency: requests")
    print("Install with: pip3 install requests")
    sys.exit(1)


def fetch_card_page(card_code: str) -> str:
    """Fetch card page HTML from ArkhamDB."""
    url = f"https://arkhamdb.com/card/{card_code}"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.5",
        "Connection": "keep-alive",
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"❌ Failed to fetch card page: {e}")
        return None


def extract_faq_from_html(html: str) -> dict:
    """
    Extract FAQ section from ArkhamDB card page HTML.
    
    Returns dict with:
    - card_name: str
    - card_code: str
    - faqs: list of dict {question, answer, source, date}
    - last_updated: str
    - comments: list of str (user comments, not official FAQ)
    """
    result = {
        "card_name": None,
        "card_code": None,
        "faqs": [],
        "last_updated": None,
        "comments": []
    }
    
    # Extract card name from title or h1
    name_match = re.search(r'<title>([^·]+)·', html)
    if name_match:
        result["card_name"] = name_match.group(1).strip()
    
    # Extract card code from URL pattern in HTML
    code_match = re.search(r'/card/(\d+)', html)
    if code_match:
        result["card_code"] = code_match.group(1)
    
    # Extract FAQ section - new HTML structure
    # Look for <h4 id="faq-header">FAQs</h4>
    faq_header_match = re.search(r'<h4\s+id="faq-header">\s*FAQs\s*</h4>', html, re.IGNORECASE)
    
    if faq_header_match:
        # Find the FAQ content after the header
        faq_start = faq_header_match.end()
        
        # Look for FAQ entries within <article class="review"> tags
        # Pattern: <strong>Q:</strong> ... <strong>A:</strong> ...
        faq_entries = re.findall(
            r'<article[^>]*class="review"[^>]*>.*?'
            r'<strong>Q:</strong>\s*(.+?)\s*'
            r'<strong>A:</strong>\s*(.+?)'
            r'(?:</div>|<div|$)',
            html[faq_start:],
            re.DOTALL | re.IGNORECASE
        )
        
        for question, answer in faq_entries:
            # Clean HTML tags
            question = re.sub(r'<[^>]+>', '', question).strip()
            answer = re.sub(r'<[^>]+>', '', answer).strip()
            
            # Try to extract source/date from answer
            source_match = re.search(r'\(([^)]+)\)$', answer)
            source = source_match.group(1) if source_match else "Official FAQ"
            if source_match:
                answer = answer[:source_match.start()].strip()
            
            result["faqs"].append({
                "question": question,
                "answer": answer,
                "source": source
            })
    
    # Extract last updated date
    updated_match = re.search(r'Last updated\s+(\d+/\d+/\d+)', html)
    if updated_match:
        result["last_updated"] = updated_match.group(1)
    
    # Extract user comments (not official FAQ, but useful context)
    # Comments typically start with dates like "1/20/25", "3/11/24", etc.
    comment_pattern = re.compile(r'\n\s*(\d+/\d+/\d+)\n(.+?)(?=\n\s*\d+/\d+/\d+\n|$)', re.DOTALL)
    comments = comment_pattern.findall(html)
    
    for date, content in comments:
        # Clean up comment content
        clean_content = re.sub(r'<[^>]+>', '', content)  # Remove HTML tags
        clean_content = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', clean_content)  # Remove markdown links
        result["comments"].append({
            "date": date,
            "content": clean_content.strip()
        })
    
    return result


def format_output(data: dict, include_comments: bool = False) -> str:
    """Format FAQ data for display."""
    if not data:
        return "❌ Failed to fetch card data"
    
    output = []
    output.append(f"## 📋 {data.get('card_name', 'Unknown Card')} ({data.get('card_code', 'N/A')})")
    output.append("")
    
    if data.get("last_updated"):
        output.append(f"**Last Updated:** {data['last_updated']}")
        output.append("")
    
    if data.get("faqs"):
        output.append("### 📖 Official FAQ")
        output.append("")
        for i, faq in enumerate(data["faqs"], 1):
            output.append(f"**{i}. Q:** {faq['question']}")
            output.append(f"   **A:** {faq['answer']}")
            output.append(f"   _Source: {faq['source']}_")
            output.append("")
    else:
        output.append("### ⚠️ No Official FAQ Found")
        output.append("")
        output.append("This card may not have official FAQ entries.")
        output.append("")
    
    if include_comments and data.get("comments"):
        output.append("### 💬 Community Comments (Unofficial)")
        output.append("")
        for comment in data["comments"][:5]:  # Limit to 5 comments
            output.append(f"**{comment['date']}:** {comment['content'][:200]}...")
            output.append("")
    
    return "\n".join(output)


def query_web_faq(card_code: str, include_comments: bool = False, raw: bool = False) -> dict | str:
    """
    Main function to query web FAQ for a card.
    
    Args:
        card_code: Card code (e.g., "10050", "01001")
        include_comments: Include community comments (default: False)
        raw: Return raw dict instead of formatted string (default: False)
    
    Returns:
        dict or str: FAQ data or formatted output
    """
    # Fetch card page
    html = fetch_card_page(card_code)
    if not html:
        return {"error": "Failed to fetch card page"} if raw else "❌ Failed to fetch card page"
    
    # Extract FAQ
    data = extract_faq_from_html(html)
    
    if raw:
        return data
    
    return format_output(data, include_comments)


def main():
    """CLI entry point."""
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/web_faq_query.py <card_code> [options]")
        print("")
        print("Options:")
        print("  --comments    Include community comments")
        print("  --json        Output as JSON")
        print("")
        print("Examples:")
        print("  python3 scripts/web_faq_query.py 10050")
        print("  python3 scripts/web_faq_query.py 01001 --comments")
        print("  python3 scripts/web_faq_query.py 10050 --json")
        sys.exit(1)
    
    card_code = sys.argv[1]
    include_comments = "--comments" in sys.argv
    output_json = "--json" in sys.argv
    
    # Query FAQ
    result = query_web_faq(card_code, include_comments, raw=output_json)
    
    if output_json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(result)


if __name__ == "__main__":
    main()
