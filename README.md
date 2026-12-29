# D&D Obsidian Agent Skills

A collection of AI agent skills for running and organizing D&D worlds, campaigns, and sessions in an Obsidian vault.

## Core Conventions

- **Hierarchy:** Strict `world → campaign → session` structure. Every campaign belongs to a primary world, and every session lives inside its campaign's `Journal/`.
- **Language:** Generated vault prose is **Polish** by default (unless overridden). **Statblocks are always English**, including overflow mechanics outside the code fence.
- **Formatting:** All notes use Obsidian Flavored Markdown via the bundled `obsidian-markdown` skill, with vault-root-qualified wikilinks (`[[Worlds/Aster/Lore/Port Aster|Port Aster]]`) and escaped alias pipes (`\|`) inside tables.
- **Single home note:** Each NPC, location, faction, religion, or item has one authoritative home note (either in `<World>/Lore/` or `<Campaign>/Lore/`) with dated `Historia i zmiany` entries rather than duplicated lore.
- **Zero required community plugins** for core vault management: uses native Obsidian Markdown and the built-in **Bases** core plugin (`Index.base`). Only `create-statblock` targets the optional **Fantasy Statblocks** plugin.

## Quick Start

1. **Install the skills** once in your global agent skills directory (or in your Obsidian vault root). Do not copy skills into individual world or campaign folders.
2. **Start your agent at your vault root** (for example, your `dnd/` vault):
   - Run **`setup-dnd-os`** to map existing worlds, campaigns, and shared resources into top-level `REFERENCE.md` + `AGENTS.md`.
   - Run **`setup-world`** to scaffold a new world (or complete an existing one).
   - Run **`setup-campaign`** to scaffold a campaign inside its primary world.
3. **During prep & after play:**
   - Use **`create-location`**, **`create-faction`**, **`create-religion`**, **`create-npc`**, **`create-statblock`**, and **`create-narrative-hazard`** to author validated notes.
   - Run **`wrap-up-session`** after each session to reconcile elapsed time, quests, disclosures, entity histories, and next-session prep.

## Default Vault Layout

```text
REFERENCE.md
AGENTS.md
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

Existing vaults keep their own paths and organization—the setup skills adapt to what is already mapped in `REFERENCE.md`.

---

## Skills Reference

### Vault, World & Campaign Management

#### [`setup-dnd-os`](skills/setup-dnd-os/SKILL.md)
Creates and maintains linked navigation maps (`REFERENCE.md` at main, world, and campaign levels) and an `AGENTS.md` discovery pointer without reorganizing existing files.
- **Key references & templates:**
  - `references/vault-structure.md` — Shared rules for layout, sources, lore, hierarchical entities, calendars, continuities, session journals, and promoting campaign lore to world lore.
  - `assets/templates/` — `main-reference.md`, `world-reference.md`, `campaign-reference.md`, `agent-instructions.md`.

#### [`setup-world`](skills/setup-world/SKILL.md)
Scaffolds a new D&D world or fills in missing world-level structure under `Worlds/<World>/`, registering it in the main `REFERENCE.md`.
- **Creates / completes:** `REFERENCE.md`, `Calendar.md`, `World Timeline.md`, `Religions.md`, `Sources/`, `Lore/`, `Campaigns/`.
- **Templates (`assets/`):** `calendar.md`, `world-timeline.md`, `religions.md` (defines world-specific cosmology without assuming default deity tiers).

#### [`setup-campaign`](skills/setup-campaign/SKILL.md)
Scaffolds a campaign inside its primary world (`Worlds/<World>/Campaigns/<Campaign>/`), enforcing `world → campaign → session` and registering the campaign in both the world and main maps.
- **Creates / completes:** `REFERENCE.md`, `Index.base` (live Obsidian Bases views across campaign & world lore and session journals), `Timeline.md`, `Quests.md`, `Disclosures.md`, `Party.md`, `Sources/`, `Lore/`, `Journal/`, and `Prep/Next Session.md`.
- **Templates (`assets/`):** `timeline.md`, `quests.md`, `disclosures.md`, `party.md`, `session.md`, `next-session.md`, `index.base`.

#### [`wrap-up-session`](skills/wrap-up-session/SKILL.md)
Reconciles a played session from raw table notes, a recap, or a draft journal entry.
- **Reconciles:**
  - In-world elapsed time (`Upływ czasu`, `Czas od rozpoczęcia kampanii`), `<Campaign>/Journal/` note, `<Campaign>/Timeline.md`, and setting-scale milestones in `<World>/World Timeline.md`.
  - Quest progress, new threads, deadlines/clocks, and resolved outcomes in `Quests.md`.
  - Revealed secrets/clues with scene links in `Disclosures.md`.
  - Durable updates and dated `Historia i zmiany` entries on both campaign-level and world-level NPCs, locations, factions, religions, and `Party.md`.
  - Post-session refresh of `Prep/Next Session.md`.

---

### Worldbuilding & Lore Authoring

#### [`create-location`](skills/create-location/SKILL.md)
Authors table-ready locations and arbitrarily nested sublocations (continents, regions, settlements, districts, taverns, dungeons) as `type: location` notes.
- **Features:** Bidirectional hierarchy (`parent` YAML property ↔ parent's `Ważne miejsca i podlokacje` table), inline plain-text landmarks vs. dedicated sublocation notes, immediate situation, sensory details, travel connections, and secrets/hooks.
- **Assets & scripts:**
  - `assets/location-template.md`
  - `scripts/validate_location.py` — Validates template structure, placeholders, table pipe escaping, and (with `--vault-root`) bidirectional parent/sublocation links and cycle freedom.

#### [`create-faction`](skills/create-faction/SKILL.md)
Authors hierarchical factions and subfactions (kingdoms, guilds, noble houses, orders, syndicates, local cells) as `type: faction` notes.
- **Features:** Bidirectional hierarchy (`parent` YAML property ↔ parent's `Podfrakcje` table), public face vs. real agenda, sibling rivalries, active plans/clocks, party standing, and `Historia i zmiany`.
- **Assets & scripts:**
  - `assets/faction-template.md`
  - `scripts/validate_faction.py` — Validates structure, placeholders, table pipe escaping, and (with `--vault-root`) bidirectional parent/subfaction links and cycle freedom.

#### [`create-religion`](skills/create-religion/SKILL.md)
Defines a world's religious/cosmological rules in `Worlds/<World>/Religions.md` and authors individual pantheons, deities, local spirits, saints, philosophies, or cults as `type: religion` notes.
- **Features:** Strictly follows the world's own classification scheme from `Religions.md`, supports nested pantheons/aspects/sects (`parent` ↔ `Składniki panteonu lub odłamy lokalne`), and cleanly separates faith (`type: religion`) from political church/order organizations (`type: faction`).
- **Assets & scripts:**
  - `assets/religion-template.md`
  - `scripts/validate_religion.py` — Validates religion notes, parent/child links with `--vault-root`, and world overviews with `--world-overview`.

#### [`create-npc`](skills/create-npc/SKILL.md)
Creates table-ready NPCs (standalone notes or embedded sections) with appearance, voice/manner, goals, fears, secrets, connections, social check DCs (`Friendly` 10 / `Indifferent` 15 / `Hostile` 20), leverage, limits, and offers.
- **Assets, references & scripts:**
  - `assets/npc-template.md`
  - `references/npc-tables.md` — Random prompt tables for generating NPCs.
  - `scripts/roll_npc.py` — Python 3 prompt roller (`--tables` supported).
  - `scripts/validate_npc.py` — Validates NPC section structure and social DC rules.

---

### Encounters & Mechanics

#### [`create-statblock`](skills/create-statblock/SKILL.md)
Creates original D&D creature statblocks or faithfully converts existing statblocks from a URL, image, or text into **English** YAML blocks for Obsidian's **Fantasy Statblocks** (`obsidian-5e-statblocks`) plugin (`Basic 5e Layout` by default).
- **References:** `references/fantasy-statblocks-format.md` — Local plugin schema and YAML formatting rules.

#### [`create-narrative-hazard`](skills/create-narrative-hazard/SKILL.md)
Builds fiction-first non-combat encounters (skill challenges, chases, escapes) driven by Progress and Danger clocks (4, 6, or 8 segments), shared Position (`Controlled` / `Risky` / `Desperate`), Edges, Complications, and Opportunities.
- **Assets & scripts:**
  - `assets/hazard-template.md`
  - `scripts/validate_hazard.py` — Validates fixed hazard rules, damage scaling, clock sizing, and canonical English damage/condition labels.

---

### Formatting Companion

#### [`obsidian-markdown`](skills/obsidian-markdown/SKILL.md)
Vendored reference for Obsidian Flavored Markdown (wikilinks, block IDs, embeds, callouts, YAML properties, tags, comments, Mermaid diagrams) used locally by all other skills without network fetches.
- **References:** `references/CALLOUTS.md`, `references/EMBEDS.md`, `references/PROPERTIES.md`.

---

## Upstream Attribution

- `skills/obsidian-markdown/` is copied from [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) (MIT License; see `skills/obsidian-markdown/LICENSE` and `UPSTREAM.md`).
- `skills/create-npc/` and `skills/create-narrative-hazard/` are adapted from [WadeWaldron/dnd-skills](https://github.com/WadeWaldron/dnd-skills) (CC0-1.0).
