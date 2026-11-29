---
name: setup-dnd-os
description: Create or update linked reference maps for your D&D worlds, campaigns, and shared resources.
---

# Set up D&D reference maps

Run when the user explicitly requests setup or maintenance of their D&D reference maps. Produce a navigable map of existing content: a main `REFERENCE.md`, world and campaign `REFERENCE.md` files, and a short discovery pointer in `AGENTS.md`.

## Establish the scope

Use locations already supplied by the user. Ask for any missing content directories and where the main map should live. Content may span multiple directories or repositories. Keep inspection within those boundaries; ask before following a resource into another location.

Find existing reference maps and applicable agent instructions first. On repeat runs, treat the maps as user-maintained documents: preserve their explanations and organization, proposing focused changes instead of replacing them with templates.

## Discover and draft

Inspect directory structure and representative content to identify shared resources, worlds, campaigns, and useful navigation categories. Read enough to explain a resource's purpose and when to consult it. Distinguish observed facts from interpretations that need the user's confirmation.

Draft new maps using these templates, adapting sections to the actual content:

- [Main reference](assets/templates/main-reference.md): shared resources and an index of worlds and their campaigns.
- [World reference](assets/templates/world-reference.md): world resources, local navigation, and its campaigns.
- [Campaign reference](assets/templates/campaign-reference.md): campaign resources, local navigation, and links to its primary world and main map.

Place each local map in its world or campaign directory. A campaign has one primary world; use cross-links for additional worlds. Link directly to each local `REFERENCE.md` so navigation does not depend on guessing a filename.

For each resource, record its location, purpose, and consultation trigger. Items and custom rules may exist at every level. Include other categories only when useful for the content present. The maps locate content; keep the substantive rules, lore, and campaign material in their existing sources.

State whether a local resource supplements or replaces an inherited resource, and the scope of any replacement, only when supported by existing instructions or confirmed by the user. Ask about consequential ambiguities such as world membership, campaign identity, conflicting rules, or which source is authoritative. Mark optional gaps `Unconfigured`; avoid inventing paths or interpreting absent resources as nonexistent.

Prefer paths relative to the containing map. When a location cannot be expressed portably, use an explicit absolute path or URL and explain the dependency. Preserve remote URLs without assuming they are readable. A path in a draft is a proposed reference, not authorization to reorganize or move its target.

Replace template tokens with confirmed values; remove template authoring directions, illustrative rows, and unused optional sections. Keep an explicit `Unconfigured` entry where a missing item or rules location would otherwise leave the reader guessing.

## Review before writing

Present the proposed hierarchy and complete drafts for new files, plus focused diffs for existing files. Include exact destination paths and the proposed `AGENTS.md` change. Identify unresolved assumptions, unavailable locations, and proposed inheritance relationships.

Resolve the user's corrections, then obtain confirmation of the concrete maps before writing. Authorization to run setup starts discovery and drafting; it does not approve the generated maps. If consequential decisions remain unresolved, continue the review before requesting final confirmation.

After confirmation, write only the approved maps and discovery instructions. Preserve unrelated agent instructions and existing content. Reuse or update an existing discovery pointer rather than adding a duplicate. A suitable pointer, adjusted to the actual main-map location, is:

> Before creating or improving D&D content, read [REFERENCE.md](REFERENCE.md). Resolve the relevant world and campaign from the request or working directory; ask if ambiguous. Follow the selected world and campaign reference maps before consulting their content. Use their explicit resource inheritance instructions.

Place the pointer in the `AGENTS.md` governing the content root. For multiple roots, propose a pointer in each relevant root so agents entering there can find the main map. Respect the scope of existing agent instructions.

## Verify and hand back

Check that every generated local link resolves relative to its containing file, including links in `AGENTS.md`. Distinguish intentionally unconfigured resources from broken links. Report inaccessible or remote targets whose contents could not be verified.

Trace a route from the main map through one world to one campaign, and check that every indexed world and campaign links to its own map. Verify parent links and any additional-world links. Where no world or campaign exists yet, report that the corresponding route could not be checked.

Check that maps contain no leftover template tokens, that local precedence claims match confirmed decisions, and that the written files match the approved drafts. Report created and updated files, remaining gaps, and any navigation limitations. Finish with navigable maps, not a reorganized content collection.
