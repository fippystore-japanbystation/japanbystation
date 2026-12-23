# DO / DON'T cutaway: Japanese taxi back door (the driver opens and closes it; don't pull the handle yourself).
# Built with cutkit. Fact: japan-guide.com e2021 (read 23 Dec 2026): "The left rear door of taxis is opened and closed
# remotely by the driver. You are not supposed to open or close the door by yourself."
import math, random
import cutkit as K
from cutkit import W, H, seg, ease, back, lerp, rrect, text, lin, disc, TWO_PI

CURB = 1180            # pavement starts here (road behind the car)
FEET = 1858
TOURIST = dict(coat=(0.93, 0.80, 0.52), hair=(0.30, 0.20, 0.14))
CAR = (0.15, 0.20, 0.33)     # dark navy taxi body
CX0, CX1 = 40, 1040           # car body x range (front at the left: we stand on the curb, the car's left side faces us)
ROOF, BELT, SILL = 1370, 1520, 1770
DX0, DX1 = 600, 860           # rear door x range (hinge at DX0)

def draw_bg(c):
    rnd = random.Random(9)
    lin(c, 0, 0, 0, 900, [(0, (0.55, 0.72, 0.88)), (1, (0.86, 0.90, 0.93))]); c.rectangle(0, 0, W, 900); c.fill()
    x = -30                                                   # city blocks behind
    while x < W:
        bw = rnd.randint(170, 260); bh = rnd.randint(380, 720); col = rnd.choice([(0.78, 0.76, 0.72), (0.70, 0.72, 0.74), (0.84, 0.80, 0.74)])
        c.set_source_rgb(*col); c.rectangle(x, 1000 - bh, bw, bh); c.fill()
        for wy in range(1000 - bh + 40, 960, 64):
            for wx in range(x + 20, x + bw - 36, 48):
                c.set_source_rgba(0.35, 0.45, 0.55, rnd.uniform(0.35, 0.7)); rrect(c, wx, wy, 28, 36, 4); c.fill()
        x += bw + 8
    lin(c, 0, 1000, 0, CURB, [(0, (0.36, 0.37, 0.40)), (1, (0.30, 0.31, 0.34))]); c.rectangle(0, 1000, W, CURB - 1000); c.fill()   # road
    for xx in range(-40, W, 220): c.set_source_rgba(1, 1, 1, 0.55); c.rectangle(xx, 1080, 120, 12); c.fill()
    c.set_source_rgb(0.72, 0.70, 0.66); c.rectangle(0, CURB, W, 26); c.fill()                                             # curb stone
    lin(c, 0, CURB + 26, 0, H, [(0, (0.80, 0.77, 0.72)), (1, (0.68, 0.65, 0.60))]); c.rectangle(0, CURB + 26, W, H); c.fill()   # pavement
    for i in range(0, W, 120):
        c.set_source_rgba(0, 0, 0, 0.06); c.rectangle(i, CURB + 26, 3, H); c.fill()
    for y in range(CURB + 120, H, 130): c.set_source_rgba(0, 0, 0, 0.06); c.rectangle(0, y, W, 3); c.fill()
    # taxi stand pole on the right, plain sign shape (no text but TAXI)
    c.set_source_rgb(0.4, 0.4, 0.42); c.rectangle(985, 760, 14, 520); c.fill()
    c.set_source_rgb(*K.NAVY); rrect(c, 900, 700, 184, 110, 14); c.fill(); text(c, "TAXI", 992, 774, 52, K.CREAM)
    K.glow(c, 540, 300, 700, (1, 0.95, 0.8), 0.25)
    K.vignette(c, 0.30)

def car(c, t, door):
    """door: 0 = shut, 1 = fully open (rotates around its front hinge towards us)."""
    c.set_source_rgba(0, 0, 0, 0.25); c.save(); c.translate(540, SILL + 70); c.scale(1, 0.12); c.arc(0, 0, 560, 0, TWO_PI); c.restore(); c.fill()
    # body
    lin(c, 0, ROOF, 0, SILL, [(0, (0.22, 0.28, 0.42)), (1, CAR)])
    c.move_to(CX0, SILL); c.line_to(CX0, 1560); c.curve_to(CX0, 1500, CX0 + 40, BELT, CX0 + 160, BELT - 10)
    c.line_to(250, BELT - 10); c.curve_to(300, ROOF + 10, 320, ROOF, 380, ROOF); c.line_to(900, ROOF); c.curve_to(950, ROOF, 980, BELT - 40, 990, BELT)
    c.line_to(CX1, BELT + 10); c.line_to(CX1, SILL); c.close_path(); c.fill()
    # roof lamp
    c.set_source_rgb(0.98, 0.84, 0.25); rrect(c, 560, ROOF - 70, 150, 72, 18); c.fill(); text(c, "TAXI", 635, ROOF - 18, 40, K.INK)
    # windows (interior dark)
    c.set_source_rgb(0.62, 0.74, 0.84); c.move_to(300, BELT - 6); c.curve_to(330, ROOF + 30, 345, ROOF + 22, 390, ROOF + 22); c.line_to(585, ROOF + 22); c.line_to(585, BELT - 6); c.close_path(); c.fill()
    c.set_source_rgb(0.58, 0.70, 0.80); rrect(c, DX0 + 10, ROOF + 22, DX1 - DX0 - 30, BELT - ROOF - 28, 10); c.fill()
    # driver silhouette in the front window + red "vacant" plate low in the windshield
    c.set_source_rgb(0.12, 0.12, 0.16); c.arc(470, ROOF + 80, 34, 0, TWO_PI); c.fill(); rrect(c, 425, ROOF + 108, 95, 60, 20); c.fill()
    c.set_source_rgb(0.95, 0.95, 0.95); c.arc(470, ROOF + 60, 36, math.pi, TWO_PI); c.fill()     # white cap
    disc(c, 310, BELT - 30, 16, (0.9, 0.12, 0.12)); K.glow(c, 310, BELT - 30, 60, (1, 0.2, 0.2), 0.5)
    # wheels
    for wx in (210, 870):
        disc(c, wx, SILL, 92, (0.08, 0.08, 0.09)); disc(c, wx, SILL, 52, (0.72, 0.74, 0.78)); disc(c, wx, SILL, 18, (0.4, 0.4, 0.42))
    # door seams + front door handle
    c.set_source_rgba(0, 0, 0, 0.35); c.set_line_width(5); c.move_to(590, ROOF + 18); c.line_to(590, SILL - 20); c.stroke()
    c.set_source_rgb(0.75, 0.78, 0.82); rrect(c, 480, BELT + 40, 70, 18, 8); c.fill()
    # rear door: opening reveals the dark doorway, the panel swings out towards the viewer (foreshortened, a bit lower)
    k = ease(door); dw = DX1 - DX0
    if k > 0.01:
        c.set_source_rgb(0.07, 0.07, 0.10); c.rectangle(DX0, ROOF + 18, dw, SILL - 20 - ROOF - 18); c.fill()
        c.set_source_rgb(0.30, 0.22, 0.18); rrect(c, DX0 + 30, BELT + 40, dw - 60, 120, 20); c.fill()      # seat
    pw_ = dw * (1 - 0.82 * k); drop = 40 * k
    c.save(); c.translate(DX0, 0)
    if k > 0.01:
        c.set_source_rgba(0, 0, 0, 0.22); c.move_to(0, ROOF + 18 + drop); c.line_to(-pw_ * 0.25 - 30, ROOF + 40); c.line_to(-pw_ * 0.25 - 30, SILL + 60); c.line_to(0, SILL); c.close_path(); c.fill()
    side = -1 if k > 0.5 else 1
    x1 = pw_ * side if k > 0.5 else pw_
    lin(c, 0, ROOF, x1, ROOF, [(0, (0.20, 0.26, 0.40)), (1, (0.13, 0.17, 0.28))])
    c.move_to(0, ROOF + 18); c.line_to(x1, ROOF + 18 + drop); c.line_to(x1, SILL - 18 + drop); c.line_to(0, SILL - 18); c.close_path(); c.fill()
    if k < 0.5:
        c.set_source_rgba(0.62, 0.74, 0.84, 1); c.move_to(10, ROOF + 26); c.line_to(x1 - 20, ROOF + 26 + drop * 0.5); c.line_to(x1 - 20, BELT - 8); c.line_to(10, BELT - 8); c.close_path(); c.fill()
        c.set_source_rgb(0.75, 0.78, 0.82); rrect(c, x1 - 120 * (1 - k), BELT + 40, 70 * (1 - k) + 1, 18, 8); c.fill()   # handle
    c.restore()

def scene(c, t):
    S = 0.66
    # door state
    if t < 8.0: door = 0 if t < 5.6 else 0.15 * ease(seg(t, 5.6, 7.0))          # driver starts it (lever)
    elif t < 12.6: door = 0.15 + 0.25 * abs(math.sin((t - 8.6) * 9)) * (1 - seg(t, 10.4, 12.4)) if t > 8.6 else 0.15   # tourist yanks it: door jerks
    else:
        u = t - 12.6
        door = 0 if u < 0.6 else ease(seg(u, 0.8, 2.4))
        if u > 4.6: door = 1 - ease(seg(u, 4.6, 5.3))                                # closes by itself behind them
    # tourist
    if t < 12.6:
        tx = lerp(-200, 330, ease(seg(t, 0.2, 2.2))) if t < 8.0 else lerp(330, 640, ease(seg(t, 8.0, 8.6)))
        walk = t < 2.2 or 8.0 <= t < 8.6
    else:
        u = t - 12.6
        tx = 640 if u < 0.2 else lerp(640, 420, ease(seg(u, 0.2, 0.8)))              # steps back, waits
        if u > 2.7: tx = lerp(420, 730, ease(seg(u, 2.7, 4.3)))                     # gets in
        walk = (0.2 <= u < 0.8) or (2.7 <= u < 4.3)
    car(c, t, door)
    hide = t >= 12.6 and t - 12.6 > 4.3
    if not hide:
        K.person(c, tx, FEET, S, bob=math.sin(t * 14) * 6 * walk, **TOURIST)
        c.set_source_rgb(0.80, 0.22, 0.20); rrect(c, tx - 132 * S, FEET - 540 * S, 70 * S, 230 * S, 26 * S); c.fill()   # backpack
        if 8.4 <= t < 12.6:                                                         # arm reaching to the handle
            hx, hy = 735, BELT + 50
            c.set_source_rgb(*TOURIST['coat']); c.set_line_width(40); c.move_to(tx + 40, FEET - 480 * S); c.line_to(hx, hy + 10); c.stroke()
            disc(c, hx, hy + 10, 26, K.SKIN)
            K.drops(c, t, 9.2, hx, hy, (0.9, 0.2, 0.2)); K.drops(c, t, 10.0, hx, hy, (0.9, 0.2, 0.2))
    # driver's lever cue (preview + plain): green arrow driver -> door
    if 5.4 <= t < 8.0 or (12.9 <= t < 15.2):
        a = 0.9 * math.sin(math.pi * min(1, (t % 1.2) / 1.2))
        c.set_source_rgba(*K.GREEN, 0.5 + 0.4 * a); c.set_line_width(14); c.move_to(500, ROOF - 120); c.curve_to(600, ROOF - 200, 700, ROOF - 200, 760, ROOF - 110); c.stroke()
        c.move_to(760, ROOF - 110); c.line_to(720, ROOF - 140); c.line_to(780, ROOF - 150); c.close_path(); c.fill()
    K.pulse(c, t, 2.6, 5.3, DX0, ROOF + 18, DX1 - DX0, SILL - ROOF - 40, 20, K.RED)
    if 12.45 <= t < 12.75:
        c.set_source_rgba(1, 1, 1, 0.85 * (1 - abs((t - 12.6) / 0.15))); c.paint()
    K.ring(c, t, 13.0, W / 2, 660 if K.PLAIN else 520)
    if 10.6 <= t < 12.5: K.stamp(c, t, "DON'T", K.RED, 10.6)
    if t >= 13.0: K.stamp(c, t, "DO THIS", K.GREEN, 13.0)
    K.card(c, t, ["The back door", "is special."], 2.8, 5.2, 420)
    K.card(c, t, ["The driver opens it."], 5.5, 7.9, 420)
    K.card(c, t, ["Don't pull the handle."], 8.2, 10.4, 420)
    K.card(c, t, ["Step back.", "It opens by itself."], 13.5, 99, 900)

K.run(scene, draw_bg, stamps=(10.6, 13.0), dur=18.0, stills=[1.5, 4.0, 6.8, 9.4, 11.2, 13.4, 15.0, 17.6])
