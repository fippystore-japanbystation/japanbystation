# DO / DON'T cutaway: chopsticks standing upright in a bowl of rice (only done with rice offered on a funeral altar).
# Do this: lay them down in front of you on the rest, tips to the left. Built with cutkit, scene drawn new for this Reel.
# Facts: japan-guide.com/e/e2039.html (read 23 Dec 2026): "Do not stick chopsticks into your food, especially not into rice"
# (done only at funerals with rice put on the altar); "lay them down in front of you with the tips to the left".
import math, random
import cutkit as K
from cutkit import W, H, seg, ease, back, lerp, rrect, text, lin, disc, TWO_PI

TOP = 1370                 # table edge; pop captions sit at y 1200-1330
BX, BY = 540, 1580         # rice bowl rim centre
RX, RY = 540, 1765         # chopstick rest
STICK = (0.36, 0.20, 0.12) # lacquered dark wood
HAND_SLEEVE = (0.30, 0.42, 0.55)

def draw_bg(c):
    # wall: warm plaster with a shoji window letting in daylight from the left
    K.wall(c, TOP, top=(0.86, 0.80, 0.70), bottom=(0.93, 0.88, 0.79), seed=21)
    wx, wy, ww, wh = 60, 170, 520, 900
    K.glow(c, wx + ww / 2, wy + wh / 2, 900, (1, 0.95, 0.80), 0.35)
    c.set_source_rgba(0, 0, 0, 0.18); rrect(c, wx + 10, wy + 14, ww, wh, 8); c.fill()
    lin(c, wx, wy, wx + ww, wy + wh, [(0, (1.0, 0.98, 0.92)), (1, (0.94, 0.90, 0.82))]); c.rectangle(wx, wy, ww, wh); c.fill()
    c.set_source_rgb(0.55, 0.38, 0.22)
    for k in range(0, 5): c.rectangle(wx + k * ww / 4 - 5, wy, 10, wh); c.fill()
    for k in range(0, 7): c.rectangle(wx, wy + k * wh / 6 - 5, ww, 10); c.fill()
    c.set_source_rgb(0.45, 0.30, 0.17); c.set_line_width(22); c.rectangle(wx, wy, ww, wh); c.stroke()
    # a bamboo shadow falling on the paper
    rnd = random.Random(8)
    for k in range(9):
        x0 = wx + 60 + k * 48; c.set_source_rgba(0.35, 0.40, 0.30, 0.10); c.save(); c.translate(x0, wy + 120 + (k % 3) * 160); c.rotate(-0.5 + rnd.uniform(-0.2, 0.2)); c.scale(1, 0.32); c.arc(0, 0, 70, 0, TWO_PI); c.restore(); c.fill()
    # hanging scroll on the right
    sx = 760
    c.set_source_rgba(0, 0, 0, 0.18); rrect(c, sx + 10, 230, 220, 700, 6); c.fill()
    c.set_source_rgb(0.40, 0.48, 0.42); c.rectangle(sx, 220, 220, 700); c.fill()
    lin(c, sx + 26, 0, sx + 194, 0, [(0, (0.95, 0.92, 0.84)), (1, (0.90, 0.86, 0.77))]); c.rectangle(sx + 26, 280, 168, 560); c.fill()
    for k, (yy, rr) in enumerate([(430, 60), (560, 30), (650, 46)]):            # a plain ink painting of hills, no text
        c.set_source_rgba(0.15, 0.15, 0.15, 0.55 - k * 0.12); c.save(); c.translate(sx + 110, yy + 120); c.scale(1.4, 0.6); c.arc(0, 0, rr + 30, math.pi, TWO_PI); c.restore(); c.fill()
    disc(c, sx + 150, 380, 22, (0.78, 0.16, 0.16), 0.8)
    c.set_source_rgb(0.30, 0.20, 0.12); rrect(c, sx - 12, 206, 244, 22, 10); c.fill(); rrect(c, sx - 12, 912, 244, 22, 10); c.fill()
    # low sideboard line + a small plant
    c.set_source_rgb(0.62, 0.45, 0.30); c.rectangle(0, 1180, W, 30); c.fill(); c.set_source_rgba(0, 0, 0, 0.12); c.rectangle(0, 1210, W, 10); c.fill()
    c.set_source_rgb(0.70, 0.40, 0.25); rrect(c, 640, 1090, 90, 92, 18); c.fill()
    for a_, l_ in [(-0.5, 120), (-0.1, 150), (0.35, 130)]:
        c.set_source_rgb(0.28, 0.48, 0.28); c.save(); c.translate(685, 1095); c.rotate(a_); c.scale(0.35, 1); c.arc(0, -l_ / 2, l_ / 2, 0, TWO_PI); c.restore(); c.fill()
    # table: dark wood with a lit edge, a woven placemat
    K.wood(c, TOP, H, top=(0.55, 0.36, 0.22), bottom=(0.42, 0.26, 0.15), seed=31)
    c.set_source_rgba(0, 0, 0, 0.15); rrect(c, 70 + 8, 1430 + 12, 940, 440, 26); c.fill()
    lin(c, 0, 1430, 0, 1870, [(0, (0.86, 0.78, 0.60)), (1, (0.78, 0.69, 0.51))]); rrect(c, 70, 1430, 940, 440, 26); c.fill()
    for k in range(1440, 1860, 16): c.set_source_rgba(0.45, 0.35, 0.20, 0.10); c.rectangle(80, k, 920, 4); c.fill()
    # grilled fish on a long plate (back left), pickles (front left), teacup (back right)
    c.set_source_rgba(0, 0, 0, 0.18); rrect(c, 110 + 8, 1460 + 12, 260, 90, 30); c.fill()
    lin(c, 110, 0, 370, 0, [(0, (0.93, 0.93, 0.90)), (0.5, (1, 1, 1)), (1, (0.88, 0.88, 0.85))]); rrect(c, 110, 1460, 260, 90, 30); c.fill()
    c.set_source_rgb(0.80, 0.55, 0.30); c.save(); c.translate(240, 1490); c.scale(1, 0.32); c.arc(0, 0, 105, 0, TWO_PI); c.restore(); c.fill()
    c.set_source_rgb(0.55, 0.32, 0.16)
    for k in range(-2, 3): c.save(); c.translate(240 + k * 34, 1488); c.rotate(0.6); c.rectangle(-3, -16, 6, 32); c.restore(); c.fill()
    c.set_source_rgb(0.55, 0.32, 0.16); c.move_to(345, 1490); c.line_to(372, 1470); c.line_to(372, 1510); c.close_path(); c.fill()
    c.set_source_rgb(1, 0.95, 0.6); c.arc(150, 1505, 14, 0, TWO_PI); c.fill()
    c.set_source_rgba(0, 0, 0, 0.2); c.save(); c.translate(200, 1690); c.scale(1, 0.35); c.arc(0, 0, 90, 0, TWO_PI); c.restore(); c.fill()
    c.set_source_rgb(0.20, 0.32, 0.50); c.save(); c.translate(195, 1670); c.scale(1, 0.4); c.arc(0, 0, 88, 0, TWO_PI); c.restore(); c.fill()
    for dx, dy, col in [(-30, -4, (0.95, 0.85, 0.30)), (12, 0, (0.95, 0.85, 0.30)), (40, -6, (0.55, 0.20, 0.35)), (-5, -14, (0.55, 0.20, 0.35))]:
        c.set_source_rgb(*col); rrect(c, 195 + dx - 16, 1660 + dy, 32, 18, 6); c.fill()
    c.set_source_rgba(0, 0, 0, 0.2); rrect(c, 895 + 8, 1410 + 10, 110, 120, 26); c.fill()
    lin(c, 895, 0, 1005, 0, [(0, (0.45, 0.52, 0.45)), (0.5, (0.62, 0.70, 0.60)), (1, (0.40, 0.47, 0.40))]); rrect(c, 895, 1410, 110, 120, 26); c.fill()
    c.set_source_rgb(0.70, 0.78, 0.45); c.save(); c.translate(950, 1414); c.scale(1, 0.25); c.arc(0, 0, 50, 0, TWO_PI); c.restore(); c.fill()
    # miso soup bowl (right), red lacquer
    c.set_source_rgba(0, 0, 0, 0.22); c.save(); c.translate(845, 1690); c.scale(1, 0.3); c.arc(0, 0, 120, 0, TWO_PI); c.restore(); c.fill()
    lin(c, 735, 0, 955, 0, [(0, (0.45, 0.07, 0.07)), (0.45, (0.80, 0.15, 0.12)), (1, (0.40, 0.06, 0.06))])
    c.move_to(735, 1590); c.curve_to(740, 1660, 790, 1690, 845, 1690); c.curve_to(900, 1690, 950, 1660, 955, 1590); c.close_path(); c.fill()
    c.set_source_rgb(0.62, 0.42, 0.20); c.save(); c.translate(845, 1590); c.scale(1, 0.26); c.arc(0, 0, 108, 0, TWO_PI); c.restore(); c.fill()
    c.set_source_rgb(0.30, 0.50, 0.25); rrect(c, 815, 1580, 26, 10, 4); c.fill(); rrect(c, 860, 1586, 22, 9, 4); c.fill()
    c.set_source_rgb(0.98, 0.96, 0.88); rrect(c, 830, 1592, 20, 12, 3); c.fill()
    c.set_source_rgba(1, 0.85, 0.6, 0.7); c.set_line_width(5); c.save(); c.translate(845, 1590); c.scale(1, 0.26); c.arc(0, 0, 110, math.pi * 1.05, math.pi * 1.55); c.restore(); c.stroke()
    # chopstick rest (small ceramic fish shape) + its label
    c.set_source_rgba(0, 0, 0, 0.2); rrect(c, RX - 46 + 5, RY - 12 + 10, 92, 30, 14); c.fill()
    lin(c, RX - 46, 0, RX + 46, 0, [(0, (0.55, 0.68, 0.78)), (0.5, (0.80, 0.90, 0.95)), (1, (0.50, 0.62, 0.72))]); rrect(c, RX - 46, RY - 12, 92, 30, 14); c.fill()
    K.label(c, "CHOPSTICK REST", RX, RY + 50, 360)
    K.glow(c, 200, 1200, 900, (1, 0.95, 0.8), 0.14)
    K.vignette(c, 0.34)

def rice_bowl(c, front=True):
    """Bowl drawn in two layers so standing chopsticks can sit inside the rice: back (rice) then front (wall)."""
    if not front:
        c.set_source_rgba(0, 0, 0, 0.22); c.save(); c.translate(BX + 8, BY + 128); c.scale(1, 0.3); c.arc(0, 0, 150, 0, TWO_PI); c.restore(); c.fill()
        c.set_source_rgb(0.97, 0.97, 0.95); c.save(); c.translate(BX, BY); c.scale(1, 0.3); c.arc(0, 0, 142, 0, TWO_PI); c.restore(); c.fill()
        rnd = random.Random(4)                                   # rice grains, a small dome
        c.set_source_rgb(1, 1, 1); c.save(); c.translate(BX, BY - 14); c.scale(1, 0.42); c.arc(0, 0, 128, math.pi, TWO_PI); c.restore(); c.fill()
        for _ in range(60):
            a = rnd.uniform(math.pi, TWO_PI); r = rnd.uniform(0, 120)
            c.set_source_rgba(0.85, 0.84, 0.80, 0.8); c.save(); c.translate(BX + math.cos(a) * r, BY - 10 + math.sin(a) * r * 0.42); c.rotate(rnd.uniform(0, 3)); c.scale(1, 0.5); c.arc(0, 0, 6, 0, TWO_PI); c.restore(); c.fill()
        return
    lin(c, BX - 150, 0, BX + 150, 0, [(0, (0.72, 0.74, 0.80)), (0.45, (0.96, 0.96, 0.98)), (1, (0.66, 0.68, 0.74))])
    c.move_to(BX - 150, BY); c.curve_to(BX - 140, BY + 100, BX - 70, BY + 130, BX, BY + 130); c.curve_to(BX + 70, BY + 130, BX + 140, BY + 100, BX + 150, BY); c.close_path(); c.fill()
    c.set_source_rgb(0.20, 0.30, 0.55); c.set_line_width(6)                   # blue band pattern
    c.move_to(BX - 138, BY + 40); c.curve_to(BX - 80, BY + 70, BX + 80, BY + 70, BX + 138, BY + 40); c.stroke()
    for k in range(-3, 4): disc(c, BX + k * 36, BY + 78 + abs(k) * -4, 7, (0.20, 0.30, 0.55))
    c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(6); c.save(); c.translate(BX, BY); c.scale(1, 0.3); c.arc(0, 0, 148, math.pi * 0.05, math.pi * 0.95); c.restore(); c.stroke()

def sticks(c, x, y, ang, L=360, a=1.0, gap=16):
    """A pair of chopsticks; x,y = tips, ang = direction from tips to the thick end."""
    for k in (-1, 1):
        c.save(); c.translate(x + k * gap / 2 * math.sin(ang), y - k * gap / 2 * math.cos(ang)); c.rotate(ang)
        c.set_source_rgba(0, 0, 0, 0.18 * a); c.move_to(4, 6); c.line_to(L + 4, -3); c.line_to(L + 4, 15); c.close_path(); c.fill()
        lin(c, 0, -8, 0, 8, [(0, (0.55, 0.32, 0.20)), (0.5, STICK), (1, (0.20, 0.10, 0.06))]); c.move_to(0, -3); c.line_to(L, -9); c.line_to(L, 9); c.line_to(0, 3); c.close_path(); c.fill()
        c.set_source_rgba(0.85, 0.25, 0.20, a); c.rectangle(L - 46, -9, 38, 18); c.fill()   # red band near the top
        c.restore()

def grain_clump(c, x, y, s=1.0):
    c.set_source_rgb(1, 1, 1); c.save(); c.translate(x, y); c.scale(s, s * 0.7); c.arc(0, 0, 20, 0, TWO_PI); c.restore(); c.fill()

def scene(c, t):
    K.steam(c, t, 805, 1560, 2, 80); K.steam(c, t * 0.8, 935, 1395, 1, 0)
    rice_bowl(c, front=False)
    if t < 12.6:
        # 0-2.4 hand comes in · 2.4-5 takes rice · 5-8 holds it over the bowl · 8-10.2 pushes the sticks upright into the rice, lets go
        if t < 8.0:
            k_in = ease(seg(t, 0.3, 2.2)); dip = math.sin(math.pi * seg(t, 2.6, 4.6))
            tx = lerp(1250, BX + 40, k_in); ty = BY - 140 + 110 * dip
            ang = -0.35
            sticks(c, tx, ty, ang); K.hand(c, tx + 300 * math.cos(ang), ty + 300 * math.sin(ang), -1.9, HAND_SLEEVE)
            if 3.6 < t < 7.2: grain_clump(c, tx + 8, ty - 4, 1.0 - seg(t, 6.6, 7.2))
            if 5.0 < t < 8.0: K.pulse(c, t, 5.0, 8.0, BX - 170, BY - 70, 340, 220, 50, K.GREEN)
            rice_bowl(c, front=True)
        else:
            p = back(seg(t, 8.0, 9.4))                                # swing upright and plunge in
            ang = lerp(-0.35, -math.pi / 2, ease(seg(t, 8.0, 8.9)))
            tx = lerp(BX + 40, BX + 6, p); ty = lerp(BY - 140, BY + 20, ease(seg(t, 8.6, 9.4)))
            wob = 0.05 * math.sin((t - 9.4) * 14) * math.exp(-(t - 9.4) * 2.5) if t > 9.4 else 0
            sticks(c, tx, ty, ang + wob, 330, gap=20)
            rice_bowl(c, front=True)
            if 9.3 < t: grain_clump(c, BX - 30, BY - 18, 0.6); grain_clump(c, BX + 42, BY - 22, 0.5)
            hx = tx + 270 * math.cos(ang); hy = ty + 270 * math.sin(ang)
            if t < 9.6: K.hand(c, hx, hy, -2.6, HAND_SLEEVE)
            else: K.hand(c, lerp(hx, hx + 700, ease(seg(t, 9.6, 10.5))), lerp(hy, hy - 300, ease(seg(t, 9.6, 10.5))), -2.6, HAND_SLEEVE)
            if t >= 10.6: K.pulse(c, t, 10.6, 12.5, BX - 170, BY - 330, 340, 480, 50, K.RED)
    else:
        u = t - 12.6
        # after the rewind: sticks in the hand over the bowl, then laid on the rest, tips to the left
        k = ease(seg(u, 0.6, 2.2))
        ang = lerp(-0.35, 0.0, k)
        tx = lerp(BX + 40, RX - 200, k); ty = lerp(BY - 140, RY - 22, k) - 90 * math.sin(math.pi * k)
        rice_bowl(c, front=True)
        sticks(c, tx, ty, ang, 400, gap=lerp(16, 10, k))
        hx = tx + 300 * math.cos(ang); hy = ty + 300 * math.sin(ang)
        if u < 2.6: K.hand(c, hx, hy, lerp(-1.9, -1.4, k), HAND_SLEEVE)
        else: K.hand(c, lerp(hx, hx + 600, ease(seg(u, 2.6, 3.4))), lerp(hy, hy - 200, ease(seg(u, 2.6, 3.4))), -1.4, HAND_SLEEVE)
        if u > 2.3:                                                 # "tips left" arrow under the sticks
            p = back(seg(u, 2.3, 2.8)); c.save(); c.translate(RX - 120, RY - 90); c.scale(p, p)
            c.set_source_rgb(*K.GREEN); c.move_to(-90, 0); c.line_to(-40, -34); c.line_to(-40, -14); c.line_to(70, -14); c.line_to(70, 14); c.line_to(-40, 14); c.line_to(-40, 34); c.close_path(); c.fill()
            c.restore(); K.ring(c, t, 15.0, RX, RY - 20)
    if 12.45 <= t < 12.75:
        c.set_source_rgba(1, 1, 1, 0.85 * (1 - abs((t - 12.6) / 0.15))); c.paint()
    if 10.6 <= t < 12.5: K.stamp(c, t, "DON'T", K.RED, 10.6)
    if t >= 13.0: K.stamp(c, t, "DO THIS", K.GREEN, 13.0)
    K.card(c, t, ["A bowl of rice."], 0.6, 2.4, 420)
    K.card(c, t, ["Taking a break?"], 5.2, 7.9, 420)
    K.card(c, t, ["Not upright!"], 8.2, 10.4, 420)
    K.card(c, t, ["On the rest,", "tips to the left."], 13.5, 99, 900)

K.run(scene, draw_bg, stamps=(10.6, 13.0), dur=18.0, stills=[1.5, 3.6, 6.5, 9.0, 10.0, 11.2, 13.8, 15.4, 17.4])
