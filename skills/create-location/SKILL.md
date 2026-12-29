---
name: create-location
description: Create or restructure a D&D location or nested sublocation (continents, regions, settlements, districts, landmarks, dungeons, taverns) with parent/child hierarchy, immediate situation, notable places and people, travel connections, and hooks. Use for Polish or English requests mentioning location, place, city, town, village, region, dungeon, tavern, lokacja, miejsce, miasto, wioska, region, dzielnica, karczma, or loch.
---

# Create a location

Build a table-ready location or nested sublocation note that fits into a geographic hierarchy (for example: Continent -> Region -> City -> District -> Tavern or Dungeon).

## 1. Establish scope and hierarchy

1. For campaign work, follow applicable `AGENTS.md` instructions, read the [shared vault rules](../setup-dnd-os/references/vault-structure.md), and use the `obsidian-markdown` skill for links and formatting.
2. Locate the main, world, and campaign `REFERENCE.md` maps. Search both `<World>/Lore/` and `<Campaign>/Lore/` before creating a new note so each location has **one home note**.
3. Place the note at the right level:
   - Put setting-wide or multi-campaign locations (continents, regions, major cities, enduring landmarks) in `<World>/Lore/`.
   - Put campaign-local sites, dungeons, hideouts, or settlements developed for one campaign in `<Campaign>/Lore/` (they can be promoted to `<World>/Lore/` later).
   - A sublocation's home scope can differ from its parent's scope. For example, a city can live in `<World>/Lore/` while a campaign-specific cellar, shrine, or safehouse inside it lives in `<Campaign>/Lore/`.
4. Determine where the location sits in the hierarchy:
   - **Top-level location:** has no parent; omit the `parent` YAML property and set `Lokacja nadrzędna` to `Brak (lokacja najwyższego poziomu)`.
   - **Sublocation:** set `parent` in YAML frontmatter to a vault-root-qualified wikilink (quoted string, e.g. `"[[Worlds/Aster/Lore/Portowe Miasto]]"`), and describe its geographic placement in `Lokacja nadrzędna` (e.g. dzielnica portowa, ruiny na północnym skraju lasu, karczma przy rynku).
5. If no file destination is established, return paste-ready Markdown. Ask when an unresolved campaign choice, scope, or hierarchy placement materially changes the result.

## 2. Fill the template

Use [the location template](assets/location-template.md) and replace every `{{...}}` placeholder. Write prose in Polish by default (or follow the user's language choice), keeping proper names, filenames, paths, property keys, and tags intact.

- **Frontmatter.** Always include `type: location`. Include `parent: "[[...]]"` only for sublocations; omit `parent` for top-level locations. Never create circular `parent` chains.
- **Quick reference.** State kind and scale (e.g. `Miasto portowe (skala regionalna)`, `Dzielnica (skala miejska)`, `Karczma (skala budynku)`, `Loch (skala kompleksu)`), parent location, ruling power or faction (linking `type: faction` / `type: npc` notes when available, or `Brak / dzicz`), immediate situation right now in play, and sources (`Nie ustalono` if improvised).
- **Atmosfera i pierwsze wrażenie.** Give concrete sensory details (sight, sound, smell, mood) and one defining feature the DM can use immediately when describing arrival.
- **Ważne miejsca i podlokacje.** List notable landmarks and direct child sublocations in the table. Link child `type: location` notes with vault-root-qualified wikilinks (escaping alias pipes as `\|` inside tables). Minor points of interest that do not need their own note can stay as plain-text rows in the table. If there are no established sublocations or landmarks, replace the table with `Brak ustalonych podlokacji.`
- **Kluczowi postacie i frakcje.** Link to existing NPC, faction, or religion notes where available; use `create-npc` or `create-faction` when full profiles are requested.
- **Połączenia, szlaki i otoczenie.** Record neighboring areas, main routes, travel time or barriers, and notable ways in or out. Mark unknown travel details `Nie ustalono`.
- **Sekrety, zagrożenia i zaczepki.** Record GM-only secrets, local dangers or hazards (linking to `create-narrative-hazard` notes if relevant), and actionable party hooks. Treat this section as GM material, not player access control.
- **Historia i zmiany.** Record dated events oldest-first using the attribution and continuity rules from `vault-structure.md` (`Rok X — Kampania Y`, `Rok X — Między kampaniami`, or `Rok X — Historia świata`). If there are no dated events yet, write `Brak odnotowanych zmian.`

## 3. Keep the hierarchy synchronized

Whenever you create a sublocation, promote an inline landmark to its own `type: location` note, or move a location under a new parent:

1. Update the **child's** `parent` YAML property and `Lokacja nadrzędna` field.
2. Update the **parent's** `Ważne miejsca i podlokacje` table to add, update, or remove the child link (creating the table if the parent previously said `Brak ustalonych podlokacji.`).
3. When creating a nested area at once (e.g., a town plus 2–3 key districts or sites), create the parent first or create all notes in one pass and verify every bidirectional link.

## 4. Validate and deliver

Run the [validator](scripts/validate_location.py) with Python 3. Pass `--vault-root` when saving inside an Obsidian vault so it also verifies that `parent` links resolve, have no cycles, and are reciprocated in the parent's `Ważne miejsca i podlokacje` section. For paste-ready output, validate a temporary file without `--vault-root`.

```text
python -X utf8 "path/to/skill/scripts/validate_location.py" "path/to/location.md"
python -X utf8 "path/to/skill/scripts/validate_location.py" "path/to/location.md" --vault-root "path/to/vault"
```

Fix all reported errors and rerun until it prints `PASS`. Report the saved paths, hierarchy placement (parent/children updated), and any unset details.
