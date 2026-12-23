# Code-drawn animated cutaway (our own flat "paper cut" look, no outlines) for the wrongway format.
# Sample: kushikatsu, no second dip. Ling 23 Dec 17:19: our own style, B-roll stays the base, never a copy of
# another account's full animation. Usage: python3 reel/cutaway_kushikatsu.py out.mp4 [--stills]
import sys, math, subprocess
import cairocffi as cairo

W, H, FPS, DUR = 1080, 1920, 30, 18.0
STAMPS = (10.6, 13.0)            # scene times when DON'T / DO THIS land (shake, flash, sound)
PLAIN = '--plain' in sys.argv   # no title / captions (reelkit pop captions carry the words); stamps stay
INK = (0.09, 0.14, 0.12); RED = (0.784, 0.063, 0.180); GREEN = (0.11, 0.48, 0.29); CREAM = (0.98, 0.97, 0.95)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def seg(t, a, b): return clamp((t - a) / (b - a))
def ease(x): return x * x * (3 - 2 * x)
def back(x):  # overshoot pop
    c = 1.70158; x -= 1; return 1 + (c + 1) * x ** 3 + c * x ** 2
def lerp(a, b, x): return a + (b - a) * x

def rrect(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()

def text(c, s, x, y, size, col=INK, weight=cairo.FONT_WEIGHT_BOLD, center=True, alpha=1.0):
    c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, weight); c.set_font_size(size)
    xb, yb, w, h, xa, ya = c.text_extents(s)
    c.move_to(x - (w / 2 + xb if center else 0), y); c.set_source_rgba(*col, alpha); c.show_text(s)
    return w

def shadow(c, x, y, w, h, r, a=0.16):
    c.set_source_rgba(0, 0, 0, a); rrect(c, x + 8, y + 14, w, h, r); c.fill()

def skewer(c, x, y, ang, sauce=0.0, bitten=False):
    """Tip (food end) at x,y pointing along ang; stick runs back from it."""
    c.save(); c.translate(x, y); c.rotate(ang)
    c.set_source_rgb(0.86, 0.76, 0.56); rrect(c, -14, -620, 28, 620, 10); c.fill()            # stick
    L = 250 if bitten else 330
    c.set_source_rgba(0, 0, 0, 0.14); rrect(c, -62 + 8, -L - 30 + 12, 124, L - (40 if bitten else 0), 60); c.fill()
    c.push_group()
    c.set_source_rgb(0.87, 0.64, 0.25); rrect(c, -62, -L - 30, 124, L, 60); c.fill()           # breaded piece
    c.set_source_rgb(0.94, 0.75, 0.38)
    for i, (dx, dy) in enumerate([(-28, -70), (20, -120), (-12, -180), (26, -230), (-26, -270)]):
        if -dy < L: c.arc(dx, dy - 30, 11, 0, 2 * math.pi); c.fill()
    if sauce > 0:                                                                              # sauce coat on the tip
        c.save(); rrect(c, -62, -L - 30, 124, L, 60); c.clip()
        c.set_source_rgb(0.26, 0.13, 0.08); c.rectangle(-70, -30 - L * 0.62 * sauce, 140, L); c.fill(); c.restore()
    if bitten:                                                                                 # bite: cut scallops out of the tip
        c.set_operator(cairo.OPERATOR_CLEAR)
        for dx in (-42, 0, 42): c.arc(dx, -18, 30, 0, 2 * math.pi); c.fill()
        c.set_operator(cairo.OPERATOR_OVER)
    c.pop_group_to_source(); c.paint()
    c.restore()

def hand(c, x, y, ang):
    """Navy sleeve + mitten hand gripping the stick end; x,y = grip point."""
    c.save(); c.translate(x, y); c.rotate(ang)
    c.set_source_rgba(0, 0, 0, 0.15); rrect(c, -95 + 10, -40 + 16, 190, 900, 80); c.fill()
    c.set_source_rgb(0.11, 0.17, 0.27); rrect(c, -95, 60, 190, 800, 70); c.fill()             # sleeve
    c.set_source_rgb(0.96, 0.94, 0.90); rrect(c, -100, 60, 200, 46, 20); c.fill()             # cuff
    c.set_source_rgb(0.95, 0.78, 0.63); rrect(c, -84, -70, 168, 170, 70); c.fill()            # palm
    c.set_source_rgb(0.91, 0.72, 0.57); rrect(c, -108, -20, 70, 96, 34); c.fill()             # thumb
    c.restore()

BG_NOW = (0.957, 0.914, 0.847)

import random
_BG = None; _GRAIN = None

def lin(c, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, col in stops: g.add_color_stop_rgba(o, *(col if len(col) == 4 else col + (1,)))
    c.set_source(g)

def draw_bg(c):
    """Static, textured set (Ling 23 Dec 17:27: more polish — textures, background, small details). Drawn once."""
    rnd = random.Random(7)
    lin(c, 0, 0, 0, 1240, [(0, (0.93, 0.87, 0.78)), (1, (0.97, 0.93, 0.87))]); c.paint()          # plaster wall
    for _ in range(2600):                                                                          # plaster speckle
        x, y = rnd.uniform(0, W), rnd.uniform(0, 1240); a = rnd.uniform(0.02, 0.07)
        c.set_source_rgba(*((0.45, 0.33, 0.2) if rnd.random() < 0.6 else (1, 1, 1)), a); c.arc(x, y, rnd.uniform(1.5, 5), 0, 2 * math.pi); c.fill()
    # wooden wainscot behind the counter + rail
    lin(c, 0, 930, 0, 1240, [(0, (0.60, 0.40, 0.24)), (1, (0.50, 0.32, 0.19))]); c.rectangle(0, 930, W, 310); c.fill()
    for x in range(0, W, 135):
        c.set_source_rgba(0, 0, 0, 0.16); c.rectangle(x, 930, 5, 310); c.fill(); c.set_source_rgba(1, 1, 1, 0.07); c.rectangle(x + 5, 930, 4, 310); c.fill()
    c.set_source_rgb(0.42, 0.27, 0.16); c.rectangle(0, 912, W, 26); c.fill(); c.set_source_rgba(1, 1, 1, 0.18); c.rectangle(0, 912, W, 5); c.fill()
    # hanging wooden menu tags (plain strokes, no real text)
    for i in range(6):
        x = 70 + i * 166; hgt = 250 + (i % 3) * 30
        c.set_source_rgba(0, 0, 0, 0.13); rrect(c, x + 6, 318 + 9, 118, hgt, 10); c.fill()
        lin(c, x, 0, x + 118, 0, [(0, (0.86, 0.72, 0.52)), (1, (0.80, 0.65, 0.45))]); rrect(c, x, 318, 118, hgt, 10); c.fill()
        c.set_source_rgb(0.30, 0.20, 0.13); c.arc(x + 59, 336, 6, 0, 2 * math.pi); c.fill()
        for j in range(4 + i % 2):
            c.set_source_rgba(0.16, 0.12, 0.10, 0.85); rrect(c, x + 44, 366 + j * 42, 30, 30, 6); c.fill()
        c.set_source_rgba(*RED, 0.9); rrect(c, x + 34, 318 + hgt - 54, 50, 30, 6); c.fill()
    c.set_source_rgb(0.30, 0.20, 0.13); c.rectangle(40, 300, W - 80, 14); c.fill()
    # noren curtain with a simple crest and cloth folds
    for i in range(5):
        x = 40 + i * 205
        c.set_source_rgba(0, 0, 0, 0.18); rrect(c, x + 8, -30 + 12, 180, 250, 24); c.fill()
        lin(c, x, 0, x + 180, 0, [(0, (0.09, 0.14, 0.24)), (0.5, (0.14, 0.21, 0.33)), (1, (0.09, 0.14, 0.24))]); rrect(c, x, -30, 180, 250, 24); c.fill()
        for fx in (48, 120):
            c.set_source_rgba(0, 0, 0, 0.14); c.rectangle(x + fx, 0, 5, 214); c.fill()
        c.set_source_rgba(0.96, 0.94, 0.90, 0.92); c.set_line_width(9); c.arc(x + 90, 118, 44, 0, 2 * math.pi); c.stroke()
        c.rectangle(x + 64, 113, 52, 10); c.fill()
    c.set_source_rgb(0.30, 0.20, 0.13); c.rectangle(0, 0, W, 16); c.fill()
    # warm lamp glow on the wall
    for lx in (250, 830):
        g = cairo.RadialGradient(lx, 700, 20, lx, 700, 560); g.add_color_stop_rgba(0, 1, 0.86, 0.55, 0.30); g.add_color_stop_rgba(1, 1, 0.86, 0.55, 0); c.set_source(g); c.rectangle(0, 200, W, 1040); c.fill()
    # counter: wood with grain, lit front edge
    lin(c, 0, 1240, 0, H, [(0, (0.76, 0.54, 0.33)), (1, (0.62, 0.42, 0.25))]); c.rectangle(0, 1240, W, 680); c.fill()
    for _ in range(46):
        y = rnd.uniform(1290, H); x = rnd.uniform(-200, W); L = rnd.uniform(260, 900); wob = rnd.uniform(-14, 14)
        c.set_source_rgba(0.36, 0.22, 0.12, rnd.uniform(0.08, 0.20)); c.set_line_width(rnd.uniform(2, 5))
        c.move_to(x, y); c.curve_to(x + L * .3, y + wob, x + L * .6, y - wob, x + L, y + wob * .4); c.stroke()
    for kx, ky in ((700, 1790), (120, 1750)):                                                      # knots
        for r in (34, 22, 11): c.set_source_rgba(0.36, 0.22, 0.12, 0.16); c.set_line_width(4); c.save(); c.translate(kx, ky); c.scale(1.6, 1); c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); c.stroke()
    lin(c, 0, 1240, 0, 1284, [(0, (0.90, 0.71, 0.48)), (1, (0.78, 0.57, 0.36))]); c.rectangle(0, 1240, W, 44); c.fill()
    c.set_source_rgba(1, 1, 1, 0.35); c.rectangle(0, 1240, W, 5); c.fill(); c.set_source_rgba(0, 0, 0, 0.16); c.rectangle(0, 1284, W, 8); c.fill()
    # steel sauce tray: brushed metal rim, glossy sauce
    tx, ty, tw, th = 90, 1330, 520, 330
    c.set_source_rgba(0, 0, 0, 0.26); rrect(c, tx + 10, ty + 22, tw, th, 40); c.fill()
    lin(c, tx, ty, tx + tw, ty + th, [(0, (0.93, 0.94, 0.95)), (0.45, (0.70, 0.73, 0.76)), (1, (0.86, 0.88, 0.90))]); rrect(c, tx, ty, tw, th, 40); c.fill()
    c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(4); rrect(c, tx + 7, ty + 7, tw - 14, th - 14, 34); c.stroke()
    c.set_source_rgba(0, 0, 0, 0.30); rrect(c, tx + 24, ty + 24, tw - 48, th - 48, 28); c.fill()
    lin(c, 0, ty + 28, 0, ty + th - 28, [(0, (0.33, 0.17, 0.10)), (1, (0.19, 0.09, 0.05))]); rrect(c, tx + 28, ty + 32, tw - 56, th - 60, 26); c.fill()
    c.set_source_rgba(1, 1, 1, 0.16); rrect(c, tx + 60, ty + 60, 190, 22, 11); c.fill(); c.set_source_rgba(1, 1, 1, 0.09); rrect(c, tx + 270, ty + 64, 60, 16, 8); c.fill()
    for (rx, ry) in ((tx + 22, ty + 22), (tx + tw - 22, ty + 22), (tx + 22, ty + th - 22), (tx + tw - 22, ty + th - 22)):
        c.set_source_rgba(0.45, 0.48, 0.52, 0.9); c.arc(rx, ry, 6, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(0, 0, 0, 0.18); rrect(c, tx + 154, ty + th + 26, 220, 64, 14); c.fill()
    c.set_source_rgb(*CREAM); rrect(c, tx + 150, ty + th + 20, 220, 64, 14); c.fill(); text(c, "SAUCE", tx + 260, ty + th + 66, 38)
    # ceramic cabbage bowl with a blue rim, leaves with veins
    bx, by = 830, 1500
    c.set_source_rgba(0, 0, 0, 0.24); c.arc(bx + 10, by + 34, 192, 0, 2 * math.pi); c.fill()
    g = cairo.RadialGradient(bx - 50, by - 60, 30, bx, by, 200); g.add_color_stop_rgb(0, 1, 1, 0.99); g.add_color_stop_rgb(1, 0.88, 0.87, 0.85); c.set_source(g); c.arc(bx, by, 190, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(0.16, 0.27, 0.48, 0.85); c.set_line_width(9); c.arc(bx, by, 176, 0, 2 * math.pi); c.stroke()
    for i, (dx, dy, r, gg) in enumerate([(-60, -30, 96, .62), (50, -50, 100, .70), (0, 40, 104, .66), (-80, 50, 74, .74), (84, 40, 78, .60)]):
        c.set_source_rgba(0, 0, 0, 0.10); c.arc(bx + dx + 5, by + dy + 8, r, 0, 2 * math.pi); c.fill()
        g = cairo.RadialGradient(bx + dx - r * .3, by + dy - r * .3, r * .1, bx + dx, by + dy, r); g.add_color_stop_rgb(0, 0.70, gg + 0.16, 0.48); g.add_color_stop_rgb(1, 0.50, gg - 0.04, 0.32); c.set_source(g); c.arc(bx + dx, by + dy, r, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(0.93, 0.97, 0.85, 0.5); c.set_line_width(4)
        for k in (-0.5, 0, 0.5):
            c.move_to(bx + dx, by + dy + r * .7); c.curve_to(bx + dx + k * r * .5, by + dy + r * .2, bx + dx + k * r, by + dy - r * .2, bx + dx + k * r * 1.2, by + dy - r * .62); c.stroke()
    c.set_source_rgba(0, 0, 0, 0.18); rrect(c, bx - 116, by + 216, 240, 64, 14); c.fill()
    c.set_source_rgb(*CREAM); rrect(c, bx - 120, by + 210, 240, 64, 14); c.fill(); text(c, "CABBAGE", bx, by + 256, 36)
    # small props: cup of used sticks, folded towel
    c.set_source_rgba(0, 0, 0, 0.22); rrect(c, 648 + 8, 1290 + 14, 96, 130, 18); c.fill()
    for k, a in enumerate((-0.22, -0.05, 0.12, 0.26)):
        c.save(); c.translate(696, 1330); c.rotate(a); c.set_source_rgb(0.86, 0.76, 0.56); rrect(c, -6, -150, 12, 160, 5); c.fill(); c.restore()
    lin(c, 648, 0, 744, 0, [(0, (0.20, 0.22, 0.26)), (0.5, (0.36, 0.39, 0.44)), (1, (0.18, 0.20, 0.24))]); rrect(c, 648, 1290, 96, 130, 18); c.fill()
    # vignette
    g = cairo.RadialGradient(W / 2, H / 2, 600, W / 2, H / 2, 1250); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.15, 0.08, 0.02, 0.32); c.set_source(g); c.paint()

def grain():
    """Fine film grain, made once."""
    import numpy as np
    n = np.random.default_rng(3).integers(0, 256, (H // 2, W // 2), dtype=np.uint8)
    a = np.zeros((H // 2, W // 2, 4), dtype=np.uint8); v = (n.astype(np.uint16) * 22 // 255).astype(np.uint8)
    a[..., 0] = v; a[..., 1] = v; a[..., 2] = v; a[..., 3] = 22                                      # premultiplied grey at low alpha
    buf = bytearray(a.tobytes()); return cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, W // 2, H // 2, (W // 2) * 4), buf

def scene(c, t):
    global _BG, _GRAIN
    if _BG is None:
        _BG = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); draw_bg(cairo.Context(_BG)); _GRAIN = grain()
    c.set_source_surface(_BG, 0, 0); c.paint()
    tx, ty, tw, th = 90, 1330, 520, 330; bx, by = 830, 1500

    dip = (350, 1560)                      # where the tip meets the sauce
    a0 = math.radians(28)                  # skewer angle
    def at(tipx, tipy, sauce, bitten, ang=a0):
        skewer(c, tipx, tipy, ang, sauce, bitten)
        gx = tipx + math.sin(ang) * 560; gy = tipy - math.cos(ang) * -560
        hand(c, tipx - math.sin(-ang) * 0 + math.sin(ang) * 0 + 560 * math.sin(ang), tipy + 560 * math.cos(ang) * -1 * -1, ang) if False else None

    def rig(tipx, tipy, sauce, bitten, ang=a0):
        # stick runs from the tip back along -y in local space, i.e. up-right on screen after rotation
        skewer(c, tipx, tipy, ang, sauce, bitten)
        ex = tipx + 600 * math.sin(ang); ey = tipy - 600 * math.cos(ang)
        hand(c, ex, ey, ang + math.pi)

    # ---- timeline (Ling 23 Dec 17:25: teach it like to a 5-year-old, one small step at a time) ----
    hov = (620, 1010)
    if 2.5 <= t < 4.8:                                   # "the sauce is shared": pulse the tray
        for i in range(2):
            ph = ((t - 2.5) * 0.9 + i * 0.5) % 1
            c.set_source_rgba(*RED, 0.55 * (1 - ph)); c.set_line_width(12); rrect(c, tx - 30 * ph - 8, ty - 30 * ph - 8, tw + 60 * ph + 16, th + 60 * ph + 16, 44 + 20 * ph); c.stroke()
    if t < 12.6:
        s_, b_ = 0, False; ang = a0
        if t < 4.8:   k = back(seg(t, 0.3, 1.2)) if t < 1.2 else 1; x = lerp(900, hov[0], k); y = lerp(300, hov[1], k) + math.sin(t * 3) * 8
        elif t < 5.6: k = ease(seg(t, 4.8, 5.6)); x = lerp(hov[0], dip[0], k); y = lerp(hov[1], dip[1], k)
        elif t < 6.6: x, y = dip; s_ = ease(seg(t, 5.6, 6.0))
        elif t < 7.3: k = ease(seg(t, 6.6, 7.3)); x = lerp(dip[0], hov[0], k); y = lerp(dip[1], hov[1], k); s_ = 1
        elif t < 8.0: k = ease(seg(t, 7.3, 8.0)); x = lerp(hov[0], 900, k); y = lerp(hov[1], 330, k); s_ = 1
        elif t < 9.8: k = back(seg(t, 8.3, 9.0)) if t < 9.0 else 1; x = lerp(900, hov[0], k); y = lerp(330, hov[1], k) + math.sin(t * 3) * 8; s_ = 0.45; b_ = True
        elif t < 10.6: k = ease(seg(t, 9.8, 10.6)); x = lerp(hov[0], dip[0] + 30, k); y = lerp(hov[1], dip[1] - 150, k); s_ = 0.45; b_ = True
        else:
            sh = math.sin((t - 10.6) * 60) * 10 * (1 - seg(t, 10.6, 11.0)); x = dip[0] + 30 + sh; y = dip[1] - 150 - 90 * ease(seg(t, 10.7, 11.2)); s_ = 0.45; b_ = True
            ang = a0 + (math.sin((t - 11.0) * 9) * 0.06 if t > 11.0 else 0)
        rig(x, y, s_, b_, ang)
    else:
        u = t - 7.7                                      # right way, same moves as before, later
        k = ease(seg(u, 4.9, 5.4))
        c.set_source_rgba(0, 0, 0, 0.14 * k); c.arc(540 + 8, 1010 + 24, 250, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(0.97, 0.96, 0.94, k); c.arc(540, 1010, 250, 0, 2 * math.pi); c.fill()
        if k > 0.5: skewer(c, 440, 1120, math.radians(58), 0.45 + 0.5 * ease(seg(u, 7.4, 8.0)), True)
        if u < 6.6: q = ease(seg(u, 5.9, 6.6)); lx = lerp(830, 350, q); ly = lerp(1450, 1470, q) - math.sin(q * math.pi) * 160; full = 0
        elif u < 7.0: lx, ly = 350, 1470; full = ease(seg(u, 6.6, 7.0))
        else: q = ease(seg(u, 7.0, 7.6)); lx = lerp(350, 520, q); ly = lerp(1470, 960, q) - math.sin(q * math.pi) * 60; full = 1 - ease(seg(u, 7.5, 8.0))
        if u > 5.9:
            c.save(); c.translate(lx, ly); c.rotate(math.radians(-18 + 50 * ease(seg(u, 7.4, 7.8))))
            c.set_source_rgba(0, 0, 0, 0.14); c.arc(8, 16, 92, 0, 2 * math.pi); c.fill()
            c.set_source_rgb(0.55, 0.72, 0.36); c.scale(1.25, 0.9); c.arc(0, 0, 80, 0, 2 * math.pi); c.fill()
            c.set_source_rgb(0.66, 0.80, 0.46); c.arc(-10, -8, 52, 0, 2 * math.pi); c.fill()
            if full > 0.02: c.set_source_rgb(0.26, 0.13, 0.08); c.arc(0, 0, 46 * full, 0, 2 * math.pi); c.fill()
            c.restore()

    # ---- life ----
    for i in range(3):
        ph = (t * 0.45 + i / 3) % 1
        c.set_source_rgba(1, 1, 1, 0.20 * math.sin(ph * math.pi)); c.arc(200 + i * 150 + math.sin(t * 2 + i) * 14, 1320 - ph * 170, 22 + 16 * ph, 0, 2 * math.pi); c.fill()
    for i, (vx, vy) in enumerate([(-150, -330), (-60, -420), (70, -400), (160, -300), (10, -470)]):
        for t0 in (5.6, 14.3):
            p = seg(t, t0, t0 + 0.5)
            if 0 < p < 1:
                c.set_source_rgba(0.26, 0.13, 0.08, 1 - p); c.arc(350 + vx * p, 1470 + vy * p + 520 * p * p, 13 * (1 - 0.4 * p), 0, 2 * math.pi); c.fill()
    if 13.0 <= t < 13.8:
        p = seg(t, 13.0, 13.8); c.set_source_rgba(*GREEN, 0.5 * (1 - p)); c.set_line_width(18 * (1 - p) + 2); c.arc(W / 2, 660 if PLAIN else 520, 260 + 320 * ease(p), 0, 2 * math.pi); c.stroke()

    # ---- words ----
    def stamp(word, col, t0, y):
        if t < t0: return
        p = seg(t, t0, t0 + 0.22); s = lerp(2.6, 1.0, ease(p)); a = clamp(p * 2)
        c.save(); c.translate(W / 2, y); c.rotate(math.radians(-7)); c.scale(s, s)
        c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(150)
        w = c.text_extents(word)[2] + 120
        c.set_source_rgba(0, 0, 0, 0.22 * a); rrect(c, -w / 2 + 10, -120 + 18, w, 220, 34); c.fill()
        c.set_source_rgba(*CREAM, a); rrect(c, -w / 2, -120, w, 220, 34); c.fill()
        c.set_source_rgba(*col, a); c.set_line_width(14); rrect(c, -w / 2 + 16, -104, w - 32, 188, 24); c.stroke()
        text(c, word, 0, 44, 150, col, alpha=a); c.restore()

    def card(lines, t0, t1, y, tag=None, tagcol=INK):
        """Big 2-line teaching card: optional step tag, then one short sentence per line."""
        if PLAIN or t < t0 or t > t1: return
        p = back(seg(t, t0, t0 + 0.3)) if t < t0 + 0.3 else 1
        c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(66)
        w = max(c.text_extents(l)[2] for l in lines) + 110; h = 86 * len(lines) + 70
        c.save(); c.translate(W / 2, y); c.scale(p, p)
        shadow(c, -w / 2, -h / 2, w, h, 36, 0.18); c.set_source_rgb(*CREAM); rrect(c, -w / 2, -h / 2, w, h, 36); c.fill()
        for i, l in enumerate(lines): text(c, l, 0, -h / 2 + 100 + i * 86, 66, INK)
        if tag:
            c.set_font_size(40); tw_ = c.text_extents(tag)[2] + 56
            c.set_source_rgb(*tagcol); rrect(c, -tw_ / 2, -h / 2 - 40, tw_, 66, 33); c.fill(); text(c, tag, 0, -h / 2 + 6, 40, CREAM)
        c.restore()

    card(["This is kushikatsu.", "Fried food on a stick."], 0.5, 2.4, 560)
    card(["The sauce is shared.", "Everyone uses this box."], 2.6, 4.7, 560)
    card(["Dip it once,", "before your first bite."], 4.9, 7.2, 560, "STEP 1", GREEN)
    card(["Now take a bite."], 7.4, 9.7, 560, "STEP 2", GREEN)
    if 10.6 <= t < 12.6:
        stamp("DON'T", RED, 10.6, 660 if PLAIN else 520); card(["Never dip again.", "Your mouth touched it."], 11.0, 12.6, 830)
    if t >= 13.0:
        stamp("DO THIS", GREEN, 13.0, 660 if PLAIN else 520)
        card(["Need more sauce?"], 13.4, 14.9, 1790); card(["Scoop it with cabbage.", "Pour it on."], 15.0, 99, 1800)

def finish(c):
    c.save(); c.scale(2, 2); c.set_source_surface(_GRAIN[0], 0, 0); c.get_source().set_filter(cairo.FILTER_NEAREST); c.paint(); c.restore()

def render(out, tmap, dur):
    """Encode `dur` seconds; tmap(local_t) gives the scene time."""
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + ".tmp.mp4"], stdin=subprocess.PIPE)
    for f in range(int(round(dur * FPS))):
        t = tmap(f / FPS); k = max((1 - (t - s0) / 0.45) if s0 <= t < s0 + 0.45 else 0 for s0 in STAMPS)   # camera shake + punch-in when a stamp lands
        c.save()
        if k > 0:
            z = 1 + 0.035 * k; c.translate(W / 2 + math.sin(t * 95) * 16 * k, H / 2 + math.cos(t * 83) * 12 * k); c.scale(z, z); c.translate(-W / 2, -H / 2)
        scene(c, t); c.restore()
        if k > 0.55: c.set_source_rgba(1, 1, 1, 0.55 * (k - 0.55) / 0.45); c.paint()                    # one-frame white flash
        finish(c); surf.flush(); ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close()
    if ff.wait() == 0:
        import os; os.replace(out + ".tmp.mp4", out)

def main():
    if "--seg" in sys.argv:   # --seg t0 t1 dur out.mp4 : one beat of the scene, stretched to a Reel slot (use with --plain)
        i = sys.argv.index("--seg"); t0, t1, dur = map(float, sys.argv[i + 1:i + 4]); out = sys.argv[i + 4]
        return render(out, lambda x: t0 + (t1 - t0) * min(1.0, x / dur), dur + 0.25)
    if "--pw" in sys.argv:    # --pw "0:8.3,0.4:9.0,0.4:9.8,0.75:10.6,2.37:12.4" out.mp4 : piecewise local->scene time (jump = repeated local time)
        i = sys.argv.index("--pw"); pts = [tuple(map(float, x.split(":"))) for x in sys.argv[i + 1].split(",")]; out = sys.argv[i + 2]
        def tm(x):
            for (l0, t0), (l1, t1) in zip(pts, pts[1:]):
                if l1 > l0 and l0 <= x <= l1: return t0 + (t1 - t0) * (x - l0) / (l1 - l0)
            return pts[-1][1]
        return render(out, tm, pts[-1][0] + 0.25)
    out = sys.argv[1] if len(sys.argv) > 1 else "cutaway.mp4"
    if "--stills" in sys.argv:
        surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
        for i, t in enumerate([1.5, 3.6, 6.2, 9.2, 11.6, 14.2, 15.2, 17.0]):
            scene(c, t); finish(c); surf.write_to_png(f"/tmp/cut_{i}.png")
        return
    render(out, lambda x: x, DUR)

main()
