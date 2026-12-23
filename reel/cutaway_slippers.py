# DO / DON'T cutaway, two mistakes in one house (side view, a traditional inn corridor at dusk):
#  A) stepping up onto the raised floor in outdoor shoes (muddy prints) -> DO: shoes off on the low genkan floor, step up,
#     slippers on, turn the shoes to face the door.
#  B) walking back out of the toilet in the toilet slippers -> DO: swap back at the door, the toilet slippers stay inside.
# New set drawn for this Reel: genkan with a stone floor and a lattice sliding door (snowy dusk outside), polished
# step edge, plank corridor, shoji upper wall with wooden wainscot, an andon floor lamp, a hanging scroll, a toilet
# door with a plain pictogram plate, a pale tiled toilet room behind it. Faceless person, our flat paper-cut look.
# Facts: japan-guide.com/e/e2001.html (read 24 Dec 2026): the genkan is the border between inside and outside; don't
# step onto the elevated floor in outdoor footwear; turn your shoes to point to the door; separate toilet slippers;
# regular slippers stay outside the toilet door; don't forget to remove the toilet slippers (a common faux pas among
# foreign travellers); the same rules in many ryokan, some restaurants and the indoor parts of temples and castles.
import math, random
import cutkit as K
from cutkit import W, H, seg, ease, back, lerp, rrect, text, lin, disc, TWO_PI

STEP_X = 400                  # edge of the raised floor
UP_Y, LOW_Y = 1680, 1800      # feet y on the raised floor / on the genkan floor
DOOR_X0, DOOR_X1, DOOR_Y0 = 780, 1010, 880
TOP = (0.27, 0.42, 0.42); TROUSER = (0.20, 0.22, 0.27); SKIN = (0.95, 0.79, 0.65); HAIR = (0.16, 0.12, 0.10)
Z, ZX, ZY = 1.32, 560, 1880
def zoom(c): c.translate(ZX, ZY); c.scale(Z, Z); c.translate(-ZX, -ZY)
SNEAK = (0.97, 0.97, 0.95); NAVYS = (0.16, 0.22, 0.38); GREENS = (0.20, 0.62, 0.42); SOCK = (0.98, 0.98, 0.96)

def planks(c, x0, y0, x1, y1, seed):
    rnd = random.Random(seed)
    lin(c, 0, y0, 0, y1, [(0, (0.58, 0.40, 0.24)), (1, (0.74, 0.54, 0.34))]); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    for k in range(6):
        y = y0 + (y1 - y0) * (k + 1) / 7
        c.set_source_rgba(0, 0, 0, 0.12); c.rectangle(x0, y, x1 - x0, 2); c.fill()
    for _ in range(40):
        y = rnd.uniform(y0, y1); x = rnd.uniform(x0, x1); L = rnd.uniform(60, 220)
        c.set_source_rgba(0.35, 0.22, 0.12, 0.12); c.rectangle(x, y, L, 2); c.fill()
    c.set_source_rgba(1, 0.9, 0.7, 0.18); c.rectangle(x0, y0 + (y1 - y0) * 0.55, x1 - x0, 10); c.fill()   # sheen

def draw_bg(c):
    rnd = random.Random(3)
    c.save(); zoom(c)
    # back wall: shoji above, wooden wainscot below
    lin(c, 0, 0, 0, 1600, [(0, (0.93, 0.89, 0.80)), (1, (0.88, 0.82, 0.70))]); c.rectangle(0, 0, W, 1600); c.fill()
    for x in range(STEP_X, W, 120):                                         # shoji grid
        c.set_source_rgba(0.45, 0.32, 0.20, 0.55); c.rectangle(x, 240, 7, 900); c.fill()
    for y in range(240, 1140, 150):
        c.set_source_rgba(0.45, 0.32, 0.20, 0.55); c.rectangle(STEP_X, y, W - STEP_X, 6); c.fill()
    K.glow(c, 700, 600, 600, (1, 0.90, 0.65), 0.25)
    lin(c, 0, 0, 0, 220, [(0, (0.30, 0.20, 0.12)), (1, (0.45, 0.31, 0.19))]); c.rectangle(0, 0, W, 220); c.fill()      # ceiling beam
    for x in range(0, W, 80): c.set_source_rgba(0, 0, 0, 0.15); c.rectangle(x, 0, 6, 220); c.fill()
    K.panels(c, 1140, 1600)
    c.set_source_rgba(0, 0, 0, 0.25); c.rectangle(0, 1140, W, 8); c.fill()
    # hanging scroll between shoji and door
    c.set_source_rgba(0, 0, 0, 0.2); rrect(c, 548, 330, 130, 520, 6); c.fill()
    c.set_source_rgb(0.50, 0.42, 0.32); rrect(c, 540, 320, 130, 520, 6); c.fill()
    c.set_source_rgb(0.95, 0.92, 0.84); c.rectangle(556, 360, 98, 430); c.fill()
    c.set_source_rgb(0.35, 0.40, 0.38); c.move_to(570, 720); c.curve_to(590, 600, 620, 640, 640, 520); c.set_line_width(6); c.stroke()
    disc(c, 610, 450, 26, (0.78, 0.25, 0.20))                               # a red sun on the scroll
    c.set_source_rgb(0.25, 0.18, 0.12); c.rectangle(530, 312, 150, 14); c.fill(); c.rectangle(530, 834, 150, 14); c.fill()
    # toilet door frame (the door itself moves, drawn in scene)
    c.set_source_rgb(0.30, 0.20, 0.12); c.rectangle(DOOR_X0 - 18, DOOR_Y0 - 18, DOOR_X1 - DOOR_X0 + 36, 1600 - DOOR_Y0 + 18); c.fill()
    # the tiled toilet room seen through the door
    lin(c, 0, DOOR_Y0, 0, 1600, [(0, (0.80, 0.88, 0.90)), (1, (0.70, 0.80, 0.83))]); c.rectangle(DOOR_X0, DOOR_Y0, DOOR_X1 - DOOR_X0, 1600 - DOOR_Y0); c.fill()
    for y in range(DOOR_Y0, 1600, 60):
        for x in range(DOOR_X0, DOOR_X1, 60): c.set_source_rgba(1, 1, 1, 0.35); c.rectangle(x, y, 58, 2); c.fill(); c.rectangle(x, y, 2, 58); c.fill()
    c.set_source_rgb(0.92, 0.94, 0.95); rrect(c, 900, 1330, 90, 200, 30); c.fill()                     # a plain toilet bowl shape
    c.set_source_rgba(0, 0, 0, 0.12); rrect(c, 900, 1480, 90, 50, 20); c.fill()
    lin(c, 0, 1560, 0, 1610, [(0, (0.66, 0.74, 0.76)), (1, (0.58, 0.66, 0.68))]); c.rectangle(DOOR_X0, 1560, DOOR_X1 - DOOR_X0, 50); c.fill()   # tile step
    # pictogram plate above the door (no text)
    c.set_source_rgba(0, 0, 0, 0.2); rrect(c, 846, 770, 120, 80, 10); c.fill()
    c.set_source_rgb(0.95, 0.93, 0.88); rrect(c, 840, 762, 120, 80, 10); c.fill()
    for px, col in ((875, (0.20, 0.35, 0.65)), (925, (0.78, 0.25, 0.25))):
        disc(c, px, 784, 9, col); c.set_source_rgb(*col); rrect(c, px - 12, 796, 24, 36, 6); c.fill()
    # genkan: lattice sliding door with dusk snow outside, stone floor
    lin(c, 0, 0, 0, 1720, [(0, (0.46, 0.33, 0.21)), (1, (0.36, 0.25, 0.15))]); c.rectangle(0, 220, STEP_X, 1500); c.fill()
    lin(c, 0, 600, 0, 1720, [(0, (0.30, 0.38, 0.58)), (0.6, (0.62, 0.62, 0.72)), (1, (0.88, 0.90, 0.95))]); c.rectangle(50, 600, 300, 1120); c.fill()
    for _ in range(60): disc(c, rnd.uniform(55, 345), rnd.uniform(610, 1700), rnd.uniform(2, 5), (1, 1, 1), 0.7)
    c.set_source_rgb(0.95, 0.97, 1.0); c.move_to(50, 1600); c.curve_to(150, 1560, 250, 1590, 350, 1570); c.line_to(350, 1720); c.line_to(50, 1720); c.close_path(); c.fill()
    for x in range(50, 351, 50): c.set_source_rgb(0.33, 0.22, 0.13); c.rectangle(x - 4, 600, 8, 1120); c.fill()
    for y in range(600, 1721, 80): c.set_source_rgb(0.33, 0.22, 0.13); c.rectangle(50, y - 3, 300, 6); c.fill()
    c.set_source_rgb(0.28, 0.18, 0.10); c.set_line_width(22); c.rectangle(50, 600, 300, 1120); c.stroke()
    # noren over the entrance
    for k in range(3):
        lin(c, 0, 500, 0, 820, [(0, (0.17, 0.25, 0.42)), (1, (0.12, 0.18, 0.32))]); rrect(c, 60 + k * 98, 520, 92, 300, 6); c.fill()
    c.set_source_rgb(0.95, 0.93, 0.88); c.arc(205, 640, 40, 0, TWO_PI); c.set_line_width(8); c.stroke()
    # raised floor (corridor): surface band + polished front face
    planks(c, STEP_X, 1600, W, 1720, 8)
    lin(c, 0, 1720, 0, H, [(0, (0.42, 0.26, 0.14)), (1, (0.26, 0.15, 0.08))]); c.rectangle(STEP_X, 1720, W - STEP_X, H - 1720); c.fill()
    c.set_source_rgba(1, 0.85, 0.6, 0.35); c.rectangle(STEP_X, 1722, W - STEP_X, 8); c.fill()
    # step edge beam (agari-kamachi) going down to the genkan
    lin(c, STEP_X - 30, 0, STEP_X + 10, 0, [(0, (0.30, 0.18, 0.09)), (1, (0.55, 0.36, 0.20))]); c.rectangle(STEP_X - 30, 1600, 40, H - 1600); c.fill()
    c.set_source_rgba(1, 0.9, 0.7, 0.45); c.rectangle(STEP_X - 4, 1600, 6, H - 1600); c.fill()
    # genkan stone floor: lower surface band
    lin(c, 0, 1720, 0, 1840, [(0, (0.45, 0.45, 0.44)), (1, (0.58, 0.58, 0.56))]); c.rectangle(0, 1720, STEP_X - 30, 120); c.fill()
    for _ in range(300): disc(c, rnd.uniform(0, STEP_X - 30), rnd.uniform(1722, 1838), rnd.uniform(2, 6), rnd.choice([(0.35, 0.35, 0.34), (0.70, 0.70, 0.68)]), 0.5)
    lin(c, 0, 1840, 0, H, [(0, (0.30, 0.30, 0.30)), (1, (0.20, 0.20, 0.20))]); c.rectangle(0, 1840, STEP_X - 30, H - 1840); c.fill()
    # andon floor lamp on the corridor (left of the scroll)
    ax = 470
    c.set_source_rgb(0.25, 0.16, 0.09); c.rectangle(ax - 50, 1560, 8, 80); c.rectangle(ax + 42, 1560, 8, 80); c.fill()
    lin(c, ax - 50, 0, ax + 50, 0, [(0, (0.98, 0.86, 0.60)), (0.5, (1.0, 0.95, 0.80)), (1, (0.96, 0.82, 0.55))]); rrect(c, ax - 50, 1330, 100, 240, 8); c.fill()
    c.set_source_rgb(0.25, 0.16, 0.09); c.rectangle(ax - 54, 1326, 108, 10); c.fill(); c.rectangle(ax - 54, 1450, 108, 6); c.fill()
    K.glow(c, ax, 1440, 360, (1, 0.80, 0.45), 0.40)
    c.restore()
    K.vignette(c, 0.42)

def foot(c, x, y, dirn, kind):
    """One foot seen from the side, toes pointing dirn (+1 right). kind: 'shoe', 'navy', 'green', 'sock'."""
    c.save(); c.translate(x, y); c.scale(dirn, 1)
    c.set_source_rgba(0, 0, 0, 0.18); c.save(); c.scale(1, 0.25); c.arc(8, 20, 46, 0, TWO_PI); c.restore(); c.fill()
    if kind == 'shoe':
        c.set_source_rgb(0.55, 0.55, 0.55); rrect(c, -34, -6, 86, 14, 6); c.fill()
        lin(c, 0, -40, 0, 0, [(0, (1, 1, 1)), (1, (0.85, 0.85, 0.83))]); rrect(c, -32, -40, 80, 38, 16); c.fill()
        c.set_source_rgb(0.75, 0.30, 0.25); c.rectangle(-6, -32, 30, 6); c.fill()
    else:
        c.set_source_rgb(*SOCK); rrect(c, -30, -36, 72, 34, 14); c.fill()
        if kind in ('navy', 'green'):
            col = NAVYS if kind == 'navy' else GREENS
            c.set_source_rgb(col[0] * 0.7, col[1] * 0.7, col[2] * 0.7); rrect(c, -36, -6, 88, 12, 5); c.fill()
            lin(c, 0, -30, 0, 0, [(0, tuple(min(1, v * 1.25) for v in col)), (1, col)]); rrect(c, 2, -30, 50, 28, 10); c.fill()
            c.set_source_rgba(1, 1, 1, 0.35); c.rectangle(8, -27, 36, 4); c.fill()
    c.restore()

def slipper_pair(c, x, y, col, ang=0.0, a=1.0, dirn=1):
    """A pair of empty slippers seen from the side (two overlapping), toes to dirn."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(dirn, 1)
    for dx, sh in ((-14, 0.8), (14, 1.0)):
        cc = tuple(v * sh for v in col)
        c.set_source_rgba(0, 0, 0, 0.18 * a); c.save(); c.scale(1, 0.25); c.arc(dx + 6, 24, 46, 0, TWO_PI); c.restore(); c.fill()
        c.set_source_rgba(cc[0] * 0.7, cc[1] * 0.7, cc[2] * 0.7, a); rrect(c, dx - 40, -6, 90, 12, 5); c.fill()
        c.set_source_rgba(*cc, a); rrect(c, dx + 2, -30, 50, 26, 10); c.fill()
    c.restore()

def shoes_pair(c, x, y, dirn, a=1.0):
    c.save(); c.translate(x, y)
    for dx in (-16, 16):
        c.save(); c.translate(dx, 0); foot(c, 0, 0, dirn, 'shoe'); c.restore()
    c.restore()

def person(c, x, y, dirn=1, walk=None, kind='shoe', a=1.0, lift=0.0):
    """Faceless person, feet at y; walk = phase (radians) or None when standing. lift raises one foot (stepping up)."""
    st = 0 if walk is None else math.sin(walk)
    for k, sgn in ((0, 1), (1, -1)):
        fx = x + dirn * 34 * st * sgn
        fy = y - (max(0, math.sin(walk + k * math.pi)) * 26 if walk is not None else 0) - (lift if k == 0 else 0)
        hip = (x + dirn * 6 * sgn, y - 300)
        c.set_source_rgb(*TROUSER); c.set_line_width(46); c.set_line_cap(1)
        c.move_to(*hip); c.line_to(fx - dirn * 4, fy - 40); c.stroke(); c.set_line_cap(0)
        foot(c, fx, fy, dirn, kind)
    by = y - 300
    lin(c, x - 90, 0, x + 90, 0, [(0, tuple(v * 0.8 for v in TOP)), (0.5, TOP), (1, tuple(v * 0.75 for v in TOP))]); rrect(c, x - 88, by - 330, 176, 350, 60); c.fill()
    c.set_source_rgba(0, 0, 0, 0.08); c.rectangle(x - 88, by - 40, 176, 14); c.fill()
    sw = 0 if walk is None else math.sin(walk + math.pi) * 0.35
    for side in (-1, 1):
        c.save(); c.translate(x + side * 70, by - 300); c.rotate(side * 0.06 + sw * side)
        c.set_source_rgb(*tuple(v * 0.85 for v in TOP)); rrect(c, -22, 0, 44, 250, 22); c.fill()
        c.set_source_rgb(*SKIN); c.arc(0, 262, 22, 0, TWO_PI); c.fill(); c.restore()
    hy = by - 400
    c.set_source_rgb(*SKIN); c.arc(x, hy, 72, 0, TWO_PI); c.fill()
    c.set_source_rgb(*HAIR); c.arc(x - dirn * 8, hy - 16, 74, math.pi, TWO_PI); c.fill(); c.arc(x - dirn * 40, hy - 10, 50, 0, TWO_PI); c.fill()
    c.set_source_rgb(SKIN[0] - 0.05, SKIN[1] - 0.08, SKIN[2] - 0.08); c.arc(x - dirn * 10, hy + 6, 16, 0, TWO_PI); c.fill()   # ear

def door(c, open_):
    """Sliding toilet door, open_ 0..1 slides it to the left behind the frame."""
    dx = -(DOOR_X1 - DOOR_X0 - 20) * open_
    c.save(); c.rectangle(DOOR_X0 - 18, DOOR_Y0 - 18, DOOR_X1 - DOOR_X0 + 36, 1630 - DOOR_Y0); c.clip()
    lin(c, DOOR_X0 + dx, 0, DOOR_X1 + dx, 0, [(0, (0.62, 0.45, 0.28)), (0.5, (0.72, 0.54, 0.34)), (1, (0.58, 0.41, 0.25))]); c.rectangle(DOOR_X0 + dx, DOOR_Y0, DOOR_X1 - DOOR_X0, 1600 - DOOR_Y0); c.fill()
    c.set_source_rgba(0.95, 0.92, 0.84, 0.9); c.rectangle(DOOR_X0 + dx + 40, DOOR_Y0 + 60, DOOR_X1 - DOOR_X0 - 80, 260); c.fill()
    for k in range(1, 4): c.set_source_rgba(0.4, 0.28, 0.16, 0.6); c.rectangle(DOOR_X0 + dx + 40, DOOR_Y0 + 60 + k * 65, DOOR_X1 - DOOR_X0 - 80, 5); c.fill()
    c.set_source_rgba(0, 0, 0, 0.25); rrect(c, DOOR_X0 + dx + 24, 1200, 14, 90, 6); c.fill()                         # pull
    c.restore()

def prints(c, t, t0, t1, xs):
    for i, x in enumerate(xs):
        p = seg(t, t0 + i * (t1 - t0) / len(xs), t0 + i * (t1 - t0) / len(xs) + 0.15)
        if p > 0:
            c.set_source_rgba(0.30, 0.18, 0.08, 0.9 * p); c.save(); c.translate(x, UP_Y - 2 + (i % 2) * 14); c.scale(1, 0.36); rrect(c, -46, -30, 92, 60, 26); c.fill(); c.restore()

def scene(c, t):
    c.save(); zoom(c)
    if t < 9.6:                        # ---------- PART A: the genkan
        door(c, 0)
        if t < 5.2:
            slipper_pair(c, 560, UP_Y, NAVYS, dirn=-1)
            # 0-1.6 walks in on the stone floor · 1.6-2.4 steps straight up in shoes · 2.4-3.2 walks on, prints appear
            if t < 1.6:
                x = lerp(-80, 300, ease(seg(t, 0, 1.6))); person(c, x, LOW_Y, 1, t * 9, 'shoe')
            elif t < 2.4:
                k = ease(seg(t, 1.6, 2.4)); x = lerp(300, 470, k); y = lerp(LOW_Y, UP_Y, ease(seg(t, 1.75, 2.2)))
                person(c, x, y, 1, t * 9, 'shoe', lift=40 * math.sin(math.pi * seg(t, 1.6, 2.1)))
            else:
                x = lerp(470, 640, ease(seg(t, 2.4, 3.2))); person(c, x, UP_Y, 1, t * 9 if t < 3.2 else None, 'shoe')
            prints(c, t, 2.0, 3.2, [430, 500, 570, 640])
            if t > 3.4:
                K.pulse(c, t, 3.4, 5.2, 380, 1600, 330, 140, 30, K.RED)
        else:
            # after the rewind: on the stone floor, shoes off (5.6-6.2), steps up in socks (6.2-6.8), slippers on
            # (6.8-7.3), shoes on the floor turn to face the door (7.5-8.3), ring
            off = seg(t, 5.6, 6.2)
            up = ease(seg(t, 6.2, 6.8))
            x = lerp(300, 520, up); y = lerp(LOW_Y, UP_Y, ease(seg(t, 6.25, 6.7)))
            turned = ease(seg(t, 7.5, 8.2))
            if off > 0:
                sx = 300 - 40 * ease(off)
                c.save(); c.translate(sx, LOW_Y)
                c.scale(lerp(1, -1, turned), 1)
                shoes_pair(c, 0, 0 - 50 * math.sin(math.pi * turned), 1)
                c.restore()
                if 7.5 < t < 8.6:
                    for i in range(6):
                        ang = i * TWO_PI / 6 + t; r = 60 + 60 * seg(t, 7.9, 8.5)
                        disc(c, sx + math.cos(ang) * r, LOW_Y - 30 + math.sin(ang) * r * 0.5, 7, (1, 0.95, 0.6), 0.9 * (1 - seg(t, 8.1, 8.6)))
            on_slip = t >= 7.0
            if not on_slip: slipper_pair(c, 560, UP_Y, NAVYS, dirn=-1)
            kind = 'shoe' if off < 0.5 else ('navy' if on_slip else 'sock')
            if t < 7.0:
                person(c, x, y, 1, t * 9 if 6.2 < t < 6.8 else None, kind, lift=40 * math.sin(math.pi * seg(t, 6.2, 6.6)))
            else:
                xx = lerp(520, 560, ease(seg(t, 6.8, 7.1)))
                person(c, xx, UP_Y, -1 if t > 7.3 else 1, None, kind)
            if t > 8.3: K.ring(c, t, 8.3, 280, 1760)
    else:                              # ---------- PART B: the toilet slippers
        u = t
        op = ease(seg(u, 10.9, 11.5)) * (1 - ease(seg(u, 12.7, 13.2))) + ease(seg(u, 13.9, 14.4)) * (1 - ease(seg(u, 18.1, 18.2)) if u < 18 else 0)
        if u >= 18.0: op = 1.0 - ease(seg(u, 20.6, 21.2))
        door(c, op)
        if u < 18.0:
            # 9.6-10.9 walks right to the door in navy slippers · 11.5-12.4 steps out of them, into the green ones,
            # goes in · 12.4-13.9 door shut (a short wait) · 14.4-16.2 walks back out and away in GREEN slippers
            if u < 12.6 or u >= 14.0:
                if u < 12.6: slipper_pair(c, 900, 1612, GREENS, dirn=-1, a=1.0 if u < 11.9 else 1 - seg(u, 11.9, 12.1))
            if u < 11.5:
                x = lerp(380, 830, ease(seg(u, 9.6, 10.9))); person(c, x, UP_Y, 1, u * 9 if u < 10.9 else None, 'navy')
            elif u < 12.6:
                k = ease(seg(u, 11.6, 12.4)); x = lerp(830, 900, k); y = lerp(UP_Y, 1612, k)
                if u > 11.8: slipper_pair(c, 820, UP_Y, NAVYS, dirn=1)
                person(c, x, y, 1, u * 9 if 11.6 < u < 12.4 else None, 'green' if u > 11.9 else 'navy', a=1)
            else:
                slipper_pair(c, 820, UP_Y, NAVYS, dirn=1)
                if u >= 14.0:
                    k = ease(seg(u, 14.4, 16.2)); x = lerp(900, 430, k); y = lerp(1612, UP_Y, ease(seg(u, 14.4, 14.9)))
                    person(c, x, y, -1, u * 9 if 14.4 < u < 16.2 else None, 'green')
                    if u > 16.4: K.pulse(c, u, 16.4, 18.0, 330, UP_Y - 120, 220, 150, 30, K.RED)
                    if u > 16.0: K.pulse(c, u, 16.4, 18.0, 760, UP_Y - 90, 140, 110, 24, K.GREEN)
            door(c, op) if False else None
        else:
            # after the rewind: at the door in green slippers, steps out (18.5-19.2) into the navy ones,
            # the green slippers stay on the tile step inside, walks away (19.6-21.0), ring
            k = ease(seg(u, 18.5, 19.2))
            x = lerp(900, 830, k); y = lerp(1612, UP_Y, k)
            slipper_pair(c, 900, 1612, GREENS, dirn=-1, a=seg(u, 18.9, 19.1))
            if u < 19.0: slipper_pair(c, 820, UP_Y, NAVYS, dirn=1, a=1 - seg(u, 18.9, 19.0))
            kind = 'green' if u < 18.95 else 'navy'
            if u > 19.4:
                x = lerp(830, 470, ease(seg(u, 19.6, 21.0)))
            person(c, x, y, -1, u * 9 if (18.5 < u < 19.2 or 19.6 < u < 21.0) else None, kind)
            if u > 19.3: K.ring(c, u, 19.3, 900, 1600)
    c.restore()
    for s0 in (5.2, 18.0):
        if s0 - 0.15 <= t < s0 + 0.15: c.set_source_rgba(1, 1, 1, 0.85 * (1 - abs((t - s0) / 0.15))); c.paint()
    if 3.4 <= t < 5.2: K.stamp(c, t, "DON'T", K.RED, 3.4, y=880)
    if 5.6 <= t < 9.6: K.stamp(c, t, "DO THIS", K.GREEN, 5.6, y=880)
    if 16.4 <= t < 18.0: K.stamp(c, t, "DON'T", K.RED, 16.4, y=880)
    if t >= 18.4: K.stamp(c, t, "DO THIS", K.GREEN, 18.4, y=880)
    K.card(c, t, ["Shoes on the", "raised floor?"], 1.8, 3.3, 420)
    K.card(c, t, ["Off, up, turn them."], 6.0, 9.4, 420)
    K.card(c, t, ["Out in the", "toilet slippers?"], 14.5, 16.3, 420)
    K.card(c, t, ["Swap at the door."], 18.8, 22, 420)

K.run(scene, draw_bg, stamps=(3.4, 5.6, 16.4, 18.4), dur=22.0, stills=[0.8, 2.2, 3.8, 6.5, 7.9, 10.4, 12.0, 15.2, 16.9, 19.8])
