#!/usr/bin/env python3
"""Shared renderer for the light 'box + bullet' infographic diagram style,
matching the 'How AI Coding Assistants Work' reference visual language:
light background, bold title, rounded-rectangle sections with colored
headers, bullet-point content, simple arrows, and an optional dashed
feedback loop at the bottom.

Pure PIL (no browser / no cairosvg needed) so it batch-renders quickly.
Produces a PNG; an SVG wrapper (embedding the PNG as base64) is written
alongside when svg_path is given, so existing .svg references keep working.
"""
import base64
import os
import textwrap
from PIL import Image, ImageDraw, ImageFont

FONT_DIR = r"C:\Windows\Fonts"


def _font(path, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, path), size)


F_TITLE = lambda s=34: _font("segoeuib.ttf", s)
F_SUBTITLE = lambda s=18: _font("segoeuii.ttf", s)
F_HEAD = lambda s=22: _font("segoeuib.ttf", s)
F_BODY = lambda s=18: _font("segoeui.ttf", s)
F_SMALL = lambda s=15: _font("segoeui.ttf", s)

BG = (250, 250, 251)
INK = (31, 31, 40)
MUTED = (100, 100, 115)
ARROW = (120, 120, 160)

PALETTE = {
    "purple": {"fill": (229, 226, 252), "stroke": (124, 109, 224), "head": (69, 48, 168)},
    "blue": {"fill": (219, 234, 254), "stroke": (96, 150, 237), "head": (29, 78, 150)},
    "green": {"fill": (214, 242, 224), "stroke": (74, 190, 128), "head": (20, 110, 66)},
    "amber": {"fill": (253, 236, 200), "stroke": (224, 170, 60), "head": (140, 92, 10)},
    "gray": {"fill": (236, 236, 240), "stroke": (150, 150, 165), "head": (60, 60, 75)},
    "rose": {"fill": (250, 223, 229), "stroke": (224, 110, 135), "head": (140, 30, 55)},
}


def _wrap(draw, text, font, max_width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]


def rounded_rect(draw, box, radius, fill, outline, width=2):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def draw_arrow(draw, p1, p2, color=ARROW, width=3, dashed=False):
    x1, y1 = p1
    x2, y2 = p2
    if dashed:
        import math
        dist = math.hypot(x2 - x1, y2 - y1)
        steps = max(1, int(dist // 12))
        for i in range(steps):
            t0, t1 = i / steps, (i + 0.55) / steps
            if i % 2 == 0:
                continue
            xa, ya = x1 + (x2 - x1) * t0, y1 + (y2 - y1) * t0
            xb, yb = x1 + (x2 - x1) * t1, y1 + (y2 - y1) * t1
            draw.line([xa, ya, xb, yb], fill=color, width=width)
    else:
        draw.line([x1, y1, x2, y2], fill=color, width=width)
    # arrowhead
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    for a in (ang + 2.6, ang - 2.6):
        xh = x2 + 12 * math.cos(a)
        yh = y2 + 12 * math.sin(a)
        draw.line([x2, y2, xh, yh], fill=color, width=width)


def render_pipeline(
    out_png,
    title,
    subtitle,
    top_box=None,          # {"label": str, "items": [str,...], "color": key}
    columns=None,          # [{"label":str,"items":[str,...],"color":key,"icon":"person"|None}, ...]
    footer_note=None,      # dashed feedback loop label, drawn under columns
    width=1200,
):
    assert columns and 1 <= len(columns) <= 4
    pad = 40
    col_gap = 28
    header_h = 120
    top_h = 150 if top_box else 0
    col_w = (width - 2 * pad - col_gap * (len(columns) - 1)) // len(columns)

    # pre-measure column heights
    tmp_img = Image.new("RGB", (10, 10))
    tmp = ImageDraw.Draw(tmp_img)
    col_heights = []
    for c in columns:
        h = 64  # header
        for item in c["items"]:
            lines = _wrap(tmp, item, F_BODY(), col_w - 56)
            h += 30 + 22 * (len(lines) - 1) + 10
        col_heights.append(h + 24)
    col_h = max(col_heights + [160])

    footer_h = 70 if footer_note else 0
    height = header_h + top_h + col_h + footer_h + pad

    img = Image.new("RGB", (width, height), BG)
    draw = ImageDraw.Draw(img)

    # Title (auto-shrink to fit width)
    max_title_w = width - 2 * pad
    title_size = 34
    title_font = F_TITLE(title_size)
    while draw.textlength(title, font=title_font) > max_title_w and title_size > 18:
        title_size -= 2
        title_font = F_TITLE(title_size)
    draw.text((width // 2, 34), title, font=title_font, fill=INK, anchor="mm")
    if subtitle:
        sub_size = 18
        sub_font = F_SUBTITLE(sub_size)
        while draw.textlength(subtitle, font=sub_font) > max_title_w and sub_size > 13:
            sub_size -= 1
            sub_font = F_SUBTITLE(sub_size)
        draw.text((width // 2, 68), subtitle, font=sub_font, fill=MUTED, anchor="mm")

    y = header_h

    # Top cross-cutting box
    if top_box:
        pal = PALETTE[top_box.get("color", "rose")]
        box = (pad, y, width - pad, y + top_h - 20)
        rounded_rect(draw, box, 16, pal["fill"], pal["stroke"])
        draw.text((pad + 20, y + 14), top_box["label"], font=F_HEAD(20), fill=pal["head"])
        items = top_box["items"]
        n = len(items)
        seg_w = (width - 2 * pad - 32) // max(n, 1)
        for i, it in enumerate(items):
            cx = pad + 16 + seg_w * i + seg_w // 2
            draw.text((cx, y + 60), it, font=F_BODY(17), fill=INK, anchor="mm")
        draw_arrow(draw, (width // 2, y + top_h - 20), (width // 2, y + top_h + 6))
        y += top_h + 16

    # Columns
    col_top = y
    for i, c in enumerate(columns):
        x0 = pad + i * (col_w + col_gap)
        x1 = x0 + col_w
        pal = PALETTE[c.get("color", "gray")]
        box = (x0, col_top, x1, col_top + col_h)
        rounded_rect(draw, box, 16, pal["fill"], pal["stroke"])
        ty = col_top + 16
        draw.text((x0 + col_w // 2, ty + 12), c["label"], font=F_HEAD(21), fill=pal["head"], anchor="mm")
        ty += 50
        for item in c["items"]:
            lines = _wrap(draw, item, F_BODY(), col_w - 56)
            draw.ellipse((x0 + 22, ty + 6, x0 + 30, ty + 14), fill=pal["head"])
            for li, line in enumerate(lines):
                draw.text((x0 + 40, ty + li * 22), line, font=F_BODY(17), fill=INK)
            ty += 22 * len(lines) + 12
        # connector arrow to next column
        if i < len(columns) - 1:
            yc = col_top + col_h // 2
            draw_arrow(draw, (x1 + 2, yc), (x1 + col_gap - 2, yc))

    y2 = col_top + col_h

    # Footer dashed feedback loop
    if footer_note:
        fy = y2 + 36
        left_x = pad + col_w // 2
        right_x = pad + (len(columns) - 1) * (col_w + col_gap) + col_w // 2
        draw.rounded_rectangle((left_x - 10, fy - 16, right_x + 10, fy + 14), radius=14,
                                outline=MUTED, width=2, fill=(238, 238, 242))
        draw.text(((left_x + right_x) // 2, fy - 1), footer_note, font=F_SMALL(16), fill=MUTED, anchor="mm")
        draw_arrow(draw, (left_x, y2 + 6), (left_x, fy - 16), color=MUTED, width=2, dashed=True)
        draw_arrow(draw, (right_x, fy - 16), (right_x, y2 + 6), color=MUTED, width=2, dashed=True)

    img.save(out_png)

    return out_png


def write_svg_wrapper(png_path, svg_path):
    with open(png_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    with Image.open(png_path) as im:
        w, h = im.size
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}">\n'
        f'  <image width="{w}" height="{h}" '
        f'href="data:image/png;base64,{b64}"/>\n'
        f"</svg>\n"
    )
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg)
    return svg_path
