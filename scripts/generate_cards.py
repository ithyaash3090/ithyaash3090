"""Generate bespoke Swiss-schematic / hardware-console SVG cards for ithyaash3090."""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"

THEMES = {
    "dark": {
        "bg": "#0b0f14",
        "surface": "#10161e",
        "surface_alt": "#161e29",
        "border": "#232c38",
        "border_strong": "#323f50",
        "crosshair": "#475569",
        "grid": "#18202b",
        "title": "#f8fafc",
        "text": "#cbd5e1",
        "muted": "#7c8b9e",
        "green": "#10b981",
        "cyan": "#38bdf8",
        "amber": "#f59e0b",
        "violet": "#a78bfa",
        "tag_bg": "#151c26",
    },
    "light": {
        "bg": "#f8fafc",
        "surface": "#ffffff",
        "surface_alt": "#f1f5f9",
        "border": "#dbe2ea",
        "border_strong": "#cbd5e1",
        "crosshair": "#94a3b8",
        "grid": "#eef2f6",
        "title": "#0f172a",
        "text": "#334155",
        "muted": "#64748b",
        "green": "#059669",
        "cyan": "#0284c7",
        "amber": "#d97706",
        "violet": "#7c3aed",
        "tag_bg": "#f1f5f9",
    },
}


def crosshairs(w: int, h: int, color: str, inset: int = 12) -> str:
    """Return crisp corner registration marks."""
    pts = [
        (inset, inset),
        (w - inset, inset),
        (inset, h - inset),
        (w - inset, h - inset),
    ]
    lines = []
    for x, y in pts:
        lines.append(
            f'<line x1="{x - 4}" y1="{y}" x2="{x + 4}" y2="{y}" stroke="{color}" stroke-width="1"/>'
            f'<line x1="{x}" y1="{y - 4}" x2="{x}" y2="{y + 4}" stroke="{color}" stroke-width="1"/>'
        )
    return "".join(lines)


def render_header(theme: str) -> str:
    """Render the bespoke animated telemetry/console hero SVG."""
    t = THEMES[theme]
    w, h = 900, 210

    # Animated acoustic bars in the right telemetry scope
    bars = [
        (598, 22, 0.0),
        (607, 38, 0.2),
        (616, 52, 0.4),
        (625, 30, 0.1),
        (634, 62, 0.5),
        (643, 44, 0.3),
        (652, 26, 0.6),
        (661, 56, 0.25),
        (670, 34, 0.45),
        (679, 18, 0.15),
    ]
    bar_svg = []
    for x, bh, delay in bars:
        y = 132 - bh // 2
        bar_svg.append(
            f'<rect x="{x}" y="{y}" width="4" height="{bh}" rx="1" fill="{t["cyan"]}" opacity="0.72">'
            f'<animate attributeName="height" values="{bh};{max(10, int(bh*0.55))};{min(68, int(bh*1.25))};{bh}" dur="2.8s" begin="{delay}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{y};{132 - max(10, int(bh*0.55))//2};{132 - min(68, int(bh*1.25))//2};{y}" dur="2.8s" begin="{delay}s" repeatCount="indefinite"/>'
            f"</rect>"
        )

    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ithyaash — Local-First AI and Systems">
  <defs>
    <pattern id="grid-{theme}" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="{t['grid']}" stroke-width="0.8"/>
    </pattern>
    <linearGradient id="traceGrad-{theme}" x1="704" y1="95" x2="862" y2="95" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['green']}" stop-opacity="0.15"/>
      <stop offset="55%" stop-color="{t['green']}" stop-opacity="1"/>
      <stop offset="100%" stop-color="{t['cyan']}" stop-opacity="1"/>
    </linearGradient>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; }}
      @keyframes pulseDot {{
        0%, 100% {{ opacity: 1; transform: scale(1); }}
        50% {{ opacity: 0.35; transform: scale(0.85); }}
      }}
      @keyframes scanSweep {{
        0% {{ transform: translateX(0px); opacity: 0; }}
        15% {{ opacity: 0.65; }}
        85% {{ opacity: 0.65; }}
        100% {{ transform: translateX(276px); opacity: 0; }}
      }}
      .live-dot {{ animation: pulseDot 2.2s ease-in-out infinite; transform-origin: 48px 37px; }}
      .scanner {{ animation: scanSweep 4.2s linear infinite; }}
    </style>
  </defs>

  <!-- Outer Frame -->
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="10" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.5"/>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="10" fill="url(#grid-{theme})" opacity="0.85"/>
  {crosshairs(w, h, t['crosshair'], 14)}

  <!-- Top Telemetry Strip -->
  <circle class="live-dot" cx="48" cy="37" r="3.5" fill="{t['green']}"/>
  <text x="60" y="40.5" class="mono" fill="{t['muted']}" font-size="11" font-weight="600" letter-spacing="1.2">AMRITA CCE  //  COIMBATORE  //  11.0168° N, 76.9558° E</text>
  <line x1="36" y1="53" x2="554" y2="53" stroke="{t['border']}" stroke-width="1"/>

  <!-- Primary Identity -->
  <text x="36" y="102" class="sans" fill="{t['title']}" font-size="42" font-weight="800" letter-spacing="-1">Ithyaash</text>
  <text x="218" y="102" class="mono" fill="{t['muted']}" font-size="15" font-weight="500">/ ithyaash3090</text>

  <text x="36" y="133" class="sans" fill="{t['text']}" font-size="15.5" font-weight="400">
    Building local-first AI, biometric security &amp; clinical ML systems.
  </text>

  <!-- Bottom Index Strip (No SaaS pills — clean monospace specs) -->
  <line x1="36" y1="156" x2="554" y2="156" stroke="{t['border']}" stroke-width="1"/>
  <text x="36" y="178" class="mono" fill="{t['green']}" font-size="11.5" font-weight="700">01</text>
  <text x="57" y="178" class="mono" fill="{t['muted']}" font-size="11.5">BIOMETRIC AUTH</text>
  <text x="182" y="178" class="mono" fill="{t['cyan']}" font-size="11.5" font-weight="700">02</text>
  <text x="203" y="178" class="mono" fill="{t['muted']}" font-size="11.5">ICU TIME-SERIES</text>
  <text x="336" y="178" class="mono" fill="{t['amber']}" font-size="11.5" font-weight="700">03</text>
  <text x="357" y="178" class="mono" fill="{t['muted']}" font-size="11.5">OCR + ARCFACE</text>
  <text x="470" y="178" class="mono" fill="{t['violet']}" font-size="11.5" font-weight="700">04</text>
  <text x="491" y="178" class="mono" fill="{t['muted']}" font-size="11.5">NEXT.JS</text>

  <!-- Right Panel: Live Signal & Acoustic Scope -->
  <rect x="576" y="26" width="292" height="158" rx="8" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="590" y="45" class="mono" fill="{t['muted']}" font-size="10" font-weight="600" letter-spacing="1">SIGNAL.TRACE // AUDIO + ICU</text>
  <text x="854" y="45" class="mono" fill="{t['green']}" font-size="10" font-weight="700" text-anchor="end">LOCAL CPU</text>
  <line x1="576" y1="54" x2="868" y2="54" stroke="{t['border']}" stroke-width="1"/>

  <!-- Scope baseline -->
  <line x1="588" y1="132" x2="856" y2="132" stroke="{t['border']}" stroke-width="1" stroke-dasharray="2 3"/>

  <!-- Animated Acoustic Bars (left half of scope) -->
  {''.join(bar_svg)}

  <!-- Clinical / Ventilator Waveform (right half of scope) -->
  <path d="M 696 132 L 716 132 L 724 124 L 730 138 L 738 82 L 746 148 L 754 120 L 764 132 L 786 132 L 796 106 L 806 136 L 814 96 L 824 142 L 832 132 L 856 132"
        stroke="url(#traceGrad-{theme})" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
  <circle cx="856" cy="132" r="3" fill="{t['cyan']}"/>

  <!-- Sweeping vertical scanner line -->
  <line class="scanner" x1="584" y1="58" x2="584" y2="178" stroke="{t['green']}" stroke-width="1" stroke-opacity="0.45"/>

  <text x="590" y="173" class="mono" fill="{t['muted']}" font-size="9.5">ECAPA-TDNN  •  AUROC 0.9376  •  ICAO-9303</text>
</svg>
"""


def render_project_card(
    theme: str,
    index: str,
    domain: str,
    title: str,
    subtitle: str,
    metric: str,
    stack: list[str],
    accent_key: str,
    graphic_svg: str,
) -> str:
    """Render one 440x182 clickable Swiss-schematic project card."""
    t = THEMES[theme]
    accent = t[accent_key]
    w, h = 440, 182

    stack_svg = []
    sx = 22
    for item in stack:
        tw = max(44, len(item) * 7 + 16)
        stack_svg.append(
            f'<rect x="{sx}" y="138" width="{tw}" height="22" rx="4" fill="{t["tag_bg"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<text x="{sx + tw / 2:.1f}" y="152.5" class="mono" fill="{t["text"]}" font-size="10.5" font-weight="600" text-anchor="middle">{html.escape(item)}</text>'
        )
        sx += tw + 7

    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{html.escape(title)}">
  <defs>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; }}
    </style>
  </defs>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="10" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.5"/>
  <!-- Left vertical accent bar -->
  <rect x="1" y="18" width="3" height="36" rx="1.5" fill="{accent}"/>

  <!-- Header row -->
  <text x="22" y="30" class="mono" fill="{accent}" font-size="10.5" font-weight="700" letter-spacing="1">{html.escape(index)} // {html.escape(domain)}</text>
  <rect x="306" y="16" width="114" height="20" rx="4" fill="{t['surface_alt']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="363" y="29.5" class="mono" fill="{t['text']}" font-size="10" font-weight="700" text-anchor="middle">{html.escape(metric)}</text>

  <!-- Title & Description -->
  <text x="22" y="60" class="sans" fill="{t['title']}" font-size="18.5" font-weight="700" letter-spacing="-0.3">{html.escape(title)}</text>
  <text x="22" y="84" class="sans" fill="{t['text']}" font-size="12.5">{html.escape(subtitle[0])}</text>
  <text x="22" y="102" class="sans" fill="{t['muted']}" font-size="12.5">{html.escape(subtitle[1])}</text>

  <!-- Domain Mini-Graphic (right side) -->
  {graphic_svg}

  <!-- Tech Tags -->
  {''.join(stack_svg)}
</svg>
"""


def build_all() -> None:
    """Build all theme-aware SVG assets."""
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        t = THEMES[theme]
        (ASSETS_DIR / f"header-{theme}.svg").write_text(render_header(theme), encoding="utf-8")

        # 01 Voice Auth mini graphic: frequency bars + lock node
        voice_g = (
            f'<g opacity="0.9">'
            f'<rect x="344" y="60" width="76" height="58" rx="6" fill="{t["surface_alt"]}" stroke="{t["border"]}"/>'
            f'<rect x="357" y="86" width="4" height="16" rx="1" fill="{t["cyan"]}" opacity="0.6"/>'
            f'<rect x="365" y="76" width="4" height="28" rx="1" fill="{t["cyan"]}" opacity="0.85"/>'
            f'<rect x="373" y="69" width="4" height="40" rx="1" fill="{t["green"]}"/>'
            f'<rect x="381" y="79" width="4" height="24" rx="1" fill="{t["cyan"]}" opacity="0.9"/>'
            f'<rect x="389" y="73" width="4" height="34" rx="1" fill="{t["green"]}"/>'
            f'<rect x="397" y="83" width="4" height="18" rx="1" fill="{t["cyan"]}" opacity="0.7"/>'
            f'<rect x="405" y="88" width="4" height="10" rx="1" fill="{t["cyan"]}" opacity="0.45"/>'
            f"</g>"
        )
        (ASSETS_DIR / f"card-voice-{theme}.svg").write_text(
            render_project_card(
                theme,
                "01",
                "BIOMETRICS",
                "Voice-Authentication",
                ("Offline Windows 11 (Win + L) logon engine", "Vosk passphrase + ECAPA-TDNN + liveness"),
                "RELEASE v3.0.0",
                ["Python", "C#", "C++", "ONNX"],
                "green",
                voice_g,
            ),
            encoding="utf-8",
        )

        # 02 Ventilator mini graphic: ICU pressure/SpO2 trace
        vent_g = (
            f'<g opacity="0.95">'
            f'<rect x="344" y="60" width="76" height="58" rx="6" fill="{t["surface_alt"]}" stroke="{t["border"]}"/>'
            f'<line x1="350" y1="98" x2="414" y2="98" stroke="{t["border"]}" stroke-dasharray="2 2"/>'
            f'<path d="M350 98 L360 98 L366 75 L373 105 L380 86 L388 98 L397 72 L404 102 L413 94" stroke="{t["cyan"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
            f'<circle cx="413" cy="94" r="2.5" fill="{t["green"]}"/>'
            f"</g>"
        )
        (ASSETS_DIR / f"card-ventilator-{theme}.svg").write_text(
            render_project_card(
                theme,
                "02",
                "CLINICAL ML",
                "MIMIC-IV Adaptive Ventilator",
                ("ICU deterioration forecasting + bounded control", "GroupKFold k=5 · 3.83h average lead time"),
                "0.9376 AUROC",
                ["Python", "XGBoost", "LightGBM", "JS"],
                "cyan",
                vent_g,
            ),
            encoding="utf-8",
        )

        # 03 Identity mini graphic: MRZ passport scan lines
        id_g = (
            f'<g opacity="0.95">'
            f'<rect x="344" y="60" width="76" height="58" rx="6" fill="{t["surface_alt"]}" stroke="{t["border"]}"/>'
            f'<rect x="352" y="68" width="16" height="20" rx="2" fill="none" stroke="{t["amber"]}" stroke-width="1.2"/>'
            f'<circle cx="360" cy="75" r="3" fill="{t["amber"]}" opacity="0.8"/>'
            f'<line x1="374" y1="72" x2="410" y2="72" stroke="{t["text"]}" stroke-width="1.5" opacity="0.6"/>'
            f'<line x1="374" y1="79" x2="404" y2="79" stroke="{t["muted"]}" stroke-width="1.5" opacity="0.6"/>'
            f'<text x="352" y="100" class="mono" fill="{t["amber"]}" font-size="8.5" font-weight="700">P&lt;IND&lt;&lt;MRZ</text>'
            f'<text x="352" y="110" class="mono" fill="{t["muted"]}" font-size="8">9303 CHECK</text>'
            f"</g>"
        )
        (ASSETS_DIR / f"card-identity-{theme}.svg").write_text(
            render_project_card(
                theme,
                "03",
                "VISION & OCR",
                "Fake Identity Detector",
                ("Local passport MRZ & ID verification", "ICAO 9303 check-digits, ELA & ArcFace"),
                "4 ★  FASTAPI",
                ["Python", "FastAPI", "Streamlit", "OpenCV"],
                "amber",
                id_g,
            ),
            encoding="utf-8",
        )

        # 04 Intel IoT Club mini graphic: modular UI wireframe
        iot_g = (
            f'<g opacity="0.95">'
            f'<rect x="344" y="60" width="76" height="58" rx="6" fill="{t["surface_alt"]}" stroke="{t["border"]}"/>'
            f'<rect x="352" y="68" width="60" height="8" rx="2" fill="{t["violet"]}" opacity="0.7"/>'
            f'<rect x="352" y="81" width="27" height="28" rx="3" fill="none" stroke="{t["border_strong"]}" stroke-width="1.2"/>'
            f'<rect x="385" y="81" width="27" height="12" rx="2" fill="{t["cyan"]}" opacity="0.35"/>'
            f'<rect x="385" y="97" width="27" height="12" rx="2" fill="none" stroke="{t["border_strong"]}" stroke-width="1.2"/>'
            f"</g>"
        )
        (ASSETS_DIR / f"card-iot-{theme}.svg").write_text(
            render_project_card(
                theme,
                "04",
                "WEB & CLUB",
                "Intel IoT Club Website",
                ("Amrita Intel IoT Club platform engineering", "Bundle-budgeted Next.js + Playwright QA"),
                "NEXT.JS 16",
                ["TypeScript", "Next.js", "React", "Tailwind"],
                "violet",
                iot_g,
            ),
            encoding="utf-8",
        )

    print("Generated bespoke header and 4 project bento card pairs (dark + light).")


if __name__ == "__main__":
    build_all()
