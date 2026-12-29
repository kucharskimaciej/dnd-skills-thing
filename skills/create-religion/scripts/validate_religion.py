#!/usr/bin/env python3
"""
Validate a religion/pantheon/deity note against assets/religion-template.md,
or validate a world's Religions.md overview with --world-overview.

When --vault-root is provided on an entity note, also validates:
- parent wikilink resolves to an existing type: religion note
- no circular parent chains (A -> B -> A)
- parent's 'Składniki panteonu lub odłamy lokalne' links back to this child
- each listed child in 'Składniki panteonu lub odłamy lokalne' resolves and points back here
"""

import argparse
import re
import sys
from pathlib import Path

REQUIRED_ENTITY_FIELDS = [
    "Klasyfikacja (wg świata)",
    "Panteon lub tradycja nadrzędna",
    "Zasięg i wyznawcy",
    "Domeny, aspekty i symbolika",
    "Powiązane organizacje i kler",
]

REQUIRED_ENTITY_SECTIONS = [
    "Dogmaty, etyka i tabu",
    "Kult, obrzędy i święta",
    "Składniki panteonu lub odłamy lokalne",
    "Relacje z innymi wierzeniami i siłami",
    "Sekrety i zaczepki",
    "Historia i zmiany",
]

REQUIRED_OVERVIEW_SECTIONS = [
    "Natura boskości i wiary",
    "Klasyfikacja obowiązująca w świecie",
    "Panteony, tradycje i zasięg kultów",
    "Synkretyzm, lokalne warianty i granice z frakcjami",
]

CHILDREN_SECTION = "Składniki panteonu lub odłamy lokalne"
OVERVIEW_PANTHEONS_SECTION = "Panteony, tradycje i zasięg kultów"

PLACEHOLDER = re.compile(r"\{\{[^{}]+\}\}")
HEADING = re.compile(r"^(#+)\s+(.*?)\s*#*\s*$")
FIELD = re.compile(r"^- \*\*(.+?):\*\*\s*(.*)$")
WIKILINK = re.compile(r"\[\[([^\[\]]+)\]\]")
UNESCAPED_TABLE_ALIAS = re.compile(r"\[\[[^\[\]\\|]+\|[^\[\]]+\]\]")


def parse_frontmatter(lines):
    if not lines or lines[0].strip() != "---":
        return {}, 0
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return {}, 0

    props = {}
    for line in lines[1:end_idx]:
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or ":" not in stripped:
            continue
        key, raw_val = stripped.split(":", 1)
        val = raw_val.strip()
        if (val.startswith('"') and val.endswith('"')) or (
            val.startswith("'") and val.endswith("'")
        ):
            val = val[1:-1].strip()
        props[key.strip()] = val
    return props, end_idx + 1


def extract_wikilink_targets(text):
    targets = []
    for match in WIKILINK.finditer(text):
        raw = match.group(1)
        target = re.split(r"\\?\|", raw, maxsplit=1)[0]
        target = target.split("#", 1)[0].strip()
        if target:
            targets.append(target)
    return targets


def normalize_vault_rel(path_str):
    cleaned = path_str.replace("\\", "/").strip().lstrip("/")
    if cleaned.lower().endswith(".md"):
        cleaned = cleaned[:-3]
    return cleaned


def resolve_note_path(vault_root, wikilink_target):
    rel = normalize_vault_rel(wikilink_target)
    candidate = (vault_root / f"{rel}.md").resolve()
    return candidate, rel


def extract_sections(lines, start_line_idx):
    top_heading = None
    top_level = None
    top_body = []
    sections = {}
    current_sec = None

    for idx in range(start_line_idx, len(lines)):
        line_no = idx + 1
        text = lines[idx]
        m = HEADING.match(text)
        if m:
            level = len(m.group(1))
            title = m.group(2).strip()
            if top_heading is None:
                top_heading = (line_no, level, title)
                top_level = level
                current_sec = None
                continue
            if level == top_level + 1:
                current_sec = title
                sections[current_sec] = []
                continue
            if level <= top_level:
                break
        if current_sec is None:
            if top_heading is not None:
                top_body.append((line_no, text))
        else:
            sections[current_sec].append((line_no, text))

    return top_heading, top_body, sections


def read_religion_metadata(note_path):
    text = note_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    props, body_start = parse_frontmatter(lines)
    _, _, sections = extract_sections(lines, body_start)
    return props, sections


def validate_hierarchy(note_path, vault_root, props, sections, error):
    vault_root = vault_root.resolve()
    note_abs = note_path.resolve()
    try:
        self_rel = normalize_vault_rel(str(note_abs.relative_to(vault_root)))
    except ValueError:
        error(
            None,
            f"Note path '{note_abs}' is not inside --vault-root '{vault_root}'",
        )
        return

    parent_val = props.get("parent", "")
    if parent_val:
        parent_targets = extract_wikilink_targets(parent_val)
        if not parent_targets:
            error(None, "YAML 'parent' must contain a vault-root-qualified wikilink")
        else:
            parent_path, parent_rel = resolve_note_path(vault_root, parent_targets[0])
            if not parent_path.exists():
                error(
                    None,
                    f"Parent religion target does not exist: '{parent_targets[0]}' (expected {parent_path})",
                )
            else:
                parent_props, parent_sections = read_religion_metadata(parent_path)
                if parent_props.get("type") != "religion":
                    error(
                        None,
                        f"Parent note '{parent_rel}' does not have 'type: religion'",
                    )
                child_lines = parent_sections.get(CHILDREN_SECTION, [])
                child_targets = {
                    normalize_vault_rel(t)
                    for _, line in child_lines
                    for t in extract_wikilink_targets(line)
                }
                if self_rel not in child_targets:
                    error(
                        None,
                        f"Parent note '{parent_rel}' does not list '[[{self_rel}]]' in '{CHILDREN_SECTION}'",
                    )

                visited = {self_rel, parent_rel}
                cursor_props = parent_props
                cursor_rel = parent_rel
                while cursor_props.get("parent"):
                    anc_targets = extract_wikilink_targets(cursor_props["parent"])
                    if not anc_targets:
                        break
                    anc_path, anc_rel = resolve_note_path(vault_root, anc_targets[0])
                    if anc_rel in visited:
                        error(
                            None,
                            f"Circular parent hierarchy detected involving '{cursor_rel}' -> '{anc_rel}'",
                        )
                        break
                    visited.add(anc_rel)
                    if not anc_path.exists():
                        break
                    cursor_props, _ = read_religion_metadata(anc_path)
                    cursor_rel = anc_rel

    for line_no, text in sections.get(CHILDREN_SECTION, []):
        stripped = text.strip()
        if not stripped.startswith("|"):
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", stripped.strip("|"))]
        if not cells or all(re.fullmatch(r":?-+:?", c) for c in cells):
            continue
        if cells[0].lower().startswith("bóstwo"):
            continue
        for child_target in extract_wikilink_targets(cells[0]):
            child_path, child_rel = resolve_note_path(vault_root, child_target)
            if not child_path.exists():
                error(
                    line_no,
                    f"Child religion target does not exist: '{child_target}' (expected {child_path})",
                )
                continue
            child_props, _ = read_religion_metadata(child_path)
            if child_props.get("type") != "religion":
                error(
                    line_no,
                    f"Child note '{child_rel}' does not have 'type: religion'",
                )
            child_parent_targets = {
                normalize_vault_rel(t)
                for t in extract_wikilink_targets(child_props.get("parent", ""))
            }
            if self_rel not in child_parent_targets:
                error(
                    line_no,
                    f"Child note '{child_rel}' does not point its YAML 'parent' back to '[[{self_rel}]]'",
                )


def validate_world_overview(note_path, vault_root=None):
    errors = []

    def error(line, message):
        errors.append((line, message))

    lines = note_path.read_text(encoding="utf-8").splitlines()
    for idx, line in enumerate(lines, start=1):
        for match in PLACEHOLDER.finditer(line):
            error(idx, f"Leftover template placeholder: {match.group(0)}")
        if line.strip().startswith("|") and UNESCAPED_TABLE_ALIAS.search(line):
            error(idx, "Unescaped wikilink alias pipe '|' inside table (use '\\|')")

    _, body_start = parse_frontmatter(lines)
    top_heading, _, sections = extract_sections(lines, body_start)
    if top_heading is None:
        error(None, "Missing world religions title heading (e.g., '# Religie i struktura boskości')")
        return errors

    for sec_name in REQUIRED_OVERVIEW_SECTIONS:
        if sec_name not in sections:
            error(None, f"Missing required section '## {sec_name}'")
        else:
            non_empty = [l for _, l in sections[sec_name] if l.strip()]
            if not non_empty:
                error(None, f"Section '## {sec_name}' is empty")

    if vault_root is not None:
        vault_root = vault_root.resolve()
        for line_no, text in sections.get(OVERVIEW_PANTHEONS_SECTION, []):
            for target in extract_wikilink_targets(text):
                target_path, _ = resolve_note_path(vault_root, target)
                if not target_path.exists():
                    error(
                        line_no,
                        f"Linked tradition target does not exist: '{target}' (expected {target_path})",
                    )

    return errors


def validate_entity(note_path, vault_root=None):
    errors = []

    def error(line, message):
        errors.append((line, message))

    lines = note_path.read_text(encoding="utf-8").splitlines()

    for idx, line in enumerate(lines, start=1):
        for match in PLACEHOLDER.finditer(line):
            error(idx, f"Leftover template placeholder: {match.group(0)}")
        if line.strip().startswith("|") and UNESCAPED_TABLE_ALIAS.search(line):
            error(idx, "Unescaped wikilink alias pipe '|' inside table (use '\\|')")

    props, body_start = parse_frontmatter(lines)
    if props.get("type") != "religion":
        error(1, "YAML frontmatter must include 'type: religion'")

    top_heading, top_body, sections = extract_sections(lines, body_start)
    if top_heading is None:
        error(None, "Missing religion/deity title heading (e.g., '# Nazwa religii lub bóstwa')")
        return errors

    found_fields = {}
    for line_no, line in top_body:
        m = FIELD.match(line.rstrip())
        if m:
            found_fields[m.group(1).strip()] = (line_no, m.group(2).strip())

    for field_name in REQUIRED_ENTITY_FIELDS:
        if not found_fields.get(field_name, (None, ""))[1]:
            error(None, f"Missing or empty quick-reference field '- **{field_name}:**'")

    parent_prop = props.get("parent", "")
    parent_field_line, parent_field_val = found_fields.get(
        "Panteon lub tradycja nadrzędna", (None, "")
    )
    if parent_prop:
        if not extract_wikilink_targets(parent_prop):
            error(None, "YAML 'parent' must be a wikilink (e.g. \"[[Worlds/.../Panteon]]\")")
        if parent_field_val.lower().startswith("brak"):
            error(
                parent_field_line,
                "YAML 'parent' is set, but 'Panteon lub tradycja nadrzędna' says 'Brak...'",
            )

    for sec_name in REQUIRED_ENTITY_SECTIONS:
        if sec_name not in sections:
            error(None, f"Missing required section '## {sec_name}'")
        else:
            non_empty = [l for _, l in sections[sec_name] if l.strip()]
            if not non_empty:
                error(None, f"Section '## {sec_name}' is empty")

    if vault_root is not None:
        validate_hierarchy(note_path, vault_root, props, sections, error)

    return errors


def main():
    parser = argparse.ArgumentParser(
        description="Validate a D&D religion/deity note or a world Religions.md overview."
    )
    parser.add_argument("path", type=Path, help="Path to the Markdown file")
    parser.add_argument(
        "--vault-root",
        type=Path,
        default=None,
        help="Optional Obsidian vault root to verify wikilinks and hierarchy",
    )
    parser.add_argument(
        "--world-overview",
        action="store_true",
        help="Validate a world-level Religions.md overview instead of a type: religion entity note",
    )
    args = parser.parse_args()

    if not args.path.exists():
        print(f"FAIL: File not found: {args.path}", file=sys.stderr)
        sys.exit(1)

    if args.world_overview:
        errors = validate_world_overview(args.path, args.vault_root)
    else:
        errors = validate_entity(args.path, args.vault_root)

    if errors:
        for line, msg in errors:
            prefix = f"Line {line}: " if line is not None else ""
            print(f"ERROR: {prefix}{msg}")
        sys.exit(1)

    print("PASS")


if __name__ == "__main__":
    main()
