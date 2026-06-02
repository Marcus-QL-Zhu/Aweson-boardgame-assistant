---
name: arkhamdb-cards
description: ArkhamDB Card Data Manager - Download, cache, and manage Arkham Horror LCG card data from ArkhamDB API.
author: Marcus Zhu
version: 1.0.0
homepage: https://arkhamdb.com/api/
triggers:
  - "download cards"
  - "update card data"
  - "arkhamdb"
metadata: {"clawdbot":{"emoji":"🃏","requires":{"bins":["python3"]}}}
---

# ArkhamDB Card Data Manager

Download, cache, and manage Arkham Horror LCG card data from ArkhamDB API.

## Features

- 📦 **Pack-based Download** - Download cards by expansion pack
- 💾 **Local Cache** - Store cards locally for fast access
- 🔄 **Incremental Update** - Only download changed packs
- 📊 **Data Statistics** - Track download progress and card counts

## Data Structure

```
arkhamdb-cards/
├── data/
│   ├── packs.json          # Pack metadata
│   └── cards/
│       ├── core.json       # Core Set cards
│       ├── dwl.json        # Dunwich Legacy
│       └── ...             # Other packs
└── logs/
    └── download.log        # Download history
```

## Commands

### Download All Cards
```bash
arkhamdb-cards download all    # Download all packs
```

### Download Specific Pack
```bash
arkhamdb-cards download core   # Download Core Set
arkhamdb-cards download dwl    # Download Dunwich Legacy
```

### Update Cards
```bash
arkhamdb-cards update          # Update all packs with changes
```

### Show Status
```bash
arkhamdb-cards status          # Show download status
arkhamdb-cards list            # List all packs
```

## API Endpoints

- `https://arkhamdb.com/api/public/packs/` - Get all packs
- `https://arkhamdb.com/api/public/cards/{pack_code}` - Get cards by pack
- `https://arkhamdb.com/api/public/card/{card_code}` - Get single card

## Data Format

Cards are stored in JSON format with fields:
- `code` - Card code (e.g., "01001")
- `name` - Card name
- `type_name` - Card type (Investigator, Asset, Event, etc.)
- `faction_name` - Faction (Guardian, Seeker, etc.)
- `pack_name` - Expansion pack
- `text` - Card text
- `traits` - Card traits
- `deck_requirements` - Deck building requirements
- `deck_options` - Deck building options

## Expansion Cycles (1-11)

Arkham Horror LCG is organized into 11 expansion cycles:

### Cycle 1: Core Set / Night of the Zealot
| Pack Code | Pack Name | Cards |
|-----------|-----------|-------|
| core | Core Set | 184 |
| rcore | Revised Core Set | 116 |
| core_2026 | Core Set 2026 | 104 |

### Cycle 2: The Dunwich Legacy
| Pack Code | Pack Name | Type | Cards |
|-----------|-----------|------|-------|
| dwl | The Dunwich Legacy | Deluxe | 104 |
| dwlp | Investigator Expansion | Deluxe | 0 |
| tmm | The Miskatonic Museum | Mythos #1 | 42 |
| tece | The Essex County Express | Mythos #2 | 37 |
| bota | Blood on the Altar | Mythos #3 | 41 |
| uau | Undimensioned and Unseen | Mythos #4 | 35 |
| wda | Where Doom Awaits | Mythos #5 | 39 |
| litas | Lost in Time and Space | Mythos #6 | 35 |
| dwlc | Campaign Expansion | Deluxe | 0 |

### Cycle 3: The Path to Carcosa
| Pack Code | Pack Name | Type | Cards |
|-----------|-----------|------|-------|
| ptc | The Path to Carcosa | Deluxe | 121 |
| ptcp | Investigator Expansion | Deluxe | 0 |
| eotp | Echoes of the Past | Mythos #1 | 41 |
| tuo | The Unspeakable Oath | Mythos #2 | 43 |
| apot | A Phantom of Truth | Mythos #3 | 40 |
| tpm | The Pallid Mask | Mythos #4 | 36 |
| bsr | Black Stars Rise | Mythos #5 | 43 |
| dca | Dim Carcosa | Mythos #6 | 59 |
| ptcc | Campaign Expansion | Deluxe | 0 |

### Cycle 4: The Forgotten Age
| Pack Code | Pack Name | Type | Cards |
|-----------|-----------|------|-------|
| tfa | The Forgotten Age | Deluxe | 102 |
| tfap | Investigator Expansion | Deluxe | 0 |
| tof | Threads of Fate | Mythos #1 | 56 |
| tbb | The Boundary Beyond | Mythos #2 | 43 |
| hote | Heart of the Elders | Mythos #3 | 39 |
| tcoa | The City of Archives | Mythos #4 | 36 |
| tdoy | The Depths of Yoth | Mythos #5 | 39 |
| sha | Shattered Aeons | Mythos #6 | 46 |
| tfac | Campaign Expansion | Deluxe | 0 |

### Cycle 5: The Circle Undone
| Pack Code | Pack Name | Type | Cards |
|-----------|-----------|------|-------|
| tcu | The Circle Undone | Deluxe | 110 |
| tcup | Investigator Expansion | Deluxe | 0 |
| tsn | The Secret Name | Mythos #1 | 42 |
| wos | The Wages of Sin | Mythos #2 | 57 |
| fgg | For the Greater Good | Mythos #3 | 44 |
| uad | Union and Disillusion | Mythos #4 | 48 |
| icc | In the Clutches of Chaos | Mythos #5 | 42 |
| bbt | Before the Black Throne | Mythos #6 | 34 |
| tcuc | Campaign Expansion | Deluxe | 0 |

### Cycle 6: The Dream-Eaters
| Pack Code | Pack Name | Type | Cards |
|-----------|-----------|------|-------|
| tde | The Dream-Eaters | Deluxe | 112 |
| tdep | Investigator Expansion | Deluxe | 0 |
| sfk | The Search for Kadath | Mythos #1 | 62 |
| tsh | A Thousand Shapes of Horror | Mythos #2 | 41 |
| dsm | Dark Side of the Moon | Mythos #3 | 40 |
| pnr | Point of No Return | Mythos #4 | 54 |
| wgd | Where the Gods Dwell | Mythos #5 | 47 |
| woc | Weaver of the Cosmos | Mythos #6 | 32 |
| tdec | Campaign Expansion | Deluxe | 0 |

### Cycle 7: The Innsmouth Conspiracy
| Pack Code | Pack Name | Type | Cards |
|-----------|-----------|------|-------|
| tic | The Innsmouth Conspiracy | Deluxe | 108 |
| ticp | Investigator Expansion | Deluxe | 0 |
| itd | In Too Deep | Mythos #1 | 44 |
| def | Devil Reef | Mythos #2 | 43 |
| hhg | Horror in High Gear | Mythos #3 | 42 |
| lif | A Light in the Fog | Mythos #4 | 42 |
| lod | The Lair of Dagon | Mythos #5 | 42 |
| itm | Into the Maelstrom | Mythos #6 | 40 |
| ticc | Campaign Expansion | Deluxe | 0 |

### Cycle 8: Edge of the Earth
| Pack Code | Pack Name | Type | Cards |
|-----------|-----------|------|-------|
| eoep | Investigator Expansion | Deluxe | 137 |
| eoec | Campaign Expansion | Deluxe | 266 |

### Cycle 9: The Scarlet Keys
| Pack Code | Pack Name | Type | Cards |
|-----------|-----------|------|-------|
| tskp | Investigator Expansion | Deluxe | 128 |
| tskc | Campaign Expansion | Deluxe | 311 |

### Cycle 10: The Feast of Hemlock Vale
| Pack Code | Pack Name | Type | Cards |
|-----------|-----------|------|-------|
| fhvp | Investigator Expansion | Deluxe | 140 |
| fhvc | Campaign Expansion | Deluxe | 301 |

### Cycle 11: The Drowned City
| Pack Code | Pack Name | Type | Cards |
|-----------|-----------|------|-------|
| tdcp | Investigator Expansion | Deluxe | 130 |
| tdcc | Campaign Expansion | Deluxe | 295 |

### Cycle Structure Notes

**Old Structure (Cycles 1-7):**
- 1 Deluxe Expansion
- 6 Mythos Packs
- Later split into Investigator/Campaign Expansions

**New Structure (Cycles 8-11):**
- Directly split into Investigator & Campaign Expansions
- No separate Mythos Packs

**Total: 11 Cycles, 109 Packs, ~3,890 Cards**

## Return to... Expansions (重返版本)

Enhanced versions of previous cycles with upgraded cards and new scenarios:

| Pack Code | Pack Name | Original Cycle | Index Cycle | Cards |
|-----------|-----------|----------------|-------------|-------|
| rtnotz | Return to the Night of the Zealot | Cycle 1 (Core) | **Cycle 2** | 10 |
| rtdwl | Return to the Dunwich Legacy | Cycle 2 (Dunwich) | **Cycle 3** | 11 |
| rtptc | Return to the Path to Carcosa | Cycle 3 (Carcosa) | **Cycle 4** | 13 |
| rttfa | Return to the Forgotten Age | Cycle 4 (Forgotten Age) | **Cycle 5** | 15 |
| rttcu | Return to the Circle Undone | Cycle 5 (Circle Undone) | **Cycle 6** | 15 |

**Total: 5 Return to... Expansions, 64 Cards**

### ⚠️ Important: Return to... Card Availability

Return to... expansion cards are **NOT available** in their original cycle. They become available in the **next cycle** (Index Cycle column above).

**Example:**
- Playing **Dunwich Legacy** campaign (Cycle 2): ❌ Cannot use rtdwl cards
- Playing **Return to Dunwich Legacy** campaign (Cycle 3): ✅ Can use rtdwl cards

This reflects the game progression: you must complete the original campaign before unlocking the Return to... version.

### What's Included in Return to... Expansions:
- Upgraded versions of existing player cards
- New scenario cards and encounter sets
- Revised campaign guide with new challenges
- Additional investigator options
- Enhanced replayability

## ⚠️ 重要：数据查询规范

**严禁编造卡牌信息！**

当无法正确查找到用户描述的卡牌时：
- ❌ **禁止**编造卡牌名称、效果、属性等任何信息
- ❌ **禁止**基于记忆或猜测回答
- ✅ **必须**直接向用户报错：
  > "未找到该卡牌，请核实卡牌名称或下载完整卡库数据"

**正确做法：**
1. 使用卡库查询系统检索
2. 未命中时直接报告失败
3. 绝不自行补充或猜测信息

---

## Card Index System (卡牌索引系统)

For fast deck building and card queries, we use a multi-layer index structure:

### Index Structure

```
data/indexes/
├── master_index.json          # All 3,890 cards with precomputed fields
├── by_investigator/           # 96 investigator-specific indexes
│   ├── 01001.json            # Roland Banks
│   ├── 01002.json            # Daisy Walker
│   └── ...
├── by_cycle/                  # 11 cycle indexes
│   ├── cycle_1.json          # Core Set cards
│   ├── cycle_2.json          # Core + Dunwich Legacy
│   └── ...
└── by_faction/                # 6 faction indexes
    ├── guardian.json
    ├── seeker.json
    └── ...
```

### Build Indexes

```bash
cd arkhamdb-cards
python3 scripts/build_indexes.py
```

**Build Time:** ~14 seconds for 3,890 cards

### Card Query System

Fast card queries using pre-built indexes:

```python
from scripts.card_query import CardQuery

query = CardQuery()

# Get cards for investigator (up to cycle 3)
roland_cards = query.get_cards_for_investigator('01001', max_cycle=3)

# Get all cards in cycle 4
cycle4_cards = query.get_cards_by_cycle(4)

# Get all Guardian cards
guardian_cards = query.get_cards_by_faction('guardian')

# Search for cards with "weapon" in text
weapon_cards = query.search_cards('weapon', field='text')

# Validate a deck
is_valid, errors = query.validate_deck(deck_cards, '01001', max_cycle=3)
```

**Query Performance:**
- Investigator lookup: ~0.01 seconds
- Cycle lookup: ~0.01 seconds
- Faction lookup: ~0.01 seconds
- Text search: ~0.1 seconds
- Deck validation: ~0.05 seconds

### Index Features

- **Precomputed Fields:** Each card includes cycle, faction, level, and compatibility info
- **Fast Queries:** O(1) lookup instead of scanning 109 pack files
- **Cycle Rules:** Automatically enforces "current cycle + previous cycles only" rule
- **Investigator Rules:** Pre-filtered cards based on deck building options
- **Validation:** Automatic integrity checks during build

### Validation

The build process includes:
1. **Data Integrity:** Verify all cards are indexed
2. **Cycle Consistency:** Ensure each cycle includes all previous cycles
3. **Investigator Compatibility:** Check faction and level restrictions
4. **Faction Coverage:** Verify all factions are represented

### Performance

| Operation | Before (Raw) | After (Indexed) |
|-----------|--------------|-----------------|
| Get cards for investigator | ~5 seconds | ~0.01 seconds |
| Get cards by cycle | ~2 seconds | ~0.01 seconds |
| Get cards by faction | ~1 second | ~0.01 seconds |
| Full deck validation | ~10 seconds | ~0.1 seconds |

**Speedup:** 100-500x faster for typical queries

## License
