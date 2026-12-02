#!/usr/bin/env python3
"""Build images/index.json and normalize uploaded images from supported folders.

Preferred upload folder: images/auto/<section>/
Also accepts <section>/, images/<section>/, and auto/<section>/.
File name: <section>-<number>.<jpg|jpeg|png|webp>
"""
import json
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUTO = os.path.join(ROOT, "images", "auto")
SECTIONS = ["pillows", "duvet", "curtains", "tablecloths", "runners", "rugs", "clocks", "tapestry"]
EXT = (".jpg", ".jpeg", ".png", ".webp")

out = {}
for sec in SECTIONS:
    canonical = os.path.join(AUTO, sec)
    os.makedirs(canonical, exist_ok=True)

    # Prefer canonical files. Import the common legacy/root upload locations
    # into the canonical folder so the website's image URLs remain consistent.
    source_dirs = [
        canonical,
        os.path.join(ROOT, sec),
        os.path.join(ROOT, "images", sec),
        os.path.join(ROOT, "auto", sec),
    ]
    pattern = re.compile(r"^" + re.escape(sec) + r"-(\d+)$", re.IGNORECASE)
    for source_dir in source_dirs[1:]:
        if not os.path.isdir(source_dir):
            continue
        for name in sorted(os.listdir(source_dir)):
            base, ext = os.path.splitext(name)
            if ext.lower() not in EXT or not pattern.fullmatch(base):
                continue
            src = os.path.join(source_dir, name)
            dst = os.path.join(canonical, name)
            if not os.path.isfile(dst):
                shutil.copy2(src, dst)
            src_txt = os.path.join(source_dir, base + ".txt")
            dst_txt = os.path.join(canonical, base + ".txt")
            if os.path.isfile(src_txt) and not os.path.isfile(dst_txt):
                shutil.copy2(src_txt, dst_txt)

    items = []
    for name in sorted(os.listdir(canonical)):
        base, ext = os.path.splitext(name)
        match = pattern.fullmatch(base)
        if ext.lower() not in EXT or not match:
            continue
        num = int(match.group(1))
        title, desc = "", ""
        txt = os.path.join(canonical, base + ".txt")
        if os.path.isfile(txt):
            with open(txt, encoding="utf-8-sig") as f:
                lines = f.read().strip().splitlines()
            if lines:
                title = lines[0].strip()
                desc = " ".join(line.strip() for line in lines[1:]).strip()
        items.append({"file": name, "num": num, "title": title, "desc": desc})
    items.sort(key=lambda item: (-item["num"], item["file"].lower()))
    out[sec] = items

path = os.path.join(ROOT, "images", "index.json")
new = json.dumps(out, ensure_ascii=False, indent=1) + "\n"
old = open(path, encoding="utf-8").read() if os.path.isfile(path) else ""
if new != old:
    with open(path, "w", encoding="utf-8") as f:
        f.write(new)
    print("index.json updated:", {key: len(value) for key, value in out.items()})
else:
    print("no changes")
