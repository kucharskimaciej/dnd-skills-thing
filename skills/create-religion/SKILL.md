---
name: create-religion
description: Define a D&D world's religious/cosmological structure or create a pantheon, deity, local spirit, saint, philosophy, or cult note aligned with that world's own classification. Use for Polish or English requests mentioning religion, deity, god, pantheon, cult, faith, religia, bóstwo, panteon, kult, wiara, or kosmologia.
---

# Create a religion, pantheon, or deity

Build world-specific religious lore without assuming a single default cosmology (such as D&D's Greater/Lesser deity tiers). Every world defines its own structure in `Worlds/<World>/Religions.md`, and individual pantheons, deities, spirits, philosophies, or cults live as `type: religion` notes in `Lore/`.

## 1. Check the world's religious structure first

1. For campaign or world work, follow applicable `AGENTS.md` instructions, read the [shared vault rules](../setup-dnd-os/references/vault-structure.md), and use the `obsidian-markdown` skill for links and formatting.
2. Locate the main, world, and campaign `REFERENCE.md` maps, and read **`Worlds/<World>/Religions.md`**.
   - If `Worlds/<World>/Religions.md` does not exist yet in the world, create it from the [world religions template](../setup-world/assets/religions.md), register it in `Worlds/<World>/REFERENCE.md`, and fill in only confirmed rules (leaving unknowns as `Nie ustalono`).
   - If the user is asking to design or update the world's overall deity structure, classification scheme, or cosmology, edit `Worlds/<World>/Religions.md` directly and ask before inventing unconfirmed world-wide rules.
3. Follow the world's established classification in `Religions.md` (for example: Old Gods / Saints / Local Spirits, Sovereign / Philosophy / Ancestor Court, Greater / Lesser / Demigod, or a godless elemental cosmology). Never impose a classification the world does not use.
4. Search both `<World>/Lore/` and `<Campaign>/Lore/` so each pantheon, deity, or tradition has **one home note**:
   - Put setting-wide or regional pantheons, deities, major faiths, and philosophies in `<World>/Lore/`.
   - Put campaign-local cults, heresies, or village spirits in `<Campaign>/Lore/` (they can be promoted to `<World>/Lore/` later).
   - A local pantheon, regional aspect, or local cult can live at campaign scope even when its parent tradition lives at world scope.

## 2. Separate faith from political institutions

- Use **`type: religion`** (`create-religion`) for the cosmology, pantheon, deity, spirit, philosophy, tenets, rituals, and local syncretic variants.
- Use **`type: faction`** ([create-faction](../create-faction/SKILL.md)) for organized churches, clerical hierarchies, knightly orders, inquisitions, or political cults with leadership, territory, active clocks, and party standing. Link the faction note from `Powiązane organizacje i kler` and from the faction's `Relacje z innymi frakcjami` / `Cele i metody`.
- Keep small, informal cults or priesthoods inside the religion note until they act as a distinct faction in play.

## 3. Fill the entity template

Use [the religion template](assets/religion-template.md) for any pantheon, deity, local spirit, saint, philosophy, or cult note, replacing every `{{...}}` placeholder. Write prose in Polish by default (or follow the user's language choice), keeping proper names, filenames, paths, property keys, and tags intact.

- **Frontmatter.** Always include `type: religion`. Include `parent: "[[...]]"` only when the entry belongs to a broader pantheon, religion, or parent deity (for example: Pantheon -> Deity, Religion -> Local Sect/Heresy, Deity -> Regional Aspect/Saint). Omit `parent` for top-level pantheons, standalone local spirits, or independent philosophies. Never create circular `parent` chains.
- **Klasyfikacja (wg świata).** Use a category from `Worlds/<World>/Religions.md` (or mark `Nie ustalono` if the world's taxonomy is still open).
- **Panteon lub tradycja nadrzędna.** Set to `Brak (samodzielna tradycja)` when standalone, or link to the parent `type: religion` note and explain the relationship (członek lokalnego panteonu, regionalny aspekt, odłam heretycki, lokalny święty).
- **Zasięg i wyznawcy.** Be explicit about whether worship is global, regional/local (link to locations), cultural/species-specific, or secret.
- **Domeny, aspekty i symbolika.** Include mechanical domains if the campaign uses them, or non-mechanical spheres/symbols/taboos for philosophies and animist traditions.
- **Kult, obrzędy i święta.** Show what worship looks like at the table (prayers, offerings, shrines, rites of passage). Link holy days to `Worlds/<World>/Calendar.md` when known.
- **Składniki panteonu lub odłamy lokalne.** For a pantheon, list its member deities/spirits with vault-root-qualified wikilinks (escaping alias pipes as `\|` in tables). For a deity or faith, list local aspects, regional names, or sects. If none exist, replace the table with `Brak ustalonych składników ani odłamów.`
- **Relacje z innymi wierzeniami i siłami.** Cover mythic rivalries, alliances, syncretism (e.g., worshipped under another name in a neighboring region), and friction with secular powers or factions.
- **Sekrety i zaczepki.** Record GM-only cosmological truths and actionable table hooks (GM record, not player access control).
- **Historia i zmiany.** Record dated changes oldest-first per `vault-structure.md` (`Rok X — Kampania Y`, `Rok X — Między kampaniami`, or `Rok X — Historia świata`), or write `Brak odnotowanych zmian.`

## 4. Keep hierarchy and world overview synchronized

1. When adding a deity/aspect/sect under a parent pantheon or tradition, set `parent` on the child and add the child to the parent's `Składniki panteonu lub odłamy lokalne` table.
2. When adding a top-level pantheon, major tradition, or notable local cult, add or update its row in `Worlds/<World>/Religions.md` under `Panteony, tradycje i zasięg kultów`.
3. When a local cult or deity is identified as an aspect of another deity or splits into a schism, update both notes and record the event in `Historia i zmiany`.

## 5. Validate and deliver

Run the [validator](scripts/validate_religion.py) with Python 3. Pass `--vault-root` when saving inside an Obsidian vault to verify parent/child links and cycle freedom. To validate `Worlds/<World>/Religions.md` itself, pass `--world-overview`.

```text
python -X utf8 "path/to/skill/scripts/validate_religion.py" "path/to/religion.md"
python -X utf8 "path/to/skill/scripts/validate_religion.py" "path/to/religion.md" --vault-root "path/to/vault"
python -X utf8 "path/to/skill/scripts/validate_religion.py" "path/to/Worlds/World/Religions.md" --world-overview
```

Fix all reported errors and rerun until it prints `PASS`. Report the saved paths, how the entry fits the world's `Religions.md` classification, any synchronized parent/overview updates, and any unset cosmological details.
