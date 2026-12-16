#!/usr/bin/env python3
"""Generate the scouting project index table from scouting/registry.yaml.

This script is the **single source of truth** for the scouting index.
Do NOT hand-edit the generated table in README.md — always run this script.

Usage:
    python3 scouting/gen_index.py             # print to stdout
    python3 scouting/gen_index.py README.md   # inject between markers in README.md

The README must contain exactly these marker lines (one per END marker, unique):
    <!-- scout-index-begin -->
    <!-- scout-index-end -->
"""
import sys, re, os
try:
    import yaml
except ImportError:
    sys.stderr.write("ERROR: PyYAML not installed. Run: pip install pyyaml\n")
    sys.exit(1)

HERE = os.path.dirname(os.path.abspath(__file__))

def load():
    path = os.path.join(HERE, "registry.yaml")
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)

def build_md(reg):
    lines = []
    lines.append("> 版本：`%s` · 最后生成：%s · 表体由 `scouting/gen_index.py` 从 `registry.yaml` 生成，禁止手改" % (
        reg.get("version", "?"), reg.get("updated", "?")))
    lines.append("")
    lines.append("| 编号 | 立项 | 领域 | 状态 | 证据 | 路线 | 缺口 |")
    lines.append("|---|---|---|---|---|---|---|")
    for p in reg.get("projects", []):
        rid = str(p["id"]).zfill(2)
        slug = p.get("slug", "")
        link = p.get("report", "")
        name = p.get("name", "?")
        domain = p.get("domain", "")
        status = p.get("status", "")
        ev = p.get("evidence_level", "")
        route = p.get("route", "")
        gap = p.get("gap_type", "")
        cell = f"[{rid} · {name}]({link})" if link else f"{rid} · {name}"
        lines.append(f"| {rid} | {cell} | {domain} | {status} | {ev} | {route} | {gap} |")
    return "\n".join(lines) + "\n"

MARKER_BEGIN = "<!-- scout-index-begin -->"
MARKER_END   = "<!-- scout-index-end -->"

def inject(readme_path, md):
    text = open(readme_path, encoding="utf-8").read()
    if MARKER_BEGIN not in text or MARKER_END not in text:
        sys.stderr.write(f"ERROR: {readme_path} missing marker {MARKER_BEGIN!r} or {MARKER_END!r}\n")
        sys.exit(2)
    pattern = re.compile(re.escape(MARKER_BEGIN) + r".*?" + re.escape(MARKER_END), re.DOTALL)
    replacement = MARKER_BEGIN + "\n" + md.rstrip("\n") + "\n" + MARKER_END
    new = pattern.sub(replacement, text, count=1)
    if new == text:
        sys.stderr.write("WARN: README unchanged — check markers\n")
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(new)
    print(f"updated {readme_path}")

def main():
    reg = load()
    md = build_md(reg)
    if len(sys.argv) > 1:
        inject(sys.argv[1], md)
    else:
        sys.stdout.write(md)

if __name__ == "__main__":
    main()
