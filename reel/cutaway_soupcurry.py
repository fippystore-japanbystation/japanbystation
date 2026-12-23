# DO / DON'T cutaway: Sapporo soup curry. Don't pour the soup over the rice (the rice goes soft); take rice on the
# spoon and dip it in the soup (guide sapporo-soup-curry-how-to-order, checked 17 Dec 2026). Our paper-cut look (cutkit).
import math, random
import cutkit as K
from cutkit import W, H, seg, ease, back, lerp, rrect, text, lin, disc, TWO_PI

BX, BY, BR = 360, 1560, 215          # soup bowl (top view)
PX, PY, PR = 830, 1600, 175          # rice plate
SOUP = (0.80, 0.42, 0.12); SOUP_D = (0.62, 0.28, 0.08)
RICE = (0.98, 0.97, 0.93)

def draw_bg(c):
    K.wood(c, 0, H, top=(0.66, 0.46, 0.28), bottom=(0.56, 0.37, 0.21), edge=False, seed=3)
    K.glow(c, 540, 900, 900, (1, 0.85, 0.55), 0.28)
    rnd = random.Random(8)
    # placemat under the set
    c.set_source_rgba(0, 0, 0, 0.18); rrect(c, 70 + 10, 1330 + 14, 960, 560, 40); c.fill()
    lin(c, 0, 1330, 0, 1890, [(0, (0.17, 0.22, 0.32)), (1, (0.13, 0.17, 0.26))]); rrect(c, 70, 1330, 960, 560, 40); c.fill()
    for _ in range(500):
        c.set_source_rgba(1, 1, 1, rnd.uniform(0.01, 0.04)); c.arc(rnd.uniform(80, 1020), rnd.uniform(1340, 1880), rnd.uniform(1, 3), 0, TWO_PI); c.fill()
    # props up top: water glass, spice-level card, napkin with chopstick rest
    c.set_source_rgba(0, 0, 0, 0.2); c.arc(230 + 10, 880 + 14, 95, 0, TWO_PI); c.fill()
    g = K.cairo.RadialGradient(215, 860, 10, 230, 880, 95); g.add_color_stop_rgba(0, 0.95, 0.98, 1, 0.95); g.add_color_stop_rgba(1, 0.70, 0.82, 0.92, 0.9)
    c.set_source(g); c.arc(230, 880, 95, 0, TWO_PI); c.fill()
    c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(8); c.arc(230, 880, 70, 3.6, 4.6); c.stroke()
    c.set_source_rgba(0, 0, 0, 0.18); rrect(c, 690 + 8, 760 + 12, 250, 300, 22); c.fill()
    c.set_source_rgb(*K.CREAM); rrect(c, 690, 760, 250, 300, 22); c.fill()
    for k in range(5):
        cx = 735 + k * 40; col = [(0.95, 0.85, 0.40), (0.98, 0.70, 0.30), (0.95, 0.50, 0.20), (0.88, 0.30, 0.15), (0.75, 0.15, 0.12)][k]
        c.set_source_rgb(*col); rrect(c, cx - 14, 980 - k * 30, 28, 40 + k * 30, 8); c.fill()
    text(c, "SPICE", 815, 850, 46, K.RED)
    c.set_source_rgb(0.95, 0.93, 0.88); rrect(c, 420, 760, 150, 300, 18); c.fill()
    c.set_source_rgb(0.35, 0.22, 0.12); rrect(c, 455, 790, 22, 250, 8); c.fill(); rrect(c, 512, 790, 22, 250, 8); c.fill()
    K.vignette(c, 0.35)

def rice(c, x, y, r, soak=0.0, flat=0.0):
    c.save(); c.translate(x, y); c.scale(1 + 0.12 * flat, 1 - 0.10 * flat)
    rnd = random.Random(2)
    c.set_source_rgb(*[lerp(a, b, soak) for a, b in zip(RICE, (0.86, 0.56, 0.26))])
    c.arc(0, 0, r, 0, TWO_PI); c.fill()
    c.set_source_rgba(0.55, 0.50, 0.42, 0.25); c.set_line_width(14); c.arc(0, 0, r - 7, 0.3, 2.6); c.stroke()
    for _ in range(140):
        a = rnd.uniform(0, TWO_PI); d = r * math.sqrt(rnd.random()) * 0.95
        c.save(); c.translate(math.cos(a) * d, math.sin(a) * d); c.rotate(rnd.uniform(0, 3.14))
        c.set_source_rgba(*([0.80, 0.78, 0.72] if soak < 0.5 else [0.95, 0.70, 0.40]), 0.8); c.scale(1, 0.45); c.arc(0, 0, 9, 0, TWO_PI); c.restore(); c.fill()
    if soak > 0.05:                                       # a puddle of soup soaking in
        c.set_source_rgba(*SOUP, 0.55 * soak); c.arc(-20, 10, r * 0.75 * soak + 10, 0, TWO_PI); c.fill()
    c.restore()

def plate(c, x, y, soak=0.0, flat=0.0):
    c.set_source_rgba(0, 0, 0, 0.22); c.arc(x + 12, y + 16, PR + 40, 0, TWO_PI); c.fill()
    g = K.cairo.RadialGradient(x - 60, y - 60, 20, x, y, PR + 40); g.add_color_stop_rgb(0, 0.62, 0.74, 0.86); g.add_color_stop_rgb(1, 0.42, 0.55, 0.70); c.set_source(g); c.arc(x, y, PR + 40, 0, TWO_PI); c.fill()
    c.set_source_rgba(0, 0, 0, 0.06); c.set_line_width(10); c.arc(x, y, PR + 12, 0, TWO_PI); c.stroke()
    rice(c, x - 10, y - 6, PR - 40, soak, flat)

def bowl(c, x, y, ang=0.0, level=1.0, t=0.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.set_source_rgba(0, 0, 0, 0.25); c.arc(12, 18, BR + 18, 0, TWO_PI); c.fill()
    g = K.cairo.RadialGradient(-60, -60, 20, 0, 0, BR + 20); g.add_color_stop_rgb(0, 0.99, 0.98, 0.95); g.add_color_stop_rgb(1, 0.85, 0.83, 0.78)
    c.set_source(g); c.arc(0, 0, BR + 18, 0, TWO_PI); c.fill()
    rs = (BR - 26) * (0.55 + 0.45 * level)
    g = K.cairo.RadialGradient(-30, -30, 10, 0, 0, rs); g.add_color_stop_rgb(0, *SOUP); g.add_color_stop_rgb(1, SOUP_D[0], SOUP_D[1], SOUP_D[2])
    c.set_source(g); c.arc(0, 0, rs, 0, TWO_PI); c.fill()
    for k in range(6):                                    # oil spots shimmer
        a = k * 1.1 + t * 0.6; c.set_source_rgba(1, 0.75, 0.3, 0.35); c.arc(math.cos(a) * rs * 0.6, math.sin(a) * rs * 0.55, 10, 0, TWO_PI); c.fill()
    if level > 0.3:
        c.save(); c.rotate(-0.5); c.set_source_rgb(0.62, 0.36, 0.17); rrect(c, -40, -150, 120, 190, 55); c.fill()     # chicken leg
        c.set_source_rgb(0.92, 0.88, 0.80); rrect(c, 10, -195, 30, 70, 14); c.fill(); c.restore()
        c.set_source_rgb(0.98, 0.96, 0.90); c.arc(-95, 40, 46, 0, TWO_PI); c.fill(); c.set_source_rgb(1.0, 0.72, 0.15); c.arc(-95, 40, 24, 0, TWO_PI); c.fill()   # egg
        c.save(); c.translate(60, 95); c.rotate(0.5); c.set_source_rgb(0.98, 0.50, 0.12); rrect(c, -75, -22, 150, 44, 22); c.fill(); c.restore()           # carrot
        c.set_source_rgb(0.85, 0.72, 0.42); c.arc(-30, 120, 40, 0, TWO_PI); c.fill()                                                                      # potato
        c.save(); c.translate(115, -20); c.rotate(-0.3); c.set_source_rgb(0.20, 0.55, 0.22); rrect(c, -40, -55, 80, 110, 30); c.fill(); c.restore()       # green pepper
        c.save(); c.translate(-120, -70); c.rotate(0.8); c.set_source_rgb(0.40, 0.20, 0.45); rrect(c, -70, -24, 140, 48, 24); c.fill(); c.restore()      # aubergine
    c.restore()

def spoon(c, x, y, ang, load=0.0, wet=0.0):
    """Metal spoon held by a hand from the bottom right; x,y = bowl of the spoon."""
    c.save(); c.translate(x, y); c.rotate(ang)
    c.set_source_rgba(0, 0, 0, 0.2); rrect(c, 8, 60, 34, 420, 16); c.fill()
    lin(c, -20, 0, 20, 0, [(0, (0.70, 0.72, 0.76)), (0.5, (0.95, 0.96, 0.98)), (1, (0.62, 0.64, 0.68))]); rrect(c, -15, 50, 30, 420, 14); c.fill()
    g = K.cairo.RadialGradient(-15, -15, 5, 0, 0, 70); g.add_color_stop_rgb(0, 0.97, 0.98, 1); g.add_color_stop_rgb(1, 0.66, 0.68, 0.72)
    c.set_source(g); c.save(); c.scale(1, 1.3); c.arc(0, 0, 55, 0, TWO_PI); c.restore(); c.fill()
    if load > 0:
        c.save(); c.scale(load, load * 1.15)
        c.set_source_rgb(*[lerp(a, b, wet) for a, b in zip(RICE, (0.90, 0.62, 0.32))]); c.arc(0, 0, 44, 0, TWO_PI); c.fill()
        for k in range(10): c.set_source_rgba(1, 1, 1, 0.7 * (1 - wet)); c.arc(math.cos(k) * 26, math.sin(k * 1.7) * 26, 7, 0, TWO_PI); c.fill()
        c.restore()
    c.restore()
    K.hand(c, x + 30 * math.cos(ang + 1.57) + 120 * math.sin(-ang) + 0, y + 380, ang - 0.05, sleeve=(0.30, 0.45, 0.62))

def scene(c, t):
    # ---- what is moving ----
    pop_b = back(seg(t, 0.1, 0.55)) if t < 0.55 else 1
    pop_p = back(seg(t, 0.4, 0.85)) if t < 0.85 else 1
    ang, bx, by, level, soak, flat = 0.0, BX, BY, 1.0, 0.0, 0.0
    if 8.0 <= t < 12.6:                                           # DON'T: the bowl lifts and pours over the rice
        k = ease(seg(t, 8.0, 9.0)); bx = lerp(BX, 610, k); by = lerp(BY, 1450, k); ang = lerp(0, 0.75, ease(seg(t, 8.6, 9.3)))
        p = seg(t, 9.2, 10.4); level = 1 - 0.45 * p; soak = ease(p); flat = ease(p)
    # plate first, then the bowl above it while pouring
    c.save(); c.translate(PX, PY); c.scale(pop_p, pop_p); c.translate(-PX, -PY); plate(c, PX, PY, soak, flat); c.restore()
    if 9.1 <= t < 10.6:                                           # the stream of soup
        c.set_source_rgba(*SOUP, 0.9); c.set_line_width(26 + 6 * math.sin(t * 30))
        c.move_to(bx + 150, by + 60); c.curve_to(bx + 220, by + 80, PX - 40, PY - 120, PX - 20, PY - 20); c.stroke()
        K.drops(c, t, 9.4, PX - 20, PY, SOUP); K.drops(c, t, 9.9, PX + 20, PY - 10, SOUP)
    c.save(); c.translate(bx, by); c.scale(pop_b, pop_b); c.translate(-bx, -by); bowl(c, bx, by, ang, level, t); c.restore()
    if t < 8.0 or t >= 12.6: K.steam(c, t, BX - 120, BY - 240, 3, 110)
    # attention: "the soup" then "the rice on its own plate"
    K.pulse(c, t, 2.6, 5.0, BX - BR - 30, BY - BR - 30, 2 * BR + 60, 2 * BR + 60, BR + 30, K.GREEN)
    K.pulse(c, t, 5.2, 7.8, PX - PR - 50, PY - PR - 50, 2 * PR + 100, 2 * PR + 100, PR + 50, K.GREEN)
    if 10.4 <= t < 12.5: K.pulse(c, t, 10.4, 12.5, PX - PR - 50, PY - PR - 50, 2 * PR + 100, 2 * PR + 100, PR + 50, K.RED)
    # ---- DO THIS: spoon takes rice, dips it in the soup, lifts it up ----
    if t >= 12.6:
        u = t
        if u < 13.3:   sx, sy, a, load, wet = 1000, 1700, -0.4, 0, 0
        elif u < 14.1: k = ease(seg(u, 13.3, 14.0)); sx, sy, a, load, wet = lerp(1000, PX + 10, k), lerp(1700, PY - 10, k), -0.4, 0, 0
        elif u < 14.5: sx, sy, a, load, wet = PX + 10, PY - 10, -0.4, ease(seg(u, 14.1, 14.4)), 0
        elif u < 15.4: k = ease(seg(u, 14.5, 15.3)); sx, sy, a, load, wet = lerp(PX + 10, BX + 40, k), lerp(PY - 10, BY - 30, k), lerp(-0.4, -0.6, k), 1, 0
        elif u < 16.2: d = math.sin(seg(u, 15.4, 16.2) * math.pi); sx, sy, a, load, wet = BX + 40, BY - 30 + 25 * d, -0.6, 1 - 0.12 * d, ease(seg(u, 15.4, 15.9))
        else:          k = ease(seg(u, 16.3, 17.5)); sx, sy, a, load, wet = lerp(BX + 40, 560, k), lerp(BY - 30, 1180, k), -0.6, 0.88, 1
        if 15.5 <= u < 16.4: K.ring(c, u, 15.5, BX, BY, K.GREEN, 0.9)
        spoon(c, sx, sy, a, load, wet)
        if u >= 16.4: K.steam(c, u, sx - 60, sy - 80, 2, 90)
    if 12.45 <= t < 12.75:
        c.set_source_rgba(1, 1, 1, 0.85 * (1 - abs((t - 12.6) / 0.15))); c.paint()
    K.label(c, "SOUP", BX, 1810, 170); K.label(c, "RICE", PX, 1810, 170)
    if 10.6 <= t < 12.5: K.stamp(c, t, "DON'T", K.RED, 10.6)
    if t >= 13.0: K.stamp(c, t, "DO THIS", K.GREEN, 13.0)
    K.card(c, t, ["Soup in one bowl."], 2.6, 5.0, 420)
    K.card(c, t, ["Rice on its own plate."], 5.2, 7.8, 420)
    K.card(c, t, ["Don't pour it", "over the rice."], 8.2, 10.4, 420)
    K.card(c, t, ["Rice on the spoon,", "dip it in the soup."], 13.4, 99, 420)

K.run(scene, draw_bg, stamps=(10.6, 13.0), dur=18.0, stills=[1.0, 3.5, 6.5, 9.6, 11.2, 13.9, 15.7, 17.2])
