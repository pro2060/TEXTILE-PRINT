#!/usr/bin/env python3
"""Builds images/index.json from the files in images/auto/<section>/.
Naming: <section>-<number>.jpg  (e.g. pillows-001.jpg)
Optional text file with the same base name (pillows-001.txt):
first line = title, remaining lines = description."""
import json, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
AUTO = os.path.join(ROOT, "images", "auto")
SECTIONS = ["pillows", "duvet", "curtains", "tablecloths", "runners", "rugs", "clocks", "tapestry"]
EXT = (".jpg", ".jpeg", ".png", ".webp")

out = {}
for sec in SECTIONS:
    folder = os.path.join(AUTO, sec)
    items = []
    if os.path.isdir(folder):
        for name in os.listdir(folder):
            base, ext = os.path.splitext(name)
            if ext.lower() not in EXT:
                continue
            m = re.search(r"(\d+)$", base)
            num = int(m.group(1)) if m else 0
            title, desc = "", ""
            txt = os.path.join(folder, base + ".txt")
            if os.path.isfile(txt):
                with open(txt, encoding="utf-8-sig") as f:
                    lines = f.read().strip().splitlines()
                if lines:
                    title = lines[0].strip()
                    desc = " ".join(l.strip() for l in lines[1:]).strip()
            items.append({"file": name, "num": num, "title": title, "desc": desc})
    items.sort(key=lambda i: (-i["num"], i["file"]))
    out[sec] = items

path = os.path.join(ROOT, "images", "index.json")
new = json.dumps(out, ensure_ascii=False, indent=1)
old = open(path, encoding="utf-8").read() if os.path.isfile(path) else ""
if new != old:
    with open(path, "w", encoding="utf-8") as f:
        f.write(new)
    print("index.json updated:", {k: len(v) for k, v in out.items()})
else:
    print("no changes")
