#!/usr/bin/env python3
"""Assemble an Eval Blog page from components.

Usage:
    python3 scripts/build-eval-blog.py leaderboard-table compare-table -o out.html
    python3 scripts/build-eval-blog.py --list

Components live in skills/diagram-design/assets/eval-blog/. Each file is a
<style> block followed by an HTML fragment. {{icon:name}} inlines icons/<name>.png (see icons/icons.json) as a data URI. base.html holds the shell
(tokens, header, article, footer) with two slots: css and components.
Components are placed in the order given; a fragment marked <!-- place:after-article --> goes below the article instead.
"""
import argparse, base64, json, re, sys
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent / "skills/diagram-design/assets/eval-blog"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("components", nargs="*")
    ap.add_argument("-o", "--out")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    avail = sorted(p.stem for p in DIR.glob("*.html") if p.stem != "base")
    if a.list or not a.components:
        print("\n".join(avail)); return 0
    css, html, after = [], [], []
    for name in a.components:
        if name not in avail:
            sys.exit(f"unknown component {name!r}; available: {', '.join(avail)}")
        src = (DIR / f"{name}.html").read_text()
        m = re.match(r"\s*<style>\n(.*?)\n</style>\n(.*)", src, re.S)
        css.append(m.group(1))
        (after if "<!-- place:after-article -->" in m.group(2) else html).append(m.group(2).rstrip())
    base = (DIR / "base.html").read_text()
    out = base.replace("    /* @slot:css */", "\n\n".join(css)).replace("    <!-- @slot:components -->", "\n\n".join(html)).replace("    <!-- @slot:after-article -->", "\n\n".join(after))
    icons = json.loads((DIR / "icons/icons.json").read_text())
    def icon(m):
        e = icons.get(m.group(1))
        if not e or not e.get("file"):
            sys.exit(f"icon {m.group(1)!r} has no file; see icons/icons.json")
        data = base64.b64encode((DIR / "icons" / e["file"]).read_bytes()).decode()
        return "data:image/png;base64," + data
    out = re.sub(r"\{\{icon:([a-z0-9-]+)\}\}", icon, out)
    if a.out: Path(a.out).write_text(out); print("wrote", a.out)
    else: print(out)
    return 0

sys.exit(main())
