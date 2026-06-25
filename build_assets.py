#!/usr/bin/env python3
"""
Re-runnable builder for thewolfeai GitHub profile assets.
80s amber-CRT throwback. Hand-authored animated SVG (SMIL) — no third-party hero widgets.
Outputs:
  assets/header.svg  -> pixel "DRAKE WOLFE" wordmark, scanlines, sweep, blinking cursor, flicker
  assets/blocks.svg  -> "blocks that fill themselves in" loading-grid animation (Claude-Code vibe)
SMIL animations render as images on GitHub (same mechanism the typing-svg and snake use).
"""
import os, random

OUT = os.path.join(os.path.dirname(__file__), "assets")
os.makedirs(OUT, exist_ok=True)

# ---- palette (orange + black, amber phosphor) ----
BLACK   = "#0A0705"
PANEL   = "#120B04"
AMBER   = "#FF7A00"   # primary orange
AMBER_HI= "#FFB000"   # bright highlight
AMBER_LO= "#7A3A00"   # dim
CREAM   = "#FFE8C2"   # near-white warm

# ---- 5x7 pixel font for the letters we need ----
FONT = {
 "A":["01110","10001","10001","11111","10001","10001","10001"],
 "D":["11110","10001","10001","10001","10001","10001","11110"],
 "E":["11111","10000","10000","11110","10000","10000","11111"],
 "F":["11111","10000","10000","11110","10000","10000","10000"],
 "K":["10001","10010","10100","11000","10100","10010","10001"],
 "L":["10000","10000","10000","10000","10000","10000","11111"],
 "O":["01110","10001","10001","10001","10001","10001","01110"],
 "R":["11110","10001","10001","11110","10100","10010","10001"],
 "W":["10001","10001","10001","10001","10101","11011","10001"],
 " ":["00000","00000","00000","00000","00000","00000","00000"],
}

def pixel_word(word, px, gap, x0, y0, color, idprefix):
    """Return (svg_rects, total_width). Each lit pixel becomes a rect with a tiny staggered fade-in so the word 'boots up'."""
    rects = []
    cx = x0
    order = 0
    cells = []
    for ch in word:
        glyph = FONT[ch]
        for ry, row in enumerate(glyph):
            for rxi, bit in enumerate(row):
                if bit == "1":
                    cells.append((cx + rxi*px, y0 + ry*px))
        cx += (5*px + gap)
    # stagger by x then y for a left-to-right boot sweep
    cells.sort(key=lambda c: (c[0], c[1]))
    n = len(cells)
    for i,(x,y) in enumerate(cells):
        begin = round(0.012*i, 3)
        rects.append(
            f'<rect x="{x}" y="{y}" width="{px-1}" height="{px-1}" rx="0.6" fill="{color}" opacity="0">'
            f'<animate attributeName="opacity" values="0;1" dur="0.18s" begin="{begin}s" fill="freeze"/>'
            f'</rect>'
        )
    total_w = cx - gap - x0
    return "\n".join(rects), total_w

def build_header():
    W, H = 900, 260
    px, gap = 7, 7
    # measure word to center it
    word = "DRAKE WOLFE"
    # width = 11 chars: each 5*px + gap, minus trailing gap
    word_w = len(word)*(5*px+gap) - gap
    x0 = (W - word_w)//2
    y0 = 70
    pixels, _ = pixel_word(word, px, gap, x0, y0, AMBER_HI, "w")

    # scanline pattern (static faint horizontal lines) + one bright animated sweep line
    scan_rows = "".join(
        f'<rect x="0" y="{y}" width="{W}" height="1" fill="{AMBER}" opacity="0.05"/>'
        for y in range(0, H, 4)
    )
    cursor_x = x0 + word_w + 10
    cursor_y = y0
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="DRAKE WOLFE">
  <defs>
    <filter id="glow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="2.2" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <radialGradient id="vig" cx="50%" cy="42%" r="75%">
      <stop offset="0%" stop-color="{PANEL}"/>
      <stop offset="100%" stop-color="{BLACK}"/>
    </radialGradient>
    <linearGradient id="sweep" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{AMBER_HI}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{AMBER_HI}" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="{AMBER_HI}" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <rect width="{W}" height="{H}" fill="url(#vig)"/>
  <rect x="6" y="6" width="{W-12}" height="{H-12}" fill="none" stroke="{AMBER_LO}" stroke-width="1.5" rx="6"/>

  <!-- top status bar -->
  <text x="22" y="34" font-family="'Courier New',monospace" font-size="13" fill="{AMBER_LO}" letter-spacing="2">SYSTEM // ELYSIUM-LABS  v26.06</text>
  <circle cx="{W-58}" cy="29" r="4" fill="{AMBER_LO}"/>
  <circle cx="{W-42}" cy="29" r="4" fill="{AMBER}"/>
  <circle cx="{W-26}" cy="29" r="4" fill="{AMBER_HI}"><animate attributeName="opacity" values="1;0.2;1" dur="1.6s" repeatCount="indefinite"/></circle>

  <!-- pixel wordmark -->
  <g filter="url(#glow)">
    {pixels}
    <!-- blinking cursor block -->
    <rect x="{cursor_x}" y="{cursor_y}" width="{px*3}" height="{px*7}" fill="{AMBER}">
      <animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1s" begin="1.6s" repeatCount="indefinite"/>
    </rect>
  </g>

  <!-- subtitle -->
  <text x="{W//2}" y="172" text-anchor="middle" font-family="'Courier New',monospace" font-size="22" fill="{AMBER}" letter-spacing="6">FOUNDER &amp; CEO</text>
  <text x="{W//2}" y="202" text-anchor="middle" font-family="'Courier New',monospace" font-size="14" fill="{AMBER_LO}" letter-spacing="4">DESIGN-LED AI VENTURE STUDIO</text>

  <!-- scanlines -->
  {scan_rows}
  <!-- bright sweep -->
  <rect x="0" y="0" width="{W}" height="48" fill="url(#sweep)">
    <animate attributeName="y" values="-48;{H}" dur="4.5s" repeatCount="indefinite"/>
  </rect>
  <!-- subtle CRT flicker over everything -->
  <rect width="{W}" height="{H}" fill="{AMBER_HI}" opacity="0">
    <animate attributeName="opacity" values="0;0.015;0;0.02;0" dur="2.3s" repeatCount="indefinite"/>
  </rect>
</svg>'''

def build_blocks():
    """Contribution-style grid where amber blocks fill themselves in, in a looping wave. The 'Claude Code' fill vibe."""
    cols, rows = 30, 7
    cell, gap = 16, 5
    pad = 16
    W = pad*2 + cols*(cell+gap) - gap
    H = pad*2 + rows*(cell+gap) - gap + 26
    rnd = random.Random(7)  # deterministic
    levels = [AMBER_LO, "#B85A00", AMBER, AMBER_HI]
    blocks = []
    for c in range(cols):
        for r in range(rows):
            x = pad + c*(cell+gap)
            y = pad + 26 + r*(cell+gap)
            lvl = rnd.choices([0,1,2,3], weights=[5,4,3,2])[0]
            color = levels[lvl]
            # wave fills by column, repeats forever; idle cells stay dim
            begin = round(c*0.06, 3)
            peak = round(0.25 + lvl*0.22, 3)
            blocks.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{color}" opacity="0.08">'
                f'<animate attributeName="opacity" values="0.08;{peak};0.08" keyTimes="0;0.5;1" '
                f'dur="3.6s" begin="{begin}s" repeatCount="indefinite"/></rect>'
            )
    blocks_svg = "\n".join(blocks)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="building">
  <rect width="{W}" height="{H}" fill="{BLACK}"/>
  <rect x="2" y="2" width="{W-4}" height="{H-4}" fill="none" stroke="{AMBER_LO}" stroke-width="1" rx="6" opacity="0.6"/>
  <text x="{pad}" y="22" font-family="'Courier New',monospace" font-size="13" fill="{AMBER}" letter-spacing="2">&gt; COMPILING_THE_STUDIO<tspan fill="{AMBER_HI}">_</tspan></text>
  {blocks_svg}
</svg>'''

with open(os.path.join(OUT,"header.svg"),"w") as f: f.write(build_header())
with open(os.path.join(OUT,"blocks.svg"),"w") as f: f.write(build_blocks())
print("wrote assets/header.svg and assets/blocks.svg")
print("header bytes:", os.path.getsize(os.path.join(OUT,"header.svg")))
print("blocks bytes:", os.path.getsize(os.path.join(OUT,"blocks.svg")))
