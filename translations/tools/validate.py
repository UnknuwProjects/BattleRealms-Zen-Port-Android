#!/usr/bin/env python3
"""Check translation XML: parse, key parity, placeholder parity."""
import os, re, sys
import xml.etree.ElementTree as ET

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PLACEHOLDER = re.compile(r"%(?:\d+\$)?[,0-9.]*[sdfx%]")

def placeholders(text):
    return sorted(m for m in PLACEHOLDER.findall(text or "") if m != "%%")

def load(path):
    tree = ET.parse(path)
    rows = []
    for el in tree.getroot().iter("string"):
        rows.append((el.get("name"), el.get("id"), el.get("flag"), el.text or ""))
    return rows

def check_group(label, ref_path, other_paths):
    errors = []
    ref = load(ref_path)
    ref_keys = [r[0] for r in ref]
    if len(set(ref_keys)) != len(ref_keys):
        errors.append(f"{label}: duplicate keys in {ref_path}")
    ref_ph = {r[0]: placeholders(r[3]) for r in ref}
    for path in other_paths:
        rows = load(path)
        keys = [r[0] for r in rows]
        if keys != ref_keys:
            errors.append(f"{label}: key order/parity differs in {path}")
            continue
        for name, _id, _flag, text in rows:
            if placeholders(text) != ref_ph[name]:
                errors.append(f"{label}: placeholder mismatch {path} {name}")
    return errors

def main():
    errors = []
    ui = os.path.join(ROOT, "ui")
    ref = os.path.join(ui, "values", "strings.xml")
    others = [os.path.join(ui, d, "strings.xml") for d in sorted(os.listdir(ui))
              if d.startswith("values-")]
    errors += check_group("ui", ref, others)
    # Game and subtitle text: Indonesian is the reference; every other
    # language must carry the same entries with the same ids.
    for area in ("game", "subtitle"):
        base = os.path.join(ROOT, area)
        if not os.path.isdir(base):
            continue
        ref_dir = os.path.join(base, "id")
        for lang in sorted(os.listdir(base)):
            if lang == "id":
                continue
            for dirpath, _dirs, files in os.walk(os.path.join(base, lang)):
                for fn in sorted(files):
                    if not fn.endswith(".xml"):
                        continue
                    rel = os.path.relpath(os.path.join(dirpath, fn),
                                          os.path.join(base, lang))
                    ref_path = os.path.join(ref_dir, rel)
                    if not os.path.exists(ref_path):
                        errors.append(f"{area}: no reference for {lang}/{rel}")
                        continue
                    ref_rows = load(ref_path)
                    rows = load(os.path.join(dirpath, fn))
                    if [(r[0], r[1], r[2]) for r in rows] != \
                       [(r[0], r[1], r[2]) for r in ref_rows]:
                        errors.append(f"{area}: entry ids differ {lang}/{rel}")
    for e in errors:
        print("ERROR", e)
    print("translations OK" if not errors else f"{len(errors)} error(s)")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
