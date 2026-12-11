"""Generate an authentic 8-bit pixel-art Morning-to-Night timeline header SVG (IST)."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = ROOT / "assets" / "pixel-sky.svg"

IST = timezone(timedelta(hours=5, minutes=30))

# 5x7 crisp bitmap pixel font for uppercase letters, digits, and punctuation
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
        "ground": "#145a32",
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
        "ground": "#15803d",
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
        "ground": "#0f172a",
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
        "ground": "#030712",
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


def draw_cloud(x0: int, y0: int, color: str) -> str:
    """Draw a tiny 8-bit pixel cloud."""
    pattern = [
        "....████....",
        "..████████..",
        ".██████████.",
        "████████████",
    ]
    out = []
    for r, row in enumerate(pattern):
        for c, ch in enumerate(row):
            if ch == "█":
                out.append(f'<rect x="{x0 + c}" y="{y0 + r}" width="1" height="1" fill="{color}"/>')
    return "".join(out)


def generate_svg(now_ist: datetime | None = None) -> str:
    """Build the 160x38 pixel-art sky SVG scaled crisply to 960x228."""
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
        (24, 32, p["sky"][3], p["sky"][3]),
    ]
    for y_start, y_end, c1, c2 in band_rows:
        for y in range(y_start, y_end):
            if y == y_end - 1 and c1 != c2:
                # 1-row pixel dither strip
                for x in range(0, gw, 2):
                    parts.append(f'<rect x="{x}" y="{y}" width="1" height="1" fill="{c1}"/>')
                    parts.append(f'<rect x="{x + 1}" y="{y}" width="1" height="1" fill="{c2}"/>')
            else:
                parts.append(f'<rect x="0" y="{y}" width="{gw}" height="1" fill="{c1}"/>')

    # 2. Pixel stars (Evening / Night)
    if p["stars"]:
        stars = [
            (12, 3, True), (24, 6, False), (38, 2, True), (55, 5, False),
            (68, 3, True), (83, 7, False), (96, 4, True), (112, 2, False),
            (121, 8, True), (149, 4, False), (154, 9, True), (7, 10, False),
        ]
        for sx, sy, blink in stars:
            if blink:
                parts.append(
                    f'<rect x="{sx}" y="{sy}" width="1" height="1" fill="#fef08a">'
                    f'<animate attributeName="opacity" values="1;0.2;1" dur="2.6s" begin="{(sx % 5)*0.4:.1f}s" repeatCount="indefinite"/>'
                    f"</rect>"
                )
            else:
                parts.append(f'<rect x="{sx}" y="{sy}" width="1" height="1" fill="#e2e8f0" opacity="0.75"/>')

    # 3. Celestial body (Sun or Crescent Moon) positioned by hour!
    if p["celestial"] == "sun":
        # Sun arc across the right half (x: 118..146, y: 5..14)
        sun_x = 136 if phase_key == "morning" else (126 if phase_key == "afternoon" else 140)
        sun_y = 11 if phase_key in ("morning", "evening") else 6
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
        # Pixel crescent moon at top-right
        mx, my = 136, 5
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

    # 4. Pixel clouds
    parts.append(draw_cloud(94, 7, p["cloud"]))
    parts.append(draw_cloud(114, 12, p["cloud"]))

    # 5. Far pixel ridge (Western Ghats silhouette)
    far_heights = [
        6, 7, 8, 9, 10, 10, 9, 8, 8, 9, 11, 12, 12, 11, 9, 8,
        7, 7, 8, 9, 10, 11, 10, 9, 8, 7, 8, 9, 11, 13, 13, 12,
        10, 9, 8, 8, 9, 10, 10, 9,
    ]
    for i, h in enumerate(far_heights):
        x = i * 4
        parts.append(f'<rect x="{x}" y="{32 - h}" width="4" height="{h}" fill="{p["hill_far"]}"/>')

    # 6. Near pixel hills + campus/city pixel blocks on right
    near_heights = [
        4, 5, 5, 6, 5, 4, 4, 5, 6, 7, 6, 5, 4, 4, 5, 6,
        5, 4, 3, 4, 5, 5, 4, 3, 4, 5, 6, 5, 4, 4, 5, 6,
        5, 4, 4, 5, 6, 5, 4, 4,
    ]
    for i, h in enumerate(near_heights):
        x = i * 4
        parts.append(f'<rect x="{x}" y="{32 - h}" width="4" height="{h}" fill="{p["hill_near"]}"/>')

    # Pixel skyline buildings (right side, x: 102..154)
    buildings = [
        (104, 8, 6), (112, 11, 7), (121, 7, 5), (128, 13, 8), (138, 9, 6), (146, 10, 7)
    ]
    for bx, bh, bw in buildings:
        by = 32 - bh
        parts.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="{p["city"]}"/>')
        if p["windows"]:
            for wy in range(by + 2, 30, 3):
                for wx in range(bx + 1, bx + bw - 1, 2):
                    if (wx + wy) % 3 != 0:
                        parts.append(f'<rect x="{wx}" y="{wy}" width="1" height="1" fill="#fde047"/>')

    # 7. Ground strip
    parts.append(f'<rect x="0" y="31" width="{gw}" height="2" fill="{p["ground"]}"/>')

    # 8. Crisp Bitmap Pixel Text: ITHYAASH & IST timestamp
    parts.extend(draw_pixel_text("ITHYAASH", 7, 6, p["title"], p["title_shadow"], scale=1))
    parts.extend(draw_pixel_text("AMRITA CCE", 7, 16, p["sub"], p["title_shadow"], scale=1))

    time_str = f"{now_ist.strftime('%H:%M')} IST {p['label']}"
    # Right-aligned above timeline or below subtitle
    parts.extend(draw_pixel_text(time_str, 7, 24, p["accent"], p["title_shadow"], scale=1))

    # 9. Bottom Morning-to-Night 24h Pixel Timeline Bar (y: 33..37)
    parts.append(f'<rect x="0" y="33" width="{gw}" height="5" fill="#090d16"/>')
    # Morning (06:00) -> Day -> Dusk -> Night (00:00..05:59) color bar across x: 26..134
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

    # Current IST hour marker on the Morning -> Night 24h bar
    shifted_hr = ((now_ist.hour - 6) % 24) + now_ist.minute / 60.0
    curr_px = bar_x0 + int((shifted_hr / 24.0) * (bar_w - 1))
    parts.append(f'<rect x="{curr_px - 1}" y="34" width="3" height="3" fill="#ffffff"/>')
    parts.append(
        f'<rect x="{curr_px}" y="34" width="1" height="3" fill="{p["accent"]}">'
        f'<animate attributeName="opacity" values="1;0.3;1" dur="1.4s" repeatCount="indefinite"/>'
        f"</rect>"
    )
    # 12:00 / 18:00 / 00:00 tick dots
    for tick_hr in (12, 18, 0):
        t_shifted = (tick_hr - 6) % 24
        tx = bar_x0 + int((t_shifted / 24.0) * (bar_w - 1))
        parts.append(f'<rect x="{tx}" y="36" width="1" height="1" fill="#94a3b8"/>')

    # Mini pixel Sun icon at left (x=18, y=34) & Moon icon at right (x=139, y=34)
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
