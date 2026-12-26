# Cutaway for tokyo-hotel-8-minutes-with-suitcases (three-hotels.md Reel 2, Ling 26 Dec 23:34: "someone pulling two
# suitcases, the walking minutes count up, stairs appear; then the bus stops at the door").
# Side view, our flat paper-cut look, no logos, no hotel photos.
# Facts: Hilton Tokyo — airport bus stops at the hotel (hilton.com, read 25 Dec; brain/hotels/hilton-tokyo.md).
# "Not every exit has a lift" = general; no numbers invented (the chip only counts the 8 walking minutes of the hook).
# Beats (scene time): 0-0.5 set pops in · 0.5-4.5 walks with 2 suitcases, street pans, chip 1 -> 8 min
# · 4.5-5.6 stairs slide in, walker stops · 6.0 NO LIFT stamp (red) · 6.2-8.6 lifts the bag a step, sweat drops
# · 9.0 new set: hotel at right · 9.0-10.6 airport bus drives in and stops at the canopy · 10.8 door opens
# · 11.0-12.4 walker + bags step off to the hotel door · 12.0 AT THE DOOR stamp (green), chip "0 stairs" · to 14.5
import math, random
import cutkit as K
from cutkit import W, H, seg, ease, back, lerp, rrect, text, disc, TWO_PI

GY = 1110                       # ground line (feet); pop captions sit at ~1200-1330, chip below them
COAT = (0.86, 0.45, 0.30); HAIR = (0.22, 0.15, 0.11)
SA, SB = (0.20, 0.52, 0.62), (0.93, 0.74, 0.30)

def draw_bg(c):
    K.lin(c, 0, 0, 0, H, [(0, (0.62, 0.80, 0.93)), (0.55, (0.93, 0.92, 0.88)), (1, (0.20, 0.22, 0.26))]); c.paint()
    K.glow(c, 820, 420, 520, (1, 0.95, 0.8), 0.25)
    c.set_source_rgb(0.20, 0.22, 0.26); c.rectangle(0, GY + 120, W, H - GY - 120); c.fill()

def town(c, off, seed=5, a=1.0):
    """Row of low buildings, scrolled by off (px)."""
    rnd = random.Random(seed); x = -400
    cols = [(0.86, 0.80, 0.72), (0.76, 0.78, 0.80), (0.90, 0.86, 0.78), (0.70, 0.66, 0.62), (0.82, 0.74, 0.66)]
    while x < W + 2400:
        bw = rnd.randint(170, 260); bh = rnd.randint(260, 470); col = rnd.choice(cols); xx = x - off
        if -300 < xx < W + 50:
            c.set_source_rgba(*col, a); c.rectangle(xx, GY - bh, bw, bh); c.fill()
            for wy in range(GY - bh + 30, GY - 90, 70):
                for wx in range(int(xx) + 22, int(xx) + bw - 40, 56):
                    c.set_source_rgba(0.40, 0.52, 0.62, 0.55 * a); rrect(c, wx, wy, 30, 40, 4); c.fill()
            c.set_source_rgba(0.35, 0.30, 0.28, a); c.rectangle(xx - 6, GY - bh - 10, bw + 12, 14); c.fill()
        x += bw + 14
    # utility poles + wires (Tokyo side street)
    for px in range(-300, W + 2400, 520):
        xx = px - off
        if -50 < xx < W + 50:
            c.set_source_rgba(0.45, 0.45, 0.47, a); c.rectangle(xx, GY - 560, 16, 560); c.fill()
            c.set_source_rgba(0.45, 0.45, 0.47, a); c.rectangle(xx - 40, GY - 530, 96, 10); c.fill()
    c.set_source_rgba(0.30, 0.30, 0.32, 0.6 * a); c.set_line_width(3)
    for k in (0, 1):
        c.move_to(-50, GY - 520 + k * 22); c.curve_to(W / 3, GY - 470 + k * 22, 2 * W / 3, GY - 470 + k * 22, W + 50, GY - 520 + k * 22); c.stroke()
    # pavement + kerb
    c.set_source_rgba(0.72, 0.71, 0.68, a); c.rectangle(0, GY, W, 60); c.fill()
    for i in range(-1, 12):
        xx = i * 110 - (off % 110); c.set_source_rgba(0.62, 0.61, 0.58, a); c.rectangle(xx, GY, 4, 60); c.fill()
    c.set_source_rgba(0.50, 0.50, 0.50, a); c.rectangle(0, GY + 60, W, 14); c.fill()
    c.set_source_rgba(0.32, 0.33, 0.36, a); c.rectangle(0, GY + 74, W, 46); c.fill()

def suitcase(c, x, y, col, tilt=0.0, s=1.0):
    """Side view, wheels at (x, y); handle top returned."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.2); c.save(); c.scale(1, 0.18); c.arc(0, 0, 70, 0, TWO_PI); c.restore(); c.fill()
    c.set_source_rgb(*col); rrect(c, -55, -190, 110, 180, 18); c.fill()
    for k in (-25, 0, 25): c.set_source_rgba(0, 0, 0, 0.14); c.rectangle(k - 3, -186, 6, 172); c.fill()
    c.set_source_rgba(1, 1, 1, 0.25); rrect(c, -46, -182, 92, 14, 6); c.fill()
    disc(c, -34, -6, 12, (0.15, 0.15, 0.17)); disc(c, 34, -6, 12, (0.15, 0.15, 0.17))
    c.set_source_rgb(0.25, 0.25, 0.28); c.rectangle(-4, -290, 8, 100); c.fill(); rrect(c, -22, -300, 44, 14, 6); c.fill()
    c.restore()
    hx = x + math.sin(tilt) * 295 * s; hy = y - math.cos(tilt) * 295 * s
    return hx, hy

def walker(c, x, t, walking, lift=0.0):
    bob = -abs(math.sin(t * 9)) * 10 if walking else 0
    K.person(c, x, GY, s=0.52, coat=COAT, hair=HAIR, bob=bob)
    # two suitcases trailing behind (left), tilted while rolling
    tl = 0.32 if walking else 0.08
    h1 = suitcase(c, x - 120, GY - lift, SA, tl, 0.9)
    h2 = suitcase(c, x - 245, GY, SB, tl, 0.9)
    c.set_source_rgb(*K.SKIN); c.set_line_width(14); c.set_line_cap(1)
    c.move_to(x - 30, GY - 230 + bob); c.line_to(*h1); c.stroke()           # arm to bag 1
    c.set_source_rgb(0.25, 0.25, 0.28); c.set_line_width(6)
    c.move_to(*h1); c.line_to(h2[0] + 10, h2[1] + 10); c.stroke()            # strap bag 2 -> bag 1
    disc(c, h1[0], h1[1], 13, K.SKIN)

def stairs(c, x0, a):
    """Flight of steps going up from x0 (station exit, no lift)."""
    if a <= 0: return
    c.save(); c.translate((1 - a) * 500, 0)
    n, sw, sh = 8, 58, 44
    c.set_source_rgb(0.58, 0.58, 0.60)
    c.move_to(x0, GY)
    for i in range(n): c.line_to(x0 + i * sw, GY - (i + 1) * sh); c.line_to(x0 + (i + 1) * sw, GY - (i + 1) * sh)
    c.line_to(W + 60, GY - n * sh); c.line_to(W + 60, GY); c.close_path(); c.fill()
    for i in range(n):
        c.set_source_rgba(1, 1, 1, 0.25); c.rectangle(x0 + i * sw, GY - (i + 1) * sh, sw, 6); c.fill()
    c.set_source_rgb(0.30, 0.30, 0.33); c.set_line_width(8)
    c.move_to(x0 + 10, GY - 120); c.line_to(x0 + n * sw, GY - n * sh - 110); c.line_to(W + 60, GY - n * sh - 110); c.stroke()
    # exit sign
    c.set_source_rgb(0.95, 0.80, 0.18); rrect(c, x0 + 250, GY - n * sh - 330, 210, 90, 14); c.fill()
    text(c, "EXIT", x0 + 355, GY - n * sh - 268, 52, K.INK)
    c.restore()

def bus(c, x, door):
    """Airport bus (plain white + blue band, no logo), front at x (facing right)."""
    y0, L, Hh = GY + 40, 820, 430
    c.save(); c.translate(x - L, 0)
    c.set_source_rgba(0, 0, 0, 0.22); c.save(); c.translate(L / 2, y0); c.scale(1, 0.08); c.arc(0, 0, L / 2, 0, TWO_PI); c.restore(); c.fill()
    c.set_source_rgb(0.96, 0.96, 0.97); rrect(c, 0, y0 - Hh, L, Hh - 30, 40); c.fill()
    c.set_source_rgb(0.18, 0.36, 0.66); c.rectangle(0, y0 - 150, L, 50); c.fill()
    c.set_source_rgb(0.30, 0.40, 0.50)
    for wx in range(40, L - 220, 120): rrect(c, wx, y0 - Hh + 40, 100, 130, 12); c.fill()
    rrect(c, L - 110, y0 - Hh + 30, 90, 190, 20); c.fill()                   # windscreen
    # door (front right side), slides open
    dx = L - 230
    c.set_source_rgb(0.30, 0.40, 0.50); rrect(c, dx, y0 - Hh + 40, 100, Hh - 80, 10); c.fill()
    if door > 0:
        c.set_source_rgb(0.12, 0.14, 0.18); rrect(c, dx + 6, y0 - Hh + 46, 88 * door, Hh - 92, 8); c.fill()
    # luggage bay hatch
    c.set_source_rgba(0, 0, 0, 0.15); rrect(c, 120, y0 - 95, 300, 50, 8); c.fill()
    for wx in (150, L - 170): disc(c, wx, y0 - 20, 52, (0.14, 0.14, 0.16)); disc(c, wx, y0 - 20, 22, (0.6, 0.6, 0.62))
    c.restore()

def hotel(c, a):
    if a <= 0: return
    x0 = 700
    c.set_source_rgba(0.88, 0.84, 0.78, a); c.rectangle(x0, GY - 900, 420, 900); c.fill()
    for wy in range(int(GY - 860), int(GY - 260), 90):
        for wx in range(x0 + 40, x0 + 400, 90): c.set_source_rgba(0.42, 0.55, 0.66, 0.6 * a); rrect(c, wx, wy, 52, 60, 5); c.fill()
    c.set_source_rgba(0.24, 0.20, 0.18, a); c.rectangle(x0 - 70, GY - 250, 360, 26); c.fill()      # canopy
    c.set_source_rgba(0.62, 0.78, 0.86, a); rrect(c, x0 + 40, GY - 220, 170, 220, 8); c.fill()    # glass door
    c.set_source_rgba(1, 1, 1, 0.35 * a); c.rectangle(x0 + 122, GY - 220, 6, 220); c.fill()
    text(c, "HOTEL", x0 + 125, GY - 268, 44, K.CREAM, alpha=a)

def chip(c, t, label, col, t0, y=1470):
    if t < t0: return
    p = back(seg(t, t0, t0 + 0.35)) if t < t0 + 0.35 else 1
    c.save(); c.translate(W / 2, y); c.scale(p, p)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(100); w = c.text_extents(label)[2] + 110
    c.set_source_rgba(0, 0, 0, 0.3); rrect(c, -w / 2 + 8, -82 + 12, w, 150, 40); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -82, w, 150, 40); c.fill()
    text(c, label, 0, 34, 100, K.CREAM); c.restore()

def scene(c, t):
    pop = back(seg(t, 0, 0.5)) if t < 0.5 else 1
    if t < 9.0:
        walk = 0.5 <= t < 4.9
        off = 900 * seg(t, 0.5, 5.0)
        c.save(); c.translate(W / 2, GY); c.scale(pop, pop); c.translate(-W / 2, -GY)
        town(c, off)
        stairs(c, 560, ease(seg(t, 4.5, 5.6)))
        lift = 0.0
        if t > 6.2: lift = 44 * abs(math.sin((t - 6.2) * 2.2))       # tries the first step, again and again
        wx = lerp(380, 470, ease(seg(t, 4.4, 5.6)))
        walker(c, wx, t, walk, lift)
        if t > 6.2:
            for i in range(2):
                ph = ((t - 6.2) * 1.3 + i * 0.5) % 1
                disc(c, wx + 40 + 30 * i, GY - 400 - 40 * ph, 10, (0.55, 0.78, 0.95), 1 - ph)
        c.restore()
        if t < 5.0: chip(c, t, f"{max(1, int(1 + 7 * seg(t, 0.6, 4.4)))} min walk", K.INK, 0.4)
        else: chip(c, t, "8 min + stairs", K.RED, 5.0)
        if t >= 5.6: K.pulse(c, t, 5.6, 9.0, 540, GY - 560, 520, 560)
        K.stamp(c, t, "NO LIFT", K.RED, 6.0)
    else:
        town(c, 1400, seed=9)
        hotel(c, 1)
        bx = lerp(-60, 640, ease(seg(t, 9.0, 10.6)))
        door = ease(seg(t, 10.7, 11.0))
        bus(c, bx, door)
        if t >= 11.0:
            u = ease(seg(t, 11.0, 12.4)); x = lerp(470, 835, u)
            c.save(); c.translate(x, GY); c.translate(-x, -GY)
            K.person(c, x, GY, s=0.52, coat=COAT, hair=HAIR, bob=-abs(math.sin(t * 9)) * 10 * (u < 1))
            suitcase(c, x + 95, GY, SA, -0.25 * (u < 1), 0.9); suitcase(c, x - 105, GY, SB, 0.25 * (u < 1), 0.9)
            c.restore()
        if t >= 12.0: K.ring(c, t, 12.0, 830, GY - 200, K.GREEN, 0.9)
        chip(c, t, "0 stairs", K.GREEN, 11.6)
        K.stamp(c, t, "AT THE DOOR", K.GREEN, 12.0)

K.run(scene, draw_bg, stamps=(6.0, 12.0), dur=14.5, stills=[0.3, 1.5, 3.5, 5.2, 6.3, 7.8, 9.8, 11.2, 12.3, 14.0])
