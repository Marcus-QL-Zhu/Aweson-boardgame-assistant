# FFG Official FAQ v2.5 - Extracted Content
# Source: ahc_faq_v25_february_2026-web.pdf
# Extracted: 2026-03-11

## Document Info
- **Title**: Notes, Errata, and Frequently Asked Questions
- **Version**: V.2.5 (February 2026)
- **Subtitle**: The Legacy Edition
- **Publisher**: Fantasy Flight Games

## New Content (v2.5)
- Errata
- Rules and Clarification
- Frequently Asked Questions
- The List of Taboos
- Ultimatums and Boons
- Refractions

---

## SECTION 1: NOTES AND ERRATA

### Rulebook Errata

**(v2.5) Rules Reference page 7, column 1, "Collection"**
Add the following two bullet points:
- The collection exists outside of the game. Effects that search the collection cannot search in-game areas, such as decks or set-aside cards.
- If a player owns multiple copies of a single product, their collection is still only defined (for the purposes of game effects) as a single copy of each unique product they own.

**(v2.5) Rules Reference page 16, column 2, "Permanent"**
Add the following bullet point:
- A permanent card cannot have its text box blanked or treated as if it were blank.

**(v1.0) Rules Reference page 7, column 1, "Costs"**
The third bullet point should read: "When a player is exhausting, sacrificing, or otherwise using cards to pay costs, only cards that are in play and under that player's control may be used…"

**(v1.0) Rules Reference page 10, column 1, "Elimination"**
Add the following, as step 0 (i.e. before step 1): "0. For the purpose of resolving weakness cards, the game has ended for the eliminated investigator. Trigger any "when the game ends" abilities on each weakness the eliminated investigator owns that is in play. Then, remove those weaknesses from the game."

**(v1.0) Rules Reference page 21, column 2, "Weakness"**
The fifth bullet point should read: "If a weakness is added to a player's deck, hand, or threat area during the play of a scenario, that weakness remains a part of that investigator's deck for the rest of the campaign. (Unless it is removed from the campaign by a card ability or scenario resolution.)

**(v1.1) Rules Reference page 16, column 2, "Permanent"**
The fourth bullet point should read: "A card with the permanent keyword cannot leave play (except by elimination)."

**(v2.0) Rules Reference page 16, column 2,"Permanent"**
Add the following bullet point: "Once added to your deck, permanent cards cannot be removed from your deck or swapped out of your deck unless explicitly stated otherwise."

**(v1.3) Rules Reference page 19, column 1, "Slots"**
The last paragraph should read: "If playing or gaining control of an asset would put an investigator above their slot limit for that type of asset, the investigator must choose and discard other assets under their control simultaneously with the new asset entering the slot."

### Campaign Guide Errata

**(v1.1) Blood on the Altar, resolutions section**
In the "If no resolution was reached" resolution, between the third and fourth bullet points, add: "If Dr. Henry Armitage is not listed under 'Sacrificed to Yog-Sothoth' in your Campaign Log, record that Dr. Henry Armitage survived The Dunwich Legacy."

**(v1.2) Echoes of the Past, resolutions section**
The final bullet point in Resolution 2 should read: "Then, add 2 chaos tokens to the chaos bag."

**(v2.0) The Last King, Resolutions 1-3 / The Unspeakable Oath, setup**
The "Lunatic" trait should read "Possessed" wherever it appears, instead.

**(v2.0) Interlude I: Lunacy's Reward**
The name of Interlude I should read "Skeptic's Reward," instead.

**(v1.2) The Unspeakable Oath, "Interlude II: Lost Soul" section**
The first part of this interlude should read: "If an investigator resigned with the asset version of Daniel Chesterfield under their control, proceed to Daniel Survived. If the enemy version of Daniel Chesterfield was in play when the scenario ended, proceed to Daniel Was Possessed. If neither of the above are true, proceed to Daniel Did Not Survive."

### Card Errata (Partial - v1.0-v2.5)

**(v1.0) Roland's .38 Special, Daisy's Tote Bag, On the Lam, Heirloom of Hyperborea, Wendy's Amulet**
These cards have no level (instead of being level 0).

**(v1.9) Wendy's Amulet**
This card's Forced ability should read: "Forced – After you play an event or discard an event from play:…"

**(v1.4) Barricade (level 3)**
This card's constant ability should read: "Each time a non-Elite enemy would spawn at attached location, spawn it at a connecting location instead, if able."

**(v1.5) Zoey Samaras, Rex Murphy, Jenny Barnes, Jim Culver, "Ashcan" Pete**
Deckbuilding Options should read: "…up to five other level 0 cards from any other classes…"

---

## SECTION 2: RULES AND CLARIFICATION (v2.5 New)

[Note: This section content needs to be extracted from the full PDF - appears to be in the latter half of the document]

---

## SECTION 3: FREQUENTLY ASKED QUESTIONS (v2.5)

[Note: This section content needs to be extracted from the full PDF - starts at page 2 according to document structure]

---

## PRIORITY ORDER FOR RULE QUERIES

1. **Errata** (Highest) - Overrides all other rules
2. **Rules and Clarification** (v2.5) - Official clarifications
3. **Frequently Asked Questions** (v2.5) - Official FAQ
4. **Local Glossary FAQ** - Cached FAQ entries
5. **Web FAQ** - ArkhamDB web FAQ
6. **Base Rules** - Rules Reference

---

## INTEGRATION NOTES

### Data Structure Proposal

```
data/
├── official_faq_v2.5/
│   ├── errata/
│   │   ├── rulebook_errata.json
│   │   ├── campaign_errata.json
│   │   └── card_errata.json
│   ├── rules_clarifications.json
│   ├── faq_v2.5.json
│   └── taboo_list.json
├── glossary/
├── appendices/
└── ...
```

### Query Flow Update

```
User Query
    ↓
1. Extract keywords (card names, rules terms)
    ↓
2. Search Errata (highest priority)
    ↓
3. Search Rules and Clarification
    ↓
4. Search Official FAQ v2.5
    ↓
5. Search Local Glossary FAQ
    ↓
6. Search Web FAQ
    ↓
7. Search Base Rules
    ↓
Output with priority标注
```

### SKILL.md Updates Needed

1. Add new data source documentation
2. Update priority order
3. Add keyword search requirements
4. Add v2.5 content notes
