---
name: setup-dnd-os
description: Create or update linked reference maps for your D&D worlds, campaigns, and shared resources.
---

# Set up D&D reference maps

Run when the user explicitly requests setup or maintenance of their D&D reference maps. Produce a navigable map of existing content: a main `REFERENCE.md`, world and campaign `REFERENCE.md` files, and a short discovery pointer in `AGENTS.md`.

For scaffolding, use [setup-world](../setup-world/SKILL.md) or [setup-campaign](../setup-campaign/SKILL.md). Consult the [shared vault rules](references/vault-structure.md) for directory conventions, sources, lore, promotion, and timelines.

## Establish the scope

Use locations already supplied by the user. Ask for any missing content directories and where the main map should live. Content may span multiple directories or repositories. Keep inspection within those boundaries; ask before following a resource into another location.

Find existing reference maps and applicable agent instructions first. On repeat runs, treat the maps as user-maintained documents: preserve their explanations and organization, proposing focused changes instead of replacing them with templates.

Identify Obsidian vault boundaries from existing `.obsidian` directories or supplied context. Ask when the vault root needed to resolve links is ambiguous; a content root and a vault root need not be the same directory.

## Content conventions

Write generated content, including reference maps and agent directions, in Polish unless the user explicitly requests another language. Statblocks are an exception: always write their content in English, including any statblock mechanics placed outside the code fence. Include this exception in generated agent directions. Preserve existing proper names, filenames, paths, property keys, tags, and quoted source text unless asked to translate or rename them. Keep the filenames `REFERENCE.md` and `AGENTS.md`.

Use Obsidian Flavored Markdown for all generated Markdown. Use the companion `obsidian-markdown` skill and its relevant local references when drafting notes. It is a standalone skill in this repository at `skills/obsidian-markdown/`; when installed, locate it through the available skills or installed skill directories. If it is unavailable, tell the user this companion skill needs to be installed before continuing Markdown generation. Routine setup and content creation use the installed skill without fetching the upstream source.

Generated agent instructions must direct future agents to use `obsidian-markdown` by name. Keep installation separate from campaign setup: setup creates reference maps and agent directions, without copying skills into each content root.

## Discover and draft

Inspect directory structure and representative content to identify shared resources, worlds, campaigns, and useful navigation categories. Read enough to explain a resource's purpose and when to consult it. Distinguish observed facts from interpretations that need the user's confirmation.

Draft new maps using these templates, adapting sections to the actual content:

- [Main reference](assets/templates/main-reference.md): shared resources and an index of worlds and their campaigns.
- [World reference](assets/templates/world-reference.md): world resources, local navigation, and its campaigns.
- [Campaign reference](assets/templates/campaign-reference.md): campaign resources, local navigation, and links to its primary world and main map.
- [Agent instructions](assets/templates/agent-instructions.md): Polish language policy, Obsidian formatting guidance, and the main-map pointer for `AGENTS.md`.

Place each local map in its world or campaign directory. A campaign has one primary world; use cross-links for additional worlds. Link directly to each local `REFERENCE.md` so navigation does not depend on guessing a filename.

For each resource, record its location, purpose, and consultation trigger. Items and custom rules may exist at every level. Include other categories only when useful for the content present. The maps locate content; keep the substantive rules, lore, and campaign material in their existing sources.

State whether a local resource supplements or replaces an inherited resource, and the scope of any replacement, only when supported by existing instructions or confirmed by the user. Ask about consequential ambiguities such as world membership, campaign identity, conflicting rules, or which source is authoritative. Mark optional gaps `Nie skonfigurowano`; avoid inventing paths or interpreting absent resources as nonexistent.

For notes within one vault, use wikilinks qualified from the vault root, such as `[[Światy/Aster/REFERENCE|Aster — mapa]]`. Bare `[[REFERENCE]]` links are ambiguous. For folder locations, record explicit paths relative to the containing map. For files outside the vault, use Obsidian-compatible Markdown links with relative paths where possible; use explicit absolute paths or URLs when needed and explain the dependency. Preserve remote URLs without assuming they are readable. A path in a draft is a proposed reference, not authorization to reorganize or move its target.

Replace template tokens with confirmed values; remove template authoring directions, illustrative rows, and unused optional sections. Keep an explicit `Nie skonfigurowano` entry where a missing item or rules location would otherwise leave the reader guessing.

## Review before writing

Present the proposed hierarchy and complete drafts for new maps and agent instructions, plus focused diffs for existing files. Include exact destination paths and the proposed `AGENTS.md` change, covering navigation, Polish as the default language, and use of the companion `obsidian-markdown` skill. Identify unresolved assumptions, unavailable locations, and proposed inheritance relationships.

Resolve the user's corrections, then obtain confirmation of the concrete maps before writing. Authorization to run setup starts discovery and drafting; it does not approve the generated maps. If consequential decisions remain unresolved, continue the review before requesting final confirmation.

After confirmation, write only the approved maps and agent instructions. Adapt the agent-instructions template to the actual main-map location. Preserve unrelated agent instructions and existing content. Reuse or update existing navigation and content conventions rather than adding duplicates. Surface conflicting existing language or formatting policies during review.

Place the pointer in the `AGENTS.md` governing the content root. For multiple roots, propose a pointer in each relevant root so agents entering there can find the main map. Respect the scope of existing agent instructions.

## Verify and hand back

Check that every generated local link resolves, including links in `AGENTS.md`: resolve qualified wikilinks from the vault root and Markdown paths from the containing file. Check heading or block targets when used and escape wikilink alias pipes inside tables. Verify that the agent directions name the companion skill and require no network fetch for Markdown guidance. Distinguish intentionally unconfigured resources from broken links. Report inaccessible or remote targets whose contents could not be verified.

Trace a route from the main map through one world to one campaign, and check that every indexed world and campaign links to its own map. Verify parent links and any additional-world links. Where no world or campaign exists yet, report that the corresponding route could not be checked.

Check that maps contain no leftover template tokens, that local precedence claims match confirmed decisions, and that the written files match the approved drafts. Verify Polish prose unless explicitly overridden, Obsidian-compatible syntax, and the presence of the language and formatting directions in each relevant `AGENTS.md`. If an Obsidian reading-view check is available, inspect the generated notes; otherwise report that rendering was not verified. Report created and updated files, remaining gaps, and any navigation limitations. Finish with navigable maps, not a reorganized content collection.
