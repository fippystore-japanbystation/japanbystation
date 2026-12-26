# Cutaway for tokyo-hotel-will-your-suitcases-open (Ling 26 Dec 23:34, three-hotels.md Reel 1: "the same two suitcases,
# to scale, in an 11 m2 room (only one opens) and a 28 m2 room (both open, someone walks past)").
# Top-down floor plan, everything in metres so both rooms and both suitcases are to scale.
# Facts: 11 m2 = APA Kabukicho rooms (apahotel.com, read 25 Dec); 28 m2 = Hilton Tokyo standard twin (travel.yahoo.co.jp
# 00000029, read 25 Dec); see brain/hotels/hilton-tokyo.md.
# Beats (scene time): 0-0.8 small room pops in, "11 m2" chip · 1.4-2.2 suitcase A opens · 2.6-3.4 suitcase B's lid hits A
# (red) · 3.8-5.6 the 2nd person walks to the bed and waits · 9.0-10.4 room grows to 28 m2 (chip counts up, green)
# · 10.6 / 11.1 both open · 11.5 green ring · 12.0-15.5 someone walks past between them.
import math, random
import cutkit as K
from cutkit import W, H, seg, ease, back, lerp, rrect, text, disc, TWO_PI

CX, CY = 540, 840   # plan drawn landscape (rotated -90°) between the point card (~y 490) and the pop captions (~y 1190)
SMALL = (-1.3, -2.1, 1.3, 2.1)          # 2.6 x 4.2 m = 10.9 m2
BIG = (-2.2, -3.2, 2.2, 3.2)            # 4.4 x 6.4 m = 28.2 m2
SUIT = (0.45, 0.70)                     # closed suitcase footprint, m
P1 = dict(coat=(0.93, 0.80, 0.52), hair=(0.30, 0.20, 0.14))
P2 = dict(coat=(0.45, 0.62, 0.78), hair=(0.12, 0.10, 0.09))
P3 = dict(coat=(0.80, 0.36, 0.34), hair=(0.22, 0.16, 0.12))
SA, SB = (0.86, 0.30, 0.26), (0.20, 0.52, 0.62)   # suitcase colours (red, teal)

def draw_bg(c):
    K.lin(c, 0, 0, 0, H, [(0, (0.13, 0.17, 0.26)), (1, (0.08, 0.10, 0.17))]); c.paint()
    rnd = random.Random(4)
    for _ in range(900):
        c.set_source_rgba(1, 1, 1, rnd.uniform(0.01, 0.04)); c.arc(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1, 4), 0, TWO_PI); c.fill()
    K.glow(c, 540, 700, 760, (1, 0.9, 0.7), 0.10)

def mrect(c, x0, y0, x1, y1, r=0.05):
    rrect(c, x0, y0, x1 - x0, y1 - y0, r)

def floor(c, R, a):
    x0, y0, x1, y1 = R
    c.set_source_rgba(0, 0, 0, 0.35 * a); mrect(c, x0 + 0.08, y0 + 0.12, x1 + 0.08, y1 + 0.12, 0.06); c.fill()
    c.save(); mrect(c, x0, y0, x1, y1, 0.04); c.clip()
    c.set_source_rgba(0.80, 0.62, 0.42, a); c.paint()
    for i in range(int((x1 - x0) / 0.22) + 2):                         # floor boards
        x = x0 + i * 0.22
        c.set_source_rgba(0.45, 0.30, 0.17, 0.25 * a); c.rectangle(x, y0, 0.012, y1 - y0); c.fill()
        c.set_source_rgba(1, 1, 1, 0.10 * a); c.rectangle(x + 0.014, y0, 0.01, y1 - y0); c.fill()
    c.restore()
    c.set_source_rgba(0.97, 0.95, 0.90, a); c.set_line_width(0.10); mrect(c, x0, y0, x1, y1, 0.04); c.stroke()   # walls

def furniture_small(c, a):
    if a <= 0: return
    # bathroom unit top-left
    c.set_source_rgba(0.90, 0.93, 0.95, a); mrect(c, -1.25, -2.05, -0.12, -0.62); c.fill()
    c.set_source_rgba(0.70, 0.80, 0.88, a); mrect(c, -1.15, -1.95, -0.55, -1.15, 0.2); c.fill()      # tub
    c.set_source_rgba(0.98, 0.98, 1, a); c.arc(-0.35, -0.95, 0.15, 0, TWO_PI); c.fill()             # toilet
    # double bed top-right
    bed(c, -0.08, -2.05, 1.25, -0.15, a)
    # door gap bottom
    c.set_source_rgba(0.80, 0.62, 0.42, a); c.rectangle(0.35, 2.03, 0.75, 0.14); c.fill()
    c.set_source_rgba(0.97, 0.95, 0.90, 0.7 * a); c.set_line_width(0.03); c.arc(0.35, 2.1, 0.75, -math.pi / 2, 0); c.stroke()

def bed(c, x0, y0, x1, y1, a):
    c.set_source_rgba(0.96, 0.96, 0.97, a); mrect(c, x0, y0, x1, y1, 0.08); c.fill()
    c.set_source_rgba(0.62, 0.70, 0.86, a); mrect(c, x0, y0 + (y1 - y0) * 0.38, x1, y1, 0.08); c.fill()   # duvet
    c.set_source_rgba(1, 1, 1, a); mrect(c, x0 + 0.08, y0 + 0.08, x1 - 0.08, y0 + 0.42, 0.08); c.fill()   # pillows

def furniture_big(c, a):
    if a <= 0: return
    c.set_source_rgba(0.90, 0.93, 0.95, a); mrect(c, -2.15, -3.15, -0.55, -1.25); c.fill()
    c.set_source_rgba(0.70, 0.80, 0.88, a); mrect(c, -2.05, -3.05, -1.3, -2.0, 0.22); c.fill()
    c.set_source_rgba(0.98, 0.98, 1, a); c.arc(-0.85, -1.65, 0.15, 0, TWO_PI); c.fill()
    bed(c, 0.0, -3.15, 1.0, -1.2, a); bed(c, 1.15, -3.15, 2.15, -1.2, a)
    c.set_source_rgba(0.55, 0.38, 0.24, a); mrect(c, -2.15, -0.7, -1.62, 1.0); c.fill()                 # desk
    c.set_source_rgba(0.30, 0.30, 0.34, a); c.arc(-1.4, 0.15, 0.2, 0, TWO_PI); c.fill()                 # chair
    c.set_source_rgba(0.85, 0.92, 1.0, 0.9 * a); c.rectangle(-1.6, 3.12, 3.2, 0.10); c.fill()           # window (shoji side)
    c.set_source_rgba(0.80, 0.62, 0.42, a); c.rectangle(-2.27, 1.8, 0.14, 0.8); c.fill()                 # door, left wall
    c.set_source_rgba(0.97, 0.95, 0.90, 0.7 * a); c.set_line_width(0.03); c.arc(-2.2, 1.8, 0.8, 0, math.pi / 2); c.stroke()

def suitcase(c, x, y, col, op, lid=1):
    """Closed footprint at (x, y) top-left, SUIT size. op 0..1 = lid unfolded; lid=+1 opens to the right, -1 to the left."""
    w, h = SUIT
    c.set_source_rgba(0, 0, 0, 0.30); mrect(c, x + 0.04, y + 0.06, x + w + 0.04, y + h + 0.06, 0.07); c.fill()
    if op < 0.02:
        c.set_source_rgb(*col); mrect(c, x, y, x + w, y + h, 0.07); c.fill()
        c.set_source_rgba(1, 1, 1, 0.22); mrect(c, x + 0.05, y + 0.05, x + w - 0.05, y + 0.12, 0.03); c.fill()
        for k in (0.33, 0.66): c.set_source_rgba(0, 0, 0, 0.18); c.rectangle(x, y + h * k, w, 0.02); c.fill()
        c.set_source_rgba(0.15, 0.15, 0.17, 1); mrect(c, x + w * 0.3, y - 0.06, x + w * 0.7, y + 0.02, 0.02); c.fill()   # handle
        return
    # base, open: lining + folded clothes
    c.set_source_rgb(*col); mrect(c, x, y, x + w, y + h, 0.07); c.fill()
    c.set_source_rgb(0.92, 0.90, 0.86); mrect(c, x + 0.04, y + 0.04, x + w - 0.04, y + h - 0.04, 0.05); c.fill()
    for i, cc in enumerate([(0.95, 0.95, 0.97), (0.35, 0.45, 0.65), (0.88, 0.70, 0.40), (0.55, 0.62, 0.50)]):
        c.set_source_rgb(*cc); mrect(c, x + 0.07, y + 0.07 + i * 0.145, x + w - 0.07, y + 0.07 + i * 0.145 + 0.125, 0.03); c.fill()
    # lid: hinged on the side, foreshortened while it swings
    k = ease(op); lw = w * k
    if lid > 0: lx0, lx1 = x + w, x + w + lw
    else: lx0, lx1 = x - lw, x
    c.set_source_rgb(col[0] * 0.85, col[1] * 0.85, col[2] * 0.85); mrect(c, lx0, y, lx1, y + h, 0.06); c.fill()
    if k > 0.5:
        c.set_source_rgba(0.84, 0.82, 0.78, (k - 0.5) * 2); mrect(c, lx0 + 0.04, y + 0.04, lx1 - 0.04, y + h - 0.04, 0.05); c.fill()

def person(c, x, y, ang, coat, hair, s=1.0, bob=0.0):
    """Top-down: shoulders + head; ang = facing direction (radians, 0 = up the screen)."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.28); c.save(); c.translate(0.04, 0.06); c.scale(0.30, 0.17); c.arc(0, 0, 1, 0, TWO_PI); c.restore(); c.fill()
    sw = 1 + 0.06 * bob
    c.set_source_rgb(*coat); c.save(); c.scale(0.27 * sw, 0.14); c.arc(0, 0, 1, 0, TWO_PI); c.restore(); c.fill()
    c.set_source_rgb(*K.SKIN); c.arc(0, -0.02, 0.105, 0, TWO_PI); c.fill()
    c.set_source_rgb(*hair); c.arc(0, 0.01, 0.105, 0, TWO_PI); c.fill()
    c.restore()

def chip(c, t, label, col, t0, y=1470):
    if t < t0: return
    p = back(seg(t, t0, t0 + 0.35)) if t < t0 + 0.35 else 1
    c.save(); c.translate(W / 2, y); c.scale(p, p)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(110); w = c.text_extents(label)[2] + 110
    c.set_source_rgba(0, 0, 0, 0.3); rrect(c, -w / 2 + 8, -86 + 12, w, 160, 40); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -86, w, 160, 40); c.fill()
    text(c, label, 0, 38, 110, K.CREAM); c.restore()

def scene(c, t):
    g = ease(seg(t, 9.0, 10.4))                                   # 0 = small room, 1 = big room
    sc = lerp(220, 150, g) * (back(seg(t, 0, 0.6)) if t < 0.6 else 1)
    R = tuple(lerp(a, b, g) for a, b in zip(SMALL, BIG))
    shake = 0.0
    if 2.95 <= t < 3.4: shake = math.sin(t * 90) * 0.04 * (1 - seg(t, 2.95, 3.4))
    c.save(); c.translate(CX + shake * sc, CY); c.rotate(-math.pi / 2); c.scale(sc, sc)
    floor(c, R, 1)
    furniture_small(c, 1 - ease(seg(t, 9.0, 9.7)))
    furniture_big(c, ease(seg(t, 9.6, 10.4)))
    # suitcase positions (closed top-left corner), small -> big room
    ax, ay = lerp(-1.15, -1.05, g), lerp(0.15, 0.1, g)
    bx, by = lerp(0.05, 0.45, g), lerp(0.15, 0.25, g)
    if t < 9.0:
        oa = seg(t, 1.4, 2.2)
        tb = seg(t, 2.6, 2.95) * 0.75 if t < 2.95 else 0.75 * (1 - seg(t, 2.95, 3.4))   # hits A's lid, bounces back
        ob, ldir = tb, -1
    else:
        oa = 1 - seg(t, 9.0, 9.4) if t < 10.6 else seg(t, 10.6, 11.2)
        ob, ldir = (0 if t < 11.1 else seg(t, 11.1, 11.7)), 1
    suitcase(c, ax, ay, SA, oa, 1)
    suitcase(c, bx, by, SB, ob, ldir)
    if 2.95 <= t < 4.4:                                           # red clash marker where the lids meet
        p = seg(t, 2.95, 4.4); c.set_source_rgba(*K.RED, 0.9 * (1 - p)); c.set_line_width(0.05)
        c.arc(-0.22, 0.5, 0.25 + 0.25 * p, 0, TWO_PI); c.stroke()
        c.set_line_width(0.07); c.move_to(-0.36, 0.36); c.line_to(-0.08, 0.64); c.move_to(-0.08, 0.36); c.line_to(-0.36, 0.64); c.stroke()
    # people
    if t < 9.0:
        a1 = 1
        person(c, -0.92, 1.15, 0, bob=math.sin(t * 8) * (t > 2.2), **P1)                 # unpacking at A
        if t < 3.8: x2, y2, an = 0.55, 1.35, -0.6
        else:
            u = ease(seg(t, 3.8, 5.4)); x2, y2 = lerp(0.55, 0.75, u), lerp(1.35, -0.9, u); an = lerp(-0.6, 0.0, u) if t < 5.4 else math.pi
        person(c, x2, y2, an, s=1.0, bob=math.sin(t * 10) * (3.8 < t < 5.4), **P2)
        if t > 5.6:                                                                        # waiting: "..." bubble
            for i in range(3):
                ph = (t * 1.5 - i * 0.25) % 1.5
                disc(c, 0.55 + i * 0.16, -1.35, 0.045 * (1 if ph < 1 else 0.4), K.CREAM)
    else:
        fa = ease(seg(t, 10.0, 10.6))
        if fa > 0:
            person(c, ax + 0.2, ay + 1.0, 0, bob=math.sin(t * 8), **P1)
            person(c, bx + 0.45, by + 1.0, 0, bob=math.sin(t * 8 + 1), **P2)
        if t >= 12.0:                                                                      # someone walks past between them
            u = seg(t, 12.0, 15.5); y3 = lerp(2.3, -0.9, ease(u)); x3 = lerp(-1.9, 0.22, ease(seg(t, 12.0, 12.8)))
            person(c, x3, y3, -0.2 if t < 12.8 else 0, bob=math.sin(t * 12) * (u < 1), **P3)
    c.restore()
    if t >= 11.5: K.ring(c, t, 11.5, CX, CY, K.GREEN, 0.9)
    # size chip: 11 m2 (red) -> counts up to 28 m2 (green)
    if t < 9.0: chip(c, t, "11 m²", K.RED, 0.5)
    else:
        n = int(round(lerp(11, 28, ease(seg(t, 9.0, 10.4)))))
        chip(c, t, f"{n} m²", K.GREEN if n >= 25 else K.RED, 0)

K.run(scene, draw_bg, stamps=(2.95, 11.5), dur=16.5, stills=[0.4, 1.0, 2.0, 3.1, 5.0, 7.0, 9.7, 11.6, 13.5, 15.4])
