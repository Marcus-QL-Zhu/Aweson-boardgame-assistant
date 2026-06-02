---
name: arkham-rules
description: Arkham Horror LCG Rules Reference - On-demand rule lookup for Arkham Horror The Card Game. Query rules, glossary terms, and card FAQs from FFG Official FAQ v2.5, ArkhamDB web, and PDF rulebook.
author: Marcus Zhu
version: 1.1.0
homepage: https://arkhamdb.com/rules
triggers:
  - "arkham rules"
  - "rule query"
  - "glossary"
  - "how does"
  - "what is"
metadata: {"clawdbot":{"emoji":"🎴","requires":{"bins":["python3"]}}}
---

# Arkham Horror LCG Rules Reference

On-demand rule lookup for Arkham Horror The Card Game. Query specific rules, glossary terms, and appendices without loading the entire rulebook into context.

## Features

- ⚡ **Fast Search** - Find rules by keyword across all sections
- 🆕 **FAQ Updates** - Includes official FAQ clarifications and additions
- 🌐 **Web FAQ Query** - Real-time FAQ from ArkhamDB

## ⚠️ 重要：规则查询规范

### 🚫 严禁编造规则信息！

当无法正确查找到用户描述的规则时：
- ❌ **禁止**编造规则解释、FAQ、卡牌互动等任何信息
- ❌ **禁止**基于记忆或猜测回答
- ✅ **必须**直接向用户报错：
  > "未找到该规则/卡牌，请核实名称或确认数据完整性"

**正确做法：**
1. 使用规则库查询系统检索
2. 未命中时直接报告失败
3. 绝不自行补充或猜测信息

---

### 🚨 FFG Official FAQ v2.5 优先级（NEW - 2026-03-12）

**FFG 官方 FAQ v2.5 包含以下三个高优先级部分：**

1. **Errata（勘误）** - 最高优先级，覆盖所有其他规则
2. **Rules and Clarification（规则澄清）** - v2.5 新增
3. **Frequently Asked Questions（官方 FAQ）** - v2.5 版本

**查询流程强制要求：**
- ✅ 每次规则查询必须首先检索这三个部分
- ✅ 使用关键词匹配（卡牌名称、规则术语）
- ✅ 如果找到相关内容，必须在输出中优先展示
- ✅ 标注来源优先级（Errata > Clarification > FAQ v2.5 > 其他）

**优先级顺序：**
```
1. Errata（勘误）⭐⭐⭐ 最高 - 覆盖所有其他规则
2. Rules and Clarification（规则澄清）⭐⭐ - 官方澄清
3. Official FAQ v2.5（官方 FAQ）⭐⭐ - v2.5 版本
4. Web FAQ（ArkhamDB 网页）
5. 📕 PDF 规则书（用户提供的官方 Rules Reference PDF）
```

**核心逻辑：勘误 > FAQ > Web FAQ > PDF 规则书**

**数据来源：**
- 📁 `/home/admin/.openclaw/workspace/skills/arkham-rules/data/official_faq_v2.5/`
- 📄 `errata/rulebook_errata.json` - 规则书勘误（8 条）
- 📄 `errata/card_errata.json` - 卡牌勘误（105 条）
- 📄 `errata/campaign_errata.json` - 战役指南勘误（33 条）
- 📄 `faq_v2.5.json` - 官方 FAQ（145 条）
- 📕 `arkham-horror-the-card-game-rules-reference.pdf` - 用户提供的官方规则书 PDF（Rules Reference）

**Taboo List 数据位置：**
- 📁 `/home/admin/.openclaw/workspace/skills/arkhamdb-cards/data/indexes/master_index.json`
- ✅ Taboo 信息已直接整合到卡牌数据中（`taboo` 字段）
- 包含：经验调整 (`exp_adjustment`)、效果变化 (`effect`)、禁止 (`type: forbidden`)

**查询脚本：**
- 🐍 `scripts/official_faq_query.py` - v2.5 专用查询脚本

---

### 📊 已提取数据统计（2026-03-12）

| 部分 | 条目数 | 文件位置 |
|------|--------|----------|
| Rulebook Errata | 8 条 | `errata/rulebook_errata.json` |
| Campaign Guide Errata | 33 条 | `errata/campaign_errata.json` |
| Card Errata | 105 条 | `errata/card_errata.json` |
| FAQ v2.5 | 145 条 | `faq_v2.5.json` |
| Taboo - 经验调整 | 22 张 | 卡牌数据库 |
| Taboo - 效果变化 | 56 张 | 卡牌数据库 |
| Taboo - 禁止 | 3 张 | 卡牌数据库 |

---

### 📋 标准化输出格式（必须严格执行！）

**在输出规则查询结论前，必须按以下顺序罗列信息，然后再展开分析：**

#### 第一步：卡牌检索结果（卡库）
```markdown
## 📋 涉及卡牌检索结果

### [卡牌名称] ([卡牌编号])
- **阵营**: [Faction]
- **类型**: [Type]
- **等级**: [Level]
- **效果文本**: [完整卡牌效果]
```

#### 第二步：网上 FAQ 检索结果
```markdown
## 📖 官方 FAQ 检索结果

### [卡牌名称/查询主题]
- **来源**: ArkhamDB Web FAQ (arkhamdb.com/card/XXX)
- **最后更新**: [日期]
- **FAQ 内容**:
  - Q: [问题]
    A: [官方回答]
```

#### 第三步：PDF 规则书检索结果（如适用）
```markdown
## 📕 PDF 规则书检索结果

### [规则条目名称]
- **来源**: Arkham Horror LCG Rules Reference (PDF 第 X 页)
- **内容**: [相关规则文本]
```

#### 第四步：分析与结论
```markdown
## 🔍 规则分析

[基于上述检索结果，逐步分析卡牌互动和规则适用]

## ✅ 最终结论

[清晰明确的结论]
```

---

### 🎯 执行流程（必须遵守！）

```
用户规则查询
    ↓
1️⃣ 提取问题中所有卡牌名称（中文/英文）
    ↓
2️⃣ 卡库检索 → 输出卡牌检索结果（编号、效果等）
    ↓
3️⃣ 检索 FFG Official FAQ v2.5（Errata / Rules and Clarification / FAQ v2.5）
    ↓
4️⃣ Web FAQ 检索 → 输出官方 FAQ 检索结果
    ↓
5️⃣ PDF 规则书检索 → 输出相关规则条目（如需要）
    ↓
6️⃣ 基于检索结果进行分析
    ↓
7️⃣ 输出最终结论
```

---

### ❌ 禁止行为（违反将导致流程失控！）

1. **禁止跳过检索直接分析**
   - ❌ 错误：直接给出结论，不展示卡牌和 FAQ 检索结果
   - ✅ 正确：先完整罗列检索结果，再分析

2. **禁止部分检索**
   - ❌ 错误：只检索部分卡牌，遗漏关键卡牌
   - ✅ 正确：检索问题中涉及的所有卡牌

3. **禁止检索失败后继续分析**
   - ❌ 错误：卡牌未找到但仍然给出结论
   - ✅ 正确：报告检索失败，请求用户核实

---

### ✅ 正确示例

**用户问题**：Eye of Chaos Level 4 调查时抽到诅咒标记怎么结算？

**正确输出结构**：
```markdown
## 📋 涉及卡牌检索结果

### Eye of Chaos (07227)
- **阵营**: Mystic
- **类型**: Asset
- **等级**: 4
- **效果文本**: Uses (3 charges). [action] Spend 1 charge: Investigate. Investigate using [willpower] instead of [intellect]. You get +2 [willpower] for this test. If you succeed, discover 1 additional clue at this location. For each [curse] token revealed during this investigation, you may discover 1 clue at a connecting location or place 1 charge on Eye of Chaos.

## 📖 官方 FAQ 检索结果

### Eye of Chaos
- **来源**: ArkhamDB Web FAQ (arkhamdb.com/card/07227)
- **最后更新**: 3/22/25
- **FAQ 内容**:
  - Q: Under FAQ 2.0, section Card Ability Interpretation 2.23...
    A: Each curse token is resolved as a separate effect...

## 🔍 规则分析

[基于上述检索结果分析...]

## ✅ 最终结论

[明确结论]
```

---

## 中文查询支持 (Chinese Query Support)

当使用中文查询规则时，系统会：

1. **自动翻译识别** - 尝试将中文卡牌/术语翻译为英文
2. **命中回答** - 找到对应英文规则后，用中文解释回答
3. **未命中提示** - 如果无法识别中文卡牌，将提示：
   > "未能识别该中文卡牌/术语，请核实英文名称后重试"

**示例：**
```
用户：手电筒的效果是什么？
AI：识别为 "Flashlight" → 查询规则 → 中文回复

用户：某个不存在的卡
AI：未能识别该中文卡牌，请核实英文名称后重试
```

---

## Commands

### FAQ Integrated Query (Local)
```bash
python3 scripts/faq_query.py "<query>"   # 卡牌+FAQ 联合查询
python3 scripts/faq_query.py "Ethereal Slip"     # 查询卡牌和相关 FAQ
python3 scripts/faq_query.py "Daisy Walker action" # 查询调查员和规则
```

**Local FAQ Query Features:**
- 🔍 自动识别问题中的卡牌名称
- 📋 查询卡库获取卡牌完整数据
- 📖 搜索本地 FAQ 中关于该卡牌的解释

### Web FAQ Query 🌐
```bash
python3 scripts/web_faq_query.py <card_code>   # 查询卡牌网页最新 FAQ
python3 scripts/web_faq_query.py 10050         # 示例：Transmogrify
python3 scripts/web_faq_query.py 01001         # 示例：Roland Banks
python3 scripts/web_faq_query.py 10050 --json  # JSON 格式输出
python3 scripts/web_faq_query.py 10050 --comments  # 包含社区评论
```

**Web FAQ Features:**
- 🌐 实时访问 ArkhamDB 卡牌网页
- 📖 提取官方 FAQ
- 📅 显示最后更新时间
- 💬 可选：包含社区评论（非官方）

**FAQ Priority Order:**
1. **Errata（勘误）** ⭐⭐⭐ 最高
2. **Rules and Clarification（规则澄清）** ⭐⭐
3. **Official FAQ v2.5（官方 FAQ）** ⭐⭐
4. **Web FAQ（ArkhamDB 网页）**
5. **PDF 规则书**

**Enhanced Query Flow:**
```
用户查询规则
    ↓
1️⃣ 提取问题中的卡牌名称/规则术语（中文/英文）
    ↓
2️⃣ 【最高优先级】检索 FFG Official FAQ v2.5
    ├─ 2a. Errata（勘误）- 覆盖所有其他规则
    ├─ 2b. Rules and Clarification（规则澄清）
    └─ 2c. FAQ v2.5（官方 FAQ）
    ↓
3️⃣ 在卡库中查询卡牌编号和完整数据
    ↓
4️⃣ 访问 ArkhamDB 网页获取最新 FAQ
    ↓
5️⃣ 在 PDF 规则书中检索相关规则条目
    ↓
6️⃣ 整合输出（按优先级排序）
    ├─ Errata（如有）
    ├─ Rules and Clarification（如有）
    ├─ FAQ v2.5（如有）
    ├─ Web FAQ
    └─ PDF 规则书
    ↓
7️⃣ 输出完整回答（标注来源优先级）
```

### Show Fundamental Rules
```bash
arkham-rules golden                  # Show Golden Rules
arkham-rules grim                    # Show Grim Rule
arkham-rules silver                  # Show Silver Rule
```

## Data Structure

```
data/
├── golden_rules.md       # Golden Rules (card text > rulebook)
├── grim_rule.md          # Grim Rule (worst possible resolution)
├── silver_rule.md        # Silver Rule (encounter > player)
├── FAQ_REFERENCE.md      # FAQ update tracking and reference
├── official_faq_v2.5/    # FFG Official FAQ v2.5 (2026-03-12)
│   ├── errata/
│   │   ├── rulebook_errata.json    # 规则书勘误 (8 条)
│   │   ├── card_errata.json        # 卡牌勘误 (105 条)
│   │   └── campaign_errata.json    # 战役指南勘误 (33 条)
│   ├── faq_v2.5.json               # 官方 FAQ (145 条)
│   └── rules_clarifications.json   # 规则澄清
└── arkham-horror-the-card-game-rules-reference.pdf  # 官方规则书 PDF

scripts/
├── faq_query.py         # Local FAQ query (legacy)
├── web_faq_query.py     # Web FAQ query
└── official_faq_query.py # FFG FAQ v2.5 query
```

### Taboo List 数据（整合到卡牌数据库）

**位置**: `/home/admin/.openclaw/workspace/skills/arkhamdb-cards/data/indexes/master_index.json`

**数据结构**:
```json
{
  "code": "10085",
  "name": "Rod of Carnamagos",
  "level": 1,
  "taboo": {
    "exp_adjustment": 2,
    "note": "Taboo: +2 experience",
    "source": "FFG FAQ v2.5"
  }
}
```

**Taboo 类型**:
- `exp_adjustment` - 经验调整（+/- 数值）
- `effect` - 效果变化文本
- `type: "forbidden"` - 禁止使用
```

## FAQ Markings

Rules include official FAQ updates marked with:
- **(Added in FAQ)** - New rule added via FAQ
- **(Amended in FAQ)** - Existing rule modified via FAQ
- **(Added in FAQ, section 'X', point Y.Z)** - Specific FAQ reference

## Usage Examples

**During gameplay:**
```
Player: "What happens with Forced abilities?"
AI: *runs* `arkham-rules query "forced ability"`
```

**Building a deck:**
```
Player: "How do Bonded cards work?"
AI: *runs* `arkham-rules query bonded`
```

**Rules dispute:**
```
Player: "Which rule takes precedence?"
AI: *runs* `arkham-rules golden`
```

**Card-specific FAQ (NEW):**
```
Player: "What's the FAQ for Transmogrify?"
AI: *runs* `python3 scripts/web_faq_query.py 10050`
```

## Source

Rules are derived from the official Arkham Horror LCG Rules Reference and FAQ updates from ArkhamDB:
- https://arkhamdb.com/rules
- Includes FAQ updates (marked in blue)
- Includes expansion rules (marked in red)
- **NEW**: Real-time web FAQ from https://arkhamdb.com/card/{code}

### FAQ Coverage
- FAQ v1.0 (2017) - Initial clarifications
- FAQ v2.0 (Aug 2022) - Bless/Curse token updates
- FAQ v2.1 (Oct 2020) - "As if..." amendments
- Expansion-specific FAQ entries
- **NEW**: Latest card-specific FAQ from ArkhamDB web pages

## License

All game text is copyrighted by Fantasy Flight Games. This tool is for reference only.

---

*Version: 1.5.0 (FFG Official FAQ v2.5 + PDF Rulebook)*  
*Last Updated: 2026-03-18*  
*Author: Marcus Zhu*  
*Changes: Removed local glossary/appendix, PDF rulebook is primary rules source*
