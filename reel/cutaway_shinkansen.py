# DO / DON'T cutaway, "3 mistakes tourists make on the bullet train" (dd-b, pair 4 twin of sushi-in-japan-dont-dip-the-rice).
# Three NEW sets (drawn for this Reel):
#  A) inside a bullet-train car, side view: a big suitcase blocks the floor in front of the seats, a ¥1,000 slip pops (DON'T)
#     -> it rolls into the space behind the last row of seats (the oversized-baggage area), green ring (DO THIS)
#  B) passenger POV at the fold-down tray: empty tray, waiting, a crossed-out trolley (DON'T)
#     -> a train bento lands on the tray, the lid lifts, tea bottle beside it (DO THIS)
#  C) the window: seat A side shows only flat buildings and wires (DON'T) -> seat E window, Mt Fuji slides in (DO THIS)
# Facts: JR Central oversized baggage page (read 25 Dec 2026): 160-250 cm (A+B+C) needs a reservation for a seat with the
#  oversized baggage area, same price as a reserved seat; without it ¥1,000 on board (Tokaido / Sanyo / Kyushu / Nishi Kyushu).
#  JR Central Golden Route page (read 25 Dec): ekiben on board is fine; no food and drink sales in Standard Class, buy before
#  boarding; Mt Fuji: seat E (Standard), seat D (Green). happyell.co.jp: Fuji visible about 46-48 min after Tokyo.
# Scene times: A1 0-2.2 (DON'T 1.2) · A2 2.4-4.6 (DO 2.8) · B1 5.0-7.2 (DON'T 6.3) · B2 7.4-9.8 (DO 7.9)
#              C1 10.0-12.2 (DON'T 11.0) · C2 12.4-14.8 (DO 12.8)
import math, random
import cutkit as K
from cutkit import W, H, seg, ease, back, lerp, rrect, lin, disc, TWO_PI

cairo = K.cairo
SKIN = (0.95, 0.79, 0.65); SLEEVE = (0.20, 0.30, 0.42)
SEAT = (0.16, 0.30, 0.58); SEAT_D = (0.10, 0.20, 0.42); COVER = (0.96, 0.96, 0.94)
_SETS = {}

def _surf(fn):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); fn(cairo.Context(s)); return s

def scenery(c, t, x, y, w, h, speed=900, kind='city', seed=5):
    """Moving view inside a window rect (clipped): sky, distant hills, scrolling poles/buildings."""
    c.save(); rrect(c, x, y, w, h, 40); c.clip()
    lin(c, 0, y, 0, y + h, [(0, (0.55, 0.74, 0.92)), (1, (0.86, 0.92, 0.97))]); c.rectangle(x, y, w, h); c.fill()
    rnd = random.Random(seed)
    if kind == 'city':
        off = (t * speed * 0.35) % 400
        for k in range(-1, int(w / 100) + 3):
            bx = x + k * 100 - off % 100; bh = 80 + (hash((k + int(t * speed * 0.35 / 100)) % 97) % 7) * 30
            c.set_source_rgb(0.62, 0.64, 0.68) if k % 2 else c.set_source_rgb(0.70, 0.71, 0.74)
            c.rectangle(bx, y + h - 120 - bh, 92, bh + 120); c.fill()
            c.set_source_rgba(1, 1, 1, 0.35)
            for j in range(int(bh / 40)): c.rectangle(bx + 14, y + h - 100 - bh + 20 + j * 40, 64, 10); c.fill()
    # near ground strip
    c.set_source_rgb(0.42, 0.46, 0.40); c.rectangle(x, y + h - 70, w, 70); c.fill()
    # catenary poles whipping past
    off = (t * speed) % 520
    for k in range(-1, int(w / 520) + 2):
        px = x + k * 520 - off
        c.set_source_rgba(0.25, 0.25, 0.28, 0.9); c.rectangle(px, y, 16, h); c.fill()
    c.set_source_rgba(0.2, 0.2, 0.22, 0.7); c.set_line_width(4); c.move_to(x, y + 60); c.line_to(x + w, y + 70); c.stroke()
    # glass reflection
    lin(c, x, y, x + w, y + h, [(0, (1, 1, 1, 0.22)), (0.4, (1, 1, 1, 0.0)), (0.7, (1, 1, 1, 0.08)), (1, (1, 1, 1, 0.0))]); c.rectangle(x, y, w, h); c.fill()
    c.restore()

def fuji(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    lin(c, -420, 0, 420, 0, [(0, (0.35, 0.42, 0.58, a)), (0.5, (0.47, 0.55, 0.72, a)), (1, (0.30, 0.37, 0.52, a))])
    c.move_to(-460, 0); c.line_to(-90, -330); c.line_to(90, -330); c.line_to(460, 0); c.close_path(); c.fill()
    c.set_source_rgba(0.98, 0.98, 1.0, a); c.move_to(-90, -330); c.line_to(90, -330); c.line_to(190, -240); c.line_to(120, -255); c.line_to(60, -215)
    c.line_to(0, -250); c.line_to(-60, -210); c.line_to(-120, -250); c.line_to(-190, -240); c.close_path(); c.fill()
    c.set_source_rgba(0.80, 0.85, 0.95, a * 0.7); c.move_to(0, -330); c.line_to(90, -330); c.line_to(190, -240); c.line_to(120, -255); c.line_to(60, -215); c.line_to(0, -250); c.close_path(); c.fill()
    c.restore()

def seat_side(c, x, floor, s=1.0, cover=True):
    """Bullet-train seat in profile, facing left; x = back of the backrest."""
    c.save(); c.translate(x, floor); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.22); c.save(); c.scale(1, 0.18); c.arc(-120, 0, 170, 0, TWO_PI); c.restore(); c.fill()
    c.set_source_rgb(0.55, 0.57, 0.60); c.rectangle(-150, -170, 24, 170); c.fill(); c.rectangle(-60, -170, 24, 170); c.fill()
    lin(c, -260, -260, -260, -160, [(0, SEAT), (1, SEAT_D)]); rrect(c, -270, -270, 270, 110, 34); c.fill()          # cushion
    lin(c, -70, -760, 10, -760, [(0, SEAT), (1, SEAT_D)]); rrect(c, -80, -760, 100, 520, 44); c.fill()                # backrest
    c.set_source_rgba(1, 1, 1, 0.18); rrect(c, -66, -740, 18, 470, 9); c.fill()
    if cover: c.set_source_rgb(*COVER); rrect(c, -86, -760, 112, 120, 30); c.fill()
    c.set_source_rgb(0.40, 0.42, 0.46); rrect(c, -240, -330, 170, 26, 12); c.fill()                                 # armrest
    c.restore()

# ---------- set A: car interior, side view, last row + baggage space by the end wall ----------
FLOOR = 1560
def set_a(c):
    lin(c, 0, 0, 0, FLOOR, [(0, (0.93, 0.93, 0.90)), (1, (0.84, 0.84, 0.80))]); c.rectangle(0, 0, W, FLOOR); c.fill()
    lin(c, 0, 0, 0, 200, [(0, (0.98, 0.98, 0.96)), (1, (0.88, 0.88, 0.86))]); c.rectangle(0, 0, W, 200); c.fill()      # ceiling
    for x in range(40, W, 260): c.set_source_rgba(1, 0.97, 0.88, 0.9); rrect(c, x, 150, 200, 26, 12); c.fill()        # light strips
    c.set_source_rgb(0.80, 0.80, 0.77); rrect(c, 0, 300, 860, 70, 16); c.fill()                                          # luggage rack
    c.set_source_rgba(0, 0, 0, 0.18); c.rectangle(0, 370, 860, 14); c.fill()
    # end wall with door + LED sign
    lin(c, 860, 0, W, 0, [(0, (0.78, 0.76, 0.70)), (1, (0.70, 0.68, 0.62))]); c.rectangle(860, 200, 220, FLOOR - 200); c.fill()
    c.set_source_rgb(0.10, 0.10, 0.12); rrect(c, 890, 250, 170, 60, 8); c.fill()
    c.set_source_rgb(1.0, 0.62, 0.12)
    for k in range(9): c.rectangle(904 + k * 17, 272, 10, 14); c.fill()
    c.set_source_rgb(0.62, 0.62, 0.64); rrect(c, 900, 520, 180, 1040, 10); c.fill()
    c.set_source_rgba(1, 1, 1, 0.25); rrect(c, 930, 620, 60, 300, 8); c.fill()
    K.glow(c, 400, 160, 900, (1, 0.97, 0.85), 0.35)
    # floor
    lin(c, 0, FLOOR, 0, H, [(0, (0.46, 0.44, 0.42)), (1, (0.30, 0.28, 0.27))]); c.rectangle(0, FLOOR, W, H - FLOOR); c.fill()
    rnd = random.Random(4)
    for _ in range(900): disc(c, rnd.uniform(0, W), rnd.uniform(FLOOR, H), rnd.uniform(1, 3), (1, 1, 1), 0.06)
    c.set_source_rgba(1, 1, 1, 0.25); c.rectangle(0, FLOOR, W, 5); c.fill()
    # baggage space outline on the wall behind the last row (green frame + suitcase icon)
    c.set_source_rgba(0.11, 0.48, 0.29, 0.20); rrect(c, 700, 980, 190, 580, 20); c.fill()
    c.set_source_rgba(0.11, 0.48, 0.29, 0.8); c.set_line_width(6); rrect(c, 700, 980, 190, 580, 20); c.stroke()
    c.set_source_rgb(0.11, 0.48, 0.29); rrect(c, 760, 1030, 70, 90, 12); c.fill(); c.set_source_rgb(1, 1, 1); rrect(c, 780, 1016, 30, 20, 6); c.fill()
    seat_side(c, 300, FLOOR, 0.95); seat_side(c, 690, FLOOR, 0.95)
    K.vignette(c, 0.36)

def windows_a(c, t):
    for x in (40, 450):
        c.set_source_rgb(0.70, 0.70, 0.68); rrect(c, x - 14, 486, 330, 330, 54); c.fill()
        scenery(c, t, x, 500, 300, 300, 1100, 'city', seed=x)

def suitcase(c, x, y, s=1.0, ang=0.0, col=(0.85, 0.24, 0.20)):
    """Big hard-shell suitcase, x,y = bottom centre."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.25); c.save(); c.scale(1, 0.15); c.arc(0, 0, 170, 0, TWO_PI); c.restore(); c.fill()
    c.set_source_rgb(0.25, 0.25, 0.27); c.rectangle(-60, -760, 14, 160); c.fill(); c.rectangle(46, -760, 14, 160); c.fill(); rrect(c, -70, -780, 140, 30, 12); c.fill()
    lin(c, -150, 0, 150, 0, [(0, tuple(v * 0.7 for v in col)), (0.35, col), (1, tuple(v * 0.6 for v in col))]); rrect(c, -150, -620, 300, 590, 40); c.fill()
    for k in range(4): c.set_source_rgba(0, 0, 0, 0.12); rrect(c, -110 + k * 66, -580, 22, 510, 11); c.fill()
    c.set_source_rgba(1, 1, 1, 0.3); rrect(c, -130, -600, 30, 540, 15); c.fill()
    disc(c, -110, -10, 26, (0.12, 0.12, 0.12)); disc(c, 110, -10, 26, (0.12, 0.12, 0.12))
    c.restore()

def fee_slip(c, x, y, p):
    if p <= 0: return
    s = back(min(1, p)); c.save(); c.translate(x, y); c.rotate(-0.08); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.25); rrect(c, -150 + 8, -80 + 12, 300, 160, 18); c.fill()
    lin(c, 0, -80, 0, 80, [(0, (1.0, 0.93, 0.70)), (1, (0.96, 0.84, 0.52))]); rrect(c, -150, -80, 300, 160, 18); c.fill()
    for k in range(7): disc(c, -150, -60 + k * 20, 6, (0.85, 0.82, 0.76))
    K.text(c, "¥1,000", 6, 30, 76, K.RED)
    c.restore()

# ---------- set B: passenger POV, seatback + fold-down tray, window at the left ----------
def set_b(c):
    lin(c, 0, 0, 0, H, [(0, (0.90, 0.90, 0.87)), (1, (0.78, 0.78, 0.74))]); c.paint()
    c.set_source_rgb(0.70, 0.70, 0.68); rrect(c, -40, 260, 360, 520, 60); c.fill()
    # seatback in front, big
    lin(c, 200, 0, 980, 0, [(0, SEAT_D), (0.5, SEAT), (1, SEAT_D)]); rrect(c, 200, 160, 780, 1240, 90); c.fill()
    c.set_source_rgb(*COVER); rrect(c, 230, 160, 720, 240, 60); c.fill()
    c.set_source_rgba(0, 0, 0, 0.08)
    for k in range(5): c.rectangle(260, 200 + k * 40, 660, 6); c.fill()
    c.set_source_rgb(0.12, 0.20, 0.40); rrect(c, 330, 600, 520, 160, 30); c.fill()                       # seat pocket
    c.set_source_rgba(1, 1, 1, 0.12); rrect(c, 350, 620, 480, 20, 10); c.fill()
    # tray table (down)
    c.set_source_rgba(0, 0, 0, 0.3); rrect(c, 150, 1330, 900, 120, 30); c.fill()
    lin(c, 0, 1180, 0, 1400, [(0, (0.86, 0.85, 0.82)), (1, (0.70, 0.69, 0.66))]); rrect(c, 130, 1180, 920, 220, 30); c.fill()
    c.set_source_rgba(1, 1, 1, 0.5); rrect(c, 160, 1190, 860, 10, 5); c.fill()
    c.set_source_rgb(0.55, 0.55, 0.58); c.rectangle(170, 1400, 30, 120); c.fill(); c.rectangle(980, 1400, 30, 120); c.fill()
    # lap / knees
    lin(c, 0, 1560, 0, H, [(0, (0.24, 0.28, 0.34)), (1, (0.16, 0.18, 0.22))]); rrect(c, 120, 1560, 860, 500, 160); c.fill()
    K.glow(c, 600, 200, 900, (1, 0.97, 0.85), 0.25)
    K.vignette(c, 0.38)

def bento(c, x, y, s=1.0, lid=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.28); rrect(c, -230 + 10, -90 + 14, 460, 180, 20); c.fill()
    lin(c, 0, -90, 0, 90, [(0, (0.22, 0.12, 0.08)), (1, (0.12, 0.06, 0.04))]); rrect(c, -230, -90, 460, 180, 20); c.fill()
    # inside (visible as the lid lifts)
    c.set_source_rgb(0.97, 0.96, 0.92); rrect(c, -214, -76, 240, 150, 12); c.fill()                       # rice
    rnd = random.Random(2)
    for _ in range(40): disc(c, rnd.uniform(-200, 10), rnd.uniform(-60, 60), 3, (0.15, 0.12, 0.1))
    disc(c, -94, 0, 22, (0.82, 0.12, 0.16))                                                                  # umeboshi
    c.set_source_rgb(0.95, 0.55, 0.42); rrect(c, 40, -76, 170, 70, 14); c.fill()                            # salmon
    c.set_source_rgba(1, 1, 1, 0.5); c.rectangle(52, -60, 140, 8); c.fill()
    c.set_source_rgb(1.0, 0.86, 0.35); rrect(c, 40, 4, 80, 70, 10); c.fill()                                 # egg
    c.set_source_rgb(0.45, 0.65, 0.25); rrect(c, 130, 4, 80, 70, 10); c.fill()                               # pickles
    if lid < 1:
        c.save(); c.translate(0, -90 - 260 * ease(lid)); c.rotate(-0.4 * ease(lid))
        lin(c, -240, 0, 240, 0, [(0, (0.90, 0.80, 0.55)), (0.5, (0.98, 0.92, 0.72)), (1, (0.86, 0.76, 0.50))]); rrect(c, -240, 0, 480, 190, 22); c.fill()
        c.set_source_rgb(0.75, 0.15, 0.12); c.rectangle(-30, 0, 60, 190); c.fill()                            # wrapping band
        c.set_source_rgb(0.18, 0.30, 0.55); rrect(c, -170, 50, 110, 90, 12); c.fill()                        # printed label block
        c.set_source_rgba(1, 1, 1, 0.6); c.arc(-115, 95, 26, 0, TWO_PI); c.fill()
        c.restore()
    c.restore()

def tea(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.25); rrect(c, -40 + 8, -260 + 10, 80, 260, 20); c.fill()
    lin(c, -40, 0, 40, 0, [(0, (0.55, 0.68, 0.30)), (0.4, (0.78, 0.86, 0.45)), (1, (0.50, 0.62, 0.26))]); rrect(c, -40, -240, 80, 240, 22); c.fill()
    c.set_source_rgb(0.18, 0.45, 0.22); c.rectangle(-40, -170, 80, 90); c.fill()
    c.set_source_rgb(0.95, 0.95, 0.92); rrect(c, -22, -280, 44, 44, 8); c.fill()
    c.set_source_rgba(1, 1, 1, 0.4); c.rectangle(-28, -230, 10, 200); c.fill()
    c.restore()

def trolley(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(0.85, 0.85, 0.82); rrect(c, -110, -200, 220, 180, 16); c.fill()
    c.set_source_rgb(0.60, 0.60, 0.62); c.rectangle(-110, -120, 220, 10); c.fill()
    for k in range(3): disc(c, -60 + k * 60, -150, 18, (0.86, 0.40, 0.30))
    c.set_source_rgb(0.4, 0.4, 0.42); c.rectangle(110, -230, 14, 120); c.fill()
    disc(c, -70, -10, 18, (0.15, 0.15, 0.15)); disc(c, 70, -10, 18, (0.15, 0.15, 0.15))
    c.restore()

# ---------- set C: the window, close (frame drawn, view moving) ----------
def set_c(c):
    lin(c, 0, 0, 0, H, [(0, (0.86, 0.86, 0.83)), (1, (0.74, 0.74, 0.70))]); c.paint()
    c.set_source_rgb(0.66, 0.66, 0.64); rrect(c, 70, 360, 940, 900, 110); c.fill()
    c.set_source_rgba(0, 0, 0, 0.15); rrect(c, 90, 380, 900, 860, 100); c.fill()
    c.set_source_rgb(0.62, 0.62, 0.60); rrect(c, 80, 1300, 920, 70, 20); c.fill()                          # sill
    # seat backrest edges at the bottom
    lin(c, 0, 1500, 0, H, [(0, SEAT), (1, SEAT_D)]); rrect(c, 520, 1470, 620, 600, 80); c.fill()
    c.set_source_rgb(*COVER); rrect(c, 540, 1470, 560, 150, 40); c.fill()
    K.vignette(c, 0.36)

def seat_plate(c, letter, x, y, col):
    c.set_source_rgba(0, 0, 0, 0.25); rrect(c, x - 70 + 6, y - 70 + 8, 140, 140, 24); c.fill()
    c.set_source_rgb(*col); rrect(c, x - 70, y - 70, 140, 140, 24); c.fill()
    K.text(c, letter, x, y + 38, 110, K.CREAM)

def view_c(c, t, fuji_in):
    x, y, w, h = 110, 400, 860, 820
    c.save(); rrect(c, x, y, w, h, 90); c.clip()
    if fuji_in > 0:
        lin(c, 0, y, 0, y + h, [(0, (0.45, 0.66, 0.90)), (1, (0.84, 0.91, 0.97))]); c.rectangle(x, y, w, h); c.fill()
        fx = lerp(x + w + 500, x + w * 0.52, ease(fuji_in)) - (t - 12.4) * 12
        fuji(c, fx, y + h - 150, 1.15)
        c.set_source_rgb(0.40, 0.52, 0.36); c.rectangle(x, y + h - 170, w, 170); c.fill()
        off = (t * 900) % 600
        for k in range(-1, 3): c.set_source_rgba(0.25, 0.25, 0.28, 0.85); c.rectangle(x + k * 600 - off, y, 14, h); c.fill()
        lin(c, x, y, x + w, y + h, [(0, (1, 1, 1, 0.20)), (0.4, (1, 1, 1, 0.0)), (1, (1, 1, 1, 0.06))]); c.rectangle(x, y, w, h); c.fill()
    else:
        c.restore(); scenery(c, t, x, y, w, h, 1300, 'city', seed=9); c.save(); rrect(c, x, y, w, h, 90); c.clip()
        # wall right next to the track = the dull side
        off = (t * 1600) % 260
        for k in range(-1, 6): c.set_source_rgba(0.55, 0.55, 0.57, 0.95); c.rectangle(x + k * 260 - off, y + h - 300, 250, 300); c.fill()
    c.restore()

def bighand(c, x, y, ang, s=0.8): c.save(); c.translate(x, y); c.scale(s, s); K.hand(c, 0, 0, ang, sleeve=SLEEVE, skin=SKIN); c.restore()

def flash(c, t, t0):
    if t0 <= t < t0 + 0.18: c.set_source_rgba(1, 1, 1, 0.85 * (1 - (t - t0) / 0.18)); c.paint()

def scene(c, t):
    if not _SETS: _SETS.update(a=_surf(set_a), b=_surf(set_b), c=_surf(set_c))
    if t < 4.8:                                        # ---- A: suitcase in the way vs in the baggage space
        c.set_source_surface(_SETS['a'], 0, 0); c.paint(); windows_a(c, t)
        rock = math.sin(t * 7) * 0.012                  # the car sways a little
        if t < 2.3:
            p = back(seg(t, 0.0, 0.7)); x = lerp(-200, 470, p)
            suitcase(c, x, 1800, 1.0, rock + math.sin(t * 12) * 0.02 * (1 - seg(t, 0.7, 1.2)))
            if t > 0.9: K.pulse(c, t, 0.9, 2.3, x - 170, 1020, 340, 800, 40, K.RED)
            fee_slip(c, 800, 900, seg(t, 1.3, 1.6))
        else:
            flash(c, t, 2.3)
            p = ease(seg(t, 2.4, 3.4)); x = lerp(470, 795, p); y = lerp(1800, 1545, p); s = lerp(1.0, 0.62, p)
            suitcase(c, x, y, s, rock)
            seat_side(c, 690, FLOOR, 0.95)                  # the last row stays in front of the bag
            if t > 3.4: K.ring(c, t, 3.4, 795, 1300, K.GREEN, 0.8)
        if 1.2 <= t < 2.3: K.stamp(c, t, "DON'T", K.RED, 1.2)
        if t >= 2.8: K.stamp(c, t, "DO THIS", K.GREEN, 2.8)
    elif t < 9.9:                                      # ---- B: waiting for a cart vs bento bought before boarding
        c.set_source_surface(_SETS['b'], 0, 0); c.paint()
        scenery(c, t, -20, 280, 320, 480, 1200, 'city', seed=3)
        if t < 7.3:
            tap = abs(math.sin(t * 8)) * 20 * seg(t, 5.2, 5.4)
            bighand(c, 760, 1290 - tap, -0.15, 0.6)
            for k in range(3):
                if t > 5.5 + k * 0.3: disc(c, 470 + k * 60, 1100, 16, (0.2, 0.2, 0.25), 0.8)
            q = back(seg(t, 5.6, 6.0))
            if q > 0:
                c.save(); c.translate(560, 950); c.scale(q, q); trolley(c, 0, 0, 0.9)
                c.new_path(); c.set_source_rgba(*K.RED, 0.9); c.set_line_width(18); c.arc(0, -110, 170, 0, TWO_PI); c.stroke()
                c.move_to(-120, 10); c.line_to(120, -230); c.stroke(); c.restore()
            if t > 6.0: K.pulse(c, t, 6.0, 7.3, 150, 1180, 880, 220, 30, K.RED)
        else:
            flash(c, t, 7.3)
            p = back(seg(t, 7.4, 8.0)); y = lerp(1900, 1270, p)
            bento(c, 520, y, 1.0, seg(t, 8.4, 9.0))
            bighand(c, 520 + 120, y + 60, -0.25, 0.6) if t < 8.2 else None
            tq = back(seg(t, 8.6, 9.0))
            if tq > 0: tea(c, 880, 1290, tq)
            if t > 9.0: K.ring(c, t, 9.0, 560, 1200, K.GREEN, 0.8)
        if 6.3 <= t < 7.3: K.stamp(c, t, "DON'T", K.RED, 6.3)
        if t >= 7.9: K.stamp(c, t, "DO THIS", K.GREEN, 7.9)
    else:                                              # ---- C: seat A side (walls, wires) vs seat E with Fuji
        c.set_source_surface(_SETS['c'], 0, 0); c.paint()
        if t < 12.3:
            view_c(c, t, 0)
            seat_plate(c, "A", 540, 1660, K.NAVY)
            if t > 10.9:
                c.new_path(); q = seg(t, 10.9, 11.2); c.set_source_rgba(*K.RED, 0.85 * q); c.set_line_width(16)
                c.arc(540, 810, 300, 0, TWO_PI); c.stroke(); c.move_to(540 - 212, 810 + 212); c.line_to(540 + 212, 810 - 212); c.stroke()
        else:
            flash(c, t, 12.3)
            view_c(c, t, seg(t, 12.5, 13.6))
            sp = back(seg(t, 12.4, 12.8)); c.save(); c.translate(540, 1660); c.scale(sp, sp); seat_plate(c, "E", 0, 0, K.GREEN); c.restore()
            if t > 13.6: K.ring(c, t, 13.6, 600, 900, K.GREEN, 0.8)
        if 11.0 <= t < 12.3: K.stamp(c, t, "DON'T", K.RED, 11.0)
        if t >= 12.8: K.stamp(c, t, "DO THIS", K.GREEN, 12.8)
    K.card(c, t, ["Big bag in the aisle?"], 0.3, 2.2, 420); K.card(c, t, ["Book the bag space."], 2.5, 4.7, 420)
    K.card(c, t, ["Waiting for a cart?"], 5.2, 7.2, 420); K.card(c, t, ["Buy a bento first."], 7.5, 9.8, 420)
    K.card(c, t, ["Seat A for Fuji?"], 10.2, 12.2, 420); K.card(c, t, ["Take seat E."], 12.5, 14.8, 420)

def draw_bg(c): c.set_source_rgb(0, 0, 0); c.paint()

K.run(scene, draw_bg, stamps=(1.2, 2.8, 6.3, 7.9, 11.0, 12.8), dur=14.8,
      stills=[0.6, 1.8, 3.6, 4.4, 5.8, 6.8, 8.6, 9.5, 11.5, 13.9])
