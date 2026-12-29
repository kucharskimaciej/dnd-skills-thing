# D&D vault structure

Use this reference when scaffolding a world or campaign, adding lore, recording sessions or downtime, or promoting a lore note. Locate existing content through the main, world, and campaign `REFERENCE.md` maps.

## Layout

These are defaults for new vault content. In an established vault, use the paths in its maps and add only missing structure. Always enforce the `world -> campaign -> session` hierarchy: every campaign belongs to a primary world, and every session lives inside its campaign's `Journal/` directory. Generate vault prose in Polish by default and use the `obsidian-markdown` skill for links and syntax. Keep existing names and paths. Statblocks use English.

```text
REFERENCE.md
Worlds/
  <World>/
    REFERENCE.md
    Calendar.md
    World Timeline.md
    Religions.md
    Sources/
    Lore/
    Campaigns/
      <Campaign>/
        REFERENCE.md
        Index.base
        Timeline.md
        Quests.md
        Disclosures.md
        Party.md
        Sources/
        Lore/
        Journal/
        Prep/
          Next Session.md
```

In the reference maps, list directories as paths and link directly to notes. Qualify same-vault wikilinks from the vault root. For example, from the campaign map use `[[Worlds/Faerûn/Calendar|Kalendarz Faerûnu]]`. Use Markdown links for sources in other vaults or outside the vault.

### Sources

Put PDFs and reading notes in the `Sources/` directory where they will be reused. For example, the *Tomb of Annihilation* PDF and adventure supplements belong in its campaign's sources. Faerûn or Chult setting material shared by several campaigns belongs in world sources. Keep a single copy of a shared PDF and link to it from the other map. Link reading notes to their source and page or chapter where known. Use lore for what is true in play and prep for what you plan to use at the table.

### Lore

Give each location, NPC, item, faction, religion, or similar entity one home note. World lore holds setting material, including material no campaign has used yet. Campaign lore holds material developed for that campaign alone. An entity's home can differ from the home of its parent location or faction. Use a singular `type` property, for example `type: location` or `type: faction`, and let the path and reference map establish scope.

Locations can form geographic hierarchies of arbitrary depth (for example, Continent -> Region -> City -> District -> Tavern or Dungeon). Give each standalone location or sublocation its own `type: location` home note. Link sublocations upward with a vault-root-qualified `parent` YAML property and downward in the parent's `Ważne miejsca i podlokacje` table; use `create-location` when creating or restructuring locations. Minor landmarks without their own note can stay as plain-text rows in the parent's table until promoted.

Factions can form hierarchies of arbitrary depth (for example, a kingdom with subordinate guilds, noble houses, orders, or local cells). Give each faction and subfaction its own `type: faction` home note. Link subfactions upward with a vault-root-qualified `parent` YAML property and downward in the parent's `Podfrakcje` table; use `create-faction` when creating or restructuring factions. Record secondary or covert allegiances in relationships rather than duplicating home notes.

Religions and cosmology are governed at the world level by `Worlds/<World>/Religions.md`, which defines the nature of divinity, the world's own classification scheme (never assuming Greater/Lesser deities unless the world uses it), and its global or local pantheons and traditions. Give each pantheon, deity, spirit, saint, philosophy, or cult its own `type: religion` home note (in `<World>/Lore/` for setting/regional traditions or `<Campaign>/Lore/` for campaign-local cults/spirits), optionally linked to a parent pantheon or tradition via `parent` and `Składniki panteonu lub odłamy lokalne`; use `create-religion` to author them. Model organized churches, clerical orders, or political cults separately as `type: faction` notes linked to the religion.

Every new lore note has a `Historia i zmiany` section for dated updates. Add it when first recording a change to an older note. For an NPC generated with `create-npc`, place it alongside the validated profile heading, at the same heading level. For items, track a particular object's changes on its own note when its history differs from the reusable rules or description.

## Calendar and campaign time

The world calendar defines era, date format, and the rules needed to advance dates. Record only established rules. Store fictional dates as text. A world timeline can have a dated setting snapshot alongside earlier and later events. A calendar epoch, a snapshot date, and a campaign start can each refer to a different moment.

The campaign's opening scene is day 0 elapsed. Record its full date, partial date, or `Nie ustalono`. Add one timeline row per played session or downtime jump with the end date, time advanced, cumulative elapsed time, and a journal link when one exists. Use the last row for the current date and elapsed time. Count a session with no time advance as zero. Use relative days for calculations until the calendar and start date support an exact date. For a flashback, date the scene where it belongs in-world and advance the campaign clock only for time elapsed in the main sequence.

Keep one journal note per played session inside the campaign's `Journal/` directory. Every session note must link to its campaign and record the in-world date or date range, how much in-world time passed during the session (including `0` when no time passed), and cumulative elapsed time matching the campaign's `Timeline.md`. Give consequential scenes headings or block IDs so history and disclosure entries can link to the specific scene. Use `wrap-up-session` after play to reconcile campaign time, quests, disclosures, campaign-level and world-level entity histories, and next-session prep.

## History and continuity

Record lasting changes to world lore on each affected home note. Campaign-local developments can be recorded in the journal or directly on the lore note. Update the lore history when the consequence will matter to later prep. A routine appearance can stay in the journal. Record off-screen changes on the home note, and reserve the world timeline for milestones worth finding at setting scale.

Use `Rok X — Kampania Y` as the visible attribution for played events. Add a precise date when available and link to the relevant journal entry. For off-screen developments use `Rok X — Między kampaniami` or `Rok X — Historia świata`; cite the source if there is one. Order entries oldest first using the world calendar. For known same-day events, use their scene order. Keep uncertain dates visibly approximate and entries with no known year under an undated heading until they can be placed.

Record the campaign's continuity once in its timeline and link to it from the map. Use the shared world continuity or an established named continuity. Label divergent entries on shared notes with the continuity name. When preparing a campaign, apply history through its current in-world date from the continuities it explicitly follows. If continuity is unset, keep durable changes visible with their source campaign and mark applicability `Ciągłość nieustalona` until decided. Use the attribution for the event's source and continuity for which campaigns inherit it.

- **Rok 1492 DR, 2 Eleint — Tomb of Annihilation** — Uszkodzona przystań została zamknięta. `[[Worlds/Faerûn/Campaigns/Tomb of Annihilation/Journal/002 - Przystań#Zamknięcie przystani|Sesja 2]]`
- **Rok 1493 DR — Między kampaniami** — Przystań ponownie otwarto.

## Promote lore to the world

1. Locate the campaign home note, the destination in world lore, and any existing world note for the same entity. Reconcile overlapping material before writing to an existing destination.
2. Move the note and preserve its history, aliases, and journal links. If the entity lives under a heading in a larger note, extract the entity and keep party-specific prep in the campaign. Preserve the original events' continuity and attribution.
3. Update links, embeds, link-valued properties (such as a sublocation's `parent` property and its parent's `Ważne miejsca i podlokacje` table, a subfaction's `parent` property and its parent's `Podfrakcje` table, or a promoted religion's `parent`, parent's `Składniki panteonu lub odłamy lokalne` table, and `Worlds/<World>/Religions.md`), and map entries that refer to the old location. Use Obsidian's move when link updates are enabled or update the references explicitly. Check any heading or block targets, especially after extraction.
4. Verify that journals can still reach the entity and that its history reaches the original journal scenes. The entity should have one home after promotion.
