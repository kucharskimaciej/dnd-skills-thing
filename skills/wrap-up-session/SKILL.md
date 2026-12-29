---
name: wrap-up-session
description: Reconcile a played D&D session inside a campaign: record elapsed campaign time, finalize the session journal, and update quests, disclosures, party notes, campaign-level and world-level NPC/location/entity histories, and next-session prep.
---

# Wrap up a D&D session

Run after a played session (from raw table notes, a recap, or a draft journal entry) to reconcile campaign state and lore against what happened in play.

Always enforce the **world → campaign → session** hierarchy: every session belongs to a campaign, and every campaign belongs to a primary world. Never wrap up a standalone session outside a campaign or a campaign without a world.

## 1. Establish world, campaign, and session context

1. Locate the vault, main `REFERENCE.md`, the primary world (`Worlds/<World>/REFERENCE.md`, `Calendar.md`, `World Timeline.md`), and the campaign (`Campaigns/<Campaign>/REFERENCE.md`, `Timeline.md`, `Quests.md`, `Disclosures.md`, `Party.md`, `Journal/`, `Lore/`, `Prep/Next Session.md`). Ask if the world or campaign is ambiguous.
2. If the primary world or campaign structure is missing, stop and run [setup-world](../setup-world/SKILL.md) and/or [setup-campaign](../setup-campaign/SKILL.md) within the authorized scope before wrapping up the session.
3. Read the [shared vault rules](../setup-dnd-os/references/vault-structure.md) and use the `obsidian-markdown` skill. Resolve sibling skill links from this repository or installed skills.
4. Read the campaign's `Timeline.md` (last row for current date, cumulative elapsed time, and continuity) and the world's `Calendar.md` (date rules).
5. Gather the session evidence: the user's summary, raw notes, transcript, or existing draft in `<Campaign>/Journal/`. Distinguish confirmed events from assumptions; ask about consequential gaps (such as missing elapsed time or whether an entity belongs at campaign or world scope) before writing.

## 2. Finalize the session journal and campaign time

1. Determine **how much in-world time passed** during the session. Every session must record elapsed time explicitly (including `0 dni` / `0 godzin` when no time passed; mark `Nie ustalono` only if genuinely undetermined).
   - Advance the date from the previous row of `Timeline.md` using `Calendar.md` rules, or use relative days when the calendar or start date is incomplete.
   - Record downtime jumps as their own row in `Timeline.md`.
   - For flashbacks, date the flashback scene where it belongs in-world and advance the campaign clock only for time elapsed in the main sequence.
2. Create or update the session note inside `<Campaign>/Journal/` using the [session template](../setup-campaign/assets/session.md):
   - Link to the campaign's `REFERENCE.md`.
   - Record the in-world date or range, **elapsed time in session (`Upływ czasu`)**, and **cumulative elapsed time (`Czas od rozpoczęcia kampanii`)**.
   - Structure `Przebieg sesji` with clear scene headings or block IDs (`^scene-id`) for every consequential event so disclosures and entity histories can link directly to the scene.
   - Record `Otwarte wątki` and fill `Rozliczenie sesji` with concise pointers to the updated campaign and world notes (do not duplicate full entity histories inside the journal).
3. Append one row to `<Campaign>/Timeline.md` (`Koniec w świecie`, `Upływ`, `Czas od rozpoczęcia`, `Sesja lub przerwa` with a vault-root-qualified wikilink to the journal note, escaping alias pipes as `\|` in tables).
4. If a setting-scale milestone occurred, add a row to `<World>/World Timeline.md` with date, campaign attribution, continuity, and a link to the journal scene.

## 3. Reconcile quests, plot threads, and disclosures

### Quests and plot threads (`Quests.md`)

Reuse an existing quests or plot-threads tracker if mapped in `<Campaign>/REFERENCE.md`. If none exists yet, create `Quests.md` from the [quests template](../setup-campaign/assets/quests.md) and register it in `<Campaign>/REFERENCE.md`.

- Promote durable `Otwarte wątki` from the session journal into `Quests.md` under `Aktywne` (or `W tle i oczekujące` for hooks/rumors not yet pursued), linking to the originating journal scene, involved NPCs/factions/locations, stakes, and any deadline, clock, or reward.
- Check off (`- [x]`) completed objectives on existing quests and add newly uncovered steps.
- Advance ticking deadlines or clocks based on the session's elapsed time and note any triggered consequences.
- Move resolved, failed, or abandoned quests to `Zakończone lub porzucone` with a brief outcome and closing journal scene link.
- If a major multi-session arc outgrows an inline entry, link from `Quests.md` to a dedicated note in `Prep/` or `Lore/` rather than duplicating details.

### Disclosures (secrets checklist)

Reuse an existing disclosures or secrets checklist if mapped in `<Campaign>/REFERENCE.md`. If none exists yet, create `Disclosures.md` from the [disclosures template](../setup-campaign/assets/disclosures.md) and register it in `<Campaign>/REFERENCE.md`.

- Check off (`- [x]`) any planned secrets or clues from `Do ujawnienia` that were revealed in play, move them under `Ujawnione`, and append the journal scene link (plus who learned it if not the whole party, and whether it was a rumor or partial truth when relevant).
- Add newly improvised reveals, clues, or handouts directly as checked items (`- [x]`) under `Ujawnione` with their journal scene link.
- Cross-link the affected entity note (for example, if an NPC's `Secret` was uncovered, check it off here and update the NPC's note). Treat this checklist as a GM record, not player access control.

## 4. Update NPCs, locations, and other entities (campaign-level and world-level)

For every NPC, location, faction, religion, or notable item meaningfully affected during the session:

1. **Locate the single home note first**: search BOTH `<Campaign>/Lore/` (campaign-level) and `<World>/Lore/` (world-level), using the campaign and world `REFERENCE.md` maps. Never create a duplicate home note for an entity that already lives at the other level.
2. **Place new entities at the right level**:
   - Put campaign-specific NPCs and locations in `<Campaign>/Lore/`.
   - Put setting-wide or multi-campaign NPCs and locations in `<World>/Lore/` (or keep them in campaign lore and promote later per `vault-structure.md`). Ask when scope is unclear.
   - Give new lore notes a singular `type` property (for example `type: npc`, `type: location`, `type: faction`, `type: religion`, `type: item`). When creating a full NPC profile, use [create-npc](../create-npc/SKILL.md) and keep `Historia i zmiany` outside the validated profile at the same heading level as the NPC heading. When creating or restructuring a location or nested sublocation, use [create-location](../create-location/SKILL.md). When creating or restructuring a faction or subfaction, use [create-faction](../create-faction/SKILL.md). When creating or updating a pantheon, deity, local spirit, philosophy, or cult, use [create-religion](../create-religion/SKILL.md) and align with `Worlds/<World>/Religions.md`.
3. **Apply the significance filter**: update campaign-level and world-level home notes for lasting or prep-relevant changes (new alliances, attitude shifts, injuries/death, revealed secrets, faction control changes, damage, closures, new leads). Routine appearances with no lasting consequence can stay in the session journal.
4. **Record dated `Historia i zmiany` entries** (creating the section if missing), ordered oldest-first, using the attribution and continuity rules from `vault-structure.md`:
   - Format: `- **Rok X, <data> — <Kampania>** — <zwięzły opis zmiany>. [[<ścieżka/do/Journal/Sesja>#<Scena>|Sesja N]]` (use relative day or approximate date if the world date is unset).
   - On world-level notes, label divergent entries with the campaign's named continuity, or mark `Ciągłość nieustalona` if the campaign's continuity is unset.
5. **Update current-state fields when durably changed**:
   - **NPCs**: current location, attitude (`Friendly` / `Indifferent` / `Hostile`), status (alive, missing, dead, imprisoned), changed goals/fears, revealed secrets, or updated connections/offers.
   - **Locations**: current situation (`Aktualna sytuacja`), controlling faction or leadership, physical damage/closures/openings, notable newly established places or inhabitants, and hierarchy changes (new sublocations or re-parenting—keeping child `parent` and parent `Ważne miejsca i podlokacje` in sync).
   - **Factions**: leadership or status changes, party standing, advanced/resolved active plans or clocks, alliance/rivalry shifts, and hierarchy changes (new subfactions, schisms, or re-parenting—keeping child `parent` and parent `Podfrakcje` in sync).
   - **Religions**: revealed cosmological truths, new or broken local cults/schisms, consecrated or desecrated shrines, and updates to `Worlds/<World>/Religions.md` if a new tradition or world-level classification rule is established.
   - **Party (`Party.md`)**: if personal hooks progressed, or if passive scores, senses, languages, or roster membership durably changed, update `<Campaign>/Party.md` (without duplicating full character sheets).

## 5. Refresh next-session prep

Update `<Campaign>/Prep/Next Session.md` so it reflects the post-session state:
- Current in-world date, elapsed time, and party location/situation under `Co się dzieje`.
- Active quests from `Quests.md`, carry-over open threads, ticking deadlines advanced by the session's elapsed time, and likely immediate follow-ups under `Możliwe sceny`.
- Concrete hooks, affected NPCs, clues, or reminders for the table under `Notatki do wykorzystania przy stole`.

## 6. Verify and hand back

1. Check all generated links:
   - `main → world → campaign → session` links resolve, and the session links back to the campaign map and `Timeline.md`.
   - Every wikilink inside the vault is qualified from the vault root, alias pipes in tables are escaped as `\|`, and every scene heading or block ID target exists in the journal note.
2. Check consistency:
   - The session note's `Upływ czasu` and `Czas od rozpoczęcia kampanii` match the new row in `Timeline.md`.
   - No duplicate home notes were created across `<Campaign>/Lore/` and `<World>/Lore/`.
   - Polish prose is used by default (English for statblocks), with no leftover template tokens.
3. Report a concise summary:
   - Session journal path, elapsed time, and new campaign date/day.
   - Quest and plot-thread updates (`Quests.md`).
   - Disclosure updates (`Disclosures.md`).
   - Updated campaign-level and world-level NPCs, locations, and other entities (including `Party.md` if changed).
   - Any newly created notes, unset dates or continuities, or open questions for the GM.
