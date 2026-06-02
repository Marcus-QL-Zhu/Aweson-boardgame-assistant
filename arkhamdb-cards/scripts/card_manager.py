#!/usr/bin/env python3
"""
ArkhamDB Card Data Manager
Download and manage card data from ArkhamDB API
"""

import json
import os
import sys
import time

# Disable output buffering
sys.stdout.reconfigure(line_buffering=True)
from pathlib import Path
from urllib.request import urlopen, Request
from urllib.error import HTTPError, URLError

# Paths
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
CARDS_DIR = DATA_DIR / "cards"
PACKS_FILE = DATA_DIR / "packs.json"
LOG_FILE = BASE_DIR / "logs" / "download.log"

# API
API_BASE = "https://arkhamdb.com/api/public"

def log(message):
    """Log message to console and file."""
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    log_msg = f"[{timestamp}] {message}"
    print(log_msg)
    
    # Ensure log directory exists
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(log_msg + '\n')

def load_packs():
    """Load pack metadata."""
    with open(PACKS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def download_pack(pack_code, pack_name):
    """Download cards for a specific pack."""
    url = f"{API_BASE}/cards/{pack_code}"
    output_file = CARDS_DIR / f"{pack_code}.json"
    
    log(f"📥 Downloading {pack_name} ({pack_code})...")
    log(f"   URL: {url}")
    
    try:
        start_time = time.time()
        req = Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        
        with urlopen(req, timeout=60) as response:
            content = response.read()
            download_time = time.time() - start_time
            
            # Parse JSON
            cards = json.loads(content.decode('utf-8'))
            
            # Save to file
            CARDS_DIR.mkdir(parents=True, exist_ok=True)
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(cards, f, indent=2, ensure_ascii=False)
            
            file_size = len(content) / 1024  # KB
            log(f"   ✅ Downloaded {len(cards)} cards in {download_time:.1f}s ({file_size:.1f} KB)")
            
            return {
                'success': True,
                'count': len(cards),
                'time': download_time,
                'size': file_size
            }
            
    except HTTPError as e:
        log(f"   ❌ HTTP Error {e.code}: {e.reason}")
        return {'success': False, 'error': f'HTTP {e.code}'}
    except URLError as e:
        log(f"   ❌ URL Error: {e.reason}")
        return {'success': False, 'error': str(e.reason)}
    except Exception as e:
        log(f"   ❌ Error: {type(e).__name__}: {e}")
        return {'success': False, 'error': str(e)}

def download_all():
    """Download all packs."""
    data = load_packs()
    packs = data['packs']
    
    log("=" * 60)
    log("🎴 Starting full card data download")
    log(f"📦 Total packs: {len(packs)}")
    log("=" * 60)
    
    results = []
    total_cards = 0
    total_time = 0
    
    for i, pack in enumerate(packs, 1):
        log(f"\n[{i}/{len(packs)}] Downloading {pack['name']}...")
        result = download_pack(pack['code'], pack['name'])
        results.append({
            'code': pack['code'],
            'name': pack['name'],
            **result
        })
        
        if result['success']:
            total_cards += result['count']
            total_time += result['time']
        
        # Small delay between requests
        if i < len(packs):
            time.sleep(1)
    
    # Summary
    log("\n" + "=" * 60)
    log("📊 Download Summary")
    log("=" * 60)
    
    success_count = sum(1 for r in results if r['success'])
    log(f"✅ Successful: {success_count}/{len(packs)}")
    log(f"🃏 Total cards: {total_cards}")
    log(f"⏱️  Total time: {total_time:.1f}s")
    log(f"💾 Data directory: {CARDS_DIR}")
    
    # Save summary
    summary_file = DATA_DIR / "download_summary.json"
    with open(summary_file, 'w', encoding='utf-8') as f:
        json.dump({
            'timestamp': time.strftime("%Y-%m-%d %H:%M:%S"),
            'total_packs': len(packs),
            'successful': success_count,
            'total_cards': total_cards,
            'total_time': total_time,
            'results': results
        }, f, indent=2)
    
    log(f"📝 Summary saved to: {summary_file}")

def download_specific(pack_code):
    """Download specific pack."""
    data = load_packs()
    pack = next((p for p in data['packs'] if p['code'] == pack_code), None)
    
    if not pack:
        log(f"❌ Pack '{pack_code}' not found")
        return
    
    result = download_pack(pack['code'], pack['name'])
    
    if result['success']:
        log(f"\n✅ Downloaded {result['count']} cards to {CARDS_DIR}/{pack_code}.json")

def show_status():
    """Show download status."""
    data = load_packs()
    packs = data['packs']
    
    log("=" * 60)
    log("📊 Download Status")
    log("=" * 60)
    
    downloaded = 0
    total_cards = 0
    
    for pack in packs:
        pack_file = CARDS_DIR / f"{pack['code']}.json"
        if pack_file.exists():
            try:
                with open(pack_file, 'r', encoding='utf-8') as f:
                    cards = json.load(f)
                    count = len(cards)
                    size = pack_file.stat().st_size / 1024
                    log(f"✅ {pack['name']:<40} {count:>4} cards ({size:>6.1f} KB)")
                    downloaded += 1
                    total_cards += count
            except:
                log(f"⚠️  {pack['name']:<40} Error reading file")
        else:
            log(f"⬜ {pack['name']:<40} Not downloaded")
    
    log("=" * 60)
    log(f"📦 Downloaded: {downloaded}/{len(packs)} packs")
    log(f"🃏 Total cards: {total_cards}")

def list_packs():
    """List all packs."""
    data = load_packs()
    
    log("=" * 60)
    log("📦 Available Packs")
    log("=" * 60)
    
    current_cycle = None
    for pack in data['packs']:
        cycle = data['cycles'].get(str(pack['cycle']), 'Unknown')
        if cycle != current_cycle:
            current_cycle = cycle
            log(f"\n📚 {cycle}")
        
        status = "✅" if (CARDS_DIR / f"{pack['code']}.json").exists() else "⬜"
        log(f"   {status} {pack['code']:<10} {pack['name']:<35} ({pack['known']}/{pack['total']} cards)")

def main():
    if len(sys.argv) < 2:
        print("Usage: arkhamdb-cards <command> [args]")
        print("\nCommands:")
        print("  download all              Download all packs")
        print("  download <pack_code>      Download specific pack")
        print("  status                    Show download status")
        print("  list                      List all packs")
        print("\nExamples:")
        print("  arkhamdb-cards download core")
        print("  arkhamdb-cards download dwl")
        print("  arkhamdb-cards status")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "download":
        if len(sys.argv) < 3:
            print("Usage: arkhamdb-cards download <pack_code>|all")
            sys.exit(1)
        
        if sys.argv[2] == "all":
            download_all()
        else:
            download_specific(sys.argv[2])
    
    elif command == "status":
        show_status()
    
    elif command == "list":
        list_packs()
    
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)

if __name__ == '__main__':
    main()
