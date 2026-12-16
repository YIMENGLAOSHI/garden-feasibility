#!/usr/bin/env python3
"""Generate the scouting index from scouting/registry.yaml.

Single source of truth for scouting tables in README.md and other docs.
Do NOT hand-edit the generated tables — always run this script.

Usage:
    python3 scouting/gen_index.py                 # print all to stdout
    python3 scouting/gen_index.py README.md       # inject tables between markers in README

Markers (README must contain all pairs):
    <!-- scout-index-begin --> ... <!-- scout-index-end -->          (all clusters)
    <!-- scout-priority-begin --> ... <!-- scout-priority-end -->    (portfolio priority matrix)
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

def header(reg):
    return ("> 版本：`%s` · 最后生成：%s · 表体由 `scouting/gen_index.py` 从 `registry.yaml` 生成，禁止手改"
            % (reg.get("version", "?"), reg.get("updated", "?")))

def build_cluster_tables(reg):
    """Return markdown for all clusters (one table per cluster)."""
    projects = reg.get("projects", [])
    clusters = reg.get("clusters", {})
    lines = [header(reg), ""]
    for cid, cinfo in clusters.items():
        lines.append(f"### {cinfo['name']} · {len(cinfo.get('ids', []))} 条")
        lines.append("")
        lines.append(f"> {cinfo.get('description', '')}")
        lines.append("")
        lines.append("| 编号 | 立项 | 领域 | 状态 | 证据 | 路线 | 缺口 |")
        lines.append("|---|---|---|---|---|---|---|")
        # Project ids are int; cluster ids may come as strings from YAML keys
        by_id = {p["id"]: p for p in projects if p.get("cluster") == cid}
        for pid in sorted(by_id.keys(), key=lambda x: int(x)):
            p = by_id[pid]
            rid = str(p["id"]).zfill(2)
            name = p.get("name", "?")
            domain = p.get("domain", "")
            status = p.get("status", "")
            ev = p.get("evidence_level", "")
            route = p.get("route", "")
            gap = p.get("gap_type", "")
            link = p.get("report", "")
            cell = f"[{rid} · {name}](scouting/{link})" if link else f"{rid} · {name}"
            lines.append(f"| {rid} | {cell} | {domain} | {status} | {ev} | {route} | {gap} |")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"

def build_priority_table(reg):
    """Return markdown for portfolio priority matrix."""
    projects = reg.get("projects", [])
    projs_by_id = {p["id"]: p for p in projects}
    prios = reg.get("priority_matrix", [])
    # Sort by rank
    prios_sorted = sorted(prios, key=lambda x: x.get("rank", 99))
    lines = [header(reg), ""]
    lines.append("| Rank | 编号 | 赛道 | 影响 | 可行 | 空白 | Score |")
    lines.append("|---|---|---|---|---|---|---|")
    for row in prios_sorted:
        pid = row.get("id", "?")
        p = projs_by_id.get(pid, {})
        rid = str(pid).zfill(2)
        name = p.get("name", "?")
        link = p.get("report", "")
        cell = f"[{rid} · {name}]({link})" if link else f"{rid} · {name}"
        impact = row.get("impact", "?")
        feat = row.get("feasibility", "?")
        gap = row.get("ev_gap", "?")
        score = row.get("score", "?")
        rank = row.get("rank", "?")
        lines.append(f"| {rank} | {cell} | {impact} | {feat} | {gap} | {score} |")
    lines.append("")
    lines.append("> 优先级矩阵由 `scouting/priority-matrix.md` 提供详细说明与执行建议；本表仅展示排序。")
    return "\n".join(lines).rstrip() + "\n"

MARKERS = [
    ("<!-- scout-index-begin -->",    "<!-- scout-index-end -->",    build_cluster_tables),
    ("<!-- scout-priority-begin -->", "<!-- scout-priority-end -->", build_priority_table),
]

def inject(readme_path):
    text = open(readme_path, encoding="utf-8").read()
    for mb, me, builder in MARKERS:
        if mb not in text or me not in text:
            sys.stderr.write(f"WARN: {readme_path} missing marker {mb!r} or {me!r} — skipping\n")
            continue
        reg = load()
        md = builder(reg)
        pattern = re.compile(re.escape(mb) + r".*?" + re.escape(me), re.DOTALL)
        replacement = mb + "\n" + md.rstrip("\n") + "\n" + me
        new = pattern.sub(replacement, text, count=1)
        if new == text:
            sys.stderr.write(f"WARN: section for {mb} unchanged\n")
        text = new
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"updated {readme_path}")

def main():
    reg = load()
    if len(sys.argv) > 1:
        inject(sys.argv[1])
    else:
        sys.stdout.write("=== 立项清单（分簇）===\n")
        sys.stdout.write(build_cluster_tables(reg))
        sys.stdout.write("\n=== portfolio 优先级矩阵 ===\n")
        sys.stdout.write(build_priority_table(reg))

if __name__ == "__main__":
    main()
