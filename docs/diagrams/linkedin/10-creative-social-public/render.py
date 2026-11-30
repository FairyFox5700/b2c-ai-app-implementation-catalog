# -*- coding: utf-8 -*-
"""Render LinkedIn-ready request-flow cards for each app in apps.json.
Style matches the catalog's documented color key for application request-flow diagrams:
teal=channel/edge, green=agent/orchestration, amber=controlled tools, violet=data,
blue=application backend, gray=external dependency, red=control plane/safety.
"""
import json
import os
import sys
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle
from matplotlib.patches import FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__))

STYLE = {
    "channel":  {"border": "#0e7490", "fill": "#ecfeff", "text": "#0e7490", "label": "channel", "legend": "Channel / edge"},
    "agent":    {"border": "#15803d", "fill": "#ecfdf5", "text": "#15803d", "label": "agent", "legend": "Agent / orchestration"},
    "tool":     {"border": "#b45309", "fill": "#fffbeb", "text": "#b45309", "label": "tool", "legend": "Controlled tool"},
    "data":     {"border": "#7c3aed", "fill": "#f5f3ff", "text": "#7c3aed", "label": "data", "legend": "Data"},
    "backend":  {"border": "#1d4ed8", "fill": "#eff6ff", "text": "#1d4ed8", "label": "backend", "legend": "App backend"},
    "external": {"border": "#4b5563", "fill": "#f3f4f6", "text": "#4b5563", "label": "external", "legend": "External dependency"},
    "control":  {"border": "#be123c", "fill": "#fff1f2", "text": "#be123c", "label": "control", "legend": "Control plane / safety"},
}

CANVAS_W, CANVAS_H = 1200, 675


def wrap(text, width):
    return "\n".join(textwrap.wrap(text, width=width, break_long_words=False))


def render_app(app, out_dir):
    stages = app["stages"]
    n = len(stages)

    fig_w, fig_h = CANVAS_W / 100, CANVAS_H / 100
    fig, ax = plt.subplots(figsize=(fig_w, fig_h), dpi=100)
    ax.set_xlim(0, CANVAS_W)
    ax.set_ylim(0, CANVAS_H)
    ax.axis("off")
    ax.invert_yaxis()

    # Outer card frame
    frame = FancyBboxPatch((8, 8), CANVAS_W - 16, CANVAS_H - 16,
                            boxstyle="round,pad=0,rounding_size=14",
                            linewidth=1.2, edgecolor="#d1d5db", facecolor="white", zorder=0)
    ax.add_patch(frame)

    # Header
    ax.text(40, 48, f"#{app['num']}  {app['title']}", fontsize=22, fontweight="bold",
            color="#111827", va="top", ha="left", family="DejaVu Sans")
    ax.text(40, 82, wrap(app["purpose"], 110), fontsize=12.5, color="#4b5563",
            va="top", ha="left", family="DejaVu Sans")

    # Layout row of stage boxes
    row_y = 330
    box_h = 150
    margin_x = 50
    gap = 26
    avail_w = CANVAS_W - 2 * margin_x
    box_w = (avail_w - gap * (n - 1)) / n

    centers = []
    for i, (label, kind) in enumerate(stages):
        x0 = margin_x + i * (box_w + gap)
        y0 = row_y - box_h / 2
        s = STYLE[kind]
        box = FancyBboxPatch((x0, y0), box_w, box_h,
                              boxstyle="round,pad=0,rounding_size=10",
                              linewidth=2.2, edgecolor=s["border"], facecolor=s["fill"], zorder=2)
        ax.add_patch(box)

        cx = x0 + box_w / 2
        centers.append((cx, row_y, x0, x0 + box_w))

        title_fs = 11.5
        wrap_chars = max(8, int((box_w - 24) / (title_fs * 0.86)))
        wrapped_label = wrap(label, wrap_chars)
        n_lines = wrapped_label.count("\n") + 1
        if n_lines >= 4:
            title_fs = 9.5
        elif n_lines == 3:
            title_fs = 10.5

        ax.text(cx, row_y - 18, wrapped_label, fontsize=title_fs, fontweight="bold",
                color="#111827", va="center", ha="center", zorder=3, linespacing=1.3)
        ax.text(cx, row_y + box_h / 2 - 20, s["label"], fontsize=8.5, color=s["text"],
                va="center", ha="center", zorder=3, style="italic")

        # step badge
        badge = Circle((x0 + 2, y0 - 2), 13, facecolor="#111827", edgecolor="none", zorder=4)
        ax.add_patch(badge)
        ax.text(x0 + 2, y0 - 2, str(i + 1), fontsize=10, color="white", fontweight="bold",
                va="center", ha="center", zorder=5)

    # Arrows between stages
    for i in range(n - 1):
        _, y1, _, x1_end = centers[i]
        _, y2, x2_start, _ = centers[i + 1]
        arrow = FancyArrowPatch((x1_end + 2, y1), (x2_start - 2, y2),
                                 arrowstyle="-|>", mutation_scale=16,
                                 linewidth=2, color="#6b7280", zorder=1)
        ax.add_patch(arrow)

    # Footer legend (only kinds present)
    present = []
    seen = set()
    for _, kind in stages:
        if kind not in seen:
            seen.add(kind)
            present.append(kind)

    ly = CANVAS_H - 86
    ax.text(40, ly, "Request flow — numbered left to right", fontsize=9.5, color="#9ca3af",
            va="center", ha="left", style="italic")

    ly2 = CANVAS_H - 50
    lx2 = 40
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    for kind in present:
        s = STYLE[kind]
        sw = Circle((lx2 + 7, ly2), 7, facecolor=s["fill"], edgecolor=s["border"], linewidth=1.5, zorder=3)
        ax.add_patch(sw)
        txt = ax.text(lx2 + 22, ly2, s["legend"], fontsize=9.5, color="#374151", va="center", ha="left")
        bbox = txt.get_window_extent(renderer=renderer)
        bbox_data = bbox.transformed(ax.transData.inverted())
        text_width = abs(bbox_data.x1 - bbox_data.x0)
        lx2 = lx2 + 22 + text_width + 34

    ax.text(CANVAS_W - 40, CANVAS_H - 26, "B2C AI App Implementation Catalog", fontsize=8, color="#9ca3af",
            va="center", ha="right", style="italic")

    fname = f"{app['num']:03d}-{app['title'].lower().replace(' ', '-').replace('/', '-')}"
    out_path = os.path.join(out_dir, f"{fname}.png")
    fig.savefig(out_path, bbox_inches=None, facecolor="white")
    plt.close(fig)
    return out_path


def main():
    with open(os.path.join(HERE, "apps.json"), "r", encoding="utf-8") as f:
        apps = json.load(f)
    out_dir = os.path.join(HERE, "out")
    os.makedirs(out_dir, exist_ok=True)
    for app in apps:
        p = render_app(app, out_dir)
        print(p)


if __name__ == "__main__":
    main()
