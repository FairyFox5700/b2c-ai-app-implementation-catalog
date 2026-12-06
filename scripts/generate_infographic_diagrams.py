#!/usr/bin/env python3
"""Batch-regenerate all Mermaid-sourced architecture diagrams (category
deployment + per-app request flow) in the new light infographic style,
driven directly from the existing .mmd source files so content stays
faithful to the original diagrams.
"""
import glob
import os
import re

from infographic_render import render_pipeline, write_svg_wrapper

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MERMAID_DIR = os.path.join(ROOT, "docs", "diagrams", "mermaid")

NODE_RE = re.compile(r'([A-Za-z0-9_]+)\["(.+?)"\]')
EDGE_RE = re.compile(r'([A-Za-z0-9_]+)\s*-->\s*([A-Za-z0-9_]+)')
GOVERNS_RE = re.compile(r'(CONTROL\w*)\s*-\.\s*(.+?)\s*\.->\s*([A-Za-z0-9_]+)')
CLASS_LINE_RE = re.compile(r'^\s*class\s+', re.MULTILINE)


def humanize(slug):
    slug = re.sub(r"^\d+-", "", slug)
    words = slug.replace("-", " ").split()
    small = {"and", "or", "of", "the", "a", "an", "for", "to", "in"}
    out = []
    for i, w in enumerate(words):
        out.append(w if (w in small and i != 0) else w.capitalize())
    return " ".join(out)


def parse_mmd(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()

    # drop class-assignment lines first; they can contain commas/keys that
    # aren't relevant and never contain edges or node declarations.
    lines = [ln for ln in text.splitlines() if not CLASS_LINE_RE.match(ln)]
    text = "\n".join(lines)

    nodes = {}
    for m in NODE_RE.finditer(text):
        nodes.setdefault(m.group(1), m.group(2))

    governs = None
    m = GOVERNS_RE.search(text)
    if m:
        governs = (m.group(1), m.group(2), m.group(3))
        text = text[: m.start()] + text[m.end():]

    # strip node label annotations so edge matching doesn't get confused by
    # arrows that might (in theory) appear inside a label string.
    cleaned = NODE_RE.sub(lambda mm: mm.group(1), text)
    edges = [(m.group(1), m.group(2)) for m in EDGE_RE.finditer(cleaned)]

    return nodes, edges, governs


def topo_ranks(nodes, edges):
    """Longest-path rank per node key (ignoring CONTROL nodes)."""
    keys = [k for k in nodes if not k.startswith("CONTROL")]
    adj = {k: [] for k in keys}
    indeg = {k: 0 for k in keys}
    for s, d in edges:
        if s in adj and d in adj:
            adj[s].append(d)
            indeg[d] += 1
    rank = {k: 0 for k in keys}
    # simple longest-path via repeated relaxation (graphs are small/DAGs)
    changed = True
    while changed:
        changed = False
        for s, d in edges:
            if s in rank and d in rank and rank[d] < rank[s] + 1:
                rank[d] = rank[s] + 1
                changed = True
    return rank


def render_app_flow(mmd_path, svg_out_path, category_label):
    nodes, edges, governs = parse_mmd(mmd_path)
    rank = topo_ranks(nodes, edges)
    max_rank = max(rank.values()) if rank else 0
    by_rank = {}
    for k, r in rank.items():
        by_rank.setdefault(r, []).append(nodes[k])

    input_items = by_rank.get(0, ["Request"])
    output_items = by_rank.get(max_rank, ["Response"])
    processing_items = []
    for r in range(1, max_rank):
        if r in by_rank:
            processing_items.append(" / ".join(by_rank[r]))
    if not processing_items:
        processing_items = ["Orchestration"]

    footer_note = None
    if governs:
        _, label, _ = governs
        control_key = governs[0]
        control_label = nodes.get(control_key, "Control plane")
        control_label = control_label.replace("<br/>", " \u2022 ")
        footer_note = f"{control_label}"

    app_slug = os.path.splitext(os.path.basename(mmd_path))[0]
    title = humanize(app_slug)

    png_out_path = svg_out_path[:-4] + ".png"
    render_pipeline(
        png_out_path,
        title,
        f"{category_label} \u2014 request flow",
        columns=[
            {"label": "Input", "color": "blue", "items": input_items},
            {"label": "Processing", "color": "purple", "items": processing_items},
            {"label": "Output", "color": "green", "items": output_items},
        ],
        footer_note=footer_note,
        width=1200,
    )
    write_svg_wrapper(png_out_path, svg_out_path)
    os.remove(png_out_path)


def render_category_deployment(mmd_path, svg_out_path, category_label):
    nodes, edges, governs = parse_mmd(mmd_path)

    def lbl(key, default=""):
        return nodes.get(key, default)

    top_box = None
    if governs:
        control_key = governs[0]
        control_label = nodes.get(control_key, "")
        parts = [p.strip() for p in control_label.split("<br/>") if p.strip()]
        head = parts[0] if parts else "Control plane"
        items = parts[1:] if len(parts) > 1 else ["Identity \u2022 secrets \u2022 policy \u2022 telemetry"]
        # split bullet-separated sub-items across the bar
        flat_items = []
        for p in items:
            flat_items.extend([seg.strip() for seg in p.split("\u2022") if seg.strip()])
        top_box = {"label": head, "color": "rose", "items": flat_items or [control_label]}

    columns = [
        {
            "label": "Edge & API",
            "color": "blue",
            "items": [v for k, v in nodes.items() if k in ("USER", "EDGE", "API")],
        },
        {
            "label": "App & Orchestration",
            "color": "purple",
            "items": [v for k, v in nodes.items() if k in ("APP", "ORCH", "MODEL")],
        },
        {
            "label": "Tools & Domain",
            "color": "amber",
            "items": [v for k, v in nodes.items() if k in ("TOOLS", "DOMAIN")],
        },
        {
            "label": "Data & Async",
            "color": "green",
            "items": [v for k, v in nodes.items() if k in ("STATE", "SEARCH", "BUS")],
        },
    ]
    # drop empty columns gracefully
    columns = [c for c in columns if c["items"]] or columns

    png_out_path = svg_out_path[:-4] + ".png"
    render_pipeline(
        png_out_path,
        f"{category_label} \u2014 Reference Deployment Architecture",
        "Deterministic business logic owns the system of record; the model proposes, the app decides",
        top_box=top_box,
        columns=columns,
        footer_note="Solid = primary request/data path \u2022 Dashed = identity, secrets, policy, telemetry",
        width=1400,
    )
    write_svg_wrapper(png_out_path, svg_out_path)
    os.remove(png_out_path)


def main():
    cat_dirs = sorted(
        d for d in glob.glob(os.path.join(MERMAID_DIR, "*")) if os.path.isdir(d)
    )
    total = 0
    arch_dir = os.path.join(ROOT, "docs", "architectures")
    for cat_dir in cat_dirs:
        cat_slug = os.path.basename(cat_dir)
        md_path_arch = os.path.join(arch_dir, cat_slug + ".md")
        if os.path.isfile(md_path_arch):
            from generate_azure_infographics import category_title
            category_label = category_title(md_path_arch, cat_slug)
        else:
            category_label = humanize(cat_slug)
        source_dir = os.path.join(cat_dir, "source")
        if not os.path.isdir(source_dir):
            continue
        for mmd_path in sorted(glob.glob(os.path.join(source_dir, "*.mmd"))):
            base = os.path.splitext(os.path.basename(mmd_path))[0]
            svg_out = os.path.join(cat_dir, base + ".svg")
            try:
                if base == "000-category-deployment":
                    render_category_deployment(mmd_path, svg_out, category_label)
                else:
                    render_app_flow(mmd_path, svg_out, category_label)
                total += 1
                print(f"rendered {svg_out}")
            except Exception as e:
                print(f"FAILED {mmd_path}: {e}")
    print(f"Total rendered: {total}")


if __name__ == "__main__":
    main()
