# DO / DON'T cutaway: the izakaya "otoshi" (small dish that comes with your first drink and is charged, ~¥300-700).
# Built with cutkit. Facts: gurunavi.com/en/japanfoodie/2017/04/otoshi-faq.html (read 23 Dec 2026): served with the first
# drink, usually 300-700 yen, works like a cover charge; say you don't want it when it arrives, not at the bill.
import math, random
import cutkit as K
from cutkit import W, H, seg, ease, back, lerp, rrect, text, lin, disc, TWO_PI

TOP = 1400              # counter top edge (pop captions sit at y 1200-1330, so the action stays below)
BX, BY = 470, 1640      # bowl centre
MX, MY = 760, 1560      # beer mug base

def draw_bg(c):
    K.wall(c, 1100, top=(0.42, 0.24, 0.16), bottom=(0.55, 0.33, 0.21), seed=4)
    K.panels(c, 1100, TOP, 120)
    rnd = random.Random(2)
    for lx, ly, col in [(170, 330, (0.92, 0.25, 0.18)), (540, 240, (0.98, 0.85, 0.55)), (900, 330, (0.92, 0.25, 0.18))]:   # lanterns
        K.glow(c, lx, ly + 90, 330, (1, 0.75, 0.4), 0.30)
        c.set_source_rgb(0.25, 0.15, 0.1); c.rectangle(lx - 3, 0, 6, ly - 60); c.fill()
        c.set_source_rgb(*col); c.save(); c.translate(lx, ly + 80); c.scale(1, 1.35); c.arc(0, 0, 95, 0, TWO_PI); c.restore(); c.fill()
        c.set_source_rgba(0, 0, 0, 0.18)
        for k in range(-3, 4): c.rectangle(lx - 95, ly + 80 + k * 30, 190, 4); c.fill()
        c.set_source_rgb(0.15, 0.1, 0.08); rrect(c, lx - 50, ly - 58, 100, 26, 6); c.fill(); rrect(c, lx - 50, ly + 196, 100, 26, 6); c.fill()
    # menu strips on the wall (plain strokes, no fake text)
    for i in range(7):
        x = 110 + i * 125; c.set_source_rgba(0, 0, 0, 0.2); rrect(c, x + 6, 640 + 8, 90, 340, 8); c.fill()
        c.set_source_rgb(0.96, 0.92, 0.82); rrect(c, x, 640, 90, 340, 8); c.fill()
        for k in range(4): c.set_source_rgb(0.2, 0.15, 0.12); rrect(c, x + 36, 680 + k * 62, 18, 40, 6); c.fill()
        c.set_source_rgb(0.75, 0.15, 0.15); rrect(c, x + 26, 930, 38, 26, 6); c.fill()
    K.wood(c, TOP, H, seed=5)
    # props: chopsticks on a rest, a towel, a soy bottle
    c.set_source_rgb(0.85, 0.72, 0.52); c.save(); c.translate(250, 1830); c.rotate(-0.08); rrect(c, -150, -8, 300, 14, 7); c.fill(); rrect(c, -150, 12, 300, 14, 7); c.fill(); c.restore()
    c.set_source_rgb(0.97, 0.97, 0.95); rrect(c, 840, 1790, 190, 70, 18); c.fill(); c.set_source_rgba(0, 0, 0, 0.08); c.rectangle(840, 1820, 190, 6); c.fill()
    c.set_source_rgba(0, 0, 0, 0.2); rrect(c, 120 + 6, 1440 + 10, 70, 140, 20); c.fill()
    c.set_source_rgb(0.35, 0.12, 0.08); rrect(c, 120, 1440, 70, 140, 20); c.fill(); c.set_source_rgb(0.9, 0.2, 0.2); rrect(c, 128, 1410, 54, 40, 10); c.fill()
    K.glow(c, 540, 1500, 700, (1, 0.8, 0.5), 0.18)
    K.vignette(c, 0.36)

def bowl(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.22 * a); c.save(); c.scale(1, 0.3); c.arc(10, 330, 150, 0, TWO_PI); c.restore(); c.fill()
    lin(c, -140, 0, 140, 0, [(0, (0.86, 0.84, 0.80)), (0.5, (0.99, 0.98, 0.96)), (1, (0.80, 0.78, 0.74))])
    c.move_to(-140, -20); c.curve_to(-130, 90, -60, 110, 0, 110); c.curve_to(60, 110, 130, 90, 140, -20); c.close_path(); c.fill()
    c.set_source_rgb(0.30, 0.45, 0.25); c.save(); c.scale(1, 0.28); c.arc(0, -70, 132, 0, TWO_PI); c.restore(); c.fill()   # food: greens
    for dx, dy in [(-50, -26), (10, -32), (60, -22), (-15, -14)]: disc(c, dx, dy, 22, (0.95, 0.78, 0.42))
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(5); c.save(); c.scale(1, 0.28); c.arc(0, -70, 138, math.pi * 1.05, math.pi * 1.6); c.restore(); c.stroke()
    c.restore()

def mug(c, x, y, fill=1.0):
    c.set_source_rgba(0, 0, 0, 0.22); c.save(); c.translate(x + 10, y + 10); c.scale(1, 0.28); c.arc(0, 0, 120, 0, TWO_PI); c.restore(); c.fill()
    c.set_source_rgba(0.95, 0.97, 1.0, 0.55); rrect(c, x + 80, y - 280, 80, 170, 40); c.set_line_width(22); c.stroke()
    lin(c, x - 100, 0, x + 100, 0, [(0, (0.86, 0.58, 0.12)), (0.5, (0.98, 0.76, 0.22)), (1, (0.84, 0.55, 0.10))])
    rrect(c, x - 100, y - 360, 200, 360, 26); c.fill()
    c.set_source_rgb(0.99, 0.97, 0.92); rrect(c, x - 104, y - 400, 208, 70, 34); c.fill()
    for k in range(5): disc(c, x - 60 + k * 30, y - 250 + (k % 2) * 60, 6, (1, 0.95, 0.75), 0.7)

def tag(c, t, t0, x, y, s="¥300-700"):
    if t < t0: return
    p = back(seg(t, t0, t0 + 0.35)) if t < t0 + 0.35 else 1
    c.save(); c.translate(x, y); c.scale(p, p); c.rotate(-0.06)
    c.select_font_face("Poppins", K.cairo.FONT_SLANT_NORMAL, K.cairo.FONT_WEIGHT_BOLD); c.set_font_size(64); w = c.text_extents(s)[2] + 70
    c.set_source_rgba(0, 0, 0, 0.25); rrect(c, -w / 2 + 6, -50 + 10, w, 100, 22); c.fill()
    c.set_source_rgb(*K.RED); rrect(c, -w / 2, -50, w, 100, 22); c.fill(); text(c, s, 0, 22, 64, K.CREAM); c.restore()

def bill(c, t, t0, t1):
    if not (t0 <= t < t1): return
    k = back(seg(t, t0, t0 + 0.5)) if t < t0 + 0.5 else 1
    y = lerp(H + 50, 1450, k)
    c.save(); c.translate(270, y); c.rotate(0.05)
    c.set_source_rgba(0, 0, 0, 0.25); rrect(c, -120 + 8, 0 + 12, 240, 420, 10); c.fill()
    c.set_source_rgb(0.99, 0.98, 0.95); rrect(c, -120, 0, 240, 420, 10); c.fill()
    for k2 in range(4): c.set_source_rgb(0.3, 0.3, 0.32); rrect(c, -90, 40 + k2 * 50, 110, 14, 7); c.fill(); text(c, "¥", 70, 56 + k2 * 50, 34)
    hl = 0.5 + 0.5 * math.sin((t - t0) * 9) if t > t0 + 0.6 else 0
    c.set_source_rgba(*K.RED, 0.25 + 0.4 * hl); rrect(c, -108, 236, 216, 70, 10); c.fill()
    text(c, "+¥500", 0, 286, 50, K.RED); c.restore()

def scene(c, t):
    # beer slides in, then the bowl nobody ordered
    mx = lerp(1300, MX, ease(seg(t, 0.3, 1.3)))
    if t < 12.6:
        bx = lerp(1350, BX, back(seg(t, 2.6, 3.4))) if t < 3.4 else BX
        if t < 2.6: bx = 1500
        bowl(c, bx, BY)
        if 3.4 <= t < 5.4: K.pulse(c, t, 3.4, 5.4, BX - 170, BY - 90, 340, 220, 40, K.RED)
        if t >= 3.4: K.steam(c, t, BX - 80, BY - 60, 3, 80)
        tag(c, t, 5.5, BX, 1850) if t < 8.0 else None
        mug(c, mx, MY)
        bill(c, t, 8.0, 12.6)
        if 9.0 <= t < 12.6:                                       # angry hand slaps the counter next to the bill
            k = ease(seg(t, 9.0, 9.4)); bump = abs(math.sin((t - 9.4) * 10)) * 30 if t > 9.4 else 0
            K.hand(c, lerp(1250, 700, k), lerp(1950, 1760 - bump, k), -0.5)
            K.drops(c, t, 9.5, 700, 1700, (0.95, 0.75, 0.3)); K.drops(c, t, 10.1, 700, 1700, (0.95, 0.75, 0.3))
    else:
        u = t - 12.6
        mug(c, MX, MY)
        bx = lerp(1350, BX, back(seg(u, 0.3, 1.0))) if u < 2.6 else lerp(BX, 1450, ease(seg(u, 2.6, 3.6)))   # dish arrives, then goes back
        bowl(c, bx, BY)
        if 0.9 <= u < 2.8:                                        # open palm: "no thanks", right when it arrives
            k = back(seg(u, 0.9, 1.3)); wave = math.sin((u - 1.3) * 8) * 0.12 if u > 1.3 else 0
            K.hand(c, lerp(-200, 230, k), lerp(1950, 1700, k), 0.35 + wave)
        if u > 3.6: K.ring(c, t, 16.3, BX, BY)
        if u > 3.8:                                               # it's only fine because they said it early: green tick
            p = back(seg(u, 3.8, 4.2)) if u < 4.2 else 1
            c.save(); c.translate(BX, BY - 20); c.scale(p, p); disc(c, 0, 0, 90, K.GREEN)
            c.set_source_rgb(*K.CREAM); c.set_line_width(22); c.move_to(-40, 0); c.line_to(-8, 32); c.line_to(46, -36); c.stroke(); c.restore()
    if 12.45 <= t < 12.75:
        c.set_source_rgba(1, 1, 1, 0.85 * (1 - abs((t - 12.6) / 0.15))); c.paint()
    K.ring(c, t, 13.0, W / 2, 660 if K.PLAIN else 520)
    if 10.6 <= t < 12.5: K.stamp(c, t, "DON'T", K.RED, 10.6)
    if t >= 13.0: K.stamp(c, t, "DO THIS", K.GREEN, 13.0)
    K.card(c, t, ["A small dish comes", "with your first drink."], 2.8, 5.2, 420)
    K.card(c, t, ["It costs ¥300-700."], 5.5, 7.9, 420)
    K.card(c, t, ["Don't fight the bill."], 8.2, 10.4, 420)
    K.card(c, t, ["Don't want it?", "Say so right away."], 13.5, 99, 900)

K.run(scene, draw_bg, stamps=(10.6, 13.0), dur=18.0, stills=[1.5, 4.0, 6.5, 9.8, 11.2, 14.0, 15.6, 17.6])
