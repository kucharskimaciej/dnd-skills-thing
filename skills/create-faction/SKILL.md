---
name: create-faction
description: Create or restructure a D&D faction or hierarchical subfaction (kingdoms, guilds, noble houses, orders, syndicates, local cells) with parent/child links, internal tensions, active plans, and party standing. Use for Polish or English requests mentioning faction, subfaction, frakcja, podfrakcja, gildia, ród, zakon, or organizacja.
---

# Create a faction

Build a table-ready faction or subfaction note that fits into a hierarchical power structure (for example: Kingdom -> Royal Council / Noble House / Chartered Guild -> Local Chapter or Secret Cell).

## 1. Establish scope and hierarchy

1. For campaign work, follow applicable `AGENTS.md` instructions, read the [shared vault rules](../setup-dnd-os/references/vault-structure.md), and use the `obsidian-markdown` skill for links and formatting.
2. Locate the main, world, and campaign `REFERENCE.md` maps. Search both `<World>/Lore/` and `<Campaign>/Lore/` before creating a new note so each faction or subfaction has **one home note**.
3. Place the note at the right level:
   - Put setting-wide or multi-campaign powers (kingdoms, churches, major guilds, great houses) in `<World>/Lore/`.
   - Put campaign-local organizations, chapters, or cells in `<Campaign>/Lore/` (they can be promoted to `<World>/Lore/` later).
   - A subfaction's home scope can differ from its parent's scope. For example, a kingdom can live in `<World>/Lore/` while a campaign-specific local guildhall or rebel cell lives in `<Campaign>/Lore/`.
4. Determine where the faction sits in the hierarchy:
   - **Top-level faction:** has no parent; omit the `parent` YAML property and set `Frakcja nadrzędna` to `Brak (frakcja główna)`.
   - **Subfaction:** set `parent` in YAML frontmatter to a vault-root-qualified wikilink (quoted string, e.g. `"[[Worlds/Aster/Lore/Królestwo Valoru]]"`), and describe the exact nature of subordination in `Frakcja nadrzędna` (vassal, royal charter, ministry, religious order, local chapter, covert branch).
   - **Dual or covert allegiances:** keep one primary formal `parent` in YAML (representing the main hierarchy tree) and record secondary patrons, secret masters, or competing loyalties under `Relacje z innymi frakcjami` and `Sekrety i zaczepki`.
5. If no file destination is established, return paste-ready Markdown. Ask when an unresolved campaign choice, scope, or hierarchy placement materially changes the result.

## 2. Fill the template

Use [the faction template](assets/faction-template.md) and replace every `{{...}}` placeholder. Write prose in Polish by default (or follow the user's language choice), keeping proper names, filenames, paths, property keys, and tags intact.

- **Frontmatter.** Always include `type: faction`. Include `parent: "[[...]]"` only for subfactions; omit `parent` for top-level factions. Never create circular `parent` chains.
- **Quick reference.** State kind and scale (e.g. `Królestwo (skala kontynentalna)`, `Gildia kupiecka (skala miejska)`, `Ród szlachecki (skala regionalna)`), parent faction and type of subordination, headquarters/territory, leadership, current status and standing with the party, and sources (`Nie ustalono` if improvised).
- **Inheritance vs. divergence.** A subfaction implicitly operates under its parent's umbrella authority and broad resources unless overridden. Focus the subfaction's `Cele i metody`, `Aktywne plany i zegary`, and `Status i nastawienie wobec drużyny` on what makes it distinct from its parent—including how the party's standing with the subfaction can differ from their standing with the parent.
- **Podfrakcje.** List direct child factions in the table with vault-root-qualified wikilinks (escaping alias pipes as `\|` inside tables), their role/relationship to the parent, and their degree of autonomy or internal friction. If a faction has no known subfactions, replace the table with `Brak ustalonych podfrakcji.`
- **Kluczowi członkowie.** Link to existing NPC notes where available; use `create-npc` when a full table-ready NPC profile is requested.
- **Relacje z innymi frakcjami.** Cover allies, rivals, vassals, covert patrons, and **sibling-subfaction rivalries** (e.g., two noble houses or rival guilds competing under the same Crown). Explain what each relationship means at the table.
- **Aktywne plany i zegary.** Track concrete schemes with a clock (e.g. `2/6`) or in-world deadline and what changes if the party does not intervene.
- **Sekrety i zaczepki.** Record GM-only secrets, internal fractures, and actionable party hooks. Treat this section as GM material, not player access control.
- **Historia i zmiany.** Record dated events oldest-first using the attribution and continuity rules from `vault-structure.md` (`Rok X — Kampania Y`, `Rok X — Między kampaniami`, or `Rok X — Historia świata`). If there are no dated events yet, write `Brak odnotowanych zmian.`

## 3. Keep the hierarchy synchronized

Whenever you create a subfaction, re-parent an existing faction, or split/dissolve a branch:

1. Update the **child's** `parent` YAML property and `Frakcja nadrzędna` field.
2. Update the **parent's** `Podfrakcje` table to add, update, or remove the child link (creating the table if the parent previously said `Brak ustalonych podfrakcji.`).
3. If moving a subfaction from one parent to another (for example, a noble house switching allegiance to a rival kingdom), update both the old parent and the new parent and log the shift in `Historia i zmiany`.
4. When creating a whole hierarchy at once (e.g., a kingdom plus 2–3 key subfactions), create the parent first or create all notes in one pass and verify every bidirectional link.

## 4. Validate and deliver

Run the [validator](scripts/validate_faction.py) with Python 3. Pass `--vault-root` when saving inside an Obsidian vault so it also verifies that `parent` links resolve, have no cycles, and are reciprocated in the parent's `Podfrakcje` section. For paste-ready output, validate a temporary file without `--vault-root`.

```text
python -X utf8 "path/to/skill/scripts/validate_faction.py" "path/to/faction.md"
python -X utf8 "path/to/skill/scripts/validate_faction.py" "path/to/faction.md" --vault-root "path/to/vault"
```

Fix all reported errors and rerun until it prints `PASS`. Report the saved paths, hierarchy placement (parent/children updated), and any unset details.
