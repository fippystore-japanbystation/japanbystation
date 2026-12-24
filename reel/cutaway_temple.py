# DO / DON'T cutaway, "3 temple mistakes" (dd-b build: three SHORT inserts, each <= 2.5 s, in three NEW sets):
#  A) at a temple hall: clapping (DON'T, clapping is for shrines) -> hands together, silent prayer (DO THIS)
#  B) incense close-up: blowing the flame out (DON'T) -> waving the hand to put it out, stick into the burner (DO THIS)
#  C) hall entrance: stepping onto the wooden floor in shoes (DON'T) -> shoes off, onto the shelf, socks step up (DO THIS)
# Facts: JNTO japan.travel/en/guide/shrine-and-temple-traditions (read 24 Dec 2026): temples: light the incense,
# extinguish the flame by waving your hand rather than blowing it out, put it in the burner, join your hands in silent
# prayer, many fan smoke towards their bodies, no need to clap; you may be required to take off your shoes in temple
# buildings: shelves at the entrance or plastic bags; wear good socks; watch for no-photography signs.
# Scene times: A1 0-2.2 (DON'T 1.2) · A2 2.4-4.6 (DO 2.8) · B1 5.0-7.2 (DON'T 6.3) · B2 7.4-9.8 (DO 7.9)
#              C1 10.0-12.2 (DON'T 11.0) · C2 12.4-14.8 (DO 12.8)
import math, random
import cutkit as K
from cutkit import W, H, seg, ease, back, lerp, rrect, lin, disc, TWO_PI

cairo = K.cairo
VERM = (0.80, 0.20, 0.14); VERM_D = (0.55, 0.12, 0.08); GOLD = (0.95, 0.74, 0.30); BRONZE = (0.36, 0.30, 0.22)
SLEEVE = (0.20, 0.36, 0.52); SKIN = (0.95, 0.79, 0.65)
_SETS = {}

def _surf(fn):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); fn(cairo.Context(s)); return s

def tiles(c, y0, y1, seed=3, top=(0.62, 0.60, 0.56), bottom=(0.42, 0.40, 0.37)):
    rnd = random.Random(seed); lin(c, 0, y0, 0, y1, [(0, top), (1, bottom)]); c.rectangle(0, y0, W, y1 - y0); c.fill()
    y, row = y0, 0
    while y < y1:
        h = 40 + 24 * row; off = (row % 2) * 90
        for x in range(-180 + off, W + 180, 180):
            c.set_source_rgba(0, 0, 0, 0.18); c.rectangle(x, y, 4, h); c.fill()
            c.set_source_rgba(1, 1, 1, rnd.uniform(0.02, 0.07)); c.rectangle(x + 6, y + 4, 170, h - 8); c.fill()
        c.set_source_rgba(0, 0, 0, 0.20); c.rectangle(0, y, W, 4); c.fill()
        y += h; row += 1
    for _ in range(700): disc(c, rnd.uniform(0, W), rnd.uniform(y0, y1), rnd.uniform(1, 3.5), rnd.choice([(0.2, 0.2, 0.2), (0.85, 0.85, 0.8)]), 0.25)

def pillar(c, x, y0, y1, w=110):
    c.set_source_rgba(0, 0, 0, 0.30); c.rectangle(x + 16, y0, w, y1 - y0); c.fill()
    lin(c, x, 0, x + w, 0, [(0, VERM_D), (0.35, VERM), (0.55, (0.92, 0.32, 0.22)), (1, VERM_D)]); c.rectangle(x, y0, w, y1 - y0); c.fill()
    c.set_source_rgba(0.15, 0.10, 0.08, 1); c.rectangle(x - 10, y1 - 40, w + 20, 40); c.fill()       # dark plinth

def lantern(c, x, y, rw=210, rh=360, sway=0.0):
    c.save(); c.translate(x, y); c.rotate(sway)
    c.set_source_rgb(0.12, 0.08, 0.05); c.rectangle(-6, -y, 12, y); c.fill()
    c.set_source_rgba(0, 0, 0, 0.25); c.save(); c.translate(14, rh / 2 + 18); c.scale(rw, rh / 2); c.arc(0, 0, 1, 0, TWO_PI); c.restore(); c.fill()
    g = cairo.LinearGradient(-rw, 0, rw, 0)
    for o, col in [(0, (0.50, 0.06, 0.05)), (0.35, (0.86, 0.16, 0.12)), (0.55, (0.98, 0.32, 0.22)), (1, (0.45, 0.05, 0.04))]: g.add_color_stop_rgb(o, *col)
    c.set_source(g); c.save(); c.translate(0, rh / 2); c.scale(rw, rh / 2); c.arc(0, 0, 1, 0, TWO_PI); c.restore(); c.fill()
    for k in range(1, 9):                                              # paper ribs
        yy = rh * k / 9; ww = rw * math.sqrt(max(0, 1 - ((yy - rh / 2) / (rh / 2)) ** 2))
        c.set_source_rgba(0.35, 0.03, 0.02, 0.45); c.rectangle(-ww, yy, 2 * ww, 3); c.fill()
    c.set_source_rgb(0.12, 0.09, 0.06); rrect(c, -rw * 0.62, -16, rw * 1.24, 34, 8); c.fill(); rrect(c, -rw * 0.62, rh - 18, rw * 1.24, 34, 8); c.fill()
    c.set_source_rgba(1, 1, 1, 0.16); c.save(); c.translate(-rw * 0.45, rh * 0.42); c.scale(rw * 0.12, rh * 0.3); c.arc(0, 0, 1, 0, TWO_PI); c.restore(); c.fill()
    c.restore()

# ---------- set A: in front of a temple hall, offering box ----------
def set_a(c):
    rnd = random.Random(7)
    lin(c, 0, 0, 0, 1400, [(0, (0.10, 0.06, 0.04)), (0.5, (0.26, 0.15, 0.08)), (1, (0.20, 0.12, 0.07))]); c.paint()
    K.glow(c, 540, 1050, 640, (1.0, 0.78, 0.36), 0.42)                  # the altar's gold light deep inside
    for k in range(9):                                                   # lattice doors folded open, gold glow between
        x = 120 + k * 104
        c.set_source_rgba(0.08, 0.05, 0.03, 0.55); c.rectangle(x, 640, 10, 760); c.fill()
    for y in range(660, 1400, 92): c.set_source_rgba(0.08, 0.05, 0.03, 0.35); c.rectangle(110, y, 860, 6); c.fill()
    for _ in range(26): disc(c, rnd.uniform(380, 700), rnd.uniform(880, 1150), rnd.uniform(4, 10), GOLD, rnd.uniform(0.3, 0.7))   # far altar lights
    # eave beams at the top
    lin(c, 0, 0, 0, 260, [(0, (0.06, 0.04, 0.03)), (1, (0.22, 0.13, 0.07))]); c.rectangle(0, 0, W, 260); c.fill()
    for x in range(-20, W, 78):
        lin(c, x, 0, x + 52, 0, [(0, (0.30, 0.18, 0.10)), (1, (0.45, 0.28, 0.15))]); rrect(c, x, 130, 52, 120, 8); c.fill()
        c.set_source_rgb(0.92, 0.88, 0.78); rrect(c, x + 6, 228, 40, 18, 4); c.fill()               # white rafter ends
    lin(c, 0, 250, 0, 330, [(0, VERM), (1, VERM_D)]); c.rectangle(0, 250, W, 80); c.fill()
    pillar(c, 0, 320, 1420, 120); pillar(c, W - 120, 320, 1420, 120)
    lantern(c, 540, 330, 230, 390)
    # stone floor
    tiles(c, 1400, H, seed=4)
    # offering box (wooden, slatted top)
    bx0, bx1, by0, by1 = 140, 940, 1480, 1800
    c.set_source_rgba(0, 0, 0, 0.35); rrect(c, bx0 + 20, by0 + 30, bx1 - bx0, by1 - by0, 14); c.fill()
    lin(c, 0, by0, 0, by1, [(0, (0.52, 0.32, 0.17)), (1, (0.30, 0.18, 0.09))]); rrect(c, bx0, by0, bx1 - bx0, by1 - by0, 14); c.fill()
    for _ in range(50):
        y = rnd.uniform(by0 + 90, by1 - 10); x = rnd.uniform(bx0, bx1 - 160); c.set_source_rgba(0.2, 0.1, 0.04, 0.2); c.rectangle(x, y, rnd.uniform(60, 220), 2); c.fill()
    lin(c, 0, by0 - 50, 0, by0 + 60, [(0, (0.80, 0.60, 0.38)), (1, (0.55, 0.36, 0.20))]); c.rectangle(bx0 - 20, by0 - 50, bx1 - bx0 + 40, 110); c.fill()
    for x in range(bx0, bx1, 48):                                        # slats
        c.set_source_rgba(0.10, 0.05, 0.02, 0.85); c.rectangle(x + 30, by0 - 40, 14, 92); c.fill()
    c.set_source_rgba(1, 1, 1, 0.35); c.rectangle(bx0 - 20, by0 - 50, bx1 - bx0 + 40, 5); c.fill()
    for x in (bx0 + 40, bx1 - 80):                                       # brass corner fittings
        lin(c, x, 0, x + 40, 0, [(0, (0.6, 0.45, 0.15)), (0.5, GOLD), (1, (0.55, 0.40, 0.12))]); rrect(c, x, by0 + 80, 40, 120, 6); c.fill()
    K.vignette(c, 0.48)

# ---------- set B: incense burner close-up ----------
def set_b(c):
    rnd = random.Random(9)
    lin(c, 0, 0, 0, H, [(0, (0.55, 0.20, 0.13)), (0.45, (0.38, 0.16, 0.10)), (1, (0.20, 0.12, 0.08))]); c.paint()
    for k in range(5):                                                   # soft, out-of-focus hall behind
        x = 80 + k * 230; c.set_source_rgba(0.75, 0.22, 0.14, 0.45); c.rectangle(x, 200, 70, 1100); c.fill()
    c.set_source_rgba(0.12, 0.07, 0.04, 0.6); c.rectangle(0, 150, W, 70); c.fill()
    for _ in range(40): disc(c, rnd.uniform(0, W), rnd.uniform(250, 1100), rnd.uniform(18, 60), (1, 0.85, 0.55), rnd.uniform(0.04, 0.12))   # bokeh
    K.glow(c, 760, 420, 500, (1, 0.85, 0.55), 0.25)
    for _ in range(14):                                                  # drifting smoke haze
        x = rnd.uniform(100, 980); y = rnd.uniform(200, 1300); r = rnd.uniform(80, 200)
        g = cairo.RadialGradient(x, y, 5, x, y, r); g.add_color_stop_rgba(0, 0.95, 0.93, 0.90, 0.10); g.add_color_stop_rgba(1, 0.95, 0.93, 0.90, 0)
        c.set_source(g); c.paint()
    # the bronze burner: wide bowl, legs, lion-face handles (plain shapes)
    cx, top = 540, 1420
    c.set_source_rgba(0, 0, 0, 0.35); c.save(); c.translate(cx, 1880); c.scale(520, 60); c.arc(0, 0, 1, 0, TWO_PI); c.restore(); c.fill()
    lin(c, cx - 500, 0, cx + 500, 0, [(0, (0.18, 0.15, 0.11)), (0.3, (0.48, 0.40, 0.29)), (0.45, (0.62, 0.53, 0.38)), (0.7, (0.32, 0.27, 0.20)), (1, (0.15, 0.12, 0.09))])
    c.move_to(cx - 480, top + 30); c.curve_to(cx - 470, top + 380, cx + 470, top + 380, cx + 480, top + 30); c.close_path(); c.fill()
    for sx in (-1, 1):
        c.set_source_rgb(0.22, 0.18, 0.13); c.move_to(cx + sx * 300, top + 300); c.line_to(cx + sx * 380, 1900); c.line_to(cx + sx * 300, 1900); c.line_to(cx + sx * 230, top + 300); c.close_path(); c.fill()
        lin(c, cx + sx * 520 - 50, 0, cx + sx * 520 + 50, 0, [(0, (0.30, 0.25, 0.18)), (0.5, (0.58, 0.48, 0.34)), (1, (0.26, 0.21, 0.15))])
        c.arc(cx + sx * 510, top + 120, 56, 0, TWO_PI); c.fill(); disc(c, cx + sx * 510, top + 120, 26, (0.15, 0.12, 0.09))
    for k in range(3):                                                   # cast bands
        c.set_source_rgba(0, 0, 0, 0.25); c.save(); c.translate(cx, top + 120 + k * 70); c.scale(470 - k * 40, 26); c.arc(0, math.pi * 0, 1, 0, math.pi); c.restore(); c.set_line_width(6); c.stroke()
    lin(c, 0, top - 20, 0, top + 60, [(0, (0.70, 0.60, 0.45)), (1, (0.38, 0.31, 0.22))])           # rim
    c.save(); c.translate(cx, top + 30); c.scale(495, 62); c.arc(0, 0, 1, 0, TWO_PI); c.restore(); c.fill()
    c.save(); c.translate(cx, top + 30); c.scale(455, 46); c.arc(0, 0, 1, 0, TWO_PI); c.restore()   # ash bed
    c.set_source_rgb(0.70, 0.68, 0.64); c.fill()
    for _ in range(260): disc(c, cx + rnd.uniform(-420, 420), top + 30 + rnd.uniform(-34, 34), rnd.uniform(2, 6), rnd.choice([(0.5, 0.48, 0.45), (0.85, 0.84, 0.80)]), 0.6)
    for k in range(16):                                                  # sticks already burning in the ash
        x = cx - 380 + k * 50 + rnd.uniform(-12, 12); h = rnd.uniform(90, 170); a = rnd.uniform(-0.15, 0.15)
        c.save(); c.translate(x, top + 30 + rnd.uniform(-20, 20)); c.rotate(a)
        c.set_source_rgb(0.36, 0.42, 0.24); c.rectangle(-4, -h, 8, h); c.fill(); disc(c, 0, -h, 6, (1, 0.45, 0.15)); c.restore()
    c.set_source_rgba(1, 1, 1, 0.25); c.save(); c.translate(cx - 260, top + 160); c.scale(60, 120); c.arc(0, 0, 1, 0, TWO_PI); c.restore(); c.fill()
    K.vignette(c, 0.45)

# ---------- set C: hall entrance, wooden floor step, shoe shelf ----------
FLOOR_Y = 1420   # top of the raised wooden floor
def set_c(c):
    rnd = random.Random(12)
    K.wall(c, 1200, top=(0.86, 0.80, 0.70), bottom=(0.93, 0.89, 0.81), seed=12)
    lin(c, 0, 0, 0, 260, [(0, (0.20, 0.12, 0.07)), (1, (0.36, 0.22, 0.12))]); c.rectangle(0, 0, W, 260); c.fill()
    for x in (0, 520): pillar(c, x, 240, FLOOR_Y, 90)
    # open sliding doors showing a tatami room
    lin(c, 0, 300, 0, FLOOR_Y, [(0, (0.55, 0.50, 0.32)), (1, (0.78, 0.72, 0.48))]); c.rectangle(110, 300, 400, FLOOR_Y - 300); c.fill()
    for y in range(900, FLOOR_Y, 130): c.set_source_rgba(0.25, 0.30, 0.15, 0.35); c.rectangle(110, y, 400, 8); c.fill()
    c.set_source_rgba(0.98, 0.96, 0.88, 0.9); c.rectangle(130, 320, 360, 420); c.fill()                  # shoji in the back
    for x in range(130, 500, 60): c.set_source_rgba(0.45, 0.32, 0.18, 0.7); c.rectangle(x, 320, 5, 420); c.fill()
    for y in range(320, 745, 70): c.set_source_rgba(0.45, 0.32, 0.18, 0.7); c.rectangle(130, y, 360, 5); c.fill()
    K.glow(c, 310, 560, 380, (1, 0.93, 0.75), 0.35)
    # shoe shelf (cubbies) on the right, a few pairs inside
    sx0, sx1, sy0, sy1 = 640, 1040, 760, FLOOR_Y - 10
    c.set_source_rgba(0, 0, 0, 0.3); rrect(c, sx0 + 16, sy0 + 20, sx1 - sx0, sy1 - sy0, 10); c.fill()
    lin(c, sx0, 0, sx1, 0, [(0, (0.50, 0.32, 0.17)), (1, (0.62, 0.42, 0.24))]); rrect(c, sx0, sy0, sx1 - sx0, sy1 - sy0, 10); c.fill()
    cols, rows = 3, 4; cw = (sx1 - sx0 - 40) / cols; ch = (sy1 - sy0 - 40) / rows
    for i in range(cols):
        for j in range(rows):
            x = sx0 + 20 + i * cw; y = sy0 + 20 + j * ch
            lin(c, 0, y, 0, y + ch, [(0, (0.18, 0.10, 0.05)), (1, (0.30, 0.18, 0.09))]); c.rectangle(x + 6, y + 6, cw - 12, ch - 12); c.fill()
            if (i, j) in ((0, 0), (2, 1), (1, 2), (0, 3), (2, 3)):
                col = rnd.choice([(0.85, 0.85, 0.88), (0.25, 0.28, 0.40), (0.55, 0.30, 0.20)])
                for k in (0, 1): shoe(c, x + cw * (0.32 + k * 0.36), y + ch - 16, col, s=0.55)
    # wooden raised floor (front lip) + stone step + gravel
    lin(c, 0, FLOOR_Y, 0, FLOOR_Y + 70, [(0, (0.86, 0.66, 0.42)), (1, (0.62, 0.43, 0.25))]); c.rectangle(0, FLOOR_Y, W, 70); c.fill()
    c.set_source_rgba(1, 1, 1, 0.4); c.rectangle(0, FLOOR_Y, W, 5); c.fill()
    lin(c, 0, FLOOR_Y + 70, 0, 1620, [(0, (0.32, 0.20, 0.11)), (1, (0.20, 0.12, 0.06))]); c.rectangle(0, FLOOR_Y + 70, W, 1620 - FLOOR_Y - 70); c.fill()
    for x in range(0, W, 140): c.set_source_rgba(0, 0, 0, 0.25); c.rectangle(x, FLOOR_Y + 70, 5, 1620 - FLOOR_Y - 70); c.fill()
    lin(c, 0, 1600, 0, 1720, [(0, (0.72, 0.70, 0.66)), (1, (0.50, 0.48, 0.45))]); rrect(c, 120, 1600, 840, 120, 26); c.fill()   # stone step
    c.set_source_rgba(1, 1, 1, 0.3); rrect(c, 140, 1604, 800, 10, 5); c.fill()
    lin(c, 0, 1720, 0, H, [(0, (0.58, 0.56, 0.52)), (1, (0.40, 0.38, 0.35))]); c.rectangle(0, 1720, W, H - 1720); c.fill()
    for _ in range(900): disc(c, rnd.uniform(0, W), rnd.uniform(1725, H), rnd.uniform(2, 6), rnd.choice([(0.3, 0.3, 0.3), (0.85, 0.84, 0.8), (0.6, 0.58, 0.52)]), 0.5)
    K.vignette(c, 0.40)

def shoe(c, x, y, col=(0.92, 0.92, 0.94), s=1.0, ang=0.0, sole=(0.95, 0.95, 0.95)):
    """Side view sneaker, toe to the right, sole bottom at y."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.25); c.save(); c.scale(1, 0.2); c.arc(0, 30, 120, 0, TWO_PI); c.restore(); c.fill()
    c.set_source_rgb(*sole); rrect(c, -120, -26, 250, 30, 14); c.fill()
    lin(c, 0, -120, 0, -20, [(0, tuple(min(1, v * 1.1) for v in col)), (1, tuple(v * 0.78 for v in col))])
    c.move_to(-118, -24); c.line_to(-112, -110); c.curve_to(-60, -122, -20, -110, 10, -80); c.curve_to(70, -70, 130, -60, 128, -24); c.close_path(); c.fill()
    c.set_source_rgba(1, 1, 1, 0.35); c.rectangle(-90, -100, 60, 8); c.fill()
    for k in range(3): c.set_source_rgba(0, 0, 0, 0.25); c.rectangle(-30 + k * 22, -96 + k * 6, 14, 5); c.fill()   # laces
    c.restore()

def leg(c, hx, hy, fx, fy, col=(0.22, 0.26, 0.36), shod=True, sock=(0.85, 0.30, 0.30), s=1.0, ang=0.0):
    """Trouser leg from hip point down to the foot (sole at fx, fy)."""
    c.set_source_rgb(*col); c.set_line_width(110 * s); c.set_line_cap(1); c.move_to(hx, hy); c.line_to(fx - 10 * s, fy - 120 * s); c.stroke(); c.set_line_cap(0)
    if shod: shoe(c, fx, fy, s=s, ang=ang)
    else:
        c.save(); c.translate(fx, fy); c.rotate(ang); c.scale(s, s)
        c.set_source_rgba(0, 0, 0, 0.2); c.save(); c.scale(1, 0.2); c.arc(0, 20, 110, 0, TWO_PI); c.restore(); c.fill()
        lin(c, 0, -120, 0, 0, [(0, sock), (1, tuple(v * 0.75 for v in sock))])
        c.move_to(-100, -6); c.line_to(-96, -116); c.curve_to(-40, -124, 0, -96, 30, -70); c.curve_to(90, -60, 125, -40, 118, -6); c.close_path(); c.fill()
        c.set_source_rgba(1, 1, 1, 0.25); c.rectangle(-96, -110, 50, 10); c.fill()
        c.restore()

def smoke(c, t, x, y, n=4, a=0.35, spread=1.0):
    for i in range(n):
        ph = (t * 0.55 + i / n) % 1
        xx = x + math.sin(t * 1.7 + i * 1.3 + ph * 4) * 26 * spread * (0.3 + ph)
        r = 10 + 34 * ph * spread
        g = cairo.RadialGradient(xx, y - ph * 360, 1, xx, y - ph * 360, r * 1.8)
        g.add_color_stop_rgba(0, 0.96, 0.95, 0.92, a * math.sin(ph * math.pi)); g.add_color_stop_rgba(1, 0.96, 0.95, 0.92, 0)
        c.set_source(g); c.paint()

def flame(c, t, x, y, k=1.0):
    if k <= 0.02: return
    fl = 1 + 0.12 * math.sin(t * 31) + 0.08 * math.sin(t * 47)
    c.save(); c.translate(x, y); c.scale(k, k * fl)
    g = cairo.RadialGradient(0, -10, 2, 0, -10, 90); g.add_color_stop_rgba(0, 1, 0.8, 0.3, 0.55); g.add_color_stop_rgba(1, 1, 0.6, 0.2, 0); c.set_source(g); c.arc(0, -10, 90, 0, TWO_PI); c.fill()
    c.set_source_rgb(1.0, 0.55, 0.12); c.move_to(0, -78); c.curve_to(34, -40, 30, 6, 0, 10); c.curve_to(-30, 6, -34, -40, 0, -78); c.fill()
    c.set_source_rgb(1.0, 0.92, 0.55); c.move_to(0, -44); c.curve_to(16, -24, 14, 4, 0, 6); c.curve_to(-14, 4, -16, -24, 0, -44); c.fill()
    c.restore()

def sticks(c, t, x, y, ang, lit, burn=0.0):
    """A bundle of 5 incense sticks held at x,y (the hand covers this point), tips up-right along ang."""
    c.save(); c.translate(x, y); c.rotate(ang)
    for k in range(5):
        dx = (k - 2) * 12
        c.set_source_rgb(0.36, 0.45, 0.22); c.rectangle(dx - 5, -430, 10, 520); c.fill()
        c.set_source_rgba(1, 1, 1, 0.25); c.rectangle(dx - 5, -430, 3, 520); c.fill()
        if burn > 0: disc(c, dx, -432, 8, (1.0, 0.42 + 0.2 * math.sin(t * 9 + k), 0.12), burn)
    c.restore()
    tipx = x + math.sin(ang) * 432; tipy = y - math.cos(ang) * 432
    return tipx, tipy

def head(c, x, y, puff=0.0):
    """Faceless head in profile looking right (no features), cheeks puff when blowing."""
    c.set_source_rgba(0, 0, 0, 0.2); c.arc(x + 10, y + 14, 120, 0, TWO_PI); c.fill()
    c.set_source_rgb(*SKIN); c.arc(x, y, 118, 0, TWO_PI); c.fill()
    c.set_source_rgb(*SKIN); c.arc(x + 96 + 16 * puff, y + 40, 46 + 20 * puff, 0, TWO_PI); c.fill()          # cheek
    c.set_source_rgb(0.18, 0.12, 0.09); c.arc(x - 20, y - 30, 120, math.pi * 0.95, math.pi * 2.02); c.fill(); c.arc(x - 70, y + 10, 80, 0, TWO_PI); c.fill()
    c.set_source_rgb(SKIN[0] - 0.06, SKIN[1] - 0.09, SKIN[2] - 0.09); c.arc(x - 18, y + 20, 24, 0, TWO_PI); c.fill()   # ear
    c.set_source_rgb(*SLEEVE); rrect(c, x - 130, y + 120, 240, 300, 80); c.fill()

def breath(c, t, t0, x, y):
    for k in range(4):
        p = seg(t, t0 + k * 0.08, t0 + k * 0.08 + 0.5)
        if 0 < p < 1:
            c.set_source_rgba(1, 1, 1, 0.75 * (1 - p)); c.set_line_width(10); c.set_line_cap(1)
            yy = y - 30 + k * 20; c.move_to(x + 160 * p, yy - 10 * p); c.line_to(x + 160 * p + 70, yy - 14 * p); c.stroke(); c.set_line_cap(0)

def bighand(c, x, y, ang, s=0.85): c.save(); c.translate(x, y); c.scale(s, s); K.hand(c, 0, 0, ang, sleeve=SLEEVE, skin=SKIN); c.restore()

def flash(c, t, t0):
    if t0 <= t < t0 + 0.18: c.set_source_rgba(1, 1, 1, 0.85 * (1 - (t - t0) / 0.18)); c.paint()

# ---------- the scene ----------
def scene(c, t):
    if not _SETS: _SETS.update(a=_surf(set_a), b=_surf(set_b), c=_surf(set_c))
    if t < 4.8:                                        # ---- A: clapping vs silent prayer
        c.set_source_surface(_SETS['a'], 0, 0); c.paint()
        smoke(c, t, 160, 1380, 3, 0.22, 1.6); smoke(c, t + 1.3, 930, 1380, 3, 0.22, 1.6)
        cy = 1000
        if t < 2.3:
            # hands rise 0-0.5, two loud claps at 0.75 and 1.15, ring bursts
            rise = ease(seg(t, 0.0, 0.5))
            d = 260
            for tc in (0.75, 1.15):
                if tc - 0.25 <= t < tc + 0.18:
                    p = seg(t, tc - 0.25, tc); q = seg(t, tc, tc + 0.18)
                    d = lerp(260, 70, ease(p)) if t < tc else lerp(70, 220, ease(q))
            if t >= 1.33: d = lerp(220, 250, ease(seg(t, 1.33, 1.8)))
            yy = lerp(1500, cy, rise)
            bighand(c, 540 - d, yy, 0.55); bighand(c, 540 + d, yy, -0.55)
            for tc in (0.75, 1.15):
                K.ring(c, t, tc, 540, cy - 30, (1, 0.85, 0.3), 0.45)
                if tc <= t < tc + 0.3:                 # clap burst lines
                    p = seg(t, tc, tc + 0.3)
                    for k in range(8):
                        a = k * TWO_PI / 8; r0 = 120 + 160 * p
                        c.set_source_rgba(1, 0.92, 0.5, 1 - p); c.set_line_width(12); c.set_line_cap(1)
                        c.move_to(540 + math.cos(a) * r0, cy - 30 + math.sin(a) * r0); c.line_to(540 + math.cos(a) * (r0 + 70), cy - 30 + math.sin(a) * (r0 + 70)); c.stroke(); c.set_line_cap(0)
        else:
            flash(c, t, 2.3)
            # hands come together slowly, held still, slight bow dip; gold calm glow
            k = ease(seg(t, 2.35, 2.9)); d = lerp(240, 74, k)
            dip = 40 * math.sin(math.pi * seg(t, 3.1, 4.1))
            yy = lerp(1300, cy, ease(seg(t, 2.3, 2.7))) + dip
            if t > 2.9:
                K.glow(c, 540, cy - 40, 420, (1, 0.9, 0.6), 0.28 * seg(t, 2.9, 3.4))
                K.ring(c, t, 2.95, 540, cy - 40, K.GREEN, 0.9)
            bighand(c, 540 - d, yy, 0.18 + 0.37 * (1 - k)); bighand(c, 540 + d, yy, -0.18 - 0.37 * (1 - k))
        if 1.2 <= t < 2.3: K.stamp(c, t, "DON'T", K.RED, 1.2)
        if t >= 2.8: K.stamp(c, t, "DO THIS", K.GREEN, 2.8)
    elif t < 9.9:                                      # ---- B: incense
        c.set_source_surface(_SETS['b'], 0, 0); c.paint()
        for k in range(6): smoke(c, t + k * 0.37, 210 + k * 130, 1380, 3, 0.28, 1.2)
        if t < 7.3:
            # stick bundle lit, held in front; head leans in 5.5-5.9, cheeks puff, blows 5.9-6.3, flame dies
            hx, hy = 640, 1500
            tipx, tipy = sticks(c, t, hx, hy, 0.28, True, 1.0)
            fk = 1.0 if t < 6.0 else 1 - ease(seg(t, 6.0, 6.25))
            lean = ease(seg(t, 5.4, 5.9))
            hdx, hdy = lerp(-160, tipx - 330, lean), tipy + 40
            head(c, hdx, hdy, seg(t, 5.7, 5.9) * (1 - seg(t, 6.2, 6.4)))
            if 5.9 <= t < 6.6: breath(c, t, 5.9, hdx + 150, hdy + 40)
            flame(c, t, tipx + (8 * math.sin(t * 40) if 5.95 < t < 6.25 else 0), tipy - 6, fk * 1.1)
            if t > 6.25: smoke(c, t, tipx, tipy, 3, 0.45, 0.8)
            bighand(c, hx, hy, -0.35, 0.8)
            if 6.0 <= t < 6.6: K.drops(c, t, 6.0, tipx, tipy, (0.95, 0.5, 0.2))      # sparks scatter
        else:
            flash(c, t, 7.3)
            # relit, hand waves the bundle side to side 7.5-8.1, flame out, then stick goes down into the ash 8.4-9.2
            wave = math.sin(seg(t, 7.45, 8.15) * math.pi * 3) * 0.35 * (1 - seg(t, 8.0, 8.2))
            down = ease(seg(t, 8.4, 9.2))
            hx, hy = lerp(640, 560, down), lerp(1500, 1330, down)
            ang = lerp(0.28, 0.0, down) + wave
            if down > 0.6:                              # sticks now stand in the ash (draw before the bowl rim? keep simple: shorter)
                pass
            tipx, tipy = sticks(c, t, hx, hy - 160 * down, ang, True, 1.0)
            fk = 1.0 if t < 7.7 else 1 - ease(seg(t, 7.7, 8.05))
            flame(c, t, tipx, tipy - 6, fk * 1.1)
            if t > 7.9: smoke(c, t, tipx, tipy, 4, 0.5, 0.9)
            if t < 9.3: bighand(c, hx, hy, -0.35 + wave * 0.6, 0.8)
            else:
                rel = ease(seg(t, 9.3, 9.8)); bighand(c, hx + 120 * rel, hy + 260 * rel, -0.35, 0.8)
            if t > 9.25: K.ring(c, t, 9.25, 540, 1460, K.GREEN, 0.7)
            if t > 7.6:                                 # motion arcs of the wave
                p = seg(t, 7.5, 8.2)
                if p < 1:
                    c.set_source_rgba(1, 1, 1, 0.5 * (1 - p)); c.set_line_width(8); c.arc(hx, hy, 300, -math.pi / 2 - 0.5, -math.pi / 2 + 0.5); c.stroke()
        if 6.3 <= t < 7.3: K.stamp(c, t, "DON'T", K.RED, 6.3)
        if t >= 7.9: K.stamp(c, t, "DO THIS", K.GREEN, 7.9)
    else:                                              # ---- C: shoes
        c.set_source_surface(_SETS['c'], 0, 0); c.paint()
        if t < 12.3:
            # sneaker foot lifts from the gravel 10.1-10.7 and plants on the wooden floor (dirt crumbs fly)
            p = ease(seg(t, 10.1, 10.75))
            fx = lerp(330, 560, p); fy = lerp(1880, FLOOR_Y + 4, p) - 140 * math.sin(math.pi * p)
            leg(c, 260, 1300 - 100 * p, 230, 1880, shod=True, s=1.0)
            leg(c, 330, 1250, fx, fy, shod=True, s=1.0, ang=-0.1 * math.sin(math.pi * p))
            if t > 10.75:
                K.drops(c, t, 10.75, fx, FLOOR_Y - 10, (0.35, 0.25, 0.15))
                for k in range(7): disc(c, fx - 90 + k * 34, FLOOR_Y + 6 - (k % 2) * 4, 7, (0.35, 0.25, 0.15), 0.85)
                K.pulse(c, t, 10.8, 12.3, fx - 160, FLOOR_Y - 150, 320, 190, 30, K.RED)
        else:
            flash(c, t, 12.3)
            # shoes already off on the step 12.4; a hand slides them into a cubby 12.5-13.1; socked foot steps up 13.2-13.9
            slide = ease(seg(t, 12.5, 13.1))
            sx_, sy_ = lerp(420, 773, slide), lerp(1600, 1067, slide)
            sc = lerp(1.0, 0.55, slide)
            for k in (0, 1): shoe(c, sx_ + k * 200 * sc, sy_, (0.92, 0.92, 0.94), s=sc)
            if t < 13.2: bighand(c, sx_ + 260 * sc, sy_ - 80, -0.9, 0.55)
            if 13.0 <= t: K.ring(c, t, 13.05, 870, 1050, K.GREEN, 0.7)
            p = ease(seg(t, 13.2, 13.9))
            fx = lerp(330, 560, p); fy = lerp(1880, FLOOR_Y + 4, p) - 140 * math.sin(math.pi * p)
            leg(c, 260, 1300 - 100 * p, 230, 1880, shod=False)
            leg(c, 330, 1250, fx, fy, shod=False, ang=-0.1 * math.sin(math.pi * p))
            if t > 13.9: K.ring(c, t, 13.9, fx, FLOOR_Y - 40, K.GREEN, 0.7)
        if 11.0 <= t < 12.3: K.stamp(c, t, "DON'T", K.RED, 11.0)
        if t >= 12.8: K.stamp(c, t, "DO THIS", K.GREEN, 12.8)
    K.card(c, t, ["Clapping?"], 0.3, 2.2, 420); K.card(c, t, ["Hands together,", "pray quietly."], 2.5, 4.7, 420)
    K.card(c, t, ["Blow it out?"], 5.2, 7.2, 420); K.card(c, t, ["Wave your hand."], 7.5, 9.8, 420)
    K.card(c, t, ["Shoes on the floor?"], 10.2, 12.2, 420); K.card(c, t, ["Shoes off, on the shelf."], 12.5, 14.8, 420)

def draw_bg(c): c.set_source_rgb(0, 0, 0); c.paint()

K.run(scene, draw_bg, stamps=(1.2, 2.8, 6.3, 7.9, 11.0, 12.8), dur=14.8,
      stills=[0.9, 1.5, 3.3, 5.6, 6.1, 6.6, 7.8, 8.8, 10.5, 11.3, 12.9, 13.7])
