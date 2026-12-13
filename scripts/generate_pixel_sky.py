"""Generate an animated 8-bit pixel-art Morning-to-Night timeline header SVG (IST)."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
import html
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = ROOT / "assets" / "pixel-sky.svg"

IST = timezone(timedelta(hours=5, minutes=30))

FONT_5X7: dict[str, list[str]] = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".####", "#....", "#....", "#....", "#....", "#....", ".####"],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".####", "#....", "#....", "#..##", "#...#", "#...#", ".###."],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": [".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "J": ["..###", "...#.", "...#.", "...#.", "#..#.", "#..#.", ".##.."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#...#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", ".#.#.", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#...#", "#.#.#", "##.##", "#...#"],
    "X": ["#...#", ".#.#.", "..#..", "..#..", "..#..", ".#.#.", "#...#"],
    "Y": ["#...#", ".#.#.", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    "0": [".###.", "#..##", "#.#.#", "#.#.#", "##..#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "2": [".###.", "#...#", "....#", "..##.", ".#...", "#....", "#####"],
    "3": ["####.", "....#", "....#", ".###.", "....#", "....#", "####."],
    "4": ["#...#", "#...#", "#...#", "#####", "....#", "....#", "....#"],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": [".###.", "#....", "####.", "#...#", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."],
    ":": [".....", "..#..", "..#..", ".....", "..#..", "..#..", "....."],
    ".": [".....", ".....", ".....", ".....", ".....", "..#..", "..#.."],
    "-": [".....", ".....", ".....", ".###.", ".....", ".....", "....."],
    "+": [".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."],
    "/": ["....#", "...#.", "...#.", "..#..", ".#...", ".#...", "#...."],
    "&": [".##..", "#..#.", "#.#..", ".#...", "#.#.#", "#..#.", ".##.#"],
    "%": ["##..#", "##.#.", "..#..", "..#..", ".#.##", "#..##", "....."],
    "#": [".#.#.", "#####", ".#.#.", ".#.#.", "#####", ".#.#.", "....."],
    "@": [".###.", "#...#", "#.###", "#.#.#", "#.###", "#....", ".###."],
    " ": [".....", ".....", ".....", ".....", ".....", ".....", "....."],
}

PHASES = {
    "morning": {
        "mood": "COFFEE & COMPILERS",
        "sky": ["#2b4c7e", "#4b79a1", "#e59866", "#f8c471"],
        "hill_far": "#3a506b",
        "hill_near": "#243b4a",
        "city": "#1b2631",
        "water": "#1e3a5f",
        "water_glint": "#fde68a",
        "cloud": "#fef3c7",
        "title": "#ffffff",
        "title_shadow": "#1e293b",
        "sub": "#fef08a",
        "celestial": "sun",
        "celestial_color": "#fde047",
        "stars": False,
        "windows": False,
        "accent": "#fbbf24",
        "hud_bg": "#1e293b",
    },
    "afternoon": {
        "mood": "SHIPPING LOCAL AI",
        "sky": ["#1d4ed8", "#2563eb", "#38bdf8", "#7dd3fc"],
        "hill_far": "#3b6e8c",
        "hill_near": "#1e5162",
        "city": "#1e293b",
        "water": "#0369a1",
        "water_glint": "#e0f2fe",
        "cloud": "#f8fafc",
        "title": "#ffffff",
        "title_shadow": "#0f172a",
        "sub": "#e0f2fe",
        "celestial": "sun",
        "celestial_color": "#fef08a",
        "stars": False,
        "windows": False,
        "accent": "#38bdf8",
        "hud_bg": "#0f172a",
    },
    "evening": {
        "mood": "GOLDEN HOUR BUILDS",
        "sky": ["#1e1b4b", "#581c87", "#be185d", "#f97316"],
        "hill_far": "#311042",
        "hill_near": "#1e0c2b",
        "city": "#140b24",
        "water": "#1e1b4b",
        "water_glint": "#fb923c",
        "cloud": "#fda4af",
        "title": "#fff7ed",
        "title_shadow": "#1e1b4b",
        "sub": "#fed7aa",
        "celestial": "sun",
        "celestial_color": "#fb923c",
        "stars": True,
        "windows": True,
        "accent": "#fb7185",
        "hud_bg": "#1e1b4b",
    },
    "night": {
        "mood": "LATE NIGHT COMMITS",
        "sky": ["#060913", "#0b1120", "#111c33", "#172554"],
        "hill_far": "#0f172a",
        "hill_near": "#090f1d",
        "city": "#050811",
        "water": "#040814",
        "water_glint": "#38bdf8",
        "cloud": "#1e293b",
        "title": "#f8fafc",
        "title_shadow": "#020617",
        "sub": "#5eead4",
        "celestial": "moon",
        "celestial_color": "#fef9c3",
        "stars": True,
        "windows": True,
        "accent": "#34d399",
        "hud_bg": "#0f172a",
    },
}


def get_phase(hour: int) -> str:
    """Map IST hour (0-23) to sky phase."""
    if 5 <= hour < 12:
        return "morning"
    if 12 <= hour < 17:
        return "afternoon"
    if 17 <= hour < 20:
        return "evening"
    return "night"


def text_pixel_width(text: str, scale: int = 1) -> int:
    """Calculate total pixel width of bitmap text."""
    return max(0, len(text) * 6 * scale - scale)


def draw_pixel_text(
    text: str,
    x0: int,
    y0: int,
    color: str,
    shadow_color: str | None = None,
    scale: int = 1,
) -> list[str]:
    """Render bitmap pixel text as integer grid <rect> pixels."""
    rects: list[str] = []
    cx = x0
    for ch in text.upper():
        glyph = FONT_5X7.get(ch, FONT_5X7[" "])
        for row_idx, row in enumerate(glyph):
            for col_idx, cell in enumerate(row):
                if cell == "#":
                    px = cx + col_idx * scale
                    py = y0 + row_idx * scale
                    if shadow_color:
                        rects.append(
                            f'<rect x="{px + scale}" y="{py + scale}" width="{scale}" height="{scale}" fill="{shadow_color}"/>'
                        )
                    rects.append(
                        f'<rect x="{px}" y="{py}" width="{scale}" height="{scale}" fill="{color}"/>'
                    )
        cx += 6 * scale
    return rects


def draw_cloud(x0: int, y0: int, color: str, dur: str, dx: int) -> str:
    """Draw a drifting 8-bit pixel cloud."""
    pattern = [
        "....██████....",
        "..██████████..",
        ".████████████.",
        "██████████████",
    ]
    rects = []
    for r, row in enumerate(pattern):
        for c, ch in enumerate(row):
            if ch == "█":
                rects.append(f'<rect x="{x0 + c}" y="{y0 + r}" width="1" height="1" fill="{color}"/>')
    return (
        f'<g opacity="0.88">'
        f"{''.join(rects)}"
        f'<animateTransform attributeName="transform" type="translate" values="0,0;{dx},0;0,0" dur="{dur}" repeatCount="indefinite"/>'
        f"</g>"
    )


def generate_svg(now_ist: datetime | None = None, xp: int = 783) -> str:
    """Build the 240x56 animated pixel-art sky SVG scaled crisply to 960x224."""
    if now_ist is None:
        now_ist = datetime.now(IST)

    phase_key = get_phase(now_ist.hour)
    p = PHASES[phase_key]
    gw, gh = 240, 56
    scale = 4
    parts: list[str] = []

    # 1. Stepped pixel sky bands + checker dither transitions (rows 0..45)
    band_rows = [
        (0, 12, p["sky"][0], p["sky"][1]),
        (12, 24, p["sky"][1], p["sky"][2]),
        (24, 35, p["sky"][2], p["sky"][3]),
        (35, 45, p["sky"][3], p["sky"][3]),
    ]
    for y_start, y_end, c1, c2 in band_rows:
        for y in range(y_start, y_end):
            if y == y_end - 1 and c1 != c2:
                for x in range(0, gw, 2):
                    parts.append(f'<rect x="{x}" y="{y}" width="1" height="1" fill="{c1}"/>')
                    parts.append(f'<rect x="{x + 1}" y="{y}" width="1" height="1" fill="{c2}"/>')
            else:
                parts.append(f'<rect x="0" y="{y}" width="{gw}" height="1" fill="{c1}"/>')

    # 2. Animated stars + shooting star (kept outside text box x: 6..136, y: 6..31)
    if p["stars"]:
        stars = [
            (22, 3, "#fef08a", True), (58, 2, "#38bdf8", True), (94, 3, "#e2e8f0", False),
            (132, 4, "#fef08a", True), (148, 8, "#cbd5e1", False), (156, 3, "#5eead4", True),
            (168, 13, "#e2e8f0", False), (178, 5, "#fef08a", True), (206, 16, "#38bdf8", True),
            (222, 18, "#e2e8f0", False), (233, 12, "#fef08a", True), (141, 17, "#cbd5e1", False),
        ]
        for sx, sy, col, blink in stars:
            if blink:
                parts.append(
                    f'<rect x="{sx}" y="{sy}" width="1" height="1" fill="{col}">'
                    f'<animate attributeName="opacity" values="1;0.15;1" dur="{2.0 + (sx % 4)*0.4:.1f}s" begin="{(sx % 5)*0.3:.1f}s" repeatCount="indefinite"/>'
                    f"</rect>"
                )
            else:
                parts.append(f'<rect x="{sx}" y="{sy}" width="1" height="1" fill="{col}" opacity="0.75"/>')

        # Shooting star meteor across right-center sky
        parts.append(
            '<g opacity="0">'
            '<rect x="132" y="3" width="1" height="1" fill="#94a3b8"/>'
            '<rect x="133" y="4" width="1" height="1" fill="#e2e8f0"/>'
            '<rect x="134" y="5" width="1" height="1" fill="#ffffff"/>'
            '<animateTransform attributeName="transform" type="translate" values="0,0;44,15;44,15" keyTimes="0;0.18;1" dur="7s" repeatCount="indefinite"/>'
            '<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.03;0.16;0.2;1" dur="7s" repeatCount="indefinite"/>'
            "</g>"
        )
    else:
        # Gliding 3-pixel birds in Morning / Daylight
        for bx, by, dur in ((132, 10, "14s"), (144, 14, "17s"), (152, 8, "19s")):
            parts.append(
                f'<g>'
                f'<rect x="{bx}" y="{by}" width="1" height="1" fill="#1e293b"/>'
                f'<rect x="{bx + 1}" y="{by + 1}" width="1" height="1" fill="#1e293b"/>'
                f'<rect x="{bx + 2}" y="{by}" width="1" height="1" fill="#1e293b"/>'
                f'<animateTransform attributeName="transform" type="translate" values="0,0;34,-3;0,0" dur="{dur}" repeatCount="indefinite"/>'
                f"</g>"
            )

    # 3. Celestial body (clean Sun or Crescent Moon — no square box halo)
    if p["celestial"] == "sun":
        sun_x = 156 if phase_key == "morning" else (150 if phase_key == "afternoon" else 160)
        sun_y = 14 if phase_key in ("morning", "evening") else 7
        sun_pixels = [
            "...████...",
            ".████████.",
            ".████████.",
            "██████████",
            "██████████",
            "██████████",
            "██████████",
            ".████████.",
            ".████████.",
            "...████...",
        ]
        for r, row in enumerate(sun_pixels):
            for c, ch in enumerate(row):
                if ch == "█":
                    parts.append(
                        f'<rect x="{sun_x + c}" y="{sun_y + r}" width="1" height="1" fill="{p["celestial_color"]}"/>'
                    )
    else:
        mx, my = 160, 6
        moon_pixels = [
            "...████...",
            ".█████....",
            "█████.....",
            "████......",
            "████......",
            "████......",
            "████......",
            "█████.....",
            ".█████....",
            "...████...",
        ]
        for r, row in enumerate(moon_pixels):
            for c, ch in enumerate(row):
                if ch == "█":
                    parts.append(
                        f'<rect x="{mx + c}" y="{my + r}" width="1" height="1" fill="{p["celestial_color"]}"/>'
                    )
        # Subtle pixel sparkle next to moon instead of a square box
        parts.append(
            '<rect x="172" y="8" width="1" height="1" fill="#fef08a">'
            '<animate attributeName="opacity" values="0.2;1;0.2" dur="3s" repeatCount="indefinite"/>'
            "</rect>"
        )

    # 4. Drifting pixel clouds (clear of text, moon, and XP HUD)
    parts.append(draw_cloud(134, 24, p["cloud"], "18s", 12))
    parts.append(draw_cloud(180, 20, p["cloud"], "24s", -10))

    # 5. Far pixel ridge (Western Ghats silhouette)
    far_heights = [
        8, 9, 10, 12, 13, 13, 11, 10, 10, 12, 14, 16, 16, 14, 12, 10,
        9, 9, 11, 13, 14, 15, 13, 12, 10, 9, 11, 13, 15, 17, 17, 15,
        13, 11, 10, 10, 12, 14, 13, 11, 10, 11, 13, 14, 12, 10, 9, 10,
    ]
    for i, h in enumerate(far_heights):
        x = i * 5
        parts.append(f'<rect x="{x}" y="{45 - h}" width="5" height="{h}" fill="{p["hill_far"]}"/>')

    # 6. Near pixel hills + Coimbatore skyline on right
    near_heights = [
        5, 6, 7, 8, 7, 6, 5, 6, 8, 9, 8, 7, 6, 5, 6, 8,
        7, 6, 5, 6, 7, 7, 5, 4, 5, 6, 8, 7, 6, 5, 6, 8,
        7, 6, 5, 6, 8, 7, 6, 5, 6, 7, 6, 5, 6, 7, 6, 5,
    ]
    for i, h in enumerate(near_heights):
        x = i * 5
        parts.append(f'<rect x="{x}" y="{45 - h}" width="5" height="{h}" fill="{p["hill_near"]}"/>')

    buildings = [
        (146, 11, 8), (156, 15, 9), (167, 10, 7), (176, 18, 10),
        (188, 12, 8), (198, 20, 11), (211, 13, 8), (221, 16, 9),
    ]
    for bx, bh, bw in buildings:
        by = 45 - bh
        parts.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="{p["city"]}"/>')
        if p["windows"]:
            for wy in range(by + 2, 42, 3):
                for wx in range(bx + 2, bx + bw - 1, 2):
                    if (wx + wy) % 3 != 0:
                        if (wx + wy) % 7 == 0:
                            parts.append(
                                f'<rect x="{wx}" y="{wy}" width="1" height="1" fill="#fde047">'
                                f'<animate attributeName="opacity" values="1;0.25;1" dur="4.5s" begin="{(wx % 4)*0.6:.1f}s" repeatCount="indefinite"/>'
                                f"</rect>"
                            )
                        else:
                            parts.append(f'<rect x="{wx}" y="{wy}" width="1" height="1" fill="#fde047"/>')

    # Radio tower antenna + blinking red beacon on tallest building (x=203)
    parts.append(f'<rect x="203" y="21" width="1" height="4" fill="{p["city"]}"/>')
    parts.append(
        '<rect x="203" y="20" width="1" height="1" fill="#ef4444">'
        '<animate attributeName="opacity" values="1;0.1;1" dur="1.6s" repeatCount="indefinite"/>'
        "</rect>"
    )

    # 7. Shimmering pixel water strip (y=45..46)
    parts.append(f'<rect x="0" y="45" width="{gw}" height="2" fill="{p["water"]}"/>')
    for gx in range(10, 232, 16):
        dur = f"{2.4 + (gx % 3) * 0.7:.1f}s"
        parts.append(
            f'<rect x="{gx}" y="45" width="4" height="1" fill="{p["water_glint"]}" opacity="0.45">'
            f'<animate attributeName="opacity" values="0.15;0.75;0.15" dur="{dur}" begin="{(gx % 5)*0.3:.1f}s" repeatCount="indefinite"/>'
            f"</rect>"
        )

    # 8. RPG HUD Text: "PLAYER : ITHYAASH S" + dynamic mood + top-right "783XP" corner tag
    title_str = "PLAYER : ITHYAASH S"
    parts.extend(draw_pixel_text(title_str, 10, 10, p["title"], p["title_shadow"], scale=1))
    cursor_x = 10 + text_pixel_width(title_str, 1) + 3
    parts.append(
        f'<rect x="{cursor_x}" y="10" width="3" height="7" fill="{p["accent"]}">'
        f'<animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/>'
        f"</rect>"
    )

    # Dynamic Morning/Afternoon/Dusk/Night mood subtitle
    parts.extend(draw_pixel_text(p["mood"], 10, 22, p["sub"], p["title_shadow"], scale=1))

    # Top-right Corner XP Badge (dynamically synced with total contributions)
    xp_str = f"{xp}XP"
    xp_w = text_pixel_width(xp_str, 1)
    badge_w = xp_w + 8
    badge_x = gw - badge_w - 8
    parts.append(f'<rect x="{badge_x}" y="7" width="{badge_w}" height="11" fill="{p["hud_bg"]}" opacity="0.85"/>')
    parts.append(f'<rect x="{badge_x}" y="7" width="{badge_w}" height="1" fill="{p["accent"]}" opacity="0.7"/>')
    parts.append(f'<rect x="{badge_x}" y="17" width="{badge_w}" height="1" fill="{p["accent"]}" opacity="0.7"/>')
    parts.extend(draw_pixel_text(xp_str, badge_x + 4, 9, p["accent"], p["title_shadow"], scale=1))

    # 9. Bottom Morning -> Night 24h Pixel Timeline Bar + phase & UTC+05:30 tag
    parts.append(f'<rect x="0" y="47" width="{gw}" height="9" fill="#090d16"/>')

    # Pixel Sun on morning end (x=10) & Moon on night end (x=125)
    parts.append('<rect x="10" y="50" width="3" height="3" fill="#fbbf24"/>')
    parts.append('<rect x="11" y="51" width="1" height="1" fill="#fef08a"/>')

    bar_x0 = 17
    bar_w = 104
    for px in range(bar_w):
        hr = (6.0 + (px / bar_w) * 24.0) % 24.0
        if 6 <= hr < 12:
            col = "#f59e0b"
        elif 12 <= hr < 17:
            col = "#38bdf8"
        elif 17 <= hr < 20:
            col = "#ec4899"
        else:
            col = "#1e3a8a"
        parts.append(f'<rect x="{bar_x0 + px}" y="51" width="1" height="1" fill="{col}"/>')

    shifted_hr = ((now_ist.hour - 6) % 24) + now_ist.minute / 60.0
    curr_px = bar_x0 + int((shifted_hr / 24.0) * (bar_w - 1))
    parts.append(f'<rect x="{curr_px - 1}" y="50" width="3" height="3" fill="#ffffff"/>')
    parts.append(
        f'<rect x="{curr_px}" y="50" width="1" height="3" fill="{p["accent"]}">'
        f'<animate attributeName="opacity" values="1;0.3;1" dur="1.4s" repeatCount="indefinite"/>'
        f"</rect>"
    )
    for tick_hr in (12, 18, 0):
        t_shifted = (tick_hr - 6) % 24
        tx = bar_x0 + int((t_shifted / 24.0) * (bar_w - 1))
        parts.append(f'<rect x="{tx}" y="52" width="1" height="1" fill="#94a3b8"/>')

    parts.append('<rect x="125" y="50" width="2" height="3" fill="#e2e8f0"/>')
    parts.append('<rect x="127" y="50" width="1" height="1" fill="#e2e8f0"/>')
    parts.append('<rect x="127" y="52" width="1" height="1" fill="#e2e8f0"/>')

    phase_labels = {
        "morning": "AM",
        "afternoon": "DAY",
        "evening": "DUSK",
        "night": "NIGHT",
    }
    ts_str = f"{phase_labels[phase_key]} UTC+05:30"
    ts_x = gw - text_pixel_width(ts_str, 1) - 8
    parts.extend(draw_pixel_text(ts_str, ts_x, 48, "#cbd5e1", None, scale=1))

    aria_label = html.escape(
        f"Player Ithyaash S — {xp_str} — {p['mood']} ({ts_str})",
        quote=True,
    )
    svg = (
        f'<svg width="{gw * scale}" height="{gh * scale}" viewBox="0 0 {gw} {gh}" '
        f'shape-rendering="crispEdges" xmlns="http://www.w3.org/2000/svg" '
        f'role="img" aria-label="{aria_label}">\n'
        + "\n".join(parts)
        + "\n</svg>\n"
    )
    ET.fromstring(svg)
    return svg


def write_sky(now_ist: datetime | None = None, xp: int = 783) -> Path:
    """Write assets/pixel-sky.svg with current IST phase and XP."""
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(generate_svg(now_ist=now_ist, xp=xp), encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({xp}XP)")
    return OUT_PATH


def main() -> None:
    """CLI entry point."""
    write_sky()


if __name__ == "__main__":
    main()
