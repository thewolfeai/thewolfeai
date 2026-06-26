#!/usr/bin/env python3
"""
Re-runnable builder for thewolfeai GitHub profile assets.
80s amber-CRT throwback. Hand-authored animated SVG (SMIL) — no third-party hero widgets.

Outputs (assets/):
  header.svg    pixel "DRAKE WOLFE" wordmark: boot-in, scanlines, sweep, blinking cursor, flicker
  build.svg     "I BUILD AI" assembled from falling Tetris cubes (loops)
  snake.svg     WHITE snake eating cubes that spell 20 rotating AI / coding words (20 levels)
  langs.svg     custom gold/orange "Most Used Languages" card (real data, animated bars)
  status.svg    SYSTEM STATUS console: typed lines, blinking ONLINE, filling bar
  divider.svg   KITT-style amber scanner bar (section divider)
  press.svg     blinking PRESS START / INSERT COIN arcade banner

SMIL animations render as images on GitHub (same mechanism the typing-svg and snake use).
"""
import os, random, subprocess, json

OUT = os.path.join(os.path.dirname(__file__), "assets")
os.makedirs(OUT, exist_ok=True)

# ---- palette (orange + black, amber phosphor) ----
BLACK   = "#0A0705"
PANEL   = "#120B04"
AMBER   = "#FF7A00"   # primary orange
AMBER_HI= "#FFB000"   # bright gold highlight
AMBER_LO= "#7A3A00"   # dim
GRID    = "#241405"   # faint board grid
CREAM   = "#FFE8C2"   # near-white warm
WHITE   = "#FFFFFF"
GOLDS   = ["#FFC300", "#FFB000", "#FF9500", "#FF7A00", "#E0610A", "#B85400"]

# ---- 5x7 font (hero wordmarks) ----
FONT5 = {
 "A":["01110","10001","10001","11111","10001","10001","10001"],
 "B":["11110","10001","10001","11110","10001","10001","11110"],
 "D":["11110","10001","10001","10001","10001","10001","11110"],
 "E":["11111","10000","10000","11110","10000","10000","11111"],
 "F":["11111","10000","10000","11110","10000","10000","10000"],
 "I":["11111","00100","00100","00100","00100","00100","11111"],
 "K":["10001","10010","10100","11000","10100","10010","10001"],
 "L":["10000","10000","10000","10000","10000","10000","11111"],
 "O":["01110","10001","10001","10001","10001","10001","01110"],
 "R":["11110","10001","10001","11110","10100","10010","10001"],
 "U":["10001","10001","10001","10001","10001","10001","01110"],
 "W":["10001","10001","10001","10001","10101","11011","10001"],
 " ":["00000","00000","00000","00000","00000","00000","00000"],
}

# ---- 3x5 micro font (snake food words) ----
FONT3 = {
 "A":["010","101","111","101","101"],
 "B":["110","101","110","101","110"],
 "C":["011","100","100","100","011"],
 "D":["110","101","101","101","110"],
 "E":["111","100","110","100","111"],
 "F":["111","100","110","100","100"],
 "G":["011","100","101","101","011"],
 "H":["101","101","111","101","101"],
 "I":["111","010","010","010","111"],
 "K":["101","110","100","110","101"],
 "L":["100","100","100","100","111"],
 "M":["101","111","111","101","101"],
 "N":["101","111","111","111","101"],
 "O":["111","101","101","101","111"],
 "P":["110","101","110","100","100"],
 "R":["110","101","110","101","101"],
 "S":["011","100","010","001","110"],
 "T":["111","010","010","010","010"],
 "U":["101","101","101","101","111"],
 "V":["101","101","101","101","010"],
 "Y":["101","101","010","010","010"],
 " ":["000","000","000","000","000"],
}

def esc(s): return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

# ---- 3D extruded cube (depth toward upper-right) — used for ALL bit-block text ----
# each "pixel" becomes a cube with a lit top face, a shaded right face, and a front face,
# so words read as stacked 3D blocks you can see the depth of.
CUBES = [
 ("#FFC300","#FFE27A","#C07400"),
 ("#FFB000","#FFD66B","#B05400"),
 ("#FF9500","#FFC25C","#9A4E00"),
]
def cube(s, d, base, top, side):
    return (f'<polygon points="0,0 {d},{-d} {s+d},{-d} {s},0" fill="{top}"/>'          # top face
            f'<polygon points="{s},0 {s+d},{-d} {s+d},{s-d} {s},{s}" fill="{side}"/>'   # right face
            f'<rect x="0" y="0" width="{s}" height="{s}" fill="{base}"/>'               # front face
            f'<line x1="0" y1="0" x2="{s}" y2="0" stroke="{top}" stroke-width="0.6" opacity="0.55"/>')

# ============================================================ HEADER
def build_header():
    W, H = 900, 260
    px, gap = 7, 7
    word = "DRAKE WOLFE"
    word_w = len(word)*(5*px+gap) - gap
    x0 = (W - word_w)//2
    y0 = 70
    cells = []
    cx = x0
    for ch in word:
        for ry,row in enumerate(FONT5[ch]):
            for rxi,bit in enumerate(row):
                if bit=="1": cells.append((cx+rxi*px, y0+ry*px))
        cx += 5*px+gap
    cells.sort(key=lambda c:(c[0],c[1]))
    pix=[]
    cb=CUBES[1]
    for i,(x,y) in enumerate(cells):
        pix.append(f'<g transform="translate({x},{y})" opacity="0">'
                   f'<animate attributeName="opacity" values="0;1" dur="0.2s" begin="{round(0.012*i,3)}s" fill="freeze"/>'
                   f'{cube(px-1, 3, *cb)}</g>')
    scan = "".join(f'<rect x="0" y="{y}" width="{W}" height="1" fill="{AMBER}" opacity="0.05"/>' for y in range(0,H,4))
    cur_x = x0+word_w+10
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="DRAKE WOLFE">
<defs>
<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="vig" cx="50%" cy="42%" r="75%"><stop offset="0%" stop-color="{PANEL}"/><stop offset="100%" stop-color="{BLACK}"/></radialGradient>
<linearGradient id="sweep" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="{AMBER_HI}" stop-opacity="0"/><stop offset="50%" stop-color="{AMBER_HI}" stop-opacity="0.18"/><stop offset="100%" stop-color="{AMBER_HI}" stop-opacity="0"/></linearGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#vig)"/>
<rect x="6" y="6" width="{W-12}" height="{H-12}" fill="none" stroke="{AMBER_LO}" stroke-width="1.5" rx="6"/>
<text x="22" y="34" font-family="'Courier New',monospace" font-size="13" fill="{AMBER_LO}" letter-spacing="2">SYSTEM // ELYSIUM-LABS  v26.06</text>
<circle cx="{W-58}" cy="29" r="4" fill="{AMBER_LO}"/><circle cx="{W-42}" cy="29" r="4" fill="{AMBER}"/>
<circle cx="{W-26}" cy="29" r="4" fill="{AMBER_HI}"><animate attributeName="opacity" values="1;0.2;1" dur="1.6s" repeatCount="indefinite"/></circle>
<g filter="url(#glow)">
{"".join(pix)}
<rect x="{cur_x}" y="{y0}" width="{px*3}" height="{px*7}" fill="{AMBER}"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1s" begin="1.6s" repeatCount="indefinite"/></rect>
</g>
<text x="{W//2}" y="172" text-anchor="middle" font-family="'Courier New',monospace" font-size="22" fill="{AMBER}" letter-spacing="6">FOUNDER &amp; CEO</text>
<text x="{W//2}" y="202" text-anchor="middle" font-family="'Courier New',monospace" font-size="14" fill="{AMBER_LO}" letter-spacing="4">DESIGN-LED AI VENTURE STUDIO</text>
{scan}
<rect x="0" y="0" width="{W}" height="48" fill="url(#sweep)"><animate attributeName="y" values="-48;{H}" dur="4.5s" repeatCount="indefinite"/></rect>
<rect width="{W}" height="{H}" fill="{AMBER_HI}" opacity="0"><animate attributeName="opacity" values="0;0.015;0;0.02;0" dur="2.3s" repeatCount="indefinite"/></rect>
</svg>'''

# ============================================================ BUILD (Tetris drop -> "I BUILD AI")
def build_build():
    word = "I BUILD AI"
    B, GAP = 13, 4
    adv = 5*B + GAP
    word_w = len(word)*adv - GAP
    PAD = 24; TOP = 46
    W = max(820, word_w + PAD*2)
    H = TOP + 7*B + 40
    x0 = (W - word_w)//2
    y0 = TOP
    # background faint compiling grid
    bg=[]
    bc = W//22
    for c in range(bc):
        for r in range(6):
            bg.append(f'<rect x="{8+c*22}" y="{TOP+r*22}" width="16" height="16" rx="2" fill="{GRID}" opacity="0.5">'
                      f'<animate attributeName="opacity" values="0.12;0.5;0.12" dur="3.4s" begin="{round(c*0.05,3)}s" repeatCount="indefinite"/></rect>')
    cells=[]; cx=x0
    for ch in word:
        for ry,row in enumerate(FONT5[ch]):
            for rxi,bit in enumerate(row):
                if bit=="1": cells.append((cx+rxi*B, y0+ry*B))
        cx += adv
    cells.sort(key=lambda c:(c[0],c[1]))
    N=len(cells); CYCLE=16.0
    blocks=[]
    for i,(x,y) in enumerate(cells):
        # slow, sequential Tetris drop: each cube falls from above and locks into place
        b = round(0.02 + 0.66*(i/max(1,N-1)), 4)   # long staggered build, left -> right
        land = round(b+0.15, 4)                      # ~2.4s slow descent per cube
        settle = round(land+0.018, 4)                # small lock/overshoot
        b2 = round(b+0.004, 4)
        blocks.append(
          f'<g transform="translate({x},{y})" opacity="0">'
          f'<animate attributeName="opacity" values="0;0;1;1;1;0" keyTimes="0;{b};{b2};0.94;0.98;1" dur="{CYCLE}s" repeatCount="indefinite"/>'
          f'<animateTransform attributeName="transform" type="translate" additive="sum" values="0 -520;0 -520;0 7;0 0;0 0;0 -520" keyTimes="0;{b};{land};{settle};0.94;1" '
          f'calcMode="spline" keySplines="0 0 1 1;0.42 0 0.85 1;0.3 0 0.35 1;0 0 1 1;0.5 0 1 1" dur="{CYCLE}s" repeatCount="indefinite"/>'
          f'{cube(B-2, 4, *CUBES[1])}'
          f'</g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="I BUILD AI">
<defs><filter id="bglow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="1.4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
<rect width="{W}" height="{H}" fill="{BLACK}"/>
<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="6" fill="none" stroke="{AMBER_LO}" stroke-width="1" opacity="0.6"/>
<text x="{PAD}" y="30" font-family="'Courier New',monospace" font-size="13" fill="{AMBER}" letter-spacing="2">&gt; ./build.sh  <tspan fill="{AMBER_LO}">// compiling the studio</tspan><tspan fill="{AMBER_HI}">_</tspan></text>
{"".join(bg)}
<g filter="url(#bglow)">{"".join(blocks)}</g>
</svg>'''

# ============================================================ SNAKE (white) eats 20 word-levels
WORDS = ["AI","CODE","BUILD","SHIP","DEBUG","DEPLOY","MODEL","AGENT","PROMPT","NEURAL",
         "PYTHON","COMMIT","MERGE","STACK","TOKEN","VECTOR","TRAIN","INFER","SCALE","LOGIC"]

def build_snake():
    COLS, ROWS, CELL, PAD, TOP = 28, 7, 18, 16, 34
    W = PAD*2 + COLS*CELL
    H = PAD*2 + TOP + ROWS*CELL
    LV = len(WORDS)
    rng = random.Random(11)
    def gx(c): return PAD + c*CELL + CELL//2
    def gy(r): return PAD + TOP + r*CELL + CELL//2
    # lay out each word's lit cubes (3x5 font, board rows 1..5)
    food_by_word=[]
    for word in WORDS:
        wcols = sum(4 for _ in word) - 1
        start = (COLS - wcols)//2
        cells=[]; col=start
        for ch in word:
            for ry,row in enumerate(FONT3[ch]):
                for rxi,bit in enumerate(row):
                    if bit=="1": cells.append((col+rxi, 1+ry))
            col += 4
        food_by_word.append(cells)
    # ONE long, slow, wandering path that hunts and eats every cube, word by word
    def steps(a,bb):
        (x,y)=a; (tx,ty)=bb; out=[]
        def mx():
            nonlocal x
            while x!=tx: x += 1 if tx>x else -1; out.append((x,y))
        def my():
            nonlocal y
            while y!=ty: y += 1 if ty>y else -1; out.append((x,y))
        if rng.random()<0.5: mx(); my()
        else: my(); mx()
        return out
    cur=(0,3); path=[cur]
    eat={}; win_start=[]
    for w,cells in enumerate(food_by_word):
        win_start.append(len(path)-1)              # word w lights up here
        remaining=list(range(len(cells))); p=cur; order=[]
        while remaining:                            # greedy nearest-neighbour = organic, almost-random route
            nxt=min(remaining, key=lambda i: abs(cells[i][0]-p[0])+abs(cells[i][1]-p[1]))
            order.append(nxt); remaining.remove(nxt); p=cells[nxt]
        for fi in order:
            for s in steps(cur, cells[fi]): path.append(s)
            eat[(w,fi)] = len(path)-1               # cube eaten when head arrives
            cur = cells[fi]
    for s in steps(cur,(0,3)): path.append(s)       # return to start -> seamless loop
    win_start.append(len(path)-1)
    T=len(path)
    CELL_TIME=0.13                                  # slow + methodical (~0.13s per cell)
    MASTER=round(T*CELL_TIME,2)
    pathd = "M " + " L ".join(f"{gx(c)} {gy(r)}" for (c,r) in path)
    grid="".join(
        f'<rect x="{PAD+c*CELL+2}" y="{PAD+TOP+r*CELL+2}" width="{CELL-4}" height="{CELL-4}" rx="2" fill="{GRID}" opacity="0.4"/>'
        for c in range(COLS) for r in range(ROWS))
    food=[]; labels=[]
    for w,cells in enumerate(food_by_word):
        appear = round(win_start[w]/T, 6)
        dend   = round(win_start[w+1]/T, 6)
        for fi,(c,r) in enumerate(cells):
            eaten = round(eat[(w,fi)]/T, 6)
            x=PAD+c*CELL+2; y=PAD+TOP+r*CELL+2; cb=CUBES[(c+r)%3]
            food.append(
              f'<g transform="translate({x},{y})" opacity="0">'
              f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;{appear};{appear};{eaten};{eaten};1" dur="{MASTER}s" repeatCount="indefinite"/>'
              f'{cube(CELL-4, 5, *cb)}</g>')
        labels.append(
          f'<text x="{W//2}" y="{PAD+22}" text-anchor="middle" font-family="\'Courier New\',monospace" font-size="14" fill="{AMBER_HI}" letter-spacing="3" opacity="0">'
          f'LVL {w+1:02d}/{LV} — {WORDS[w]}'
          f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;{appear};{round(appear+0.0005,6)};{round(dend-0.0005,6)};{dend};1" dur="{MASTER}s" repeatCount="indefinite"/></text>')
    NSEG=10; segs=[]
    for k in range(NSEG):
        t=k/(NSEG-1)
        col = WHITE if k==0 else (CREAM if k>=NSEG-2 else "#F4F4F4")
        op = round(1.0-0.6*t, 3)
        s = CELL-4 - int(k*0.4)
        begin = round(k*CELL_TIME, 3)               # trails head by k cells
        glow = ' filter="url(#shglow)"' if k==0 else ''
        segs.append(
          f'<g{glow}><rect x="{-s//2}" y="{-s//2}" width="{s}" height="{s}" rx="3" fill="{col}" opacity="{op}">'
          f'<animateMotion path="{pathd}" dur="{MASTER}s" begin="{begin}s" repeatCount="indefinite"/></rect></g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="white snake eats cubes that spell AI and coding words across 20 levels">
<defs><filter id="shglow" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="2.4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
<rect width="{W}" height="{H}" fill="{BLACK}"/>
<rect x="2" y="2" width="{W-4}" height="{H-4}" rx="6" fill="none" stroke="{AMBER_LO}" stroke-width="1" opacity="0.6"/>
<text x="{PAD}" y="{PAD+22}" font-family="'Courier New',monospace" font-size="13" fill="{AMBER_LO}" letter-spacing="2">&gt; SNAKE.EXE</text>
{grid}
{"".join(food)}
{"".join(segs)}
{"".join(labels)}
</svg>'''

# ============================================================ LANGS (custom gold/orange card)
def fetch_langs():
    try:
        repos=json.loads(subprocess.check_output(["gh","api","users/thewolfeai/repos?per_page=100"],text=True))
        tot={}
        for rp in repos:
            if rp.get("fork") or rp["name"]=="thewolfeai": continue
            d=json.loads(subprocess.check_output(["gh","api",f"repos/thewolfeai/{rp['name']}/languages"],text=True))
            for k,v in d.items(): tot[k]=tot.get(k,0)+v
        if not tot: raise ValueError("empty")
        return tot
    except Exception as e:
        return {"TypeScript":150536,"JavaScript":45012,"CSS":16779,"HTML":7680}

def build_langs():
    tot=fetch_langs()
    items=sorted(tot.items(), key=lambda x:-x[1])[:5]
    s=sum(v for _,v in items) or 1
    W,H=440,210; PAD=20
    barY=64; barW=W-PAD*2; barH=16
    bar=[]; legend=[]; x=PAD; lx=PAD; ly=104
    for i,(name,val) in enumerate(items):
        frac=val/s; w=round(barW*frac,2); col=GOLDS[i%len(GOLDS)]
        bar.append(f'<rect x="{x}" y="{barY}" width="0" height="{barH}" fill="{col}">'
                   f'<animate attributeName="width" values="0;{w}" dur="0.9s" begin="{round(0.12*i,3)}s" fill="freeze" calcMode="spline" keySplines="0.2 0.7 0.2 1"/></rect>')
        x=round(x+w,2)
        col_i=i//3; row_i=i%3
        gx=PAD + col_i*210; gy=ly + row_i*30
        legend.append(
          f'<g opacity="0"><animate attributeName="opacity" values="0;1" dur="0.4s" begin="{round(0.3+0.1*i,3)}s" fill="freeze"/>'
          f'<rect x="{gx}" y="{gy-10}" width="11" height="11" rx="2" fill="{col}"/>'
          f'<text x="{gx+18}" y="{gy}" font-family="\'Courier New\',monospace" font-size="13" fill="{CREAM}">{esc(name)} <tspan fill="{AMBER_LO}">{frac*100:.1f}%</tspan></text></g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="most used languages">
<rect width="{W}" height="{H}" rx="8" fill="{BLACK}"/>
<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="8" fill="none" stroke="{AMBER_LO}" stroke-width="1"/>
<text x="{PAD}" y="36" font-family="'Courier New',monospace" font-size="16" fill="{AMBER_HI}" letter-spacing="2">// MOST USED LANGUAGES</text>
<rect x="{PAD}" y="{barY}" width="{barW}" height="{barH}" rx="3" fill="{PANEL}"/>
<g>{"".join(bar)}</g>
<rect x="{PAD}" y="{barY}" width="{barW}" height="{barH}" rx="3" fill="none" stroke="{AMBER_LO}" stroke-width="0.75"/>
{"".join(legend)}
</svg>'''

# ============================================================ STATUS console
def build_status():
    W,H=440,210; PAD=18
    lines=[("UPTIME","12y strategy + ∞ build"),
           ("FOCUS","shipping enterprise AI"),
           ("STACK","TS · Py · Swift · Supabase"),
           ("OUTPUT","production, not prototypes")]
    rows=[]
    for i,(k,v) in enumerate(lines):
        y=70+i*24
        rows.append(f'<text x="{PAD}" y="{y}" font-family="\'Courier New\',monospace" font-size="13" fill="{AMBER}" opacity="0">'
                    f'{k}{"."*(8-len(k))}: <tspan fill="{CREAM}">{esc(v)}</tspan>'
                    f'<animate attributeName="opacity" values="0;1" dur="0.3s" begin="{round(0.4+0.35*i,3)}s" fill="freeze"/></text>')
    # filling bar
    bx,by,bw=PAD,178,W-PAD*2-70
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="system status">
<rect width="{W}" height="{H}" rx="8" fill="{BLACK}"/>
<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="8" fill="none" stroke="{AMBER_LO}" stroke-width="1"/>
<text x="{PAD}" y="34" font-family="'Courier New',monospace" font-size="16" fill="{AMBER_HI}" letter-spacing="2">// SYSTEM STATUS</text>
<circle cx="{W-PAD-8}" cy="29" r="5" fill="#39FF6A" opacity="0.9"><animate attributeName="opacity" values="1;0.2;1" dur="1.4s" repeatCount="indefinite"/></circle>
<text x="{W-PAD-20}" y="34" text-anchor="end" font-family="'Courier New',monospace" font-size="12" fill="{AMBER}">ONLINE</text>
{"".join(rows)}
<text x="{bx}" y="{by+12}" font-family="'Courier New',monospace" font-size="12" fill="{AMBER_LO}">LOAD</text>
<rect x="{bx+44}" y="{by}" width="{bw}" height="12" rx="2" fill="{PANEL}" stroke="{AMBER_LO}" stroke-width="0.5"/>
<rect x="{bx+44}" y="{by}" width="0" height="12" rx="2" fill="{AMBER}"><animate attributeName="width" values="0;{round(bw*0.86)}" dur="1.4s" begin="1.8s" fill="freeze" calcMode="spline" keySplines="0.2 0.7 0.2 1"/></rect>
<text x="{bx+44+bw+8}" y="{by+11}" font-family="'Courier New',monospace" font-size="12" fill="{AMBER_HI}">86%</text>
</svg>'''

# ============================================================ DIVIDER (KITT scanner)
def build_divider():
    W,H=900,16; n=44; cw=W/n
    sq=[]
    for c in range(n):
        x=round(c*cw+1,2)
        sq.append(f'<rect x="{x}" y="3" width="{round(cw-3,2)}" height="10" rx="2" fill="{AMBER}" opacity="0.15">'
                  f'<animate attributeName="opacity" values="0.15;1;0.15" keyTimes="0;0.5;1" dur="2.6s" begin="{round(c*0.045,3)}s" repeatCount="indefinite"/>'
                  f'<animate attributeName="fill" values="{AMBER_LO};{AMBER_HI};{AMBER_LO}" dur="2.6s" begin="{round(c*0.045,3)}s" repeatCount="indefinite"/></rect>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="divider"><rect width="{W}" height="{H}" fill="{BLACK}"/>{"".join(sq)}</svg>'

# ============================================================ PRESS START
def build_press():
    W,H=440,72
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="press start">
<rect width="{W}" height="{H}" rx="6" fill="{BLACK}"/>
<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="6" fill="none" stroke="{AMBER_LO}" stroke-width="1"/>
<text x="{W//2}" y="34" text-anchor="middle" font-family="'Courier New',monospace" font-size="22" font-weight="bold" fill="{AMBER_HI}" letter-spacing="4">&#9654; PRESS START
<animate attributeName="opacity" values="1;1;0.15;0.15" keyTimes="0;0.5;0.55;1" dur="1.1s" repeatCount="indefinite"/></text>
<text x="{W//2}" y="56" text-anchor="middle" font-family="'Courier New',monospace" font-size="12" fill="{AMBER_LO}" letter-spacing="3">INSERT COIN TO COLLABORATE</text>
</svg>'''

# ============================================================ write all
ASSETS = {
 "header.svg": build_header, "build.svg": build_build, "snake.svg": build_snake,
 "langs.svg": build_langs, "status.svg": build_status, "divider.svg": build_divider, "press.svg": build_press,
}
for fn,fxn in ASSETS.items():
    with open(os.path.join(OUT,fn),"w") as f: f.write(fxn())
    print(f"wrote assets/{fn}  ({os.path.getsize(os.path.join(OUT,fn))} bytes)")
