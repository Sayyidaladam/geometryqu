#!/usr/bin/env python3
"""Consistency check for the geometryqu lab (index.html).

Fails (exit 1) when:
- a data-i18n / data-i18n-aria / data-i18n-ph key used in the HTML is
  missing from the UI18N dictionary, or any UI18N entry lacks en/ar;
- any STR entry lacks _id/en/ar;
- the set of model ids in MODELS differs from MODEL_I18N, or a model's
  translated segment array (g) does not cover all its segments with
  non-empty theme/note in both languages;
- the "[belum diterjemahkan]" fallback marker appears anywhere except
  the two mechanism lines (the U() fallback and the markEl marker).

Run: python3 scripts/check_i18n.py [path/to/index.html]
"""
import json
import re
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "index.html"
h = open(path, encoding="utf-8").read()
errors = []

# --- UI18N ---
ui_block = re.search(r"var UI18N = \{(.*?)\n      \};", h, re.S)
if not ui_block:
    errors.append("UI18N block not found")
    ui_entries = {}
else:
    body = ui_block.group(1)
    ui_entries = set(re.findall(r"(\w+): \{ en: '(?:[^'\\]|\\.)*', ar: '(?:[^'\\]|\\.)*' \}", body))
    total = len(re.findall(r"\w+: \{ en:", body))
    if len(ui_entries) != total:
        errors.append(f"UI18N: {total} entries started but only {len(ui_entries)} complete (en+ar)")

html_keys = set(re.findall(r'data-i18n(?:-aria|-ph)?="([A-Za-z0-9_]+)"', h))
missing = sorted(k for k in html_keys if k not in ui_entries)
if missing:
    errors.append(f"HTML keys missing from UI18N: {missing}")

# --- STR ---
str_block = re.search(r"var STR = \{(.*?)\n      \};", h, re.S)
if not str_block:
    errors.append("STR block not found")
else:
    body = str_block.group(1)
    complete = re.findall(r"(\w+): \{ _id: '(?:[^'\\]|\\.)*', en: '(?:[^'\\]|\\.)*', ar: '(?:[^'\\]|\\.)*' \}", body)
    total = len(re.findall(r"\w+: \{ _id:", body))
    if len(complete) != total:
        errors.append(f"STR: {total} entries started but only {len(complete)} complete (_id+en+ar)")

# --- MODELS vs MODEL_I18N ---
models_region = re.search(r"var MODELS = \[(.*?)\n      \];", h, re.S)
mi_match = re.search(r"var MODEL_I18N = (\{.*?\});\n", h, re.S)
if not models_region or not mi_match:
    errors.append("MODELS or MODEL_I18N block not found")
else:
    blocks = re.split(r"\n        \{\n          id:'", models_region.group(1))
    model_ids = []
    seg_counts = {}
    for b in blocks[1:]:
        mid = b.split("'", 1)[0]
        model_ids.append(mid)
        seg_counts[mid] = b.count("pair:'")
    try:
        mi = json.loads(mi_match.group(1))
    except json.JSONDecodeError as e:
        errors.append(f"MODEL_I18N is not valid JSON: {e}")
        mi = {}
    if set(mi) != set(model_ids):
        errors.append(f"model id mismatch: only in MODELS {sorted(set(model_ids)-set(mi))}, "
                      f"only in MODEL_I18N {sorted(set(mi)-set(model_ids))}")
    for mid in model_ids:
        d = mi.get(mid)
        if not d:
            continue
        if not (d.get("t", {}).get("en") and d.get("t", {}).get("ar")):
            errors.append(f"{mid}: title translation incomplete")
        if not (d.get("s", {}).get("en") and d.get("s", {}).get("ar")):
            errors.append(f"{mid}: source translation incomplete")
        g = d.get("g", [])
        if len(g) != seg_counts[mid]:
            errors.append(f"{mid}: g has {len(g)} segments, MODELS has {seg_counts[mid]}")
        for i, row in enumerate(g):
            if len(row) != 4 or not all(row):
                errors.append(f"{mid} segment {i}: incomplete g row")
                break

# --- fallback marker confinement ---
marker_lines = [ln for ln in h.split("\n") if "belum diterjemahkan" in ln]
if len(marker_lines) > 2:
    errors.append(f"'[belum diterjemahkan]' appears on {len(marker_lines)} lines (expected at most 2 mechanism lines)")

if errors:
    print("i18n check FAILED:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print(f"i18n check: OK (UI18N {len(ui_entries)} keys, {len(html_keys)} HTML keys covered, "
      f"{len(seg_counts) if 'seg_counts' in dir() else 0} models fully translated)")
