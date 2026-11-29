# Fantasy Statblocks: D&D 5e format

Local reference for plugin `obsidian-5e-statblocks`, checked against its published Basic 5e example and layout definition on 2026-11-29. This is an authored format guide, not a copy of the upstream monster examples. Read it locally during statblock creation; use source links below when updating the guide or investigating a version mismatch.

## Container and field names

Use a fenced code block whose language is exactly `statblock`. Its body is YAML, not JSON or Markdown frontmatter. Set `layout: Basic 5e Layout` explicitly for the standard D&D layout. All statblock text and identifiers are English, except preserved proper names. The layout defines display headings independently of the supplied values.

## Basic 5e fields

| Field | Shape and meaning |
| --- | --- |
| `layout` | Exact installed layout name; standard value: `Basic 5e Layout`. |
| `name` | Creature name as a string. |
| `size`, `type`, `subtype`, `alignment` | Descriptive strings; omit an absent subtype. |
| `ac` | Armor class; use the supplied number. Preserve explanatory armor information in a trait or outside the block if the local layout does not support it. |
| `hp` | Supplied hit point total as a number. |
| `hit_dice` | Quoted dice expression, including the modifier, e.g. `"5d8 + 10"`. |
| `speed` | String retaining all movement modes, distances, units, and qualifications. |
| `stats` | Exactly six numeric **scores**, not modifiers: Strength, Dexterity, Constitution, Intelligence, Wisdom, Charisma. |
| `saves` | List of single-entry mappings from saving throw label to numeric bonus. |
| `skillsaves` | List of single-entry mappings from skill label to numeric bonus. This key is not `skills`. |
| `damage_vulnerabilities`, `damage_resistances`, `damage_immunities` | Strings preserving damage types and all qualifying conditions. |
| `condition_immunities` | String listing condition immunities. |
| `senses`, `languages` | Strings; preserve passive perception, ranges, and telepathy where supplied. |
| `cr` | Challenge rating; quote fractions, e.g. `"1/4"`. The standard layout derives XP and proficiency display from CR; custom values need an explicit note or an appropriate custom layout. |
| `traits`, `actions`, `bonus_actions`, `reactions` | Lists of mappings with `name` and `desc` strings. Preserve section membership. |
| `legendary_actions`, `mythic_actions`, `lair_actions` | Same `name`/`desc` list shape. Include only sections present in the source or deliberately designed for a new creature. |
| `legendary_description` | Introductory legendary action rules as a string, including action pool and recovery timing. |
| `spells` | List of introductory strings and/or single-entry mappings from casting frequency or spell level to a spell-list string. Quote labels and text. |
| `spellsNotes` | Exact case matters; optional additional spellcasting text supported by the layout. |
| `image` | Optional quoted path, URL, or wikilink to an existing image. A screenshot of a statblock is input material, not automatically a creature portrait. |

Labels inside `saves` and `skillsaves` are display labels, unlike the fixed field names. Use English labels such as `strength` and `perception`. Keep bonuses numeric, e.g. `3`, not the quoted string `"+3"`.

## YAML details that matter

- Use spaces for indentation, unique keys, numeric values for scores and bonuses, and strings for narrative text.
- Quote text containing YAML-sensitive syntax, especially `: `, `#`, leading `*`, and wikilinks. For multiline descriptions, use `desc: >-` with indented text. Preserve paragraph breaks when mechanically relevant using a literal scalar `|-`.
- Quote `image: "[[Bestiariusz/Portrety/strażnik.png]]"`; unquoted double brackets are parsed as YAML collections. An entire statblock needs no outer `---` delimiters.
- Keep dice expressions in `d` notation. Translation must preserve recharge ranges, action costs, spell slots, attack bonuses, DCs, and success/failure clauses.
- Omit optional absent fields. Keep review notes, sources, and unresolved values outside the fence. Avoid a `monster:` lookup when the goal is a self-contained conversion: that would depend on an existing bestiary entry.
- Layouts render their configured fields. A syntactically valid new key does not establish that anything will display it. Preserve unsupported source details outside the fence unless a verified custom layout supports them.

## Minimal complete example

Original illustrative creature, not a transcription of a published statblock:

````markdown
```statblock
layout: Basic 5e Layout
name: Ruin Guard
size: Medium
type: humanoid
alignment: neutral
ac: 13
hp: 22
hit_dice: "4d8 + 4"
speed: "30 ft."
stats: [14, 12, 12, 10, 11, 10]
saves:
  - strength: 4
skillsaves:
  - perception: 2
senses: "passive Perception 12"
languages: "Common"
cr: "1/4"
traits:
  - name: Keen Hearing
    desc: "The guard has advantage on Wisdom (Perception) checks that rely on hearing."
actions:
  - name: Spear
    desc: >-
      Melee Weapon Attack: +4 to hit, reach 5 ft., one target.
      Hit: 5 (1d6 + 2) piercing damage.
```
````

Optional spellcasting shape (merge into the same YAML mapping only when applicable):

```yaml
spells:
  - "Its spellcasting ability is Intelligence (spell save DC 13, +5 to hit with spell attacks)."
  - "Cantrips (at will)": "light, mage hand"
  - "1st level (2 slots)": "shield, magic missile"
spellsNotes: "Preserve any additional spellcasting restrictions from the source here."
```

Names, restrictions, spells, and mechanics in examples are illustrative; they are not defaults to add to converted creatures. The standard layout does not support every D&D edition-specific field.

## Sources

- [Plugin registry entry](https://community.obsidian.md/plugins/obsidian-5e-statblocks)
- [Published Basic 5e format](https://github.com/Obsidian-TTRPG-Community/fantasy-statblocks/blob/f248f4af8a3d748c2f64534f15e01c2d846e8b12/src/layouts/basic%205e/publish/Basic%205e%20Layout.md)
- [Basic 5e layout field definitions](https://github.com/Obsidian-TTRPG-Community/fantasy-statblocks/blob/f248f4af8a3d748c2f64534f15e01c2d846e8b12/src/layouts/basic%205e/other/Basic%205e%20Layout.json)
- [Plugin documentation](https://plugins.javalent.com/home)
