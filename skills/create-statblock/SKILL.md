---
name: create-statblock
description: Create Fantasy Statblocks plugin statblocks for Obsidian, including converting an existing D&D statblock from a URL, image, or supplied text. Use when the user asks to create a statblock or blok statystyk.
---

# Create a statblock

Produce an Obsidian Markdown note or paste-ready `statblock` code block for the Fantasy Statblocks plugin (`obsidian-5e-statblocks`). Read [the local format reference](references/fantasy-statblocks-format.md) before drafting. Use the companion `obsidian-markdown` skill for the surrounding note. Routine formatting uses these installed references without fetching plugin documentation again.

## Establish the task

Distinguish conversion of an existing statblock from creation of a new creature. A supplied URL or image normally means faithful conversion; change mechanics, balance, or edition only when requested. For an original creature, infer requirements from the request and campaign context, asking for missing decisions that materially affect the design, such as its intended role and power level.

Follow applicable `AGENTS.md` instructions. When saving campaign content, read the main `REFERENCE.md` and the selected world and campaign maps to find the destination, local rules, terminology, and any custom layout. Resolve ambiguous world or campaign selection before campaign-specific work. Standalone conversion can proceed without choosing a campaign or requiring setup files.

Use the documented `Basic 5e Layout` unless existing notes or the user's request establish a different installed layout. For a custom layout, inspect an existing working example and its layout definition when available. Ask for the definition if required fields cannot be established; arbitrary new YAML keys may not render.

## Read the source

- **URL:** retrieve the actual statblock and any continuation needed to capture it completely. If it is an image or scanned page, inspect that image. Search snippets and a remembered creature with the same name are insufficient substitutes. If the source is inaccessible or has multiple plausible versions, ask for the relevant text, image, or version.
- **Image:** inspect all supplied images, zooming or cropping when needed. OCR can assist, but check its output against the image, especially signs, fractions, dice, ability scores, recharge ranges, and footnotes. Follow continued sections across images. Ask for a clearer image or clarification when a consequential value remains unreadable.
- **Text:** use the supplied version, including custom changes. Preserve disagreements or apparent source errors for the user to resolve instead of silently correcting them.

Account for every source section: identity, defenses, movement, six ability scores, saves, skills, senses, languages, challenge, resistances and immunities, spellcasting, traits, and each action category. Preserve introductory rules for legendary or lair actions, action costs, usage limits, recharge conditions, targets, ranges, durations, saving throw outcomes, and damage riders. Separate source conversion from any requested adaptation so changes are identifiable.

## Write the result

Always write statblocks in English, including descriptive values, saving throw and skill labels, traits, actions, and spellcasting text. This is an exception to the campaign's Polish content default. Preserve an English source's wording; translate non-English source rules faithfully into English. Preserve YAML field names, layout identifiers, existing proper names, paths, and canonical dice syntax such as `2d6 + 3`. Preserve numbers, units, and mechanical meaning; convert units only when requested or established by explicit campaign rules. Surrounding campaign prose and delivery notes follow the normal Polish default unless explicitly overridden.

Build a complete YAML mapping inside a `statblock` fence using the local format reference. Quote ambiguous YAML strings and wikilinks. Put traits and actions in their correct sections; include all supplied spellcasting details. Omit absent optional sections rather than populating them with invented abilities, zeroes, or placeholders. An unreadable value is unresolved, not absent: obtain clarification before presenting a complete conversion. If a partial draft is useful, label it as incomplete and list gaps outside the code block.

If an installed layout cannot represent a source detail, preserve it in a clearly labeled English section outside the code block and explain the limitation. For example, retain edition-specific initiative or special resource details there rather than hiding them in unused YAML fields. These overflow mechanics remain part of the English statblock even though they sit outside the fence.

For a saved note, follow the established destination and naming conventions and preserve unrelated content when editing. When no destination is established, return a paste-ready code block rather than creating a file in an arbitrary directory. Include a source URL or available image filename outside the code block for converted material; keep conversion uncertainties and adaptation notes there too.

## Verify

Parse the YAML with an available parser and check for duplicate keys, correct field shapes, and six ability scores in the documented order. If no parser is available, check syntax manually and disclose that parsing was not verified. Verify that statblock text, including any overflow mechanics, is English. Compare the result against every source section, checking numbers and mechanics independently of any translation. Flag apparent arithmetic inconsistencies without silently changing the source; for original creatures, correct internal inconsistencies before delivery.

Check local note links when used. Verify rendering in Obsidian with Fantasy Statblocks when an existing session is available and the user has requested that check; otherwise report that plugin rendering was not verified. Syntax validation alone is not evidence of successful plugin rendering. Deliver the statblock with only the source, changes, or unresolved issues needed to use it.
