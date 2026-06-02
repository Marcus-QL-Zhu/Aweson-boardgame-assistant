# Appendix II: Timing and Gameplay

This appendix provides timing diagrams that illustrate the structure of a game round, as well as a detailed explanation of how to handle each game step presented in those diagrams.

## Round Structure

A round consists of four phases, resolved in the following order:

### 1. Mythos Phase

**Step 1.1: Place 1 doom on the current agenda.**
- Place 1 doom token on the current agenda card.

**Step 1.2: Check agenda advancement.**
- If the doom on the agenda plus doom on other cards equals or exceeds the agenda's doom threshold, the agenda advances.
- Follow the steps for advancing the agenda deck.

**Step 1.3: Each investigator draws 1 encounter card.**
- In player order, each investigator draws the top card of the encounter deck.
- Resolve revelation abilities.
- Resolve spawn instructions for enemies.

**Step 1.4: Resolve enemy attacks.**
- Each engaged enemy attacks the investigator it is engaged with.
- Attacks resolve in player order of the engaged investigators.
- Each enemy makes one attack.

### 2. Investigation Phase

**Step 2.1: Active investigator takes actions.**
- The active investigator may take up to 3 actions.
- Actions include: Draw, Resource, Move, Investigate, Fight, Engage, Evade, Activate, Play, Resign, Parley.
- Between actions, there are player windows for free triggered abilities.

**Step 2.2: Turn ends.**
- The active investigator's turn ends.
- If they have unused actions, they are forfeited.
- The next investigator becomes the active investigator.

### 3. Enemy Phase

**Step 3.1: Hunter enemies move.**
- Each ready enemy with the hunter keyword moves one location toward the nearest investigator.
- Enemies that are engaged do not move.

**Step 3.2: Enemies attack.**
- Each engaged enemy attacks the investigator it is engaged with.
- Attacks resolve in player order.
- Each enemy makes one attack.

**Step 3.3: Enemies ready.**
- All exhausted enemies ready.

### 4. Upkeep Phase

**Step 4.1: Reset actions.**
- Each investigator's actions are reset to 3.

**Step 4.2: Ready cards.**
- Each exhausted card in play readies.

**Step 4.3: Draw 1 card.**
- Each investigator draws 1 card from their deck.
- If the deck is empty, shuffle the discard pile into the deck.

**Step 4.4: Gain 1 resource.**
- Each investigator gains 1 resource.

**Step 4.5: Check hand size.**
- Each investigator with more cards than their hand size must discard down to hand size.

## Player Windows

Free triggered abilities and fast cards can be used during the following player windows:

1. Before the Mythos phase begins
2. Before placing doom on the agenda
3. Before drawing encounter cards
4. Before enemy attacks during the Mythos phase
5. Before the Investigation phase begins
6. Before taking an action
7. After taking an action
8. Before the Enemy phase begins
9. Before hunter enemies move
10. Before enemies attack during the Enemy phase
11. Before the Upkeep phase begins
12. Before resetting actions
13. Before readying cards
14. Before drawing cards
15. Before gaining resources
16. Before checking hand size
17. After the Upkeep phase ends

## Skill Test Timing

When making a skill test, follow these steps:

### ST.1: Declare intent to make a skill test
- Announce the skill test and its purpose.
- Identify the skill being tested and the difficulty.

### ST.2: Determine skill value
- Start with the base skill value.
- Add modifiers from committed cards.
- Add modifiers from card abilities.
- This is your modified skill value.

### ST.3: Reveal chaos token
- Draw the top token from the chaos bag.
- Resolve any immediate effects.

### ST.4: Determine modified skill value
- Apply the chaos token modifier to your skill value.
- Apply any other modifiers.
- This is your final skill value.

### ST.5: Compare to difficulty
- Compare your final skill value to the test difficulty.
- If equal or greater, you succeed.
- If less, you fail.

### ST.6: Resolve success or failure
- If you succeed, resolve success effects.
- If you fail, resolve failure effects.
- Resolve [reaction] abilities.

## Priority of Simultaneous Resolution

When multiple abilities would resolve simultaneously:

1. **Forced abilities** resolve first (in the order they would affect play)
2. **Revelation abilities** resolve next
3. **[reaction] abilities** resolve last, in player order

If multiple forced abilities would resolve simultaneously, resolve them in the order that minimizes the change to the game state.
