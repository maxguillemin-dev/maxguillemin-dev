"""Builds every profile SVG (light + dark) into assets/.

    python scripts/build_profile.py

Static content lives in this file; the yellow sticky reads data/now.json and the
green one reads data/contributions.json (refreshed daily by fetch_contributions.py).
"""
import json
from datetime import date, datetime, timedelta
from pathlib import Path

from macos9 import (BTN_GRADIENT, bevel, icon_app, icon_doc, icon_monitor, icon_trash, push_button,
                    rect, svg_open, tag, text, text_width, window, wrap)
from theme import THEMES

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

STACK = [
    ("Frontend", ["TypeScript", "React", "Next.js", "Tailwind CSS", "Zustand"]),
    ("Backend", ["NestJS", "Node.js", "PostgreSQL", "pgvector"]),
    ("DevOps", ["Docker", "AWS", "Vercel", "Git"]),
    ("IA", ["Claude Code", "Claude API", "OpenAI API"]),
]

PROJECTS = {
    "portfolio": {
        "title": "Portfolio Mac OS 9",
        "status": "En ligne · maximeguillemin.dev",
        "ok": True,
        "desc": "Un bureau Mac OS 9 qui fonctionne vraiment : intro 3D du moniteur, "
                "fenêtres déplaçables, sons d'époque.",
        "tags": ["Next.js", "React", "TypeScript", "Three.js", "Tailwind"],
    },
    "milo": {
        "title": "Milo",
        "status": "En développement · dépôt privé",
        "ok": False,
        "desc": "Cockpit Linux pour piloter ses agents IA (Claude Code) : approbations lisibles, "
                "règles par projet, journal d'audit.",
        "tags": ["Rust", "Tauri", "TypeScript", "Claude Code"],
    },
}


def dots_pattern(t, pid="dots") -> str:
    return (f'<defs><pattern id="{pid}" width="4" height="4" patternUnits="userSpaceOnUse">'
            f'<rect width="4" height="4" fill="{t["desk"]}"/><rect width="1" height="1" fill="{t["desk_dot"]}"/>'
            f'</pattern></defs>')


def etched(x, y, w, t) -> str:
    return rect(x, y, w, 1, t["sh"]) + rect(x, y + 1, w, 1, t["hi"])


def desk_label(cx, y, label, t) -> str:
    w = round(text_width(label, 11, 0.64)) + 8
    return rect(round(cx - w / 2), y, w, 15, t["label_bg"]) + text(cx, y + 11, label, "sans", 11, t["label_fg"], "middle")


# ------------------------------------------------------------------ hero

def hero(t) -> str:
    W, H = 880, 300
    o = [svg_open(W, H, label="Maxime Guillemin, développeur full stack augmenté par l'IA. "
                              "TypeScript, React, Next.js, NestJS, PostgreSQL. Disponible immédiatement pour un CDI, "
                              "Clermont-Ferrand."),
         dots_pattern(t), f'<rect width="{W}" height="{H}" fill="url(#dots)"/>']
    # menu bar
    o.append(rect(0, 0, W, 22, t["menubar"]) + rect(0, 22, W, 1, t["line"]))
    o.append(icon_monitor(10, 3, 0.5))
    x = 40
    for m in ["Fichier", "Édition", "Présentation", "Spécial", "Aide"]:
        o.append(text(x, 16, m, "sans", 13, t["text"], weight="bold"))
        x += round(text_width(m, 13, 0.68)) + 20
    o.append(f'<circle cx="{W - 250}" cy="11" r="4.5" fill="{t["ok"]}" shape-rendering="auto"/>')
    o.append(text(W - 14, 16, "Dispo CDI · Clermont-Ferrand", "sans", 13, t["text"], "end", weight="bold"))

    # desktop icons (right column)
    icons = [("Portfolio", lambda x, y: icon_monitor(x, y, 1.25)), ("Milo", lambda x, y: icon_app(x, y, 1.25)),
             ("Lisez-moi", lambda x, y: icon_doc(x, y, 1.25)), ("Corbeille", lambda x, y: icon_trash(x, y, 1.25))]
    col = 790
    for i, (name, draw) in enumerate(icons):
        y = 36 + i * 64
        o.append(f'<g class="f" style="animation-delay:{0.05 + i * 0.06:.2f}s">{draw(col - 20, y)}'
                 f'{desk_label(col, y + 42, name, t)}</g>')

    # zoom rectangles: Portfolio icon -> window (classic Finder open animation)
    wx, wy, ww, wh = 26, 44, 640, 236
    for i in range(4):
        b = i * 0.05
        o.append(f'<rect x="{col - 20}" y="36" width="40" height="40" fill="none" stroke="{t["line"]}" '
                 f'stroke-dasharray="2 2" opacity="0">'
                 f'<animate attributeName="x" from="{col - 20}" to="{wx}" begin="{b:.2f}s" dur=".32s" fill="freeze"/>'
                 f'<animate attributeName="y" from="36" to="{wy}" begin="{b:.2f}s" dur=".32s" fill="freeze"/>'
                 f'<animate attributeName="width" from="40" to="{ww}" begin="{b:.2f}s" dur=".32s" fill="freeze"/>'
                 f'<animate attributeName="height" from="40" to="{wh}" begin="{b:.2f}s" dur=".32s" fill="freeze"/>'
                 f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.05;.9;1" begin="{b:.2f}s" dur=".34s" fill="freeze"/>'
                 f'</rect>')

    win, (cx, cy, cw, ch) = window(wx, wy, ww, wh, "Maxime Guillemin", t,
                                   info="2 projets, motivation illimitée disponible")
    body = [
        f'<g class="r" style="animation-delay:.48s"><text x="{cx + 26}" y="{cy + 56}" class="pix" font-size="46" '
        f'fill="{t["text"]}">Maxime Guillemin<tspan class="blink" fill="{t["accent"]}">_</tspan></text></g>',
        f'<g class="r" style="animation-delay:.58s">'
        + text(cx + 28, cy + 92, "Développeur full stack augmenté par l'IA", "sans", 21, t["text"], weight="bold") + "</g>",
        f'<g class="r" style="animation-delay:.66s">'
        + text(cx + 28, cy + 120, "TypeScript · React · Next.js · NestJS · PostgreSQL", "mono", 15, t["muted"]) + "</g>",
        f'<g class="r" style="animation-delay:.74s">{etched(cx + 28, cy + 138, cw - 56, t)}</g>',
        f'<g class="r" style="animation-delay:.82s">'
        f'<circle cx="{cx + 34}" cy="{cy + 162}" r="5.5" fill="{t["ok"]}" shape-rendering="auto"/>'
        f'<text x="{cx + 47}" y="{cy + 167}" class="sans" font-size="15">'
        f'<tspan fill="{t["ok"]}" font-weight="bold">Disponible immédiatement pour un CDI</tspan>'
        f'<tspan fill="{t["muted"]}">  ·  Clermont-Ferrand, France</tspan></text></g>',
    ]
    o.append(f'<g class="f" style="animation-delay:.36s">{win}</g>')
    o.extend(body)
    o.append("</svg>")
    return "\n".join(o)


# ------------------------------------------------------------------ about

def about(t) -> str:
    W, H = 880, 432
    stack_txt = ". ".join(f"{d} : {', '.join(tools)}" for d, tools in STACK)
    o = [svg_open(W, H, label="À propos : Maxime Guillemin, développeur full stack augmenté par l'IA. "
                              "2 ans d'alternance chez Les Biens en Commun (casiers connectés). "
                              "Master Epitech (2025) et titre RNCP niveau 6. Français natif, anglais B1 vers B2. "
                              f"Stack. {stack_txt}.")]
    win, (cx, cy, cw, ch) = window(1, 1, W - 2, H - 2, "À propos de ce développeur", t)
    o.append(win)
    o.append(f'<g class="f">{icon_monitor(cx + 22, cy + 22, 3.4)}</g>')
    x0 = cx + 160
    o.append(f'<g class="r" style="animation-delay:.05s">'
             + text(x0, cy + 46, "Maxime Guillemin", "pix", 28, t["text"])
             + text(x0, cy + 68, "Développeur full stack · augmenté par l'IA", "sans", 13, t["muted"]) + "</g>")
    rows = [("Expérience", "2 ans d'alternance chez Les Biens en Commun (casiers connectés)"),
            ("Formation", "Master Epitech (2025) + titre RNCP niveau 6"),
            ("Langues", "Français (natif) · Anglais (B1 → B2)")]
    for i, (k, v) in enumerate(rows):
        y = cy + 98 + i * 22
        o.append(f'<g class="r" style="animation-delay:{.12 + i * .06:.2f}s">'
                 + text(x0, y, k, "sans", 13, t["text"], weight="bold") + text(x0 + 100, y, v, "sans", 13, t["text"]) + "</g>")
    o.append(etched(cx + 16, cy + 160, cw - 32, t))
    o.append(text(cx + 24, cy + 184, "Domaine", "sans", 11, t["muted"]))
    o.append(text(cx + 170, cy + 184, "Outils utilisés au quotidien", "sans", 11, t["muted"]))
    bx, bw = cx + 170, cw - 170 - 24
    for i, (dom, tools) in enumerate(STACK):
        y = cy + 194 + i * 36
        o.append(text(cx + 24, y + 17, dom, "sans", 14, t["text"], weight="bold"))
        o.append(rect(bx, y, bw, 24, t["line"]) + rect(bx + 1, y + 1, bw - 2, 22, t["content"]) + bevel(bx + 1, y + 1, bw - 2, 22, t, inset=True))
        sx = bx + 2
        for j, tool in enumerate(tools):
            sw = round(text_width(tool, 12, 0.64)) + 22
            d = .25 + i * .1 + j * .05
            o.append(f'<g class="f" style="animation-delay:{d:.2f}s">'
                     + rect(sx, y + 2, sw, 20, t["seg"]) + rect(sx + sw, y + 2, 1, 20, t["seg_line"])
                     + text(sx + sw // 2, y + 16, tool, "sans", 12, t["text"], "middle") + "</g>")
            sx += sw + 1
    fy = cy + 194 + 4 * 36 + 10
    o.append(etched(cx + 16, fy, cw - 32, t))
    o.append(text(cx + 24, fy + 24, "Hors du code : culture japonaise · jeux vidéo · cartes à collectionner · développement personnel",
                  "sans", 12, t["muted"]))
    o.append("</svg>")
    return "\n".join(o)


# ------------------------------------------------------------------ project cards

def illus_portfolio(x, y, w, h, t) -> str:
    o = [dots_pattern(t, "dots2"), rect(x, y, w, h, "url(#dots2)"), rect(x, y, w, 12, t["menubar"]), rect(x, y + 12, w, 1, t["line"]),
         icon_monitor(x + 4, y + 1, 0.32)]
    for k, m in enumerate(["Fichier", "Édition", "Spécial"]):
        o.append(text(x + 22 + k * 46, y + 9, m, "sans", 8, t["text"], weight="bold"))
    w1, (a, b, c, d) = window(x + 14, y + 24, 200, 104, "À propos", t)
    o.append(w1)
    for k in range(4):
        o.append(rect(a + 10, b + 12 + k * 13, [150, 120, 160, 90][k], 5, t["sh"] if k else t["accent"]))
    w2, (a, b, c, d) = window(x + 150, y + 44, 190, 96, "Projets", t)
    o.append(w2)
    for k in range(3):
        o.append(icon_doc(a + 14 + k * 58, b + 10, 0.9) if k != 1 else icon_app(a + 14 + k * 58, b + 10, 0.9))
    o.append(icon_trash(x + w - 34, y + h - 38, 0.9))
    o.append(icon_monitor(x + w - 34, y + 20, 0.9))
    return "".join(o)


def illus_milo(x, y, w, h, t) -> str:
    bg, panel, line, fg, mut, acc = "#141519", "#1f2026", "#33343d", "#ececf1", "#8d8d99", "#9aaaff"
    o = [rect(x, y, w, h, bg), rect(x, y, w, 18, panel), rect(x, y + 18, w, 1, line),
         text(x + 10, y + 13, "milo", "sans", 10, fg, weight="bold"), rect(x + 116, y + 19, 1, h - 19, line)]
    sessions = [("#56d273", "portfolio", False), ("#e3b341", "site-vitrine", True), ("#56d273", "mcp-github", False), ("#5d5e66", "notes", False)]
    for k, (col, name, sel) in enumerate(sessions):
        yy = y + 26 + k * 26
        if sel:
            o.append(rect(x + 4, yy - 4, 108, 22, "#2a2b33"))
        o.append(f'<circle cx="{x + 13}" cy="{yy + 7}" r="3" fill="{col}" shape-rendering="auto"/>')
        o.append(text(x + 22, yy + 11, name, "mono", 10, fg if sel else mut))
    cxx, cyy, cww = x + 130, y + 30, w - 144
    o.append(f'<rect x="{cxx + .5}" y="{cyy + .5}" width="{cww - 1}" height="106" rx="6" fill="{panel}" stroke="{line}" shape-rendering="auto"/>')
    o.append(text(cxx + 12, cyy + 20, "Bash · autorisation demandée", "sans", 10, mut))
    o.append(text(cxx + 12, cyy + 44, "$ rm -rf ./dist", "mono", 13, fg))
    o.append(text(cxx + 12, cyy + 64, "risque moyen · hors règle du projet", "sans", 10, "#e3b341"))
    o.append(f'<rect x="{cxx + 12.5}" y="{cyy + 76.5}" width="70" height="20" rx="4" fill="#2a2b33" stroke="{line}" shape-rendering="auto"/>')
    o.append(text(cxx + 47, cyy + 90, "Refuser", "sans", 10.5, fg, "middle"))
    o.append(f'<rect x="{cxx + 90}" y="{cyy + 77}" width="80" height="20" rx="4" fill="{acc}" shape-rendering="auto"/>')
    o.append(text(cxx + 130, cyy + 90, "Autoriser", "sans", 10.5, "#111", "middle", weight="bold"))
    return "".join(o)


def project(key, t) -> str:
    p = PROJECTS[key]
    W, H = 430, 330
    o = [svg_open(W, H, label=f"{p['title']} ({p['status']}). {p['desc']} Stack : {', '.join(p['tags'])}.")]
    win, (cx, cy, cw, ch) = window(1, 1, W - 2, H - 2, p["title"], t, info=p["status"],
                                   info_dot=t["ok"] if p["ok"] else t["warn"])
    o.append(win)
    ix, iy, iw, ih = cx + 10, cy + 10, cw - 20, 150
    o.append(rect(ix - 1, iy - 1, iw + 2, ih + 2, t["line"]))
    o.append(f'<g class="f" style="animation-delay:.1s"><svg x="{ix}" y="{iy}" width="{iw}" height="{ih}" overflow="hidden">'
             + (illus_portfolio(0, 0, iw, ih, t) if key == "portfolio" else illus_milo(0, 0, iw, ih, t)) + "</svg></g>")
    for k, line in enumerate(wrap(p["desc"], 47)):
        o.append(f'<g class="r" style="animation-delay:{.2 + k * .06:.2f}s">'
                 + text(cx + 12, cy + 184 + k * 19, line, "sans", 13, t["text"]) + "</g>")
    tx = cx + 12
    for name in p["tags"]:
        s, w = tag(tx, cy + ch - 30, name, t)
        o.append(s)
        tx += w + 6
    o.append("</svg>")
    return "\n".join(o)


# ------------------------------------------------------------------ stickies

NOTE = {
    "yellow": {"light": ("#fff59a", "#ebdc5c"), "dark": ("#e9dc78", "#c9b94e")},
    "green": {"light": ("#c8f5b4", "#9bdc80"), "dark": ("#a9d99a", "#82b971")},
}


def sticky(W, H, color, t, title):
    body, bar = NOTE[color][t["name"]]
    o = [rect(0, 0, W, H, "#000"), rect(1, 1, W - 2, H - 2, body), rect(1, 1, W - 2, 15, bar), rect(1, 16, W - 2, 1, "#00000040"),
         rect(7, 4, 9, 9, "#000"), rect(8, 5, 7, 7, bar),
         text(W // 2, 13, title, "sans", 11, "#1a1a1a", "middle", weight="bold")]
    return "".join(o)


def note_now(t) -> str:
    items = json.loads((ROOT / "data" / "now.json").read_text())["items"]
    W, H = 430, 230
    label = "En ce moment : " + " ; ".join(i["text"] for i in items) + "."
    o = [svg_open(W, H, label=label), sticky(W, H, "yellow", t, "Pense-bête"),
         text(22, 50, "En ce moment", "sans", 19, "#1a1a1a", weight="bold")]
    for k, it in enumerate(items):
        y = 84 + k * 34
        hl = it.get("highlight")
        o.append(f'<g class="r" style="animation-delay:{.1 + k * .08:.2f}s">'
                 + rect(22, y - 12, 14, 14, "#1a1a1a") + rect(23, y - 11, 12, 12, NOTE["yellow"][t["name"]][0])
                 + text(46, y, it["text"], "sans", 14, "#1a1a1a", weight="bold" if hl else None) + "</g>")
    o.append("</svg>")
    return "\n".join(o)


def weekly(days, weeks=12):
    today = date.today()
    counts = {d["date"]: d["count"] for d in days}
    out = []
    for w in range(weeks - 1, -1, -1):
        end = today - timedelta(days=7 * w)
        out.append(sum(counts.get((end - timedelta(days=i)).isoformat(), 0) for i in range(7)))
    return out


def note_activity(t) -> str:
    data = json.loads((ROOT / "data" / "contributions.json").read_text())
    wk = weekly(data["days"])
    upd = datetime.fromisoformat(data["updated"].rstrip("Z")).strftime("%d/%m/%Y")
    W, H = 430, 230
    ink = "#1a1a1a"
    o = [svg_open(W, H, label=f"Activité GitHub : {data['total']} contributions sur 12 mois, série en cours "
                              f"{data['current_streak']} jours, record {data['longest_streak']} jours. "
                              f"{sum(wk[-1:])} contributions cette semaine. Mis à jour le {upd}."),
         sticky(W, H, "green", t, "Activité GitHub"),
         text(22, 50, f"{data['total']} contributions", "sans", 19, ink, weight="bold"),
         text(W - 22, 50, "12 derniers mois", "sans", 11, "#2c4a22", "end"),
         text(22, 74, f"Série en cours : {data['current_streak']} j   ·   record : {data['longest_streak']} j   ·   "
                      f"cette semaine : {wk[-1]}", "sans", 12.5, ink)]
    bx, by, bh, gap = 22, 96, 86, 6
    bw = (W - 44 - gap * (len(wk) - 1)) / len(wk)
    top = max(wk) or 1
    o.append(rect(bx, by + bh, W - 44, 1, ink))
    for k, v in enumerate(wk):
        hgt = max(2, round(v / top * (bh - 4)))
        x = round(bx + k * (bw + gap))
        o.append(f'<g class="r" style="animation-delay:{.1 + k * .04:.2f}s">'
                 + rect(x, by + bh - hgt, round(bw), hgt, "#2f7a3a" if k == len(wk) - 1 else "#3f8f4a99")
                 + rect(x, by + bh - hgt, round(bw), 1, ink) + "</g>")
    o.append(text(bx, by + bh + 18, "il y a 12 semaines", "sans", 10.5, "#2c4a22"))
    o.append(text(W - 22, by + bh + 18, f"cette semaine · maj {upd}", "sans", 10.5, "#2c4a22", "end"))
    o.append("</svg>")
    return "\n".join(o)


# ------------------------------------------------------------------ buttons

BUTTONS = {"portfolio": ("Portfolio", False), "linkedin": ("LinkedIn", False), "email": ("Me contacter", True)}


def button(key, t) -> str:
    label, default = BUTTONS[key]
    W, H = 190, 52
    return (svg_open(W, H, label=label) + BTN_GRADIENT + push_button(10, 10, 170, 32, label, t, default, 14) + "</svg>")


def main() -> None:
    OUT.mkdir(exist_ok=True)
    n = 0
    for t in THEMES:
        files = {"hero": hero(t), "about": about(t), "project-portfolio": project("portfolio", t),
                 "project-milo": project("milo", t), "note-now": note_now(t), "note-activity": note_activity(t)}
        files.update({f"btn-{k}": button(k, t) for k in BUTTONS})
        for name, svg in files.items():
            (OUT / f"{name}-{t['name']}.svg").write_text(svg)
            n += 1
    print(f"wrote {n} SVGs to {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
