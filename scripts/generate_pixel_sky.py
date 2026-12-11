"""Generate an animated 8-bit pixel-art Morning-to-Night timeline header SVG (IST)."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from pathlib import Path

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
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "...."],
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
    "/": ["....#", "...#.", "...#.", "..#..", ".#...", ".#...", "#...."],
    "@": [".###.", "#...#", "#.###", "#.#.#", "#.###", "#....", ".###."],
    " ": [".....", ".....", ".....", ".....", ".....", ".....", "....."],
}

PHASES = {
    "morning": {
        "label": "MORNING",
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
        "celestial_glow": "#fb923c",
        "stars": False,
        "windows": False,
        "accent": "#fbbf24",
    },
    "afternoon": {
        "label": "DAYLIGHT",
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
        "celestial_glow": "#facc15",
        "stars": False,
        "windows": False,
        "accent": "#38bdf8",
    },
    "evening": {
        "label": "DUSK",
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
        "celestial_glow": "#f43f5e",
        "stars": True,
        "windows": True,
        "accent": "#fb7185",
    },
    "night": {
        "label": "NIGHT",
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
        "celestial_glow": "#fde047",
        "stars": True,
        "windows": True,
        "accent": "#34d399",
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
        "....████....",
        "..████████..",
        ".██████████.",
        "████████████",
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


def generate_svg(now_ist: datetime | None = None) -> str:
    """Build the 160x38 animated pixel-art sky SVG scaled crisply to 960x228."""
    if now_ist is None:
        now_ist = datetime.now(IST)

    phase_key = get_phase(now_ist.hour)
    p = PHASES[phase_key]
    gw, gh = 160, 38
    scale = 6
    parts: list[str] = []

    # 1. Stepped pixel sky bands + checker dither transitions
    band_rows = [
        (0, 8, p["sky"][0], p["sky"][1]),
        (8, 16, p["sky"][1], p["sky"][2]),
        (16, 24, p["sky"][2], p["sky"][3]),
        (24, 31, p["sky"][3], p["sky"][3]),
    ]
    for y_start, y_end, c1, c2 in band_rows:
        for y in range(y_start, y_end):
            if y == y_end - 1 and c1 != c2:
                for x in range(0, gw, 2):
                    parts.append(f'<rect x="{x}" y="{y}" width="1" height="1" fill="{c1}"/>')
                    parts.append(f'<rect x="{x + 1}" y="{y}" width="1" height="1" fill="{c2}"/>')
            else:
                parts.append(f'<rect x="0" y="{y}" width="{gw}" height="1" fill="{c1}"/>')

    # 2. Animated stars + shooting star (Evening / Night)
    if p["stars"]:
        stars = [
            (12, 3, "#fef08a", True), (24, 6, "#e2e8f0", False), (38, 2, "#38bdf8", True),
            (55, 5, "#e2e8f0", False), (68, 3, "#fef08a", True), (83, 7, "#cbd5e1", False),
            (96, 4, "#5eead4", True), (112, 2, "#e2e8f0", False), (121, 8, "#fef08a", True),
            (149, 4, "#e2e8f0", False), (154, 9, "#38bdf8", True), (7, 10, "#cbd5e1", False),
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

        # Shooting star meteor streaking across the upper sky
        parts.append(
            '<g opacity="0">'
            '<rect x="64" y="2" width="1" height="1" fill="#94a3b8"/>'
            '<rect x="65" y="3" width="1" height="1" fill="#e2e8f0"/>'
            '<rect x="66" y="4" width="1" height="1" fill="#ffffff"/>'
            '<animateTransform attributeName="transform" type="translate" values="0,0;36,12;36,12" keyTimes="0;0.18;1" dur="7s" repeatCount="indefinite"/>'
            '<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.03;0.16;0.2;1" dur="7s" repeatCount="indefinite"/>'
            "</g>"
        )
    else:
        # Gliding 3-pixel birds in Morning / Daylight
        for bx, by, dur in ((74, 8, "14s"), (82, 11, "17s")):
            parts.append(
                f'<g>'
                f'<rect x="{bx}" y="{by}" width="1" height="1" fill="#1e293b"/>'
                f'<rect x="{bx + 1}" y="{by + 1}" width="1" height="1" fill="#1e293b"/>'
                f'<rect x="{bx + 2}" y="{by}" width="1" height="1" fill="#1e293b"/>'
                f'<animateTransform attributeName="transform" type="translate" values="0,0;28,-2;0,0" dur="{dur}" repeatCount="indefinite"/>'
                f"</g>"
            )

    # 3. Celestial body (Sun or Crescent Moon with subtle pulse aura)
    if p["celestial"] == "sun":
        sun_x = 136 if phase_key == "morning" else (126 if phase_key == "afternoon" else 140)
        sun_y = 11 if phase_key in ("morning", "evening") else 6
        parts.append(
            f'<rect x="{sun_x - 1}" y="{sun_y - 1}" width="10" height="10" fill="{p["celestial_glow"]}" opacity="0.22">'
            f'<animate attributeName="opacity" values="0.15;0.38;0.15" dur="3.4s" repeatCount="indefinite"/>'
            f"</rect>"
        )
        sun_pixels = [
            "..████..",
            ".██████.",
            "████████",
            "████████",
            "████████",
            "████████",
            ".██████.",
            "..████..",
        ]
        for r, row in enumerate(sun_pixels):
            for c, ch in enumerate(row):
                if ch == "█":
                    parts.append(
                        f'<rect x="{sun_x + c}" y="{sun_y + r}" width="1" height="1" fill="{p["celestial_color"]}"/>'
                    )
    else:
        mx, my = 136, 5
        parts.append(
            f'<rect x="{mx - 1}" y="{my - 1}" width="10" height="10" fill="{p["celestial_glow"]}" opacity="0.12">'
            f'<animate attributeName="opacity" values="0.08;0.22;0.08" dur="4s" repeatCount="indefinite"/>'
            f"</rect>"
        )
        moon_pixels = [
            "..████..",
            ".████...",
            "████....",
            "████....",
            "████....",
            "████....",
            ".████...",
            "..████..",
        ]
        for r, row in enumerate(moon_pixels):
            for c, ch in enumerate(row):
                if ch == "█":
                    parts.append(
                        f'<rect x="{mx + c}" y="{my + r}" width="1" height="1" fill="{p["celestial_color"]}"/>'
                    )

    # 4. Drifting pixel clouds
    parts.append(draw_cloud(86, 7, p["cloud"], "18s", 14))
    parts.append(draw_cloud(110, 12, p["cloud"], "24s", -10))

    # 5. Far pixel ridge (Western Ghats silhouette)
    far_heights = [
        6, 7, 8, 9, 10, 10, 9, 8, 8, 9, 11, 12, 12, 11, 9, 8,
        7, 7, 8, 9, 10, 11, 10, 9, 8, 7, 8, 9, 11, 13, 13, 12,
        10, 9, 8, 8, 9, 10, 10, 9,
    ]
    for i, h in enumerate(far_heights):
        x = i * 4
        parts.append(f'<rect x="{x}" y="{31 - h}" width="4" height="{h}" fill="{p["hill_far"]}"/>')

    # 6. Near pixel hills + campus/city pixel blocks on right
    near_heights = [
        4, 5, 5, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6,
        5, 4, 3, 4, 5, 5, 4, 3, 4, 5, 6, 5, 4, 4, 5, 6,
        5, 4, 4, 5, 6, 5, 4, 4,
    ]
    for i, h in enumerate(near_heights):
        x = i * 4
        parts.append(f'<rect x="{x}" y="{31 - h}" width="4" height="{h}" fill="{p["hill_near"]}"/>')

    buildings = [
        (104, 8, 6), (112, 11, 7), (121, 7, 5), (128, 13, 8), (138, 9, 6), (146, 10, 7),
    ]
    for bx, bh, bw in buildings:
        by = 31 - bh
        parts.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="{p["city"]}"/>')
        if p["windows"]:
            for wy in range(by + 2, 29, 3):
                for wx in range(bx + 1, bx + bw - 1, 2):
                    if (wx + wy) % 3 != 0:
                        if (wx + wy) % 7 == 0:
                            parts.append(
                                f'<rect x="{wx}" y="{wy}" width="1" height="1" fill="#fde047">'
                                f'<animate attributeName="opacity" values="1;0.25;1" dur="4.5s" begin="{(wx % 4)*0.6:.1f}s" repeatCount="indefinite"/>'
                                f"</rect>"
                            )
                        else:
                            parts.append(f'<rect x="{wx}" y="{wy}" width="1" height="1" fill="#fde047"/>')

    # Radio tower antenna + blinking red aviation beacon on tallest building (x=131)
    parts.append(f'<rect x="131" y="15" width="1" height="3" fill="{p["city"]}"/>')
    parts.append(
        '<rect x="131" y="14" width="1" height="1" fill="#ef4444">'
        '<animate attributeName="opacity" values="1;0.1;1" dur="1.6s" repeatCount="indefinite"/>'
        "</rect>"
    )

    # 7. Shimmering pixel water strip (y=31..32)
    parts.append(f'<rect x="0" y="31" width="{gw}" height="2" fill="{p["water"]}"/>')
    for gx in range(8, 154, 14):
        dur = f"{2.4 + (gx % 3) * 0.7:.1f}s"
        parts.append(
            f'<rect x="{gx}" y="31" width="3" height="1" fill="{p["water_glint"]}" opacity="0.45">'
            f'<animate attributeName="opacity" values="0.15;0.75;0.15" dur="{dur}" begin="{(gx % 5)*0.3:.1f}s" repeatCount="indefinite"/>'
            f"</rect>"
        )

    # 8. Crisp Bitmap Pixel Text + blinking pixel terminal cursor
    parts.extend(draw_pixel_text("ITHYAASH", 7, 6, p["title"], p["title_shadow"], scale=1))
    parts.append(
        f'<rect x="56" y="6" width="3" height="7" fill="{p["accent"]}">'
        f'<animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/>'
        f"</rect>"
    )
    parts.extend(draw_pixel_text("AMRITA CCE", 7, 16, p["sub"], p["title_shadow"], scale=1))

    time_str = f"{now_ist.strftime('%H:%M')} IST {p['label']}"
    parts.extend(draw_pixel_text(time_str, 7, 24, p["accent"], p["title_shadow"], scale=1))

    # 9. Bottom Morning (06:00) -> Night (00:00..05:59) 24h Pixel Timeline Bar
    parts.append(f'<rect x="0" y="33" width="{gw}" height="5" fill="#090d16"/>')
    bar_x0 = 26
    bar_w = 108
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
        parts.append(f'<rect x="{bar_x0 + px}" y="35" width="1" height="1" fill="{col}"/>')

    shifted_hr = ((now_ist.hour - 6) % 24) + now_ist.minute / 60.0
    curr_px = bar_x0 + int((shifted_hr / 24.0) * (bar_w - 1))
    parts.append(f'<rect x="{curr_px - 1}" y="34" width="3" height="3" fill="#ffffff"/>')
    parts.append(
        f'<rect x="{curr_px}" y="34" width="1" height="3" fill="{p["accent"]}">'
        f'<animate attributeName="opacity" values="1;0.3;1" dur="1.4s" repeatCount="indefinite"/>'
        f"</rect>"
    )
    for tick_hr in (12, 18, 0):
        t_shifted = (tick_hr - 6) % 24
        tx = bar_x0 + int((t_shifted / 24.0) * (bar_w - 1))
        parts.append(f'<rect x="{tx}" y="36" width="1" height="1" fill="#94a3b8"/>')

    # Pixel Sun on morning end & Moon on night end
    parts.append('<rect x="18" y="34" width="3" height="3" fill="#fbbf24"/>')
    parts.append('<rect x="19" y="35" width="1" height="1" fill="#fef08a"/>')
    parts.append('<rect x="139" y="34" width="2" height="3" fill="#e2e8f0"/>')
    parts.append('<rect x="141" y="34" width="1" height="1" fill="#e2e8f0"/>')
    parts.append('<rect x="141" y="36" width="1" height="1" fill="#e2e8f0"/>')

    return (
        f'<svg width="{gw * scale}" height="{gh * scale}" viewBox="0 0 {gw} {gh}" '
        f'shape-rendering="crispEdges" xmlns="http://www.w3.org/2000/svg" '
        f'role="img" aria-label="Pixel Sky Timeline — {time_str}">\n'
        + "\n".join(parts)
        + "\n</svg>\n"
    )


def main() -> None:
    """Write assets/pixel-sky.svg for the current IST time."""
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(generate_svg(), encoding="utf-8")
    print(f"Wrote {OUT_PATH}")


if __name__ == "__main__":
    main()
