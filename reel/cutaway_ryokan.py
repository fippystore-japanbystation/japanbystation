# DO / DON'T cutaway, "3 mistakes at a Japanese inn (ryokan)" (dd-b build: SHORT inserts in three NEW sets):
#  A) room threshold, low side view: slippers walk from the wooden corridor onto the tatami (DON'T) ->
#     slippers left on the wood, socked foot steps onto the mats (DO THIS)
#  B) tatami room: suitcase dragged on its wheels across the mats, straw scuffs fly (DON'T) ->
#     two hands lift it and carry it (DO THIS)
#  C) inn entrance at night, glass doors to a snowy street: guest in the inn's robe + slippers heads out (DON'T) ->
#     a bell on the front desk rings (ask first), then the guest leaves in a coat and shoes (DO THIS)
# Facts: Aichi Now (official Aichi travel guide) "Etiquette for an enjoyable stay at a ryokan", read 24 Dec 2026:
#  "You shouldn't wear slippers in the guest rooms"; tatami "easily get damaged when large pieces of luggage are
#  dragged around on them"; don't go outside the building in a yukata and slippers (rules vary, check with staff);
#  don't take yukatas home.
# Scene times: A1 0-2.2 (DON'T 1.2) · A2 2.4-4.6 (DO 2.8) · B1 5.0-7.2 (DON'T 6.3) · B2 7.4-9.8 (DO 7.9)
#              C1 10.0-12.2 (DON'T 11.0) · C2 12.4-14.8 (DO 12.8)
import math, random
import cutkit as K
from cutkit import W, H, seg, ease, back, lerp, rrect, lin, disc, TWO_PI

cairo = K.cairo
SKIN = (0.95, 0.79, 0.65); SOCK = (0.96, 0.95, 0.92)
TAT = (0.80, 0.74, 0.46); TAT_D = (0.62, 0.56, 0.32); HERI = (0.12, 0.16, 0.14)
INDIGO = (0.14, 0.20, 0.38); SLIP = (0.42, 0.24, 0.13)
_SETS = {}

def _surf(fn):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); fn(cairo.Context(s)); return s

def weave(c, x0, y0, x1, y1, horiz=True, seed=1):
    """A tatami mat: straw weave lines, a soft sheen, and a dark cloth border on the long sides."""
    rnd = random.Random(seed)
    if horiz: lin(c, 0, y0, 0, y1, [(0, TAT), (0.5, (0.86, 0.80, 0.52)), (1, TAT_D)])
    else: lin(c, x0, 0, x1, 0, [(0, TAT_D), (0.5, (0.86, 0.80, 0.52)), (1, TAT)])
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    step = 9
    if horiz:
        y = y0
        while y < y1:
            c.set_source_rgba(0.40, 0.34, 0.14, rnd.uniform(0.10, 0.22)); c.rectangle(x0, y, x1 - x0, 2); c.fill(); y += step
        c.set_source_rgb(*HERI); c.rectangle(x0, y0, x1 - x0, 18); c.fill(); c.rectangle(x0, y1 - 18, x1 - x0, 18); c.fill()
        c.set_source_rgba(1, 1, 1, 0.12); c.rectangle(x0, y0 + 4, x1 - x0, 3); c.fill()
    else:
        x = x0
        while x < x1:
            c.set_source_rgba(0.40, 0.34, 0.14, rnd.uniform(0.10, 0.22)); c.rectangle(x, y0, 2, y1 - y0); c.fill(); x += step
        c.set_source_rgb(*HERI); c.rectangle(x0, y0, 18, y1 - y0); c.fill(); c.rectangle(x1 - 18, y0, 18, y1 - y0); c.fill()
    for _ in range(int((x1 - x0) * (y1 - y0) / 2500)):
        disc(c, rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(1, 2.5), (0.95, 0.9, 0.6), 0.25)

def planks(c, x0, y0, x1, y1, seed=3, base=((0.66, 0.44, 0.24), (0.46, 0.29, 0.15))):
    rnd = random.Random(seed); lin(c, 0, y0, 0, y1, [(0, base[0]), (1, base[1])]); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    y = y0
    while y < y1:
        c.set_source_rgba(0, 0, 0, 0.22); c.rectangle(x0, y, x1 - x0, 4); c.fill()
        for _ in range(6):
            xx = rnd.uniform(x0, x1); L = rnd.uniform(120, 420)
            c.set_source_rgba(0.30, 0.18, 0.08, rnd.uniform(0.10, 0.25)); c.set_line_width(2); c.move_to(xx, y + rnd.uniform(10, 50)); c.rel_line_to(L, rnd.uniform(-3, 3)); c.stroke()
        y += 64
    c.set_source_rgba(1, 0.92, 0.75, 0.10); c.rectangle(x0, y0, x1 - x0, 14); c.fill()

def fusuma(c, x, y, w, h, seed=5):
    rnd = random.Random(seed)
    c.set_source_rgba(0, 0, 0, 0.25); c.rectangle(x + 10, y + 12, w, h); c.fill()
    lin(c, x, y, x, y + h, [(0, (0.96, 0.93, 0.85)), (1, (0.88, 0.84, 0.74))]); c.rectangle(x, y, w, h); c.fill()
    for _ in range(5):                                               # soft ink mountains, the classic door painting
        cx, cy, r = rnd.uniform(x + 40, x + w - 40), y + h * rnd.uniform(0.55, 0.8), rnd.uniform(60, 140)
        c.set_source_rgba(0.40, 0.46, 0.44, 0.18); c.move_to(cx - r, cy); c.curve_to(cx - r / 3, cy - r, cx + r / 3, cy - r, cx + r, cy); c.close_path(); c.fill()
    c.set_source_rgb(0.20, 0.12, 0.07); c.set_line_width(14); c.rectangle(x, y, w, h); c.stroke()
    lin(c, x + w - 70, y + h / 2 - 34, x + w - 40, y + h / 2 + 34, [(0, (0.55, 0.42, 0.18)), (1, (0.85, 0.70, 0.35))])
    c.arc(x + w - 55, y + h / 2, 22, 0, TWO_PI); c.fill()            # round door pull

def andon(c, x, y):
    c.set_source_rgba(0, 0, 0, 0.25); c.save(); c.translate(x + 10, y + 6); c.scale(110, 20); c.arc(0, 0, 1, 0, TWO_PI); c.restore(); c.fill()
    c.set_source_rgb(0.22, 0.13, 0.07); c.rectangle(x - 80, y - 20, 160, 20); c.fill()
    lin(c, x - 70, 0, x + 70, 0, [(0, (0.95, 0.80, 0.50)), (0.5, (1.0, 0.95, 0.78)), (1, (0.92, 0.76, 0.46))]); c.rectangle(x - 70, y - 300, 140, 280); c.fill()
    c.set_source_rgb(0.22, 0.13, 0.07)
    for xx in (x - 74, x + 66): c.rectangle(xx, y - 310, 8, 300); c.fill()
    for yy in (y - 310, y - 165): c.rectangle(x - 74, yy, 148, 8); c.fill()

# ---------- set A: room threshold, low side view ----------
SILL = 560
def set_a(c):
    K.wall(c, 1420, top=(0.84, 0.77, 0.64), bottom=(0.92, 0.87, 0.76), seed=21)
    lin(c, 0, 0, 0, 240, [(0, (0.22, 0.13, 0.07)), (1, (0.38, 0.24, 0.13))]); c.rectangle(0, 0, W, 240); c.fill()   # lintel beam
    c.set_source_rgba(1, 1, 1, 0.12); c.rectangle(0, 236, W, 4); c.fill()
    fusuma(c, 600, 300, 430, 1120, seed=7)                             # sliding door of the room (right), half open
    lin(c, 60, 0, 520, 0, [(0, (0.30, 0.20, 0.12)), (1, (0.42, 0.29, 0.17))]); c.rectangle(60, 300, 470, 1120); c.fill()   # dim corridor wall
    for x in range(60, 530, 94): c.set_source_rgba(0, 0, 0, 0.18); c.rectangle(x, 300, 5, 1120); c.fill()
    K.glow(c, 820, 900, 520, (1, 0.86, 0.55), 0.35); andon(c, 900, 1420)
    # floor band seen low: corridor planks (left) | dark sill | tatami (right, a step higher)
    planks(c, 0, 1420, SILL, H, seed=4)
    c.set_source_rgb(0.18, 0.10, 0.05); c.rectangle(SILL - 6, 1395, 34, H - 1395); c.fill()
    c.set_source_rgba(1, 1, 1, 0.18); c.rectangle(SILL - 6, 1395, 34, 4); c.fill()
    weave(c, SILL + 28, 1395, W, H, horiz=True, seed=9)
    c.set_source_rgb(*HERI); c.rectangle(SILL + 28, 1395, W - SILL - 28, 22); c.fill()
    c.set_source_rgba(0, 0, 0, 0.25); c.rectangle(SILL + 28, 1417, W - SILL - 28, 10); c.fill()
    K.vignette(c, 0.42)

def slipper(c, x, y, s=1.0, col=SLIP, ang=0.0):
    """Side view open-back slipper, toe to the right, sole bottom at y."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.25); c.save(); c.scale(1, 0.2); c.arc(0, 24, 125, 0, TWO_PI); c.restore(); c.fill()
    lin(c, 0, -30, 0, 0, [(0, (0.86, 0.80, 0.70)), (1, (0.66, 0.60, 0.50))]); rrect(c, -125, -26, 255, 28, 12); c.fill()   # sole
    lin(c, 0, -110, 0, -20, [(0, tuple(min(1, v * 1.25) for v in col)), (1, col)])
    c.move_to(-10, -24); c.curve_to(10, -95, 90, -100, 128, -30); c.line_to(128, -24); c.close_path(); c.fill()           # toe cap
    c.set_source_rgba(1, 1, 1, 0.25); c.move_to(20, -70); c.curve_to(50, -88, 80, -86, 100, -66); c.set_line_width(6); c.stroke()
    c.restore()

def leg(c, hx, hy, fx, fy, foot='slipper', s=1.0, ang=0.0, col=INDIGO):
    c.set_source_rgb(*col); c.set_line_width(120 * s); c.set_line_cap(1); c.move_to(hx, hy); c.line_to(fx - 10 * s, fy - 120 * s); c.stroke(); c.set_line_cap(0)
    for k in range(3):                                                # robe stripes on the leg
        c.set_source_rgba(1, 1, 1, 0.20); c.set_line_width(6); c.move_to(lerp(hx, fx, 0.2 + 0.25 * k) - 40, lerp(hy, fy - 120, 0.2 + 0.25 * k)); c.rel_line_to(80, 0); c.stroke()
    c.save(); c.translate(fx, fy); c.rotate(ang); c.scale(s, s)
    c.set_source_rgb(*SKIN); rrect(c, -50, -150, 90, 70, 30); c.fill()                                  # ankle
    if foot == 'sock' or foot == 'slipper':
        c.set_source_rgba(0, 0, 0, 0.2); c.save(); c.scale(1, 0.2); c.arc(0, 20, 110, 0, TWO_PI); c.restore(); c.fill()
        lin(c, 0, -120, 0, 0, [(0, SOCK), (1, (0.82, 0.81, 0.78))])
        c.move_to(-100, -6); c.line_to(-96, -116); c.curve_to(-40, -124, 0, -96, 30, -70); c.curve_to(90, -60, 125, -40, 118, -6); c.close_path(); c.fill()
    c.restore()
    if foot == 'slipper': slipper(c, fx + 4, fy + 4, s, ang=ang)

def scuffs(c, t, t0, x, y):
    for k in range(9):
        p = seg(t, t0 + k * 0.03, t0 + k * 0.03 + 0.55)
        if 0 < p < 1:
            a = -math.pi / 2 + (k - 4) * 0.28; r = 40 + 240 * p
            c.save(); c.translate(x + math.cos(a) * r, y + math.sin(a) * r + 200 * p * p); c.rotate(k + t * 6)
            c.set_source_rgba(0.88, 0.80, 0.48, 1 - p); c.rectangle(-16, -3, 32, 6); c.fill(); c.restore()

# ---------- set B: tatami room from above ----------
def set_b(c):
    rnd = random.Random(31)
    # back: shoji window wall with winter light, low table with tea set
    K.wall(c, 760, top=(0.80, 0.74, 0.62), bottom=(0.88, 0.83, 0.72), seed=31)
    lin(c, 0, 120, 0, 700, [(0, (0.97, 0.96, 0.92)), (1, (0.90, 0.88, 0.82))]); c.rectangle(80, 120, 920, 560); c.fill()
    for x in range(80, 1010, 92): c.set_source_rgba(0.35, 0.22, 0.12, 0.85); c.rectangle(x, 120, 7, 560); c.fill()
    for y in range(120, 690, 80): c.set_source_rgba(0.35, 0.22, 0.12, 0.85); c.rectangle(80, y, 920, 7); c.fill()
    for x in range(140, 1000, 60):                                     # snowy branch shadow on the paper
        c.set_source_rgba(0.40, 0.36, 0.30, 0.10); c.arc(x + rnd.uniform(-20, 20), 300 + rnd.uniform(-80, 140), rnd.uniform(20, 46), 0, TWO_PI); c.fill()
    K.glow(c, 540, 420, 700, (1, 0.98, 0.92), 0.35)
    lin(c, 0, 700, 0, 780, [(0, (0.30, 0.18, 0.09)), (1, (0.20, 0.12, 0.06))]); c.rectangle(0, 690, W, 90); c.fill()
    # mats: four tatami in a classic layout
    weave(c, 0, 780, 560, 1340, horiz=False, seed=32); weave(c, 560, 780, W, 1060, horiz=True, seed=33)
    weave(c, 560, 1060, W, 1340, horiz=True, seed=34); weave(c, 0, 1340, W, H, horiz=True, seed=35)
    # low table with tea set at the top left
    c.set_source_rgba(0, 0, 0, 0.28); rrect(c, 70, 860, 400, 230, 26); c.fill()
    lin(c, 0, 830, 0, 1060, [(0, (0.42, 0.20, 0.10)), (1, (0.28, 0.13, 0.06))]); rrect(c, 50, 830, 400, 220, 26); c.fill()
    c.set_source_rgba(1, 1, 1, 0.18); rrect(c, 70, 840, 360, 18, 9); c.fill()
    for (x, y, r) in ((170, 930, 46), (300, 950, 40)):                 # tea cups seen from above
        disc(c, x, y + 6, r, (0, 0, 0), 0.2); disc(c, x, y, r, (0.92, 0.90, 0.84)); disc(c, x, y, r - 12, (0.50, 0.62, 0.30))
    lin(c, 360, 0, 430, 0, [(0, (0.24, 0.24, 0.26)), (1, (0.45, 0.45, 0.48))]); c.arc(390, 905, 44, 0, TWO_PI); c.fill()   # teapot
    K.vignette(c, 0.40)

def suitcase(c, x, y, tilt=0.0, s=1.0):
    """Upright four-wheel case, wheels at y; x = centre."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.25); c.save(); c.scale(1, 0.18); c.arc(10, 40, 230, 0, TWO_PI); c.restore(); c.fill()
    for wx in (-150, 150): disc(c, wx, -14, 26, (0.12, 0.12, 0.14)); disc(c, wx, -14, 10, (0.5, 0.5, 0.55))
    lin(c, -190, 0, 190, 0, [(0, (0.10, 0.36, 0.46)), (0.4, (0.20, 0.56, 0.66)), (1, (0.08, 0.30, 0.38))]); rrect(c, -190, -560, 380, 530, 46); c.fill()
    for k in range(4): c.set_source_rgba(0, 0, 0, 0.18); c.rectangle(-150 + k * 100, -540, 10, 490); c.fill()
    c.set_source_rgba(1, 1, 1, 0.25); rrect(c, -170, -545, 60, 470, 26); c.fill()
    c.set_source_rgb(0.18, 0.18, 0.20); c.rectangle(-70, -760, 14, 200); c.rectangle(56, -760, 14, 200); c.fill(); rrect(c, -90, -790, 180, 46, 20); c.fill()
    c.restore()

# ---------- set C: inn entrance at night, glass doors to a snowy street ----------
def set_c(c):
    rnd = random.Random(41)
    K.panels(c, 0, 1400, step=110, top=(0.36, 0.22, 0.12), bottom=(0.48, 0.31, 0.17))
    # glass doors in the middle: night street outside, lanterns, snow on the ground
    lin(c, 0, 260, 0, 1400, [(0, (0.06, 0.08, 0.16)), (1, (0.16, 0.18, 0.28))]); c.rectangle(300, 260, 480, 1140); c.fill()
    for k in range(4):                                                 # houses across the street
        x = 300 + k * 130; c.set_source_rgb(0.10, 0.10, 0.14); c.rectangle(x, 700 - k % 2 * 60, 120, 500); c.fill()
        c.set_source_rgba(1, 0.78, 0.40, 0.8); c.rectangle(x + 30, 860, 50, 70); c.fill()
    for (x, y) in ((380, 640), (700, 600)):
        K.glow(c, x, y, 150, (1, 0.55, 0.25), 0.55); c.set_source_rgb(0.85, 0.25, 0.15); c.save(); c.translate(x, y); c.scale(46, 66); c.arc(0, 0, 1, 0, TWO_PI); c.restore(); c.fill()
    lin(c, 0, 1200, 0, 1400, [(0, (0.82, 0.86, 0.94)), (1, (0.66, 0.70, 0.80))]); c.rectangle(300, 1200, 480, 200); c.fill()   # snow
    c.set_source_rgb(0.20, 0.12, 0.06)
    for x in (290, 530, 770): c.rectangle(x, 250, 20, 1160); c.fill()
    c.rectangle(290, 250, 500, 20); c.fill()
    c.set_source_rgba(1, 1, 1, 0.10); c.move_to(330, 300); c.line_to(420, 300); c.line_to(330, 520); c.close_path(); c.fill()
    # noren above the door
    for k in range(3):
        x0 = 300 + k * 160; lin(c, x0, 0, x0 + 150, 0, [(0, INDIGO), (0.5, (0.22, 0.30, 0.52)), (1, INDIGO)]); c.rectangle(x0, 120, 150, 210); c.fill()
    disc(c, 540, 220, 52, (0.96, 0.95, 0.90))
    # front desk on the left with a call bell, a vase on the right
    c.set_source_rgba(0, 0, 0, 0.3); rrect(c, -20, 1080, 300, 340, 10); c.fill()
    lin(c, 0, 1040, 0, 1400, [(0, (0.60, 0.38, 0.20)), (1, (0.40, 0.24, 0.12))]); c.rectangle(-30, 1040, 290, 360); c.fill()
    c.set_source_rgba(1, 1, 1, 0.25); c.rectangle(-30, 1040, 290, 6); c.fill()
    lin(c, 120, 0, 220, 0, [(0, (0.62, 0.48, 0.16)), (0.5, (0.95, 0.82, 0.40)), (1, (0.55, 0.40, 0.12))]); c.arc(170, 1040, 46, math.pi, TWO_PI); c.fill(); disc(c, 170, 988, 10, (0.9, 0.8, 0.4))
    lin(c, 880, 0, 980, 0, [(0, (0.30, 0.34, 0.40)), (1, (0.55, 0.60, 0.66))]); rrect(c, 880, 1140, 100, 260, 40); c.fill()
    c.set_source_rgb(0.30, 0.45, 0.22); c.arc(930, 1090, 70, 0, TWO_PI); c.fill(); disc(c, 905, 1070, 16, (0.85, 0.25, 0.2)); disc(c, 955, 1100, 14, (0.85, 0.25, 0.2))
    K.glow(c, 540, 260, 700, (1, 0.85, 0.55), 0.22)
    # polished wooden floor + entrance stone strip
    planks(c, 0, 1400, W, H, seed=42, base=((0.62, 0.40, 0.21), (0.40, 0.25, 0.12)))
    lin(c, 0, 1400, 0, 1440, [(0, (0.70, 0.68, 0.64)), (1, (0.52, 0.50, 0.46))]); c.rectangle(290, 1400, 500, 40); c.fill()
    K.vignette(c, 0.42)

def guest(c, x, y, s=1.0, robe=True, step=0.0):
    """Faceless guest, feet at x,y. robe=True: striped indigo yukata + obi + slippers; else coat + boots."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.18); c.save(); c.scale(1, 0.22); c.arc(0, 0, 150, 0, TWO_PI); c.restore(); c.fill()
    sw = math.sin(step * math.pi * 2) * 26
    if robe:
        for fx in (-40 + sw, 40 - sw):
            c.set_source_rgb(*SKIN); rrect(c, fx - 22, -70, 44, 60, 16); c.fill(); slipper(c, fx + 20, 0, 0.55)
        lin(c, -130, 0, 130, 0, [(0, (0.10, 0.15, 0.30)), (0.5, INDIGO), (1, (0.10, 0.15, 0.30))])
        c.move_to(-110, -600); c.line_to(110, -600); c.line_to(130, -70); c.line_to(-130, -70); c.close_path(); c.fill()
        for k in range(6): c.set_source_rgba(1, 1, 1, 0.22); c.rectangle(-120 + k * 44, -590, 8, 515); c.fill()
        c.set_source_rgb(0.62, 0.16, 0.14); c.rectangle(-116, -390, 232, 56); c.fill()                       # obi
        c.set_source_rgba(1, 1, 1, 0.5); c.move_to(-40, -600); c.line_to(20, -470); c.set_line_width(10); c.stroke()  # collar overlap
    else:
        for fx in (-40 + sw, 40 - sw):
            c.set_source_rgb(0.15, 0.12, 0.10); rrect(c, fx - 34, -120, 68, 120, 18); c.fill(); rrect(c, fx - 34, -36, 96, 36, 14); c.fill()
        c.set_source_rgb(0.20, 0.22, 0.28); rrect(c, -62, -330, 54, 220, 22); c.fill(); rrect(c, 8, -330, 54, 220, 22); c.fill()
        lin(c, -130, 0, 130, 0, [(0, (0.45, 0.30, 0.18)), (0.5, (0.66, 0.46, 0.28)), (1, (0.42, 0.28, 0.16))])
        rrect(c, -125, -620, 250, 330, 70); c.fill()
        c.set_source_rgb(0.75, 0.20, 0.18); rrect(c, -80, -640, 160, 40, 18); c.fill()                        # scarf
    c.set_source_rgb(*SKIN); c.arc(0, -690, 80, 0, TWO_PI); c.fill()
    c.set_source_rgb(0.16, 0.12, 0.10); c.arc(0, -712, 82, math.pi, TWO_PI); c.fill()
    c.restore()

def bighand(c, x, y, ang, s=0.85): c.save(); c.translate(x, y); c.scale(s, s); K.hand(c, 0, 0, ang, sleeve=INDIGO, skin=SKIN); c.restore()

def flash(c, t, t0):
    if t0 <= t < t0 + 0.18: c.set_source_rgba(1, 1, 1, 0.85 * (1 - (t - t0) / 0.18)); c.paint()

def snow(c, t, x0, x1, y0, y1, n=40):
    rnd = random.Random(5)
    for i in range(n):
        x = rnd.uniform(x0, x1); sp = rnd.uniform(60, 140); ph = rnd.uniform(0, 1)
        y = y0 + ((ph * (y1 - y0) + t * sp) % (y1 - y0)); xx = x + math.sin(t * 1.3 + i) * 10
        if x0 < xx < x1: disc(c, xx, y, rnd.uniform(3, 7), (1, 1, 1), 0.8)

# ---------- the scene ----------
def scene(c, t):
    if not _SETS: _SETS.update(a=_surf(set_a), b=_surf(set_b), c=_surf(set_c))
    if t < 4.8:                                        # ---- A: slippers on the tatami
        c.set_source_surface(_SETS['a'], 0, 0); c.paint()
        if t < 2.3:
            p = ease(seg(t, 0.15, 0.9))
            fx = lerp(260, 820, p); fy = lerp(1800, 1730, p) - 150 * math.sin(math.pi * p)
            leg(c, 200, 1250, 170, 1800, 'slipper')
            leg(c, 300, 1230 - 60 * p, fx, fy, 'slipper', ang=-0.12 * math.sin(math.pi * p))
            if t > 0.9:
                scuffs(c, t, 0.9, fx, 1700)
                K.pulse(c, t, 0.95, 2.3, 640, 1460, 420, 330, 30, K.RED)
        else:
            flash(c, t, 2.3)
            # the slippers sit neatly on the wood by the sill; socked foot lifts out of them and steps onto the mats
            slipper(c, 320, 1830, 0.95); slipper(c, 440, 1860, 0.95)
            p = ease(seg(t, 2.45, 3.2))
            fx = lerp(330, 820, p); fy = lerp(1820, 1730, p) - 150 * math.sin(math.pi * p)
            leg(c, 260, 1250, 200, 1810, 'sock')
            leg(c, 340, 1230 - 60 * p, fx, fy, 'sock', ang=-0.12 * math.sin(math.pi * p))
            if t > 3.2: K.ring(c, t, 3.2, fx, 1680, K.GREEN, 0.8)
            if t > 3.0: K.glow(c, 800, 1650, 360, (1, 0.95, 0.7), 0.2 * seg(t, 3.0, 3.5))
        if 1.2 <= t < 2.3: K.stamp(c, t, "DON'T", K.RED, 1.2)
        if t >= 2.8: K.stamp(c, t, "DO THIS", K.GREEN, 2.8)
    elif t < 9.9:                                      # ---- B: dragging the suitcase
        c.set_source_surface(_SETS['b'], 0, 0); c.paint()
        if t < 7.3:
            p = ease(seg(t, 5.0, 6.6)); x = lerp(980, 380, p); y = 1830
            wob = math.sin(t * 40) * 0.015 if 5.0 < t < 6.6 else 0
            # scratch marks left behind the wheels
            if p > 0:
                for k, dy in enumerate((-8, 8)):
                    c.set_source_rgba(0.98, 0.95, 0.75, 0.85); c.set_line_width(5); c.move_to(x + 150, y - 14 + dy); c.line_to(980 + 150, y - 14 + dy); c.stroke()
                    c.set_source_rgba(0.45, 0.38, 0.15, 0.6); c.set_line_width(3); c.move_to(x - 150, y - 6 + dy); c.line_to(x + 150, y - 6 + dy); c.stroke()
            suitcase(c, x, y, -0.06 + wob, 0.95)
            bighand(c, x + 30, y - 740, -0.25 - 0.2 * p, 0.7)
            if 5.2 < t < 6.8: scuffs(c, t, 5.2 + ((t - 5.2) // 0.5) * 0.5, x - 150, y - 20)
            if t > 6.2: K.pulse(c, t, 6.2, 7.3, x - 220, y - 80, 640, 130, 30, K.RED)
        else:
            flash(c, t, 7.3)
            # two hands lift the case off the mats (overshoot), carry it to the right, the mats are clean
            up = back(seg(t, 7.45, 8.0)); x = lerp(380, 700, ease(seg(t, 8.1, 9.4))); y = 1830 - 260 * up
            suitcase(c, x, y, 0.0, 0.95)
            bighand(c, x - 190, y - 300, 0.9, 0.65); bighand(c, x + 190, y - 300, -0.9, 0.65)
            if 7.5 < t < 8.2:
                for k in range(3):
                    c.set_source_rgba(1, 1, 1, 0.6 * (1 - seg(t, 7.5, 8.2))); c.set_line_width(8)
                    c.move_to(x - 120 + k * 120, y + 40); c.line_to(x - 120 + k * 120, y + 140); c.stroke()
            if t > 8.0: K.ring(c, t, 8.0, x, y - 300, K.GREEN, 0.8)
        if 6.3 <= t < 7.3: K.stamp(c, t, "DON'T", K.RED, 6.3)
        if t >= 7.9: K.stamp(c, t, "DO THIS", K.GREEN, 7.9)
    else:                                              # ---- C: robe and slippers out into the street
        c.set_source_surface(_SETS['c'], 0, 0); c.paint()
        snow(c, t, 310, 770, 270, 1200)
        if t < 12.3:
            p = ease(seg(t, 10.0, 11.2)); x = lerp(860, 540, p); y = lerp(1900, 1560, p); s = lerp(1.15, 0.9, p)
            guest(c, x, y, s, robe=True, step=(t * 1.6) if p < 1 else 0)
            if t > 11.0:
                for k in range(4):                               # cold puffs at the open door
                    ph = (t * 0.8 + k / 4) % 1; c.set_source_rgba(0.85, 0.92, 1, 0.35 * (1 - ph)); c.arc(470 + k * 50, 1250 - ph * 180, 30 + 30 * ph, 0, TWO_PI); c.fill()
                K.pulse(c, t, 11.0, 12.3, 400, 900, 280, 700, 40, K.RED)
        else:
            flash(c, t, 12.3)
            # the bell on the desk rings (ask first) ...
            if t < 13.2:
                q = seg(t, 12.45, 12.75)
                bighand(c, 170, 985 - 40 * math.sin(math.pi * q), math.pi, 0.45)
                K.ring(c, t, 12.7, 170, 1000, (1, 0.85, 0.3), 0.5)
                guest(c, 420, 1700, 1.0, robe=False)
            else:                                       # ... then out in a coat and shoes
                p = ease(seg(t, 13.2, 14.6)); x = lerp(420, 540, p); y = lerp(1700, 1440, p); s = lerp(1.0, 0.75, p)
                guest(c, x, y, s, robe=False, step=t * 1.6)
                K.ring(c, t, 13.3, 540, 900, K.GREEN, 0.8)
        if 11.0 <= t < 12.3: K.stamp(c, t, "DON'T", K.RED, 11.0)
        if t >= 12.8: K.stamp(c, t, "DO THIS", K.GREEN, 12.8)
    K.card(c, t, ["Slippers on tatami?"], 0.3, 2.2, 420); K.card(c, t, ["Leave them at", "the door."], 2.5, 4.7, 420)
    K.card(c, t, ["Dragging the case?"], 5.2, 7.2, 420); K.card(c, t, ["Lift and carry it."], 7.5, 9.8, 420)
    K.card(c, t, ["Robe and slippers", "outside?"], 10.2, 12.2, 420); K.card(c, t, ["Ask first,", "or change."], 12.5, 14.8, 420)

def draw_bg(c): c.set_source_rgb(0, 0, 0); c.paint()

K.run(scene, draw_bg, stamps=(1.2, 2.8, 6.3, 7.9, 11.0, 12.8), dur=14.8,
      stills=[0.6, 1.5, 3.3, 5.6, 6.5, 8.5, 10.6, 11.5, 12.6, 13.9])
