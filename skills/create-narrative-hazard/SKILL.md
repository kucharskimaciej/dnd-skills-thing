---
name: create-narrative-hazard
description: Create a non-combat D&D encounter with Progress and Danger clocks. Use for narrative hazards, skill challenges, chases, and escapes, including Polish requests for zagrożenie narracyjne, wyzwanie umiejętności, pościg, or ucieczka.
license: CC0-1.0
metadata:
  upstream: https://github.com/WadeWaldron/dnd-skills/tree/24d2dc8819b8b2e78803b08b06e4ba58a30806da/skills/create-narrative-hazard
---

# Create a narrative hazard

Build a fiction-first encounter in which the party always reaches its goal. The first clock to fill determines whether the party gets there cleanly or pays a cost.

## Establish the scene

Identify the party level, the goal, the opposing threat, and the destination. For campaign work, follow applicable `AGENTS.md` instructions and use the available `REFERENCE.md` maps to find the relevant campaign notes and established names. Read the location, NPC, or encounter notes that inform the scene. Ask for missing information when it materially changes the hazard and the available context cannot resolve it. Return paste-ready Markdown if no file destination is established.

## Fill the template

Use [the hazard template](assets/hazard-template.md) as the source of truth for the hazard's structure and fixed rules. Replace every placeholder and retain the wording and order of the fixed text. Set the heading level to fit the destination, keeping subheadings one level below the hazard heading and both ending branches one level below `Ending`. Preserve surrounding content when inserting a section.

Write scene prose in Polish by default and follow the user's language choice if specified. Keep the template's fixed English text and labels, including the canonical English damage types and conditions that the validator checks. For Obsidian notes, use the local `obsidian-markdown` skill when available for vault links and surrounding note formatting. Keep the hazard itself in the template's structure.

- **Setup.** Name the goal on the Progress Clock and the threat on the Danger Clock. Size each clock independently at 4 segments for a quick scene, 6 for a standard scene, or 8 for a long scene. Choose the starting Position from the fiction. For the damage rows, set Risky to 1d6 per three party levels, rounding up. Double those dice for Desperate. For Controlled, halve the Risky dice and round up, using 1d4 at levels 1–3.
- **Edges and Complications.** Use each *In this hazard* line to show how its fixed effect appears in this scene. Name a fitting damage type for Damage and one of the listed conditions for Condition. For Loss, identify something the party can plausibly lose here.
- **Opportunities.** Write at least two. The Opportunity Edge reveals one, and a successful targeted action claims it. A Treasure states the exact lasting reward. An Aid names one other Edge. Any character can spend the Aid at any time during the hazard to gain that Edge, and unspent Aid expires when the hazard ends.
- **Ending.** If Progress fills, describe how the party reaches the goal cleanly and where it ends up. If Danger fills, describe how it still reaches the goal and what lasting narrative setback it suffers. Choose one mechanical cost for every character, either the Desperate dice in a fitting damage type or 1 level of exhaustion. Apply it without a saving throw and use the template's exact sentence for the chosen cost.

## Apply the encounter rules

- Position is shared by the party. Use it to set the DC and damage dice, and change it only through Position Improves or Position Degrades. Temporary Respite always uses the Controlled dice.
- Give everyone a turn before anyone takes a second one, with flexible order and exceptions when the fiction calls for one. Each player describes an action and the DM chooses the fitting ability or skill. Spending a turn to Help gives the helped roll advantage. A spell or feature that plainly accomplishes the action counts as a success without a roll.
- Use the Outcomes table for actions toward the goal. Every ordinary action ticks one clock. Clear Path and Cascading Failure shift the roll's result one row toward a stronger or weaker outcome, respectively, stopping at the ends. Apply the template's targeted-action wording when either effect modifies a targeted action.
- A player can target a specific Edge or try to claim a revealed Opportunity. Success grants the chosen Edge or Opportunity and ticks no clock. Failure ticks Danger once with no Edge or Complication. End the hazard as soon as either clock fills.

## Validate and deliver

Run the [validator](scripts/validate_hazard.py) with Python 3. Resolve the script path from this skill's folder and pass the document path and exact hazard heading as arguments. For a paste-ready result, put the draft in a temporary Markdown file for validation.

```text
python "path/to/skill/scripts/validate_hazard.py" "path/to/document.md" --section "Hazard heading"
```

Fix reported problems and rerun until it prints `PASS`. Check that scene prose adds no mechanical effects, both endings reach the stated goal, and any vault links resolve. Link the saved document and name the heading when embedded, or return the validated Markdown directly for paste-ready output.
