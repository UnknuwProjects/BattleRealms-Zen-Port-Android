#!/usr/bin/env python3
"""Check language packs: index, labels, placeholders, fallbacks."""
import os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PLACEHOLDER = re.compile(r"%(?:\d+\$)?[,0-9.]*[sdfx%]")
ESCAPE = re.compile(r"\\(.)")


def placeholders(text):
    return sorted(m for m in PLACEHOLDER.findall(text or "") if m != "%%")


def read_pack(path, errors):
    meta, sections, current = {}, {}, None
    try:
        lines = open(path, encoding="utf-8").read().split("\n")
    except (OSError, UnicodeDecodeError) as e:
        errors.append(f"{path}: {e}")
        return meta, sections
    if lines[-1] != "":
        errors.append(f"{path}: no final newline")
    for n, line in enumerate(lines, 1):
        if not line or line.startswith("#"):
            continue
        if line.startswith("[") and line.endswith("]"):
            current = line[1:-1]
            if current in sections:
                errors.append(f"{path}:{n}: duplicate section {current}")
            sections.setdefault(current, [])
            continue
        if current is None:
            errors.append(f"{path}:{n}: text before first section")
            continue
        if line.startswith("!"):
            sections[current].append((line, None))
            continue
        label, sep, text = line.partition(" = ")
        if not sep:
            if not line.endswith(" ="):
                errors.append(f"{path}:{n}: expected 'label = text'")
                continue
            label, text = line[:-2], ""
        for m in ESCAPE.finditer(text):
            if m.group(1) not in "ntr s\\".replace(" ", ""):
                errors.append(f"{path}:{n}: bad escape \\{m.group(1)}")
        if text != text.strip():
            errors.append(f"{path}:{n}: edge space must be written \\s")
        if current in ("meta", "language"):
            meta[label] = text
        else:
            sections[current].append((label, text))
    for name, rows in sections.items():
        labels = [r[0] for r in rows]
        if len(set(labels)) != len(labels):
            errors.append(f"{path}: duplicate label in [{name}]")
    return meta, sections


def main():
    errors = []
    index = {}
    for line in open(os.path.join(ROOT, "index.txt"), encoding="utf-8"):
        if line.strip() and not line.startswith("#"):
            parts = line.split()
            index[parts[0]] = parts[-3:]
    folders = sorted(d for d in os.listdir(ROOT)
                     if os.path.isfile(os.path.join(ROOT, d, "strings.txt")))
    if folders != sorted(index):
        errors.append(f"index/folders differ: {sorted(index)} vs {folders}")
    packs = {c: read_pack(os.path.join(ROOT, c, "strings.txt"), errors)
             for c in folders}
    for code, (meta, _s) in packs.items():
        if meta.get("code") != code:
            errors.append(f"{code}: language code is {meta.get('code')!r}")
        want = index.get(code, [])
        got = [meta.get(a) for a in ("ui", "game", "subtitle")]
        if got != want:
            errors.append(f"{code}: language status {got} != index {want}")
    # UI: every language carries the English labels, in order.
    ref_ui = packs["en"][1].get("ui", [])
    ref_labels = [r[0] for r in ref_ui]
    ref_ph = {r[0]: placeholders(r[1]) for r in ref_ui}
    for code, (_m, sections) in packs.items():
        rows = sections.get("ui", [])
        if [r[0] for r in rows] != ref_labels:
            errors.append(f"{code}: ui labels differ from en")
            continue
        for label, text in rows:
            if placeholders(text) != ref_ph[label]:
                errors.append(f"{code}: ui placeholder mismatch {label}")
    # Game/subtitle: Indonesian is the reference. A complete area must
    # carry the same sections and labels; a fallback area must carry
    # exactly the marker and no entries.
    ref = packs["id"][1]
    for area in ("game", "subtitle"):
        ref_secs = [s for s in ref if s.startswith(area + ":")]
        for code, (meta, sections) in packs.items():
            secs = [s for s in sections if s.startswith(area + ":")]
            if meta.get(area) == "complete":
                if secs != ref_secs:
                    errors.append(f"{code}: {area} sections differ from id")
                    continue
                for sec in secs:
                    if [r[0] for r in sections[sec]] != \
                       [r[0] for r in ref[sec]]:
                        errors.append(f"{code}: {area} labels differ in {sec}")
            else:
                if secs or sections.get(area) != \
                        [("!untranslated fallback=stock-game", None)]:
                    errors.append(f"{code}: {area} needs the fallback marker")
    for e in errors:
        print("ERROR", e)
    print("languages OK" if not errors else f"{len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
