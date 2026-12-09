"""Mac OS 9 "Platinum" palette (light) and its night variant (dark), shared by every SVG."""
import base64
from pathlib import Path

LIGHT = {
    "name": "light",
    "desk": "#6a6aae", "desk_dot": "#7b7bbb",
    "menubar": "#eeeeee",
    "frame": "#dddddd", "hi": "#ffffff", "sh": "#8a8a8a", "line": "#000000",
    "stripe": "#bdbdbd",
    "content": "#ffffff", "text": "#111111", "muted": "#5a5a5a",
    "accent": "#3a4fc4", "seg": "#ccccff", "seg_line": "#6666cc",
    "ok": "#1b7f35", "warn": "#a86a00",
    "label_bg": "#ffffff", "label_fg": "#000000",
    "ring": "#000000",
}

DARK = {
    "name": "dark",
    "desk": "#20223a", "desk_dot": "#2a2d4a",
    "menubar": "#2b2c31",
    "frame": "#3c3d43", "hi": "#5d5e66", "sh": "#1d1d21", "line": "#000000",
    "stripe": "#4c4d55",
    "content": "#1d1e22", "text": "#ededf2", "muted": "#a3a3ae",
    "accent": "#9aaaff", "seg": "#2f3566", "seg_line": "#6f7fe0",
    "ok": "#56d273", "warn": "#e3b341",
    "label_bg": "#1d1e22", "label_fg": "#ededf2",
    "ring": "#cfcfd6",
}

THEMES = (LIGHT, DARK)

PIX = "'MacPix','Pixelify Sans',monospace"
SANS = "Geneva,Verdana,'DejaVu Sans',sans-serif"
MONO = "Monaco,'DejaVu Sans Mono',ui-monospace,Menlo,monospace"

_FONT = Path(__file__).resolve().parent / "fonts" / "PixelifySans-SemiBold.woff2"


def font_face() -> str:
    """Pixelify Sans (SIL OFL 1.1) embedded as a data URI: GitHub's image proxy blocks external fonts."""
    b64 = base64.b64encode(_FONT.read_bytes()).decode()
    return f"@font-face{{font-family:'MacPix';src:url(data:font/woff2;base64,{b64}) format('woff2');font-weight:600}}"
