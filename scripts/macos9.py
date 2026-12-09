"""Tiny Mac OS 9 (Platinum) widget kit that outputs SVG strings.

Everything is drawn with 1px rects on integer coordinates (shape-rendering: crispEdges)
so bevels stay sharp once GitHub scales the image.
"""
from xml.sax.saxutils import escape

from theme import MONO, PIX, SANS, font_face

BASE_CSS = """
.pix{font-family:%(pix)s;font-weight:600}
.sans{font-family:%(sans)s}
.mono{font-family:%(mono)s}
text{shape-rendering:auto}
@keyframes rise{from{opacity:0;transform:translateY(5px)}to{opacity:1;transform:none}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes blink{50%%{opacity:0}}
.r{animation:rise .35s ease-out backwards}
.f{animation:fade .3s ease-out backwards}
.blink{animation:blink 1.1s step-end infinite}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
""" % {"pix": PIX, "sans": SANS, "mono": MONO}


def svg_open(w: int, h: int, css: str = "", label: str = "") -> str:
    aria = f' role="img" aria-label="{escape(label)}"' if label else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'shape-rendering="crispEdges"{aria}>\n<style>{font_face()}{BASE_CSS}{css}</style>\n')


def rect(x, y, w, h, fill, extra="") -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"{extra}/>'


def text(x, y, s, cls="sans", size=13, fill="#000", anchor="start", weight=None, extra="") -> str:
    wt = f' font-weight="{weight}"' if weight else ""
    return (f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}"{wt}{extra}>{escape(s)}</text>')


def bevel(x, y, w, h, t, inset=False) -> str:
    """1px highlight / shadow pair around a box (raised by default)."""
    a, b = (t["sh"], t["hi"]) if inset else (t["hi"], t["sh"])
    return (rect(x, y, w, 1, a) + rect(x, y, 1, h, a)
            + rect(x, y + h - 1, w, 1, b) + rect(x + w - 1, y, 1, h, b))


def box_button(x, y, t, kind="close") -> str:
    """Close / zoom / collapse boxes of the title bar (13x13 with the frame gap)."""
    out = [rect(x - 1, y - 1, 15, 15, t["frame"]), rect(x, y, 13, 13, t["line"]),
           rect(x + 1, y + 1, 11, 11, t["frame"]), bevel(x + 1, y + 1, 11, 11, t)]
    if kind == "zoom":
        out.append(rect(x + 3, y + 3, 5, 5, t["sh"]) + rect(x + 4, y + 4, 3, 3, t["frame"]))
    elif kind == "collapse":
        out.append(rect(x + 3, y + 5, 7, 1, t["sh"]) + rect(x + 3, y + 7, 7, 1, t["sh"]))
    return "".join(out)


def text_width(s: str, size: float, k: float = 0.6) -> float:
    return len(s) * size * k


def window(x, y, w, h, title, t, info=None, info_dot=None):
    """A Platinum window. Returns (svg, (cx, cy, cw, ch)) where the tuple is the white content area.

    `info` adds a Finder-style status strip under the title bar; with `info_dot` (a colour)
    the strip is left-aligned and starts with a status dot.
    """
    o = [rect(x, y, w, h, t["line"]), rect(x + 1, y + 1, w - 2, h - 2, t["frame"]), bevel(x + 1, y + 1, w - 2, h - 2, t)]
    # pinstriped title bar
    for yy in range(y + 6, y + 18, 2):
        o.append(rect(x + 6, yy, w - 12, 1, t["stripe"]))
        o.append(rect(x + 6, yy + 1, w - 12, 1, t["hi"]))
    o.append(box_button(x + 10, y + 5, t, "close"))
    o.append(box_button(x + w - 40, y + 5, t, "zoom"))
    o.append(box_button(x + w - 23, y + 5, t, "collapse"))
    tw = text_width(title, 12, 0.7) + 22
    o.append(rect(round(x + w / 2 - tw / 2), y + 4, round(tw), 16, t["frame"]))
    o.append(text(x + w // 2, y + 16, title, "sans", 12, t["text"], "middle", weight="bold"))
    top = y + 23
    if info and info_dot:
        o.append(f'<circle cx="{x + 18}" cy="{y + 32}" r="4.5" fill="{info_dot}" shape-rendering="auto"/>')
        o.append(text(x + 29, y + 36, info, "sans", 11.5, t["text"]))
    elif info:
        o.append(text(x + w // 2, y + 36, info, "sans", 11, t["muted"], "middle"))
    if info:
        o.append(rect(x + 6, y + 42, w - 12, 1, t["sh"]) + rect(x + 6, y + 43, w - 12, 1, t["hi"]))
        top = y + 47
    cx, cw, ch = x + 6, w - 12, y + h - 6 - top
    o.append(rect(cx, top, cw, ch, t["line"]))
    o.append(rect(cx + 1, top + 1, cw - 2, ch - 2, t["content"]))
    return "".join(o), (cx + 1, top + 1, cw - 2, ch - 2)


def push_button(x, y, w, h, label, t, default=False, size=13) -> str:
    """Platinum push button; the default one gets the thick ring."""
    o = []
    if default:
        o.append(f'<rect x="{x - 4}" y="{y - 4}" width="{w + 8}" height="{h + 8}" rx="7" fill="none" '
                 f'stroke="{t["ring"]}" stroke-width="3" shape-rendering="auto"/>')
    o.append(f'<rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{h - 1}" rx="4" fill="url(#btn)" '
             f'stroke="#000" shape-rendering="auto"/>')
    o.append(f'<path d="M{x + 3} {y + h - 3}V{y + 4}Q{x + 3} {y + 2} {x + 5} {y + 2}H{x + w - 5}" '
             f'fill="none" stroke="#fff" shape-rendering="auto"/>')
    o.append(text(x + w // 2, y + h // 2 + 5, label, "sans", size, "#000", "middle", weight="bold"))
    return "".join(o)


BTN_GRADIENT = ('<defs><linearGradient id="btn" x1="0" y1="0" x2="0" y2="1">'
                '<stop offset="0" stop-color="#f4f4f4"/><stop offset="1" stop-color="#c4c4c4"/></linearGradient></defs>')


def tag(x, y, label, t, size=11) -> tuple[str, int]:
    """Small bevelled chip, returns (svg, width)."""
    w = round(text_width(label, size, 0.62)) + 14
    s = (rect(x, y, w, 18, t["line"]) + rect(x + 1, y + 1, w - 2, 16, t["frame"]) + bevel(x + 1, y + 1, w - 2, 16, t)
         + text(x + w // 2, y + 13, label, "sans", size, t["text"], "middle"))
    return s, w


def wrap(s: str, max_chars: int) -> list[str]:
    lines, cur = [], ""
    for word in s.split():
        if cur and len(cur) + 1 + len(word) > max_chars:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}".strip()
    return lines + ([cur] if cur else [])


# ---------------------------------------------------------------- icons (original drawings, 32x32 grid)

def icon_monitor(x, y, s=1.0, screen="MG") -> str:
    """Beige all-in-one computer with initials on screen."""
    def r(a, b, c, d, f):
        return rect(round(x + a * s), round(y + b * s), max(1, round(c * s)), max(1, round(d * s)), f)
    return "".join([
        r(4, 1, 24, 22, "#000"), r(5, 2, 22, 20, "#e9e4d4"), r(7, 4, 18, 13, "#000"), r(8, 5, 16, 11, "#24348f"),
        r(9, 19, 6, 1, "#9b968a"), r(20, 19, 4, 1, "#2a9d4a"),
        r(8, 23, 16, 3, "#000"), r(9, 23, 14, 2, "#cfc9b8"), r(2, 26, 28, 5, "#000"), r(3, 27, 26, 3, "#e9e4d4"),
        text(round(x + 16 * s), round(y + 13.5 * s), screen, "pix", round(7 * s), "#ffffff", "middle"),
    ])


def icon_doc(x, y, s=1.0) -> str:
    def r(a, b, c, d, f):
        return rect(round(x + a * s), round(y + b * s), max(1, round(c * s)), max(1, round(d * s)), f)
    o = [r(6, 1, 18, 30, "#000"), r(7, 2, 16, 28, "#ffffff"), r(19, 1, 7, 7, "#000"), r(19, 2, 6, 6, "#dddddd"),
         r(19, 1, 1, 7, "#000"), r(24, 7, 2, 24, "#000"), r(7, 30, 18, 1, "#000"), r(23, 8, 2, 22, "#ffffff")]
    for i in range(6):
        o.append(r(10, 11 + i * 3, 12 if i % 2 else 9, 1, "#7d7d7d"))
    return "".join(o)


def icon_trash(x, y, s=1.0) -> str:
    def r(a, b, c, d, f):
        return rect(round(x + a * s), round(y + b * s), max(1, round(c * s)), max(1, round(d * s)), f)
    o = [r(12, 1, 8, 3, "#000"), r(13, 2, 6, 1, "#c9c9c9"), r(5, 4, 22, 4, "#000"), r(6, 5, 20, 2, "#d9d9d9"),
         r(7, 8, 18, 23, "#000"), r(8, 8, 16, 22, "#c9c9c9")]
    for i in range(4):
        o.append(r(10 + i * 4, 11, 1, 17, "#7d7d7d"))
    return "".join(o)


def icon_app(x, y, s=1.0, accent="#9aaaff") -> str:
    """Dark rounded 'cockpit' app icon (Milo)."""
    def r(a, b, c, d, f):
        return rect(round(x + a * s), round(y + b * s), max(1, round(c * s)), max(1, round(d * s)), f)
    return "".join([
        r(2, 2, 28, 28, "#000"), r(3, 3, 26, 26, "#1b1c22"), r(3, 3, 26, 5, "#2c2d35"),
        r(6, 11, 6, 2, "#56d273"), r(6, 15, 6, 2, "#e3b341"), r(6, 19, 6, 2, "#56d273"),
        r(14, 11, 12, 10, "#2c2d35"), r(15, 13, 8, 1, "#a3a3ae"), r(15, 16, 6, 1, "#a3a3ae"),
        r(16, 23, 9, 4, accent), r(5, 23, 9, 4, "#3c3d43"),
    ])
