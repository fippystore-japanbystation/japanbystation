# DO / DON'T cutaway: nigiri dunked rice-side down into soy sauce (rice soaks it up, crumbs fall into the dish).
# Do this: turn it over and dip the fish side; hands are fine. New set drawn for this Reel: a hinoki sushi counter
# at night, cedar wall with a paper lantern and plain wooden menu tags, geta board, gari, a tall tea cup, blue-white soy dish.
# Facts: JNTO japan.travel/en/guide/sushi-in-japan (read 24 Dec 2026): "Dip with neta (topping) first. Don't dunk the
# shari (rice) into the soy sauce"; "hands are perfectly acceptable as well".
import math, random
import cutkit as K
from cutkit import W, H, seg, ease, back, lerp, rrect, text, lin, disc, TWO_PI, clamp

TOP = 1130                    # counter edge (wall above); props are drawn in a 1.45x close-up (zoom) so the action reads
GX, GY = 330, 1560            # geta board centre (zoom space)
DX, DY = 600, 1690            # soy dish centre (zoom space)
Z, ZX, ZY = 1.45, 540, 1600
def zoom(c): c.translate(ZX, ZY); c.scale(Z, Z); c.translate(-ZX, -ZY)
SLEEVE = (0.22, 0.24, 0.30)
RICE = (0.98, 0.97, 0.93); SOY = (0.20, 0.09, 0.04)
SALMON = (0.98, 0.52, 0.30); TUNA = (0.78, 0.12, 0.16)

def ell(c, x, y, rx, ry):
    c.save(); c.translate(x, y); c.scale(1, ry / rx); c.arc(0, 0, rx, 0, TWO_PI); c.restore()

def draw_bg(c):
    # cedar wall, darker at the top, warm lamp light in the middle
    K.panels(c, 0, TOP, step=120, top=(0.36, 0.22, 0.13), bottom=(0.56, 0.37, 0.22))
    K.glow(c, 540, 520, 900, (1, 0.80, 0.50), 0.30)
    # noren strip along the top (plain indigo cloth, three panels with slits, soft folds)
    for k in range(3):
        x0 = 40 + k * 340
        lin(c, x0, 0, x0 + 320, 0, [(0, (0.10, 0.16, 0.30)), (0.5, (0.16, 0.24, 0.42)), (1, (0.10, 0.16, 0.30))]); c.rectangle(x0, 0, 320, 170); c.fill()
        c.set_source_rgba(1, 1, 1, 0.06)
        for f in range(4): c.rectangle(x0 + 40 + f * 70, 0, 14, 170); c.fill()
        c.set_source_rgba(0, 0, 0, 0.20); c.rectangle(x0, 170, 320, 10); c.fill()
    c.set_source_rgb(0.30, 0.20, 0.12); c.rectangle(0, 0, W, 26); c.fill()
    # row of plain wooden menu tags hanging from a rail (strokes only, no fake text)
    c.set_source_rgb(0.28, 0.17, 0.10); c.rectangle(40, 300, 1000, 18); c.fill()
    rnd = random.Random(5)
    for k in range(9):
        x = 70 + k * 108
        c.set_source_rgba(0, 0, 0, 0.22); rrect(c, x + 6, 324, 84, 300, 6); c.fill()
        lin(c, x, 0, x + 84, 0, [(0, (0.86, 0.76, 0.58)), (0.5, (0.95, 0.88, 0.72)), (1, (0.84, 0.73, 0.55))]); rrect(c, x, 318, 84, 300, 6); c.fill()
        c.set_source_rgba(0.12, 0.10, 0.08, 0.75); c.set_line_width(9)
        y = 350
        for s in range(rnd.randint(2, 4)):
            L = rnd.uniform(30, 60); c.move_to(x + 42, y); c.line_to(x + 42 + rnd.uniform(-6, 6), y + L); c.stroke(); y += L + 16
        if k % 3 == 1: disc(c, x + 42, 590, 12, (0.78, 0.16, 0.16), 0.85)
    # paper lantern (andon) on the right with its own glow
    lx, ly = 900, 820
    K.glow(c, lx, ly, 420, (1, 0.78, 0.42), 0.45)
    c.set_source_rgba(0, 0, 0, 0.25); rrect(c, lx - 95 + 10, ly - 170 + 14, 190, 340, 60); c.fill()
    lin(c, lx - 95, 0, lx + 95, 0, [(0, (0.95, 0.72, 0.42)), (0.5, (1.0, 0.93, 0.74)), (1, (0.93, 0.68, 0.38))]); rrect(c, lx - 95, ly - 170, 190, 340, 60); c.fill()
    c.set_source_rgba(0.55, 0.35, 0.18, 0.35); c.set_line_width(4)
    for k in range(1, 6): c.move_to(lx - 92, ly - 170 + k * 56); c.curve_to(lx - 30, ly - 162 + k * 56, lx + 30, ly - 162 + k * 56, lx + 92, ly - 170 + k * 56); c.stroke()
    c.set_source_rgb(0.18, 0.11, 0.07); rrect(c, lx - 70, ly - 190, 140, 26, 8); c.fill(); rrect(c, lx - 70, ly + 164, 140, 26, 8); c.fill()
    # glass sushi case on the back of the counter (cool reflections)
    c.set_source_rgba(0.75, 0.85, 0.90, 0.18); c.rectangle(60, 980, 960, 150); c.fill()
    c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(4); c.move_to(60, 980); c.line_to(1020, 980); c.stroke()
    for k, col in enumerate([(0.85, 0.20, 0.20), (0.98, 0.60, 0.40), (0.95, 0.95, 0.90), (0.40, 0.25, 0.15), (0.98, 0.70, 0.20)]):
        c.set_source_rgba(*col, 0.55); ell(c, 160 + k * 180, 1090, 70, 22); c.fill()
    c.set_source_rgba(1, 1, 1, 0.20); c.move_to(120, 990); c.line_to(220, 990); c.line_to(140, 1120); c.line_to(60, 1120); c.close_path(); c.fill()
    # hinoki counter: pale wood with grain and a lit lip
    K.wood(c, TOP, H, top=(0.90, 0.76, 0.56), bottom=(0.80, 0.64, 0.44), seed=41)
    c.save(); zoom(c)
    # geta board with two legs, holding a tuna piece (the salmon piece is drawn by scene())
    c.set_source_rgba(0, 0, 0, 0.22); rrect(c, GX - 210 + 12, GY - 40 + 40, 420, 90, 14); c.fill()
    lin(c, 0, GY - 40, 0, GY + 30, [(0, (0.86, 0.68, 0.45)), (1, (0.70, 0.52, 0.32))]); rrect(c, GX - 210, GY - 40, 420, 70, 12); c.fill()
    c.set_source_rgba(1, 1, 1, 0.30); c.rectangle(GX - 205, GY - 38, 410, 6); c.fill()
    c.set_source_rgb(0.55, 0.38, 0.22); c.rectangle(GX - 170, GY + 30, 40, 26); c.fill(); c.rectangle(GX + 130, GY + 30, 40, 26); c.fill()
    nigiri(c, GX + 120, GY - 70, 0, fish=TUNA, s=0.85)
    # gari (pink pickled ginger) at the board's left end
    for k, (dx, dy) in enumerate([(-150, -50), (-128, -60), (-165, -62), (-140, -72)]):
        c.set_source_rgb(0.98, 0.78 - k * 0.03, 0.78 - k * 0.03); c.save(); c.translate(GX + dx, GY + dy); c.rotate(k * 0.7); c.scale(1, 0.45); c.arc(0, 0, 26, 0, TWO_PI); c.restore(); c.fill()
    # tall tea cup (yunomi), right, with a rim highlight
    tx, ty = 860, 1560
    c.set_source_rgba(0, 0, 0, 0.22); ell(c, tx + 10, ty + 112, 80, 20); c.fill()
    lin(c, tx - 70, 0, tx + 70, 0, [(0, (0.36, 0.42, 0.40)), (0.45, (0.62, 0.68, 0.62)), (1, (0.30, 0.36, 0.34))]); rrect(c, tx - 70, ty - 100, 140, 210, 26); c.fill()
    c.set_source_rgba(0.95, 0.92, 0.85, 0.85); c.set_line_width(6)
    for k in range(3): c.move_to(tx - 70, ty - 30 + k * 26); c.curve_to(tx - 20, ty - 20 + k * 26, tx + 20, ty - 40 + k * 26, tx + 70, ty - 30 + k * 26); c.stroke()
    c.set_source_rgb(0.62, 0.70, 0.36); ell(c, tx, ty - 100, 68, 16); c.fill()
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(4); c.save(); c.translate(tx, ty - 100); c.scale(1, 16 / 70); c.arc(0, 0, 70, math.pi * 1.1, math.pi * 1.6); c.restore(); c.stroke()
    # soy dish: shallow blue-white saucer
    c.set_source_rgba(0, 0, 0, 0.24); ell(c, DX + 12, DY + 30, 150, 42); c.fill()
    lin(c, DX - 150, 0, DX + 150, 0, [(0, (0.80, 0.84, 0.90)), (0.5, (0.99, 0.99, 1.0)), (1, (0.76, 0.80, 0.86))]); ell(c, DX, DY + 8, 150, 44); c.fill()
    c.set_source_rgb(0.18, 0.30, 0.58); c.set_line_width(6); c.save(); c.translate(DX, DY); c.scale(1, 40 / 140); c.arc(0, 0, 140, 0, TWO_PI); c.restore(); c.stroke()
    for k in range(12):
        a = k / 12 * TWO_PI; disc(c, DX + math.cos(a) * 128, DY + math.sin(a) * 36, 5, (0.18, 0.30, 0.58))
    lin(c, DX - 110, 0, DX + 110, 0, [(0, (0.12, 0.05, 0.02)), (0.5, SOY), (1, (0.10, 0.04, 0.02))]); ell(c, DX, DY, 110, 30); c.fill()
    c.set_source_rgba(1, 0.85, 0.6, 0.35); ell(c, DX - 40, DY - 10, 40, 7); c.fill()
    K.label(c, "SOY SAUCE", DX, DY + 80, 260)
    # wasabi dab on the board
    c.set_source_rgb(0.55, 0.72, 0.30); ell(c, GX - 70, GY - 52, 22, 12); c.fill()
    c.restore()
    K.glow(c, 540, 1550, 800, (1, 0.90, 0.70), 0.14)
    K.vignette(c, 0.40)

def nigiri(c, x, y, ang, fish=SALMON, s=1.0, soak=0.0, crumble=0.0):
    """Nigiri centred at x,y (fish on top when ang=0). soak 0..1 browns the rice from below; crumble opens gaps."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.18); rrect(c, -100 + 6, -10 + 12, 200, 80, 34); c.fill()
    # rice block with shading, browned from the bottom by soak
    r0 = (RICE[0], RICE[1], RICE[2]); br = (0.62, 0.42, 0.24)
    mid = lerp(1.0, 0.0, soak)
    lin(c, 0, -10, 0, 70, [(0, r0), (max(0.01, min(0.99, mid)), tuple(lerp(a, b, 0.25 * soak) for a, b in zip(r0, br))), (1, tuple(lerp(a, b, soak) for a, b in zip((0.86, 0.85, 0.80), br)))])
    rrect(c, -100, -10, 200, 80, 34); c.fill()
    rnd = random.Random(9)
    for _ in range(40):
        gx, gy = rnd.uniform(-88, 88), rnd.uniform(-4, 62)
        c.set_source_rgba(0.80, 0.78, 0.72, 0.55); c.save(); c.translate(gx, gy); c.rotate(rnd.uniform(0, 3)); c.scale(1, 0.5); c.arc(0, 0, 6, 0, TWO_PI); c.restore(); c.fill()
    if crumble > 0:   # soggy, broken bottom edge: dark wet patches and loose grains hanging off
        for k, gx in enumerate([-62, -12, 44, 80]):
            c.set_source_rgba(0.52, 0.32, 0.16, 0.7 * crumble); c.save(); c.translate(gx, 66); c.scale(1, 0.6); c.arc(0, 0, 11 * crumble * (1 + 0.15 * k), 0, TWO_PI); c.restore(); c.fill()
            c.set_source_rgba(0.90, 0.84, 0.72, crumble); c.save(); c.translate(gx + 10, 78 + 10 * crumble); c.rotate(k); c.scale(1, 0.5); c.arc(0, 0, 7, 0, TWO_PI); c.restore(); c.fill()
    # fish slice: draped, with fat stripes and a gloss
    lin(c, -110, -40, 110, 0, [(0, tuple(v * 0.85 for v in fish)), (0.5, fish), (1, tuple(v * 0.80 for v in fish))])
    c.move_to(-112, -2); c.curve_to(-110, -50, -40, -58, 0, -56); c.curve_to(60, -54, 112, -44, 116, -4); c.curve_to(60, 6, -60, 8, -112, -2); c.close_path(); c.fill()
    c.set_source_rgba(1, 1, 1, 0.45 if fish == SALMON else 0.10); c.set_line_width(6)
    for k in range(-2, 3): c.move_to(-30 + k * 40, -52); c.curve_to(-20 + k * 40, -30, -34 + k * 40, -16, -24 + k * 40, 0); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(5); c.move_to(-70, -44); c.curve_to(-30, -54, 20, -54, 60, -46); c.stroke()
    c.restore()

import cairocffi as _cairo
def cairo_clear(): return _cairo.OPERATOR_DEST_OUT
def cairo_over(): return _cairo.OPERATOR_OVER

def held(c, x, y, ang, soak=0.0, crumble=0.0, hand_ang=-1.15):
    """Hand gripping the salmon piece from the lower right; x,y = piece centre."""
    hx = x + 120; hy = y + 20
    K.hand(c, hx, hy, hand_ang, SLEEVE)
    nigiri(c, x, y, ang, SALMON, 1.0, soak, crumble)

def scene(c, t):
    c.save(); zoom(c)
    K.steam(c, t, 840, 1440, 2, 50)
    if t < 12.6:
        # 0-1.8 hand comes in · 1.8-2.6 grips the salmon piece on the board · 2.6-5.4 lifts it over the soy dish
        # 7.9-9.5 plunges it rice-side DOWN · 9.5-10.6 the rice browns, crumbs fall · 10.6-12.4 lifted: soggy, dripping
        if t < 2.6:
            k = ease(seg(t, 0.2, 1.8)); nigiri(c, GX - 70, GY - 64, 0, SALMON)
            K.hand(c, lerp(1300, GX + 50, k), lerp(1420, GY - 44, k), -1.15, SLEEVE)
        elif t < 7.9:
            k = ease(seg(t, 2.6, 5.2)); x = lerp(GX - 70, DX, k); y = lerp(GY - 64, DY - 170, k) - 120 * math.sin(math.pi * k)
            held(c, x, y, 0.0)
            K.pulse(c, t, 4.6, 7.9, DX - 170, DY - 70, 340, 150, 50, K.RED)
        else:
            ang = 0.0                                                           # rice side down: the wrong way
            dip = back(seg(t, 8.2, 9.2)) - ease(seg(t, 10.0, 10.8))
            y = DY - 170 + 140 * dip
            soak = ease(seg(t, 9.1, 10.4)); crumble = ease(seg(t, 9.6, 10.6))
            wob = 0.04 * math.sin((t - 9.4) * 16) * math.exp(-(t - 9.4) * 2) if t > 9.4 else 0
            held(c, DX, y, ang + wob, soak, crumble)
            if t > 9.3:                                                         # splash + floating grains
                K.drops(c, t, 9.3, DX, DY - 20, SOY)
                rnd = random.Random(2)
                for i in range(9):
                    t0 = 9.6 + i * 0.09; q = seg(t, t0, t0 + 0.5)
                    gx = DX + rnd.uniform(-90, 90); gy = lerp(y + 60, DY + rnd.uniform(-14, 14), ease(q))
                    if q > 0: c.set_source_rgb(0.92, 0.88, 0.80); c.save(); c.translate(gx, gy); c.rotate(i); c.scale(1, 0.5); c.arc(0, 0, 8, 0, TWO_PI); c.restore(); c.fill()
            if t > 10.6:                                                        # drips from the soggy rice
                for i in range(3):
                    ph = ((t - 10.6) * 1.3 + i / 3) % 1
                    disc(c, DX - 50 + i * 50, y + 75 + ph * 120, 9 * (1 - ph * 0.5), SOY, 1 - ph)
                K.pulse(c, t, 10.6, 12.5, DX - 170, y - 160, 340, 260, 50, K.RED)
    else:
        u = t - 12.6
        # after the rewind: clean piece, turned fish-down, a light dip of the fish edge, lifted with a glint
        ang = lerp(0.0, math.pi, ease(seg(u, 0.6, 1.8)))
        dip = math.sin(math.pi * seg(u, 2.0, 2.8))
        lift = ease(seg(u, 3.6, 5.2))
        y = DY - 170 + 105 * dip - 120 * lift
        x = DX - 120 * lift
        held(c, x, y, ang - math.pi * ease(seg(u, 3.6, 5.0)), 0, 0)
        if 2.2 < u < 3.3:                                                       # small ripple only
            q = seg(u, 2.2, 3.3); c.set_source_rgba(1, 0.85, 0.6, 0.6 * (1 - q)); c.set_line_width(5); ell(c, DX, DY, 40 + 60 * q, 10 + 14 * q); c.stroke()
        K.ring(c, t, 15.6, x, y)
        if 2.0 < u < 4.0:                                                       # glint on the fish after the dip
            q = seg(u, 2.9, 3.6)
            if q > 0:
                c.save(); c.translate(x - 40, y + (60 if ang > 1.5 else -60)); c.rotate(q * 2); s_ = math.sin(math.pi * q) * 30
                c.set_source_rgba(1, 1, 0.9, 0.9); c.move_to(0, -s_); c.line_to(6, -6); c.line_to(s_, 0); c.line_to(6, 6); c.line_to(0, s_); c.line_to(-6, 6); c.line_to(-s_, 0); c.line_to(-6, -6); c.close_path(); c.fill(); c.restore()
    c.restore()
    if 12.45 <= t < 12.75:
        c.set_source_rgba(1, 1, 1, 0.85 * (1 - abs((t - 12.6) / 0.15))); c.paint()
    if 10.6 <= t < 12.5: K.stamp(c, t, "DON'T", K.RED, 10.6)
    if t >= 13.0: K.stamp(c, t, "DO THIS", K.GREEN, 13.0)
    K.card(c, t, ["This is nigiri."], 0.6, 2.4, 420)
    K.card(c, t, ["Rice side down?"], 8.0, 10.4, 420)
    K.card(c, t, ["Fish side first."], 13.5, 99, 900)

K.run(scene, draw_bg, stamps=(10.6, 13.0), dur=18.0, stills=[1.2, 3.8, 6.5, 9.2, 10.2, 11.3, 13.6, 15.0, 17.2])
