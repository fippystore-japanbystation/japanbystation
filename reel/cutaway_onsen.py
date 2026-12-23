# DO / DON'T cutaway: walking straight into the onsen bath without washing. Do this: sit at the wash station, wash
# with soap and shampoo, rinse, then pour hot water over yourself (kakeyu) before you get in.
# New set drawn for this Reel: an indoor onsen wash area (blue-grey tiles, a row of low taps with mirrors, hinoki stools
# and buckets, a stone bath with steam, a steamed-up window with snow outside). The bather wears a wrap (no nudity).
# Facts: JNTO japan.travel/en/guide/bathing-manners-and-tips (read 24 Dec 2026): wash thoroughly at the washing station
# with soap and shampoo and rinse completely before entering; pour hot water over your body before getting in.
import math, random
import cutkit as K
from cutkit import W, H, seg, ease, back, lerp, rrect, text, lin, disc, TWO_PI

FLOOR = 1600                      # wall above, wet tile floor below
SX, SY = 300, 1760                # stool (seat centre on the floor)
TX = 250                          # tap / mirror x
BATH_X0, BATH_Y = 600, 1600       # stone bath starts at x 600; water line y
WATER = 1640
SKIN = (0.96, 0.80, 0.66); WRAP = (0.97, 0.96, 0.93); HAIR = (0.15, 0.11, 0.09)
HINOKI = (0.90, 0.76, 0.54)
Z, ZX, ZY = 1.55, 450, 1960       # close-up: the whole set is drawn 1.55x around the stool so the bather reads
def zoom(c): c.translate(ZX, ZY); c.scale(Z, Z); c.translate(-ZX, -ZY)

def tiles(c, x0, y0, x1, y1, s, base, seed):
    rnd = random.Random(seed)
    for y in range(int(y0), int(y1), s):
        for x in range(int(x0), int(x1), s):
            v = rnd.uniform(-0.03, 0.03)
            c.set_source_rgb(base[0] + v, base[1] + v, base[2] + v); c.rectangle(x + 2, y + 2, s - 4, s - 4); c.fill()
            c.set_source_rgba(1, 1, 1, 0.10); c.rectangle(x + 2, y + 2, s - 4, 4); c.fill()

def draw_bg(c):
    c.save(); zoom(c)
    # wall: blue-grey tiles, a wooden ceiling band, a steamed window with snow outside
    lin(c, 0, 0, 0, FLOOR, [(0, (0.30, 0.38, 0.42)), (1, (0.42, 0.50, 0.54))]); c.rectangle(0, 0, W, FLOOR); c.fill()
    tiles(c, 0, 220, W, FLOOR, 90, (0.52, 0.62, 0.66), 3)
    lin(c, 0, 0, 0, 220, [(0, (0.45, 0.30, 0.18)), (1, (0.62, 0.44, 0.27))]); c.rectangle(0, 0, W, 220); c.fill()
    for x in range(0, W, 70): c.set_source_rgba(0, 0, 0, 0.14); c.rectangle(x, 0, 6, 220); c.fill()
    c.set_source_rgba(0, 0, 0, 0.25); c.rectangle(0, 220, W, 12); c.fill()
    wx, wy, ww, wh = 600, 330, 400, 560                       # window over the bath
    c.set_source_rgba(0, 0, 0, 0.25); rrect(c, wx + 10, wy + 14, ww, wh, 10); c.fill()
    lin(c, wx, wy, wx, wy + wh, [(0, (0.70, 0.80, 0.88)), (1, (0.90, 0.94, 0.97))]); c.rectangle(wx, wy, ww, wh); c.fill()
    for k, (cx, cy, r) in enumerate([(680, 760, 160), (860, 790, 200), (960, 700, 120)]):   # snowy hills + pines outside
        c.set_source_rgb(0.97, 0.98, 1.0); c.arc(cx, cy + 120, r, math.pi, 2 * math.pi); c.fill()
    for px in (690, 760, 930):
        c.set_source_rgb(0.25, 0.40, 0.35); c.move_to(px, 650); c.line_to(px - 40, 780); c.line_to(px + 40, 780); c.close_path(); c.fill()
        c.set_source_rgb(0.97, 0.98, 1.0); c.move_to(px, 650); c.line_to(px - 18, 705); c.line_to(px + 18, 705); c.close_path(); c.fill()
    c.set_source_rgba(1, 1, 1, 0.35); c.rectangle(wx, wy, ww, wh); c.fill()               # steam on the glass
    c.set_source_rgb(0.40, 0.28, 0.17); c.set_line_width(20); c.rectangle(wx, wy, ww, wh); c.stroke()
    c.rectangle(wx + ww / 2 - 6, wy, 12, wh); c.fill()
    # wash row: mirror, tap, shower on a hook, plain bottles (no text) on a ledge
    for mx in (TX, TX - 330):
        c.set_source_rgba(0, 0, 0, 0.22); rrect(c, mx - 110 + 8, 960 + 10, 220, 300, 14); c.fill()
        lin(c, mx - 110, 960, mx + 110, 1260, [(0, (0.80, 0.88, 0.92)), (0.5, (0.95, 0.98, 1.0)), (1, (0.72, 0.80, 0.86))]); rrect(c, mx - 110, 960, 220, 300, 14); c.fill()
        c.set_source_rgba(1, 1, 1, 0.5); c.move_to(mx - 80, 990); c.line_to(mx - 30, 990); c.line_to(mx - 90, 1100); c.close_path(); c.fill()
        c.set_source_rgb(0.62, 0.70, 0.74); c.rectangle(mx - 160, 1380, 320, 26); c.fill()          # ledge
        c.set_source_rgba(1, 1, 1, 0.3); c.rectangle(mx - 160, 1380, 320, 5); c.fill()
        for k, col in enumerate([(0.95, 0.95, 0.92), (0.30, 0.45, 0.60), (0.80, 0.55, 0.30)]):        # bottles
            bx = mx - 120 + k * 52
            c.set_source_rgba(0, 0, 0, 0.18); rrect(c, bx + 4, 1296, 40, 86, 10); c.fill()
            lin(c, bx, 0, bx + 40, 0, [(0, tuple(v * 0.8 for v in col)), (0.5, col), (1, tuple(v * 0.75 for v in col))]); rrect(c, bx, 1290, 40, 90, 10); c.fill()
            c.set_source_rgb(0.25, 0.25, 0.28); rrect(c, bx + 12, 1270, 16, 24, 4); c.fill()
        c.set_source_rgb(0.75, 0.78, 0.80); rrect(c, mx + 40, 1420, 90, 30, 10); c.fill()                # tap
        c.set_source_rgb(0.85, 0.87, 0.90); rrect(c, mx + 70, 1230, 26, 70, 8); c.fill()                # shower hook
        c.set_source_rgb(0.80, 0.82, 0.85); c.set_line_width(10); c.move_to(mx + 85, 1440); c.curve_to(mx + 130, 1500, mx + 140, 1360, mx + 84, 1290); c.stroke()
    # stone bath on the right: rim, water, steam
    lin(c, BATH_X0, 0, W, 0, [(0, (0.46, 0.46, 0.44)), (1, (0.36, 0.36, 0.34))]); c.rectangle(BATH_X0, BATH_Y - 70, W - BATH_X0, 90); c.fill()
    rnd = random.Random(12)
    for _ in range(30):
        x = rnd.uniform(BATH_X0, W); y = rnd.uniform(BATH_Y - 66, BATH_Y + 14)
        c.set_source_rgba(0.25, 0.25, 0.23, 0.4); c.save(); c.translate(x, y); c.scale(1, 0.5); c.arc(0, 0, rnd.uniform(10, 26), 0, TWO_PI); c.restore(); c.fill()
    # floor: wet stone tiles with reflections
    lin(c, 0, FLOOR, 0, H, [(0, (0.46, 0.50, 0.50)), (1, (0.32, 0.36, 0.37))]); c.rectangle(0, FLOOR + 20, BATH_X0, H - FLOOR); c.fill()
    tiles(c, 0, FLOOR + 20, BATH_X0, H, 120, (0.48, 0.52, 0.52), 9)
    c.set_source_rgba(1, 1, 1, 0.10)
    for k in range(5): c.save(); c.translate(120 + k * 100, 1700 + (k % 2) * 120); c.scale(1, 0.25); c.arc(0, 0, 40, 0, TWO_PI); c.restore(); c.fill()
    lin(c, 0, WATER, 0, H, [(0, (0.55, 0.75, 0.74)), (1, (0.30, 0.50, 0.52))]); c.rectangle(BATH_X0, WATER, W - BATH_X0, H - WATER); c.fill()
    c.set_source_rgba(1, 1, 1, 0.25); c.rectangle(BATH_X0, WATER, W - BATH_X0, 6); c.fill()
    c.set_source_rgb(0.38, 0.38, 0.36); c.rectangle(BATH_X0 - 30, BATH_Y - 70, 40, H); c.fill()                  # side wall of the bath
    # a spare stool + bucket stacked by the wall
    stool(c, 110, 1700, 0.8); bucket(c, 100, 1620, 0.8)
    c.restore()
    K.glow(c, 800, 300, 800, (1, 0.92, 0.75), 0.22)
    K.glow(c, 950, 1450, 520, (1, 0.80, 0.50), 0.22)
    K.glow(c, 300, 1500, 700, (1, 0.85, 0.6), 0.14)
    K.vignette(c, 0.40)

def stool(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.25); c.save(); c.scale(1, 0.25); c.arc(0, 200, 110, 0, TWO_PI); c.restore(); c.fill()
    lin(c, -100, 0, 100, 0, [(0, (0.78, 0.62, 0.40)), (0.5, HINOKI), (1, (0.74, 0.58, 0.38))]); rrect(c, -100, -10, 200, 34, 10); c.fill()
    c.set_source_rgb(0.70, 0.55, 0.35); rrect(c, -90, 20, 30, 70, 6); c.fill(); rrect(c, 60, 20, 30, 70, 6); c.fill()
    c.set_source_rgba(1, 1, 1, 0.35); c.rectangle(-96, -8, 192, 5); c.fill()
    c.restore()

def bucket(c, x, y, s=1.0, tilt=0.0):
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    lin(c, -60, 0, 60, 0, [(0, (0.72, 0.56, 0.36)), (0.5, HINOKI), (1, (0.70, 0.54, 0.34))])
    c.move_to(-62, -40); c.line_to(62, -40); c.line_to(52, 40); c.line_to(-52, 40); c.close_path(); c.fill()
    c.set_source_rgb(0.40, 0.42, 0.45); c.rectangle(-60, -22, 120, 8); c.fill(); c.rectangle(-55, 18, 110, 8); c.fill()
    c.set_source_rgb(0.62, 0.48, 0.30); c.save(); c.translate(0, -40); c.scale(1, 0.25); c.arc(0, 0, 62, 0, TWO_PI); c.restore(); c.fill()
    c.restore()

def bather(c, x, y, s=0.62, sit=0.0, walk=0.0, arm=0.0, sink=0.0, towel_head=False):
    """Faceless bather in a white wrap; x,y = feet. sit 0..1 lowers onto a stool, walk = phase for the leg swing,
    arm 0..1 raises the right arm (washing / pouring). sink = how far the body is under the water line (clipped)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.18 * (1 - sink)); c.save(); c.scale(1, 0.22); c.arc(0, 0, 120, 0, TWO_PI); c.restore(); c.fill()
    drop = 230 * sit
    sw = math.sin(walk) * 22 * (1 - sit)
    # legs (bent when sitting)
    c.set_source_rgb(*SKIN)
    if sit < 0.5:
        rrect(c, -54 + sw, -250, 46, 250, 22); c.fill(); rrect(c, 8 - sw, -250, 46, 250, 22); c.fill()
    else:
        rrect(c, -60, -260 + drop, 150, 46, 22); c.fill(); rrect(c, 60, -260 + drop, 46, 260 - drop + 10, 22); c.fill()
        rrect(c, -40, -230 + drop, 150, 46, 22); c.fill(); rrect(c, 80, -230 + drop, 46, 230 - drop + 10, 22); c.fill()
    # body: wrap with folds and shading
    by = -560 + drop
    lin(c, -100, by, 100, by, [(0, (0.82, 0.82, 0.80)), (0.45, WRAP), (1, (0.80, 0.80, 0.78))]); rrect(c, -95, by + 60, 190, 300, 60); c.fill()
    c.set_source_rgba(0, 0, 0, 0.07); c.set_line_width(6)
    for k in range(3): c.move_to(-80, by + 140 + k * 60); c.curve_to(-20, by + 150 + k * 60, 30, by + 130 + k * 60, 85, by + 145 + k * 60); c.stroke()
    c.set_source_rgb(*SKIN); rrect(c, -70, by + 20, 140, 70, 30); c.fill()                     # shoulders
    # arms
    c.set_source_rgb(*SKIN)
    rrect(c, -125, by + 60, 40, 220, 20); c.fill()
    c.save(); c.translate(105, by + 70); c.rotate(-2.4 * arm); rrect(c, -20, 0, 40, 220, 20); c.fill(); c.restore()
    # head + hair (hair tied up in a bun)
    hy = by - 20
    c.set_source_rgb(*SKIN); c.arc(0, hy, 78, 0, TWO_PI); c.fill()
    c.set_source_rgb(*HAIR); c.arc(0, hy - 18, 80, math.pi, TWO_PI); c.fill(); c.arc(0, hy - 96, 34, 0, TWO_PI); c.fill()
    c.set_source_rgba(1, 1, 1, 0.25); c.arc(-28, hy - 40, 16, 0, TWO_PI); c.fill()
    if towel_head:
        c.set_source_rgb(0.98, 0.98, 0.98); rrect(c, -60, hy - 140, 120, 40, 14); c.fill()
    c.restore()

def soaker(c, x, t, shake=0.0):
    """Another bather's head above the water (faceless), with a little shake when the rule is broken."""
    dx = math.sin(t * 30) * 8 * shake
    c.set_source_rgba(0.3, 0.5, 0.5, 0.5); c.save(); c.translate(x + dx, WATER + 4); c.scale(1, 0.25); c.arc(0, 0, 70, 0, TWO_PI); c.restore(); c.fill()
    c.set_source_rgb(*SKIN); c.arc(x + dx, WATER - 40, 46, 0, TWO_PI); c.fill()
    c.set_source_rgb(*HAIR); c.arc(x + dx, WATER - 52, 47, math.pi, TWO_PI); c.fill()
    c.set_source_rgb(0.98, 0.98, 0.98); rrect(c, x + dx - 38, WATER - 108, 76, 26, 10); c.fill()    # folded towel on the head

def water_cover(c):
    lin(c, 0, WATER, 0, H, [(0, (0.55, 0.75, 0.74, 1.0)), (1, (0.30, 0.50, 0.52, 1.0))]); c.rectangle(BATH_X0, WATER, W - BATH_X0, H - WATER); c.fill()
    c.set_source_rgba(1, 1, 1, 0.25); c.rectangle(BATH_X0, WATER, W - BATH_X0, 6); c.fill()

def scene(c, t):
    c.save(); zoom(c)
    K.steam(c, t, 640, 1560, 3, 90)
    for i in range(3):
        ph = (t * 0.35 + i / 3) % 1
        c.set_source_rgba(1, 1, 1, 0.30 * (1 - ph)); c.set_line_width(3); c.save(); c.translate(760, WATER + 30); c.scale(1, 0.18); c.arc(0, 0, 40 + 160 * ph, 0, TWO_PI); c.restore(); c.stroke()
    sh = 1.0 if 10.0 <= t < 12.4 else 0.0
    soaker(c, 790, t, sh)
    if t < 12.6:
        # 0-2.4 bather walks in from the left · 2.4-5.4 stops by the wash station (pulse) · 7.9-10.2 walks straight on and
        # steps into the bath (splash) · 10.6 DON'T · the other bather shakes, the water clouds
        if t < 7.9:
            k = ease(seg(t, 0.2, 2.4)); x = lerp(60, 330, k)
            bather(c, x, 1840, walk=t * 7 if t < 2.4 else 0)
            K.pulse(c, t, 2.6, 5.4, 170, 1270, 420, 330, 30, K.GREEN)
            stool(c, SX + 160, SY + 40)
            bucket(c, SX + 260, SY - 10)
        else:
            stool(c, SX + 160, SY + 40); bucket(c, SX + 260, SY - 10)
            k = ease(seg(t, 7.9, 9.2)); x = lerp(330, 690, k)
            step = ease(seg(t, 9.0, 9.8))
            y = lerp(1840, 1930, step)
            bather(c, x, y, walk=t * 8 if t < 9.2 else 0, sink=step)
            water_cover(c)
            if t > 9.6:
                K.drops(c, t, 9.6, 690, WATER, (0.85, 0.95, 0.97))
                q = seg(t, 9.8, 11.0)                                                  # cloudy patch spreading
                c.set_source_rgba(0.62, 0.55, 0.40, 0.35 * q); c.save(); c.translate(720, WATER + 50); c.scale(1, 0.3); c.arc(0, 0, 50 + 110 * q, 0, TWO_PI); c.restore(); c.fill()
            K.pulse(c, t, 10.6, 12.5, 610, 1460, 260, 220, 30, K.RED)
    else:
        u = t - 12.6
        # after the rewind: sits on the stool (13.0-13.8), showers with bubbles (13.8-15.4), pours the bucket (15.6-16.6)
        sit = ease(seg(u, 0.3, 1.1))
        stool(c, SX + 160, SY + 40)
        pour = seg(u, 3.0, 4.0)
        arm = ease(seg(u, 1.2, 1.6)) * (1 - ease(seg(u, 2.6, 2.9))) + ease(seg(u, 3.0, 3.4)) * (1 - ease(seg(u, 4.2, 4.6)))
        if pour <= 0: bucket(c, SX + 260, SY - 10)
        bather(c, SX + 150, 1840, sit=sit, arm=arm)
        if 1.3 < u < 2.9:                                                                 # shower spray + soap bubbles
            for i in range(14):
                ph = (u * 2.2 + i / 14) % 1
                disc(c, SX + 120 + (i % 5 - 2) * 20 + ph * 10, 1410 + ph * 250, 6, (0.75, 0.90, 1.0), 0.8 * (1 - ph))
            rnd = random.Random(int(u * 3))
            for i in range(10):
                bx = SX + 150 + rnd.uniform(-90, 90); by = 1660 - 300 + rnd.uniform(-120, 160)
                c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(3); c.arc(bx, by, rnd.uniform(8, 20), 0, TWO_PI); c.stroke()
        if pour > 0:
            tilt = -1.8 * ease(seg(u, 3.0, 3.5)) * (1 - ease(seg(u, 4.2, 4.6)))
            bx = SX + 260 - 80 * ease(seg(u, 2.9, 3.3)); byy = SY - 10 - 380 * ease(seg(u, 2.9, 3.3)) * (1 - ease(seg(u, 4.3, 4.7)))
            bucket(c, bx, byy, 1.0, tilt)
            if 3.4 < u < 4.3:
                for i in range(16):
                    ph = (u * 3 + i / 16) % 1
                    disc(c, SX + 130 + math.sin(i) * 60, byy + 20 + ph * 300, 9 * (1 - 0.5 * ph), (0.75, 0.90, 1.0), 0.85 * (1 - ph))
        if u > 4.6: K.ring(c, t, 17.3, SX + 150, 1650)
    c.restore()
    if 12.45 <= t < 12.75:
        c.set_source_rgba(1, 1, 1, 0.85 * (1 - abs((t - 12.6) / 0.15))); c.paint()
    if 10.6 <= t < 12.5: K.stamp(c, t, "DON'T", K.RED, 10.6)
    if t >= 13.0: K.stamp(c, t, "DO THIS", K.GREEN, 13.0)
    K.card(c, t, ["The wash area."], 0.6, 2.4, 420)
    K.card(c, t, ["Straight in?"], 8.0, 10.4, 420)
    K.card(c, t, ["Wash, rinse, then pour."], 13.5, 99, 900)

K.run(scene, draw_bg, stamps=(10.6, 13.0), dur=18.0, stills=[1.2, 3.8, 8.6, 9.8, 11.2, 13.9, 14.8, 16.2, 17.6])
