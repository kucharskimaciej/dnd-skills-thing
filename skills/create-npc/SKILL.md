---
name: create-npc
description: Create a D&D NPC ready to run at the table, with a voice, motives, campaign connections, and social check DCs. Use for named or random NPCs, including requests for an NPC, BN, or bohater niezależny.
license: CC0-1.0
metadata:
  upstream: https://github.com/WadeWaldron/dnd-skills/tree/24d2dc8819b8b2e78803b08b06e4ba58a30806da/skills/create-npc
---

# Create an NPC

## Establish the character and destination

Use the supplied role, meeting place, and defining details. For campaign work, follow applicable `AGENTS.md` instructions and use the available `REFERENCE.md` maps to find the campaign's NPC, location, faction, and creature notes. Check for an existing NPC with the same name or role before introducing another. Ask when an unresolved campaign choice or character detail materially changes the result.

Use the requested destination or the campaign's established NPC location. An NPC can be a standalone note or a heading inside an existing note. If no file destination is established, return paste-ready Markdown. For Obsidian notes, use the local `obsidian-markdown` skill when available and follow vault conventions for links and note formatting.

When saving a standalone lore note in a vault that uses the D&D setup skills, apply the [shared vault rules](../setup-dnd-os/references/vault-structure.md) for its world or campaign home and history section. Keep the history outside the validated profile.

## Fill the template

Use [the NPC template](assets/npc-template.md) and replace every placeholder. Use one heading for the NPC, put the template subheadings one level below it, and preserve the surrounding content when inserting a section. Write the NPC prose in Polish by default or follow the user's language choice. Keep the template's English headings, labels, attitude values, and social approach names for validation.

- **Appearance, voice, and manner.** Give the DM something to describe immediately, something to say or a distinctive way of speaking, and a physical habit they can act out.
- **Wants.** State what the NPC is doing now to pursue their goal, what they fear, and what changes if the party learns their secret.
- **Connections.** Include one to three people, factions, or places. Explain how each relationship affects the party. Link to campaign notes when they exist. In Obsidian, qualify wikilinks from the vault root and escape alias pipes as `\|` inside tables.
- **Social play.** Use base DC 10 for `Friendly`, 15 for `Indifferent`, or 20 for `Hostile`. For each approach, use the base or adjust it by exactly 5 when the fiction warrants it. Explain what works or how the NPC reacts. Name leverage that grants advantage on these checks, what the NPC refuses regardless of the roll, and the specific information, access, goods, or aid they can offer.
- **Stat Block.** Use `None` when the NPC needs no combat stats. Otherwise name a suitable creature or link to an existing statblock note, using the campaign's sources. If the task calls for writing or converting a full block, use the local `create-statblock` skill and keep the statblock in English. Put the full block outside the validated NPC section and reference it from the `Stat Block` field.

For a random NPC, run the [prompt roller](scripts/roll_npc.py) with Python 3. Use `python -X utf8` to preserve diacritics in the [NPC tables](references/npc-tables.md). Pass `--tables` with a comma-separated list when only some details are open.

- Combine First Name and Last Name for a new identity. Use Nickname, Species, Setting, Social Position, and Role when the encounter context leaves them open. Pick a Connection that fits the campaign and show why it matters to the party.
- Combine Height, Build, Attire, and Distinguishing Feature. Select finer details such as hairstyle, gait, or scent when they help the DM describe the NPC. For a quick sketch, pass `--tables "Height,Build,Attire,Distinguishing Feature"`.
- Use Immediate Need for what brings the NPC into the scene today and Goal for what they want over time. Use Obstacle to complicate either aim. Fit these prompts together with Fear and Secret.
- Use Observable Clue for something the party can discover and Insight for what the party can infer from the NPC's behavior. Put visible cues in Appearance or Voice and Manner. Use clues and inferences that require closer attention in the relevant Social Play notes. Adapt the Leverage and Offer rolls to what the party can plausibly do or gain.
- Use Also Carrying for possessions that reveal something about the NPC or give the party a lead. Fit useful items into the overview or the relevant template field.

## Validate and deliver

Run the [validator](scripts/validate_npc.py) with Python 3, resolving its path from this skill's folder. For a paste-ready result, use a temporary Markdown file.

```text
python -X utf8 "path/to/skill/scripts/validate_npc.py" "path/to/document.md" --section "NPC name"
```

Fix reported problems and rerun until it prints `PASS`. Check that vault links resolve and the character's leverage, limits, and offers agree with established campaign details. Link the saved note and name the NPC heading if embedded, or return the validated Markdown directly.
