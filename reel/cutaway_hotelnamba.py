# Cutaway for osaka-hotel-near-namba-which-namba (brain/hotels/osaka-kyoto-hotels.md, Ling 27 Dec 08:55: every city its
# own worry + own drawing). Top-down schematic of the Namba area (north up, NOT to scale, no street names invented):
# the four stations called Namba, the airport train arriving at only one (Nankai Namba), the walk to the others with
# suitcases, the map search "Namba" (4 pins) vs "Nankai Namba" (1 pin), then a hotel tower right above that station.
# Facts: four stations named Namba (Nankai Namba, Osaka Metro Namba, Kintetsu/Hanshin Osaka-Namba, JR Namba); the
# Nankai airport line ends at Nankai Namba; Swissotel Nankai Osaka sits above Nankai Namba (osaka-info.jp / swissotel,
# read 27 Dec, osaka-kyoto-hotels.md). No walking minutes shown (none checked). No logos, no hotel photos.
# Beats (scene time): 0-0.5 map pops · 0.4-1.1 search "Namba" types · 1.1-3.1 four pins pop, chip 1 -> 4
# · 3.3-5.8 plain blue airport train runs up the track into Nankai Namba · 5.9 green ring, others grey, chip "airport train: 1"
# · 6.1-8.4 suitcase walker follows the dashed underground walk west · 7.6 LONG WALK stamp (red)
# · 9.0-10.4 search clears and types "Nankai Namba", 3 pins drop away · 11.0-12.3 hotel tower rises over Nankai Namba
# · 12.4-13.4 lift arrow climbs from the platform into the tower · 13.0 RIGHT ABOVE stamp (green) · to 15.0
import math
import cutkit as K
from cutkit import W, H, seg, ease, back, lerp, rrect, text, disc, TWO_PI

PAPER = (0.96, 0.94, 0.89); ROAD = (1, 1, 1); BLOCK = (0.88, 0.85, 0.79); GREY = (0.62, 0.62, 0.64)
TRAIN = (0.16, 0.30, 0.66)
ST = {   # name lines, centre, line colour (schematic positions only)
    'metro':    (("METRO", "NAMBA"), (640, 770), (0.80, 0.20, 0.25)),
    'kintetsu': (("KINTETSU", "NAMBA"), (400, 850), (0.88, 0.48, 0.16)),
    'jr':       (("JR", "NAMBA"), (170, 960), (0.12, 0.55, 0.85)),
    'nankai':   (("NANKAI", "NAMBA"), (660, 1010), (0.20, 0.52, 0.36)),
}
ORDER = ['metro', 'kintetsu', 'jr', 'nankai']
TRACK = [(880, 1190), (800, 1120), (700, 1060)]

def draw_bg(c):
    c.set_source_rgb(0.93, 0.91, 0.86); c.paint()

def mapbase(c, a=1.0):
    c.set_source_rgba(*PAPER, a); rrect(c, 40, 680, W - 80, 520, 40); c.fill()
    c.save(); rrect(c, 40, 680, W - 80, 520, 40); c.clip()
    for (x, y, w, h) in [(70, 700, 220, 150), (330, 700, 230, 60), (700, 700, 300, 40), (80, 1040, 200, 140), (300, 920, 230, 120),
                         (760, 820, 240, 120), (460, 1100, 140, 90), (840, 980, 160, 70)]:
        c.set_source_rgba(*BLOCK, a); rrect(c, x, y, w, h, 14); c.fill()
    c.set_source_rgba(*ROAD, a); c.set_line_width(26)
    for (x0, y0, x1, y1) in [(40, 880, W - 40, 880), (40, 790, W - 40, 790), (560, 680, 560, 1200), (300, 680, 300, 1200), (740, 680, 740, 1200)]:
        c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    # canal strip (north edge)
    c.set_source_rgba(0.55, 0.75, 0.88, 0.8 * a); c.rectangle(40, 680, W - 80, 22); c.fill()
    # airport railway track from the south
    c.set_source_rgba(0.35, 0.35, 0.38, a); c.set_line_width(14)
    c.move_to(*TRACK[0]); c.curve_to(*TRACK[1], *TRACK[2], 690, 1040); c.stroke()
    c.set_source_rgba(1, 1, 1, a); c.set_line_width(4); c.set_dash([14, 12])
    c.move_to(*TRACK[0]); c.curve_to(*TRACK[1], *TRACK[2], 690, 1040); c.stroke(); c.set_dash([])
    c.restore()

def badge(c, key, p, state):
    """state 0 normal, 1 green (the one), -1 grey (the others)."""
    if p <= 0: return
    lines, (x, y), col = ST[key]
    if state == 1: col = K.GREEN
    if state == -1: col = GREY
    s = back(p) if p < 1 else 1
    c.save(); c.translate(x, y); c.scale(s, s)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(40); w = max(c.text_extents(l)[2] for l in lines) + 60
    c.set_source_rgba(0, 0, 0, 0.18); rrect(c, -w / 2 + 6, -56 + 10, w, 112, 26); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -56, w, 112, 26); c.fill()
    text(c, lines[0], 0, -8, 40, K.CREAM); text(c, lines[1], 0, 38, 40, K.CREAM)
    # pin tip
    c.set_source_rgb(*col); c.move_to(-16, 54); c.line_to(16, 54); c.line_to(0, 80); c.close_path(); c.fill()
    c.restore()

def search(c, t, s_txt, n, col=K.INK):
    """Map search bar above the map. n = characters typed."""
    x0, y0, w, h = 90, 560, W - 180, 96
    c.set_source_rgba(0, 0, 0, 0.18); rrect(c, x0 + 6, y0 + 10, w, h, 48); c.fill()
    c.set_source_rgb(1, 1, 1); rrect(c, x0, y0, w, h, 48); c.fill()
    # magnifier
    c.set_source_rgb(*GREY); c.set_line_width(8); c.arc(x0 + 62, y0 + 44, 20, 0, TWO_PI); c.stroke()
    c.move_to(x0 + 76, y0 + 58); c.line_to(x0 + 94, y0 + 76); c.stroke()
    s = s_txt[:n]
    tw = text(c, s, x0 + 130, y0 + 66, 50, col, center=False)
    if int(t * 2.5) % 2 == 0: c.set_source_rgb(*K.INK); c.rectangle(x0 + 140 + tw, y0 + 24, 5, 52); c.fill()

def train(c, u):
    """Plain blue train (no logo) sliding along the track; u 0..1."""
    if u <= 0: return
    pts = [(880, 1260), (840, 1160), (760, 1090), (690, 1040)]
    def bez(t):
        a, b, cc, d = pts; m = 1 - t
        return (m**3 * a[0] + 3 * m * m * t * b[0] + 3 * m * t * t * cc[0] + t**3 * d[0], m**3 * a[1] + 3 * m * m * t * b[1] + 3 * m * t * t * cc[1] + t**3 * d[1])
    c.save(); rrect(c, 40, 680, W - 80, 520, 40); c.clip()
    for k in range(3):
        tt = max(0.0, u - k * 0.11)
        x, y = bez(tt); x2, y2 = bez(min(1, tt + 0.01))
        ang = math.atan2(y2 - y, x2 - x) if tt < 1 else math.atan2(1040 - 1090, 690 - 760)
        c.save(); c.translate(x, y); c.rotate(ang)
        c.set_source_rgba(0, 0, 0, 0.2); rrect(c, -50, -18, 100, 44, 14); c.fill()
        c.set_source_rgb(*TRAIN); rrect(c, -54, -24, 104, 48, 16 if k else 22); c.fill()
        c.set_source_rgba(1, 1, 1, 0.8)
        for wx in (-36, -8, 20): rrect(c, wx, -12, 20, 14, 4); c.fill()
        c.restore()
    c.restore()

def walker(c, t, u):
    """Small suitcase icon walking the dashed underground path Nankai -> Kintetsu -> JR."""
    path = [(620, 1010), (520, 960), (400, 900), (280, 930), (190, 990)]
    n = len(path) - 1; f = u * n; i = min(int(f), n - 1); r = f - i
    x = lerp(path[i][0], path[i + 1][0], r); y = lerp(path[i][1], path[i + 1][1], r)
    c.set_source_rgba(0.45, 0.30, 0.20, 0.9); c.set_line_width(8); c.set_dash([16, 12])
    c.move_to(*path[0])
    for k in range(1, i + 1): c.line_to(*path[k])
    c.line_to(x, y); c.stroke(); c.set_dash([])
    bob = -abs(math.sin(t * 10)) * 6
    c.save(); c.translate(x, y - 40 + bob)
    c.set_source_rgba(0, 0, 0, 0.2); rrect(c, -30, -36, 64, 80, 12); c.fill()
    c.set_source_rgb(0.93, 0.74, 0.30); rrect(c, -34, -40, 64, 80, 12); c.fill()
    c.set_source_rgb(0.25, 0.25, 0.28); c.rectangle(-5, -66, 6, 28); c.fill(); rrect(c, -16, -72, 28, 10, 4); c.fill()
    disc(c, -20, 42, 7, (0.15, 0.15, 0.17)); disc(c, 16, 42, 7, (0.15, 0.15, 0.17))
    c.restore()

def tower(c, h):
    """Hotel tower rising straight up from Nankai Namba (drawn above the map; plain, no name, no logo)."""
    if h <= 0: return
    x, y = ST['nankai'][1]; w = 190; top = y - 60 - h
    c.set_source_rgba(0, 0, 0, 0.2); rrect(c, x - w / 2 + 10, top + 12, w, h, 16); c.fill()
    K.lin(c, x - w / 2, 0, x + w / 2, 0, [(0, (0.86, 0.83, 0.78)), (1, (0.74, 0.72, 0.70))]); rrect(c, x - w / 2, top, w, h, 16); c.fill()
    for wy in range(int(top) + 30, int(y - 90), 44):
        for wx in (x - 66, x - 22, x + 22):
            c.set_source_rgba(0.40, 0.55, 0.68, 0.7); rrect(c, wx, wy, 34, 26, 4); c.fill()
    if h > 120:
        c.set_source_rgb(0.24, 0.20, 0.18); rrect(c, x - 70, top - 54, 140, 50, 12); c.fill()
        text(c, "HOTEL", x, top - 16, 34, K.CREAM)

def lift(c, t, u, h):
    if u <= 0: return
    x, y = ST['nankai'][1]; x += 120
    y0 = y - 30; y1 = y - 60 - h + 40; yy = lerp(y0, y1, ease(u))
    c.set_source_rgba(*K.GREEN, 0.9); c.set_line_width(10); c.move_to(x, y0); c.line_to(x, yy); c.stroke()
    c.move_to(x - 30, yy + 34); c.line_to(x, yy); c.line_to(x + 30, yy + 34); c.stroke()
    c.set_source_rgb(*K.GREEN); rrect(c, x + 30, yy - 10, 130, 60, 18); c.fill(); text(c, "LIFT", x + 95, yy + 34, 38, K.CREAM)

def chip(c, t, label, col, t0, y=1480):
    if t < t0: return
    p = back(seg(t, t0, t0 + 0.35)) if t < t0 + 0.35 else 1
    c.save(); c.translate(W / 2, y); c.scale(p, p)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(84); w = c.text_extents(label)[2] + 100
    c.set_source_rgba(0, 0, 0, 0.3); rrect(c, -w / 2 + 8, -74 + 12, w, 136, 38); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -74, w, 136, 38); c.fill()
    text(c, label, 0, 30, 84, K.CREAM); c.restore()

def scene(c, t):
    pop = back(seg(t, 0, 0.5)) if t < 0.5 else 1
    c.save(); c.translate(W / 2, 940); c.scale(pop, pop); c.translate(-W / 2, -940)
    mapbase(c)
    the_one = t >= 5.9
    train(c, ease(seg(t, 3.3, 5.8)))
    for i, k in enumerate(ORDER):
        p = seg(t, 1.1 + i * 0.5, 1.45 + i * 0.5)
        if k != 'nankai' and t >= 9.6: p = 1 - seg(t, 9.6 + 0.1 * i, 9.95 + 0.1 * i)
        st = 0
        if the_one: st = 1 if k == 'nankai' else -1
        if k != 'nankai' and p <= 0: continue
        badge(c, k, max(p, 0.0) if p < 1 else 1.0, st)
    if 6.1 <= t < 9.6: walker(c, t, ease(seg(t, 6.1, 8.2)))
    if t >= 5.9: K.ring(c, t, 5.9, *ST['nankai'][1], K.GREEN, 0.9)
    if 7.4 <= t < 9.0: K.pulse(c, t, 7.4, 9.0, 80, 880, 380, 180, col=K.RED)
    h = 330 * ease(seg(t, 11.0, 12.3))
    tower(c, h); lift(c, t, seg(t, 12.4, 13.4), h)
    c.restore()
    # search bar (outside the pop group so it reads steadily)
    if t < 8.9: search(c, t, "Namba", int(seg(t, 0.4, 1.1) * 5 + 0.001))
    elif t < 9.0: search(c, t, "", 0)
    else: search(c, t, "Nankai Namba", int(seg(t, 9.0, 10.4) * 12 + 0.001), K.GREEN if t > 10.4 else K.INK)
    # chips
    if t < 3.3: chip(c, t, f"{max(1, min(4, int(1 + 4 * seg(t, 1.1, 3.1))))} called Namba", K.INK, 1.1)
    elif t < 5.9: chip(c, t, "Airport train", K.NAVY, 3.3)
    elif t < 6.1: chip(c, t, "Only 1 of 4", K.GREEN, 5.9)
    elif t < 7.6: chip(c, t, "Only 1 of 4" if t < 6.9 else "Walk + suitcases", K.GREEN if t < 6.9 else K.RED, 5.9 if t < 6.9 else 6.9)
    elif t < 12.4: chip(c, t, "1 pin, not 4", K.GREEN, 10.2)
    elif t < 9.0: pass
    elif t < 13.0: chip(c, t, "Train, then lift", K.GREEN, 12.4)
    if 7.6 <= t < 9.0: K.stamp(c, t, "LONG WALK", K.RED, 7.6, y=1480)
    K.stamp(c, t, "RIGHT ABOVE", K.GREEN, 13.0, y=1480)

K.run(scene, draw_bg, stamps=(7.6, 13.0), dur=15.0, stills=[0.3, 1.0, 2.9, 4.6, 6.0, 7.0, 8.0, 10.0, 11.8, 13.5, 14.6])
