# FFG Official FAQ v2.5 Integration Plan

## 🎯 Integration Goals

1. **Priority Enforcement**: Errata > Rules & Clarification > FAQ v2.5 > existing sources
2. **Keyword Search**: Every rule query must check these three sections first
3. **Data Structure**: Create searchable JSON indexes
4. **Query Flow**: Update scripts to enforce priority order

---

## 📁 Proposed Data Structure

```
/home/admin/.openclaw/workspace/skills/arkham-rules/
├── data/
│   ├── official_faq_v2.5/
│   │   ├── errata/
│   │   │   ├── rulebook_errata.json       # 规则书勘误
│   │   │   ├── campaign_errata.json       # 战役指南勘误
│   │   │   └── card_errata.json           # 卡牌勘误
│   │   ├── rules_clarifications.json      # 规则澄清
│   │   ├── faq_v2.5.json                  # 官方 FAQ
│   │   ├── taboo_list.json                # 禁忌列表
│   │   └── extracted_content.md           # 原始提取内容
│   ├── glossary/                          # 原有术语表
│   ├── appendices/                        # 原有附录
│   └── ...
├── scripts/
│   ├── faq_query.py                       # 需要更新
│   ├── web_faq_query.py                   # 需要更新
│   └── official_faq_query.py              # 新建：v2.5 专用查询
└── SKILL.md                               # 需要更新
```

---

## 📋 Data Format Specifications

### 1. rulebook_errata.json

```json
{
  "version": "2.5",
  "updated": "2026-02-2026",
  "source": "FFG Official FAQ v2.5",
  "entries": [
    {
      "id": "errata_rulebook_001",
      "version_added": "v2.5",
      "section": "Collection",
      "page_reference": "Rules Reference p.7, col.1",
      "type": "addition",
      "keywords": ["collection", "search", "product", "deck"],
      "original_text": "",
      "corrected_text": "The collection exists outside of the game. Effects that search the collection cannot search in-game areas, such as decks or set-aside cards.",
      "notes": "Clarifies collection vs in-game areas"
    },
    {
      "id": "errata_rulebook_002",
      "version_added": "v2.5",
      "section": "Permanent",
      "page_reference": "Rules Reference p.16, col.2",
      "type": "addition",
      "keywords": ["permanent", "blank", "text box"],
      "original_text": "",
      "corrected_text": "A permanent card cannot have its text box blanked or treated as if it were blank.",
      "notes": "Protects permanent cards from blank effects"
    }
  ]
}
```

### 2. card_errata.json

```json
{
  "version": "2.5",
  "updated": "2026-02-2026",
  "source": "FFG Official FAQ v2.5",
  "entries": [
    {
      "id": "errata_card_001",
      "version_added": "v1.0",
      "card_name": "Roland's .38 Special",
      "card_code": "00006",
      "type": "level_correction",
      "keywords": ["roland", "special", "level"],
      "original_text": "Level 0",
      "corrected_text": "No level",
      "notes": "Starter cards have no level, not level 0"
    },
    {
      "id": "errata_card_002",
      "version_added": "v1.9",
      "card_name": "Wendy's Amulet",
      "card_code": "00014",
      "type": "ability_text",
      "keywords": ["wendy", "amulet", "forced", "event"],
      "original_text": "Forced – After you discard an event from play:…",
      "corrected_text": "Forced – After you play an event or discard an event from play:…",
      "notes": "Triggers on both play and discard"
    }
  ]
}
```

### 3. rules_clarifications.json

```json
{
  "version": "2.5",
  "updated": "2026-02-2026",
  "source": "FFG Official FAQ v2.5",
  "entries": [
    {
      "id": "clarification_001",
      "topic": "Chaos Token Revelation",
      "keywords": ["chaos token", "reveal", "Rod of Carnamagos", "during"],
      "question": "Do tokens revealed via Rod of Carnamagos count as 'revealed during a skill test'?",
      "answer": "Yes; if you use Eye of Chaos to initiate an investigation, and then use the ability on Rod of Carnamagos during a player window in that skill test, those tokens are considered 'revealed during this investigation'.",
      "official_source": "April 2024 FAQ",
      "related_cards": ["10085", "07227"]
    }
  ]
}
```

### 4. faq_v2.5.json

```json
{
  "version": "2.5",
  "updated": "2026-02-2026",
  "source": "FFG Official FAQ v2.5",
  "entries": [
    {
      "id": "faq_v25_001",
      "topic": "Elder Sign Effect",
      "keywords": ["elder sign", "automatic success", "chaos token"],
      "question": "...",
      "answer": "...",
      "related_cards": [],
      "related_rules": ["Chaos Tokens", "Automatic Failure/Success"]
    }
  ]
}
```

### 5. taboo_list.json

```json
{
  "version": "2.5",
  "updated": "2026-02-2026",
  "source": "FFG Official FAQ v2.5 - The List of Taboos",
  "taboo_cards": [
    {
      "card_code": "XXXXX",
      "card_name": "...",
      "restriction": "limited_1",
      "reason": "...",
      "version_added": "v2.5"
    }
  ]
}
```

---

## 🔄 Query Flow Update

### Current Flow (BEFORE)
```
User Query
    ↓
1. Card lookup (faq_query.py)
2. Web FAQ (web_faq_query.py)
3. Local glossary
4. Base rules
```

### New Flow (AFTER)
```
User Query
    ↓
1. Extract keywords (card names, rules terms)
    ↓
2. 【NEW】Search Errata (official_faq_query.py)
   ├─ Card Errata (highest priority for card queries)
   ├─ Rulebook Errata (highest priority for rules)
   └─ Campaign Errata (for scenario queries)
    ↓
3. 【NEW】Search Rules and Clarification
    ↓
4. 【NEW】Search Official FAQ v2.5
    ↓
5. Search Local Glossary FAQ (existing)
    ↓
6. Search Web FAQ (existing)
    ↓
7. Search Base Rules (existing)
    ↓
Output with priority annotations
```

---

## 📝 SKILL.md Updates

### Add to "Important: Rule Query Standards" section:

```markdown
### 🚨 FFG Official FAQ v2.5 Priority (NEW - 2026-03-12)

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
1. Errata（勘误）⭐⭐⭐ 最高
2. Rules and Clarification（规则澄清）⭐⭐
3. Official FAQ v2.5（官方 FAQ）⭐⭐
4. Local Glossary FAQ（本地术语表）
5. Web FAQ（ArkhamDB 网页）
6. Base Rules（基础规则）
```
```

### Add to "Enhanced Query Flow" diagram:

```markdown
```
用户查询规则
    ↓
1️⃣ 提取问题中的卡牌名称/规则术语（中文/英文）
    ↓
2️⃣ 【新增】检索 FFG Official FAQ v2.5
    ├─ 2a. Errata（勘误）- 最高优先级
    ├─ 2b. Rules and Clarification（规则澄清）
    └─ 2c. FAQ v2.5（官方 FAQ）
    ↓
3️⃣ 在卡库中查询卡牌编号和完整数据
    ↓
4️⃣ 访问 ArkhamDB 网页获取最新 FAQ
    ↓
5️⃣ 在本地 glossary 中搜索该卡牌名称的 FAQ 条目
    ↓
6️⃣ 整合输出（按优先级排序）
    ↓
7️⃣ 输出完整回答（标注来源优先级）
```
```

---

## 🛠️ Implementation Steps

### Phase 1: Data Preparation (HIGH PRIORITY)
- [ ] 完整提取 PDF 中 Errata 部分内容
- [ ] 完整提取 PDF 中 Rules and Clarification 部分内容
- [ ] 完整提取 PDF 中 FAQ v2.5 部分内容
- [ ] 完整提取 PDF 中 Taboo List 部分内容
- [ ] 创建 JSON 数据结构

### Phase 2: Script Updates
- [ ] 创建 `scripts/official_faq_query.py` - v2.5 专用查询脚本
- [ ] 更新 `scripts/faq_query.py` - 集成 v2.5 查询
- [ ] 更新 `scripts/web_faq_query.py` - 添加优先级标注
- [ ] 创建关键词索引系统

### Phase 3: Documentation Updates
- [ ] 更新 `SKILL.md` - 添加 v2.5 优先级说明
- [ ] 更新 `FAQ_REFERENCE.md` - 记录 v2.5 整合状态
- [ ] 创建 `data/official_faq_v2.5/README.md` - 数据结构说明

### Phase 4: Testing
- [ ] 测试 Errata 查询（卡牌勘误）
- [ ] 测试 Rules and Clarification 查询
- [ ] 测试 FAQ v2.5 查询
- [ ] 测试优先级顺序是否正确
- [ ] 测试关键词检索准确性

---

## ⚠️ Important Considerations

### 1. Data Freshness
- FFG Official FAQ v2.5 是官方权威来源
- 本地数据需要定期更新（关注 FFG 发布新版本）
- 建议添加版本检查机制

### 2. Conflict Resolution
- 如果 Errata 与 Web FAQ 冲突，以 Errata 为准
- 如果 Rules and Clarification 与基础规则冲突，以 Clarification 为准
- 必须在输出中明确标注冲突和优先级

### 3. Search Accuracy
- 关键词检索需要支持：
  - 卡牌名称（英文/中文）
  - 卡牌编号（如 10085）
  - 规则术语（如 "chaos token", "investigate"）
  - 版本号（如 "v2.5"）

### 4. Performance
- JSON 文件需要建立索引以加速搜索
- 考虑使用 Elasticsearch 或简单关键词索引
- 避免每次查询都加载全部数据

---

## 📊 Expected Benefits

1. **准确性提升**: 直接使用 FFG 官方来源，避免过时信息
2. **优先级清晰**: 明确标注信息来源和优先级
3. **勘误覆盖**: 自动应用最新勘误，避免错误规则
4. **Taboo 支持**: 支持禁忌列表查询（之前缺失的功能）
5. **可维护性**: 结构化数据便于更新和维护

---

## 🎯 Next Actions

1. **立即**: 完整提取 PDF 剩余部分（Rules and Clarification, FAQ, Taboo List）
2. **优先**: 创建 JSON 数据结构并填充 Errata 内容
3. **高优**: 更新 faq_query.py 支持 v2.5 查询
4. **中优**: 更新 SKILL.md 文档
5. **低优**: 创建测试用例验证查询准确性

---

*Created: 2026-03-12*
*Author: Marcus Zhu (AI Agent)*
*Status: Planning Phase*
