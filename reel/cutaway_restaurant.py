# DO / DON'T cutaway, "3 mistakes at a Japanese restaurant" (dd-b build: SHORT inserts in three NEW sets):
#  A) table, front view: the rolled wet towel (oshibori) goes up to wipe the face (DON'T) -> it wipes the hands (DO THIS)
#  B) table after the meal: a hand waves a card for the bill at the table (DON'T) ->
#     the bill slip is picked up and carried to the cashier counter by the door (DO THIS)
#  C) small town restaurant till: a card is held out, a red "no" ring pulses (DON'T) -> yen notes come out of a wallet (DO THIS)
# Facts: JAL "What to know when dining in Japan" (read 24 Dec 2026): oshibori = wet towel to clean your hands before
#  and during the meal; "In most restaurants, except for high-end ones, you pay at the cashier counter and not at the
#  table"; outside major cities "most restaurants and stores prefer cash". JNTO customs page (facts file #6): wiping your
#  face with the oshibori is bad manners.
# Scene times: A1 0-2.2 (DON'T 1.2) · A2 2.4-4.6 (DO 2.8) · B1 5.0-7.2 (DON'T 6.3) · B2 7.4-9.8 (DO 7.9)
#              C1 10.0-12.2 (DON'T 11.0) · C2 12.4-14.8 (DO 12.8)
import math, random
import cutkit as K
from cutkit import W, H, seg, ease, back, lerp, rrect, lin, disc, TWO_PI

cairo = K.cairo
SKIN = (0.95, 0.79, 0.65); SLEEVE = (0.55, 0.22, 0.18); TOWEL = (0.97, 0.97, 0.95)
_SETS = {}

def _surf(fn):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); fn(cairo.Context(s)); return s

def lantern(c, x, y, r=90, col=(0.85, 0.22, 0.15)):
    c.set_source_rgb(0.12, 0.08, 0.05); c.rectangle(x - 4, 0, 8, y - r); c.fill()
    K.glow(c, x, y, r * 3, (1, 0.6, 0.3), 0.30)
    lin(c, x - r, 0, x + r, 0, [(0, tuple(v * 0.6 for v in col)), (0.5, tuple(min(1, v * 1.2) for v in col)), (1, tuple(v * 0.55 for v in col))])
    c.save(); c.translate(x, y); c.scale(r, r * 1.3); c.arc(0, 0, 1, 0, TWO_PI); c.restore(); c.fill()
    for k in range(-3, 4): c.set_source_rgba(0, 0, 0, 0.18); c.rectangle(x - r * math.sqrt(max(0, 1 - (k / 4) ** 2)), y + k * r * 0.3, 2 * r * math.sqrt(max(0, 1 - (k / 4) ** 2)), 3); c.fill()
    c.set_source_rgb(0.12, 0.08, 0.05); rrect(c, x - r * 0.6, y - r * 1.35, r * 1.2, 18, 6); c.fill(); rrect(c, x - r * 0.6, y + r * 1.25, r * 1.2, 18, 6); c.fill()

def menu_tags(c, x0, y0, n=7, w=74, h=260, seed=2):
    rnd = random.Random(seed)
    for k in range(n):
        x = x0 + k * (w + 14)
        c.set_source_rgba(0, 0, 0, 0.2); c.rectangle(x + 5, y0 + 6, w, h); c.fill()
        lin(c, x, 0, x + w, 0, [(0, (0.95, 0.91, 0.80)), (1, (0.88, 0.83, 0.70))]); c.rectangle(x, y0, w, h); c.fill()
        for j in range(4):                                         # plain brush strokes, no fake text
            c.set_source_rgba(0.12, 0.10, 0.08, 0.75); c.set_line_width(rnd.uniform(7, 11)); c.set_line_cap(1)
            yy = y0 + 30 + j * 46 + rnd.uniform(-4, 4); c.move_to(x + w / 2 + rnd.uniform(-6, 6), yy); c.line_to(x + w / 2 + rnd.uniform(-6, 6), yy + rnd.uniform(18, 30)); c.stroke()
        c.set_source_rgb(0.75, 0.15, 0.12); c.rectangle(x + w / 2 - 14, y0 + h - 56, 28, 36); c.fill()       # price stamp block

# ---------- set A: table front view, izakaya wall ----------
TABLE = 1360
def set_a(c):
    K.panels(c, 0, TABLE, step=120, top=(0.30, 0.18, 0.10), bottom=(0.46, 0.29, 0.16))
    menu_tags(c, 120, 300, n=9, seed=3)
    lantern(c, 900, 760, 80); lantern(c, 140, 820, 66, (0.95, 0.85, 0.55))
    K.glow(c, 540, 900, 700, (1, 0.82, 0.50), 0.25)
    K.wood(c, TABLE, H, top=(0.72, 0.50, 0.30), bottom=(0.52, 0.34, 0.18), seed=12)
    # tray with the towel rest, small dish, beer glass, chopsticks on a rest
    c.set_source_rgba(0, 0, 0, 0.25); rrect(c, 640, 1640, 300, 120, 20); c.fill()
    lin(c, 0, 1620, 0, 1740, [(0, (0.20, 0.12, 0.08)), (1, (0.10, 0.06, 0.04))]); rrect(c, 630, 1620, 300, 110, 20); c.fill()   # empty towel tray
    disc(c, 260, 1700, 90, (0, 0, 0), 0.2); disc(c, 250, 1690, 90, (0.95, 0.93, 0.88)); disc(c, 250, 1690, 62, (0.55, 0.35, 0.20))
    for k in range(5): disc(c, 230 + k * 12, 1680 + (k % 2) * 10, 14, (0.85, 0.65, 0.30))
    lin(c, 420, 0, 540, 0, [(0, (0.95, 0.72, 0.18)), (0.5, (1.0, 0.86, 0.40)), (1, (0.90, 0.65, 0.14))]); rrect(c, 420, 1420, 120, 260, 16); c.fill()   # beer
    c.set_source_rgb(0.98, 0.97, 0.92); rrect(c, 414, 1400, 132, 60, 20); c.fill()
    c.set_source_rgba(1, 1, 1, 0.4); c.rectangle(436, 1470, 14, 190); c.fill()
    c.set_source_rgb(0.80, 0.70, 0.55); c.rectangle(700, 1800, 330, 12); c.fill(); c.rectangle(700, 1826, 330, 12); c.fill()
    K.vignette(c, 0.42)

def diner(c, x, y, s=1.0):
    """Faceless diner seen across the table, head + shoulders."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*SLEEVE); rrect(c, -230, 0, 460, 420, 160); c.fill()
    c.set_source_rgb(0.96, 0.94, 0.90); c.move_to(-60, 0); c.line_to(0, 90); c.line_to(60, 0); c.close_path(); c.fill()
    c.set_source_rgb(*SKIN); c.arc(0, -120, 120, 0, TWO_PI); c.fill()
    c.set_source_rgb(0.16, 0.12, 0.10); c.arc(0, -150, 124, math.pi * 1.02, math.pi * 1.98); c.fill()
    c.restore()

def towel(c, x, y, ang=0.0, s=1.0, unrolled=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    w = lerp(190, 300, unrolled); h = lerp(70, 150, unrolled)
    c.set_source_rgba(0, 0, 0, 0.2); rrect(c, -w / 2 + 8, -h / 2 + 10, w, h, 30); c.fill()
    lin(c, 0, -h / 2, 0, h / 2, [(0, TOWEL), (1, (0.84, 0.85, 0.86))]); rrect(c, -w / 2, -h / 2, w, h, 30); c.fill()
    for k in range(4): c.set_source_rgba(0.6, 0.62, 0.66, 0.35); c.rectangle(-w / 2 + 20 + k * w / 4.5, -h / 2 + 8, 4, h - 16); c.fill()
    c.restore()

def bighand(c, x, y, ang, s=0.8, sleeve=SLEEVE): c.save(); c.translate(x, y); c.scale(s, s); K.hand(c, 0, 0, ang, sleeve=sleeve, skin=SKIN); c.restore()

def flash(c, t, t0):
    if t0 <= t < t0 + 0.18: c.set_source_rgba(1, 1, 1, 0.85 * (1 - (t - t0) / 0.18)); c.paint()

# ---------- set B: table after the meal, cashier counter by the door in the back ----------
def set_b(c):
    K.wall(c, 1300, top=(0.78, 0.70, 0.58), bottom=(0.88, 0.81, 0.70), seed=51)
    lin(c, 0, 0, 0, 220, [(0, (0.24, 0.15, 0.08)), (1, (0.36, 0.23, 0.12))]); c.rectangle(0, 0, W, 220); c.fill()
    # entrance door with noren on the right, the cashier counter + till beside it
    lin(c, 700, 0, 1000, 0, [(0, (0.86, 0.90, 0.96)), (1, (0.72, 0.78, 0.88))]); c.rectangle(700, 360, 300, 940); c.fill()
    for k in range(2):
        x0 = 700 + k * 152; lin(c, x0, 0, x0 + 148, 0, [(0, (0.12, 0.18, 0.34)), (0.5, (0.20, 0.28, 0.48)), (1, (0.12, 0.18, 0.34))]); c.rectangle(x0, 360, 148, 260); c.fill()
    c.set_source_rgb(0.25, 0.15, 0.08); c.rectangle(690, 350, 320, 16); c.fill(); c.rectangle(690, 350, 14, 960); c.rectangle(996, 350, 14, 960); c.fill()
    c.set_source_rgba(0, 0, 0, 0.3); rrect(c, 330, 960, 380, 360, 12); c.fill()
    lin(c, 0, 940, 0, 1300, [(0, (0.62, 0.40, 0.22)), (1, (0.42, 0.26, 0.13))]); c.rectangle(320, 940, 380, 360); c.fill()
    c.set_source_rgba(1, 1, 1, 0.25); c.rectangle(320, 940, 380, 6); c.fill()
    lin(c, 420, 0, 600, 0, [(0, (0.22, 0.22, 0.25)), (1, (0.40, 0.40, 0.44))]); rrect(c, 430, 820, 170, 120, 14); c.fill()      # till
    c.set_source_rgb(0.55, 0.85, 0.65); rrect(c, 455, 840, 120, 40, 6); c.fill()
    lin(c, 0, 0, 0, 1, [(0, (0.75, 0.55, 0.20)), (1, (0.75, 0.55, 0.20))]); rrect(c, 360, 900, 70, 40, 8); c.fill()             # cash tray
    menu_tags(c, 60, 300, n=6, w=60, h=220, seed=8)
    K.glow(c, 520, 700, 600, (1, 0.85, 0.55), 0.22)
    K.wood(c, 1300, H, top=(0.70, 0.48, 0.28), bottom=(0.50, 0.32, 0.17), seed=52)
    # empty plates + the bill slip on its clipboard
    for (x, y, r) in ((230, 1560, 110), (800, 1700, 95)):
        disc(c, x + 8, y + 12, r, (0, 0, 0), 0.2); disc(c, x, y, r, (0.94, 0.92, 0.86)); disc(c, x, y, r - 26, (0.88, 0.85, 0.78))
    K.vignette(c, 0.40)

def bill(c, x, y, ang=0.0, s=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.25); rrect(c, -80 + 8, -120 + 10, 160, 240, 10); c.fill()
    lin(c, 0, 0, 0, 1, [(0, (0.30, 0.20, 0.12)), (1, (0.30, 0.20, 0.12))]); rrect(c, -80, -120, 160, 240, 10); c.fill()
    c.set_source_rgb(0.98, 0.97, 0.93); c.rectangle(-64, -96, 128, 200); c.fill()
    for k in range(6): c.set_source_rgba(0.3, 0.3, 0.3, 0.6); c.rectangle(-50, -76 + k * 28, 70 + (k % 3) * 10, 6); c.fill()
    c.set_source_rgb(0.75, 0.62, 0.30); rrect(c, -30, -132, 60, 26, 6); c.fill()
    c.restore()

def card(c, x, y, ang=0.0, s=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    lin(c, -120, -76, 120, 76, [(0, (0.18, 0.36, 0.70)), (1, (0.10, 0.20, 0.45))]); rrect(c, -120, -76, 240, 152, 16); c.fill()
    lin(c, -80, -20, -30, 20, [(0, (0.95, 0.80, 0.40)), (1, (0.75, 0.58, 0.22))]); rrect(c, -86, -24, 56, 44, 8); c.fill()
    c.set_source_rgba(1, 1, 1, 0.5); c.rectangle(-86, 40, 150, 10); c.fill()
    c.restore()

def notes(c, x, y, k=1.0):
    for i in range(3):
        c.save(); c.translate(x + i * 26 * k, y - i * 20 * k); c.rotate(-0.12 + i * 0.08)
        lin(c, -130, 0, 130, 0, [(0, (0.80, 0.78, 0.66)), (0.5, (0.92, 0.90, 0.80)), (1, (0.78, 0.76, 0.64))]); rrect(c, -130, -64, 260, 128, 8); c.fill()
        c.set_source_rgba(0.45, 0.40, 0.30, 0.6); c.arc(70, 0, 34, 0, TWO_PI); c.set_line_width(5); c.stroke()
        c.set_source_rgba(0.45, 0.40, 0.30, 0.5); c.rectangle(-110, -40, 110, 10); c.fill(); c.rectangle(-110, 24, 80, 10); c.fill()
        c.restore()

# ---------- set C: small-town restaurant till, close ----------
def set_c(c):
    rnd = random.Random(61)
    lin(c, 0, 0, 0, 1200, [(0, (0.20, 0.30, 0.26)), (1, (0.32, 0.42, 0.36))]); c.rectangle(0, 0, W, 1200); c.fill()   # green plaster
    for _ in range(1800): disc(c, rnd.uniform(0, W), rnd.uniform(0, 1200), rnd.uniform(1, 4), (1, 1, 1) if rnd.random() < 0.5 else (0, 0, 0), 0.05)
    # window with a snowy country street outside
    lin(c, 0, 160, 0, 760, [(0, (0.70, 0.78, 0.88)), (1, (0.92, 0.94, 0.97))]); c.rectangle(560, 160, 440, 600); c.fill()
    for k in range(3): c.set_source_rgb(0.30, 0.32, 0.36); c.move_to(560 + k * 160, 760); c.line_to(620 + k * 160, 520); c.line_to(700 + k * 160, 760); c.close_path(); c.fill()
    c.set_source_rgb(0.97, 0.97, 0.99); c.rectangle(560, 680, 440, 80); c.fill()
    c.set_source_rgb(0.24, 0.15, 0.08)
    for x in (550, 770, 990): c.rectangle(x, 150, 14, 620); c.fill()
    c.rectangle(550, 150, 454, 14); c.rectangle(550, 756, 454, 14); c.fill()
    menu_tags(c, 70, 220, n=5, w=70, h=240, seed=9)
    lantern(c, 300, 640, 70, (0.95, 0.85, 0.55))
    K.glow(c, 540, 600, 700, (1, 0.85, 0.55), 0.24)
    # counter with the till and a cash tray
    lin(c, 0, 1100, 0, 1200, [(0, (0.80, 0.58, 0.34)), (1, (0.62, 0.42, 0.24))]); c.rectangle(0, 1100, W, 100); c.fill()
    K.wood(c, 1200, H, top=(0.66, 0.44, 0.24), bottom=(0.44, 0.28, 0.14), edge=True, seed=62)
    c.set_source_rgba(0, 0, 0, 0.3); rrect(c, 590, 1460, 420, 260, 20); c.fill()
    lin(c, 600, 0, 1000, 0, [(0, (0.22, 0.22, 0.25)), (0.5, (0.40, 0.40, 0.44)), (1, (0.20, 0.20, 0.23))]); rrect(c, 580, 1430, 420, 260, 20); c.fill()
    c.set_source_rgb(0.40, 0.80, 0.60); rrect(c, 620, 1460, 200, 60, 8); c.fill()
    for i in range(3):
        for j in range(3): c.set_source_rgb(0.85, 0.85, 0.80); rrect(c, 850 + i * 44, 1460 + j * 44, 34, 34, 6); c.fill()
    lin(c, 0, 1760, 0, 1830, [(0, (0.86, 0.66, 0.30)), (1, (0.66, 0.48, 0.18))]); rrect(c, 120, 1740, 320, 110, 18); c.fill()   # cash tray
    c.set_source_rgba(1, 1, 1, 0.35); rrect(c, 140, 1748, 280, 10, 5); c.fill()
    K.vignette(c, 0.40)

def scene(c, t):
    if not _SETS: _SETS.update(a=_surf(set_a), b=_surf(set_b), c=_surf(set_c))
    if t < 4.8:                                        # ---- A: towel to the face vs to the hands
        c.set_source_surface(_SETS['a'], 0, 0); c.paint()
        diner(c, 540, 1060, 1.0)
        K.steam(c, t, 220, 1600, 2, 60)
        if t < 2.3:
            up = ease(seg(t, 0.1, 0.7)); wipe = math.sin(seg(t, 0.7, 2.2) * math.pi * 4) * 60
            tx, ty = lerp(780, 540 + wipe, up), lerp(1680, 950, up)
            towel(c, tx, ty, 0.1 + wipe * 0.002, 1.0, up)
            bighand(c, tx + 40, ty + 50, -0.35, 0.7)
            if t > 0.9: K.pulse(c, t, 0.9, 2.3, 380, 800, 320, 320, 160, K.RED)
        else:
            flash(c, t, 2.3)
            # towel opens over the table, two hands rub inside it, then it's folded back onto the tray
            k = ease(seg(t, 2.4, 2.8)); rub = math.sin(seg(t, 2.8, 4.0) * math.pi * 6) * 30
            fold = ease(seg(t, 4.0, 4.6))
            tx, ty = lerp(540, 780, fold), lerp(1500, 1675, fold)
            towel(c, tx, ty, 0.0, 1.0, 1 - fold)
            if fold < 0.6:
                bighand(c, 470 + rub, 1520, 0.6, 0.6); bighand(c, 610 - rub, 1520, -0.6, 0.6)
            if t > 3.0: K.ring(c, t, 3.0, 540, 1500, K.GREEN, 0.8)
        if 1.2 <= t < 2.3: K.stamp(c, t, "DON'T", K.RED, 1.2)
        if t >= 2.8: K.stamp(c, t, "DO THIS", K.GREEN, 2.8)
    elif t < 9.9:                                      # ---- B: waiting at the table vs paying at the counter
        c.set_source_surface(_SETS['b'], 0, 0); c.paint()
        if t < 7.3:
            bill(c, 560, 1640, 0.1)
            wave = math.sin(t * 9) * 0.25 * seg(t, 5.2, 5.5)
            bighand(c, 820, 1400 - 80 * ease(seg(t, 5.0, 5.4)), -0.2 + wave, 0.7)
            card(c, 820 + math.sin(t * 9) * 30 * seg(t, 5.2, 5.5), 1290 - 80 * ease(seg(t, 5.0, 5.4)), wave, 0.8)
            for k in range(3):                                 # "waiting" dots
                if t > 5.6 + k * 0.3: disc(c, 860 + k * 50, 1120, 14, (1, 1, 1), 0.8)
            if t > 6.0: K.pulse(c, t, 6.0, 7.3, 440, 1500, 240, 280, 30, K.RED)
        else:
            flash(c, t, 7.3)
            # hand picks the slip up and carries it to the cashier counter (back, smaller), ring at the till
            p = ease(seg(t, 7.5, 9.0)); x = lerp(560, 470, p); y = lerp(1640, 980, p); s = lerp(1.0, 0.55, p)
            bill(c, x, y, lerp(0.1, 0.0, p), s); bighand(c, x + 40 * s, y + 120 * s, -0.3, 0.7 * s)
            if t > 9.0: K.ring(c, t, 9.0, 515, 880, K.GREEN, 0.8)
        if 6.3 <= t < 7.3: K.stamp(c, t, "DON'T", K.RED, 6.3)
        if t >= 7.9: K.stamp(c, t, "DO THIS", K.GREEN, 7.9)
    else:                                              # ---- C: card only vs carry cash
        c.set_source_surface(_SETS['c'], 0, 0); c.paint()
        if t < 12.3:
            p = back(seg(t, 10.0, 10.6)); x = lerp(300, 300, p); y = lerp(2100, 1560, p)
            card(c, x, y - 120, -0.2, 1.0); bighand(c, x, y, -0.2, 0.75)
            if t > 10.9:
                q = seg(t, 10.9, 11.2); c.set_source_rgba(*K.RED, 0.85 * q); c.set_line_width(16)
                c.arc(300, 1440, 170, 0, TWO_PI); c.stroke(); c.move_to(300 - 120, 1440 + 120); c.line_to(300 + 120, 1440 - 120); c.stroke()
                card(c, x + math.sin(t * 40) * 8 * (1 - seg(t, 11.0, 11.5)), y - 120, -0.2, 1.0)
        else:
            flash(c, t, 12.3)
            # yen notes slide out of a wallet into the tray, coins bounce
            p = ease(seg(t, 12.4, 13.2))
            c.set_source_rgba(0, 0, 0, 0.25); rrect(c, 120, 1600 - 200 * (1 - p), 340, 220, 24); c.fill()
            lin(c, 0, 1400, 0, 1700, [(0, (0.42, 0.22, 0.12)), (1, (0.30, 0.15, 0.08))]); rrect(c, 110, 1580 - 200 * (1 - p), 340, 220, 24); c.fill()
            n = ease(seg(t, 13.0, 13.8)); notes(c, 290, lerp(1520, 1780, n), 1.0)
            for i in range(3):
                b = seg(t, 13.6 + i * 0.12, 14.2 + i * 0.12)
                if b > 0:
                    yy = 1790 - abs(math.sin(b * math.pi * 2)) * 80 * (1 - b)
                    disc(c, 380 + i * 40, yy, 26, (0.86, 0.76, 0.40)); disc(c, 380 + i * 40, yy, 12, (0.70, 0.58, 0.25))
            if t > 13.9: K.ring(c, t, 13.9, 280, 1780, K.GREEN, 0.8)
        if 11.0 <= t < 12.3: K.stamp(c, t, "DON'T", K.RED, 11.0)
        if t >= 12.8: K.stamp(c, t, "DO THIS", K.GREEN, 12.8)
    K.card(c, t, ["Towel on your face?"], 0.3, 2.2, 420); K.card(c, t, ["Hands only."], 2.5, 4.7, 420)
    K.card(c, t, ["Waiting for the bill?"], 5.2, 7.2, 420); K.card(c, t, ["Pay at the counter."], 7.5, 9.8, 420)
    K.card(c, t, ["Card only?"], 10.2, 12.2, 420); K.card(c, t, ["Carry some cash."], 12.5, 14.8, 420)

def draw_bg(c): c.set_source_rgb(0, 0, 0); c.paint()

K.run(scene, draw_bg, stamps=(1.2, 2.8, 6.3, 7.9, 11.0, 12.8), dur=14.8,
      stills=[0.6, 1.5, 3.3, 4.3, 5.8, 6.5, 8.5, 9.5, 11.5, 13.9])
