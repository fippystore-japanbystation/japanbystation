# DO / DON'T cutaway: the shrine water basin (temizuya). Don't drink from the ladle. Do this: right hand pours on the
# left hand, switch and pour on the right, pour a little into the left hand, rinse your mouth from the HAND, spit
# beside the basin (the ladle never touches your mouth).
# New set drawn for this Reel (POV, the viewer's own hands): a winter temizuya pavilion — dark wooden roof beam with
# snow, straw shimenawa rope with swaying paper shide, granite basin with a bamboo spout and dripping water, bamboo
# rails with wooden ladles, a stone gutter with gravel in front; behind: snowy courtyard, cedars, a stone lantern and
# a small vermilion torii far away. Snow falls slowly.
# Facts: JNTO japan.travel/en/guide/shrine-and-temple-traditions (read 24 Dec 2026): right hand pours on left, left
# hand pours on right, pour water into your left hand, rinse your mouth and spit beside the fountain; never touch the
# ladle directly to your mouth.
import math, random
import cutkit as K
from cutkit import W, H, seg, ease, back, lerp, rrect, text, lin, disc, TWO_PI

SLEEVE = (0.14, 0.20, 0.32); SKIN = (0.95, 0.79, 0.65)
BASIN_Y = 1300                    # top of the granite basin
WATER_Y0, WATER_Y1 = 1335, 1450   # water ellipse band seen from above
HINOKI = (0.86, 0.70, 0.47)

def draw_bg(c):
    rnd = random.Random(5)
    # winter sky + courtyard behind the pavilion
    lin(c, 0, 0, 0, 900, [(0, (0.74, 0.80, 0.86)), (1, (0.90, 0.92, 0.94))]); c.rectangle(0, 0, W, 900); c.fill()
    for i, x in enumerate(range(-60, W + 120, 120)):                                   # cedars, two rows
        for row, (base, col) in enumerate([(760, (0.20, 0.30, 0.26)), (840, (0.15, 0.24, 0.20))]):
            hh = rnd.uniform(380, 560) - row * 60; xx = x + row * 60
            c.set_source_rgb(*col); c.move_to(xx, base - hh); c.line_to(xx - 90, base); c.line_to(xx + 90, base); c.close_path(); c.fill()
            c.set_source_rgba(1, 1, 1, 0.55)
            for k in range(3):
                yy = base - hh + hh * (0.3 + 0.22 * k); ww_ = 90 * (0.3 + 0.22 * k)
                c.move_to(xx - ww_, yy); c.line_to(xx, yy - 30); c.line_to(xx + ww_, yy); c.line_to(xx, yy - 12); c.close_path(); c.fill()
    lin(c, 0, 820, 0, 1300, [(0, (0.92, 0.93, 0.95)), (1, (0.84, 0.85, 0.87))]); c.rectangle(0, 820, W, 480); c.fill()   # snowy ground
    for _ in range(500):
        c.set_source_rgba(0.55, 0.55, 0.58, rnd.uniform(0.05, 0.15)); c.arc(rnd.uniform(0, W), rnd.uniform(840, 1300), rnd.uniform(2, 6), 0, TWO_PI); c.fill()
    # small vermilion torii far away
    tx, ty = 560, 830
    c.set_source_rgb(0.80, 0.25, 0.15); c.rectangle(tx - 85, ty - 210, 16, 210); c.fill(); c.rectangle(tx + 69, ty - 210, 16, 210); c.fill()
    c.rectangle(tx - 110, ty - 180, 220, 14); c.fill()
    c.set_source_rgb(0.15, 0.12, 0.12); c.move_to(tx - 135, ty - 222); c.curve_to(tx - 60, ty - 212, tx + 60, ty - 212, tx + 135, ty - 222); c.line_to(tx + 128, ty - 200); c.line_to(tx - 128, ty - 200); c.close_path(); c.fill()
    c.set_source_rgba(1, 1, 1, 0.8); c.rectangle(tx - 130, ty - 226, 260, 6); c.fill()
    # stone lantern on the left
    lx = 180
    c.set_source_rgba(0, 0, 0, 0.12); c.save(); c.translate(lx, 1180); c.scale(1, 0.2); c.arc(0, 0, 110, 0, TWO_PI); c.restore(); c.fill()
    for (y, w_, h_) in [(1120, 160, 60), (900, 46, 220), (850, 150, 50), (760, 110, 90), (700, 190, 60), (660, 40, 40)]:
        lin(c, lx - w_ / 2, 0, lx + w_ / 2, 0, [(0, (0.52, 0.52, 0.50)), (0.5, (0.70, 0.70, 0.68)), (1, (0.46, 0.46, 0.44))]); rrect(c, lx - w_ / 2, y, w_, h_, 10); c.fill()
    c.set_source_rgba(1, 0.85, 0.5, 0.9); rrect(c, lx - 26, 780, 52, 50, 6); c.fill()
    c.set_source_rgba(1, 1, 1, 0.85); rrect(c, lx - 98, 694, 196, 14, 7); c.fill()                       # snow on the cap
    K.glow(c, lx, 805, 160, (1, 0.8, 0.45), 0.35)
    # soft depth: haze over the background
    c.set_source_rgba(0.93, 0.94, 0.96, 0.22); c.rectangle(0, 0, W, 1300); c.fill()
    # pavilion pillars
    for px in (0, W - 78):
        lin(c, px, 0, px + 78, 0, [(0, (0.30, 0.20, 0.13)), (0.5, (0.50, 0.35, 0.22)), (1, (0.28, 0.18, 0.11))]); c.rectangle(px, 0, 78, 1400); c.fill()
        for y in range(80, 1400, 140): c.set_source_rgba(0, 0, 0, 0.10); c.rectangle(px, y, 78, 4); c.fill()
    # roof beam with snow on top
    lin(c, 0, 60, 0, 230, [(0, (0.24, 0.15, 0.09)), (1, (0.40, 0.27, 0.16))]); c.rectangle(0, 60, W, 170); c.fill()
    for x in range(0, W, 90): c.set_source_rgba(0, 0, 0, 0.18); c.rectangle(x, 60, 8, 170); c.fill()
    c.set_source_rgba(1, 1, 1, 0.12); c.rectangle(0, 222, W, 6); c.fill()
    c.set_source_rgb(0.97, 0.98, 1.0); c.move_to(0, 70)
    for x in range(0, W + 60, 60): c.line_to(x, 52 + 10 * math.sin(x * 0.05))
    c.line_to(W, 0); c.line_to(0, 0); c.close_path(); c.fill()
    lin(c, 0, 0, 0, 60, [(0, (0.86, 0.88, 0.92)), (1, (0.97, 0.98, 1.0))]); c.rectangle(0, 0, W, 40); c.fill()
    # shimenawa (twisted straw rope) along the beam
    for x in range(-20, W + 40, 34):
        y = 268 + 22 * math.sin(math.pi * x / W)
        lin(c, x, y - 34, x, y + 34, [(0, (0.92, 0.84, 0.60)), (0.5, (0.80, 0.68, 0.40)), (1, (0.62, 0.50, 0.28))])
        c.save(); c.translate(x, y); c.rotate(0.6); rrect(c, -24, -30, 48, 60, 22); c.fill(); c.restore()
    # granite basin
    c.set_source_rgba(0, 0, 0, 0.28); rrect(c, 110, BASIN_Y + 30, 880, 520, 40); c.fill()
    lin(c, 0, BASIN_Y, 0, 1780, [(0, (0.62, 0.62, 0.60)), (0.15, (0.55, 0.55, 0.53)), (1, (0.36, 0.36, 0.35))]); rrect(c, 100, BASIN_Y, 880, 480, 34); c.fill()
    for _ in range(1600):
        x = rnd.uniform(110, 970); y = rnd.uniform(BASIN_Y + 6, 1770)
        c.set_source_rgba(*((0.15, 0.15, 0.15) if rnd.random() < 0.6 else (1, 1, 1)), rnd.uniform(0.05, 0.18)); c.arc(x, y, rnd.uniform(1, 3.5), 0, TWO_PI); c.fill()
    c.set_source_rgba(1, 1, 1, 0.30); rrect(c, 104, BASIN_Y + 2, 872, 8, 4); c.fill()
    # water inset (seen from above)
    lin(c, 0, WATER_Y0, 0, WATER_Y1, [(0, (0.10, 0.26, 0.28)), (1, (0.20, 0.42, 0.44))]); rrect(c, 150, WATER_Y0, 780, WATER_Y1 - WATER_Y0, 26); c.fill()
    c.set_source_rgba(0.85, 0.92, 0.95, 0.35); c.move_to(220, WATER_Y0 + 20); c.curve_to(400, WATER_Y0 + 12, 600, WATER_Y0 + 30, 860, WATER_Y0 + 16); c.set_line_width(5); c.stroke()
    c.set_source_rgba(0, 0, 0, 0.25); rrect(c, 150, WATER_Y0, 780, 10, 5); c.fill()
    # bamboo spout from the right pillar
    c.save(); c.translate(1010, 1190); c.rotate(0.38)
    lin(c, 0, -22, 0, 22, [(0, (0.55, 0.65, 0.30)), (0.5, (0.72, 0.80, 0.42)), (1, (0.45, 0.55, 0.24))]); rrect(c, -250, -22, 260, 44, 18); c.fill()
    c.set_source_rgba(0, 0, 0, 0.18); c.rectangle(-140, -22, 6, 44); c.fill()
    c.set_source_rgb(0.30, 0.38, 0.16); c.save(); c.translate(-250, 0); c.scale(0.35, 1); c.arc(0, 0, 22, 0, TWO_PI); c.restore(); c.fill()
    c.restore()
    # two bamboo rails across the basin
    for y in (1468, 1500):
        lin(c, 0, y - 10, 0, y + 10, [(0, (0.78, 0.82, 0.50)), (1, (0.52, 0.58, 0.28))]); rrect(c, 120, y - 9, 840, 18, 9); c.fill()
    # resting ladles (upside down) on the rails
    for cx in (230, 500):
        ladle(c, cx, 1470, 0.0, 1.0, math.pi, 0.0, rest=True)
    # stone gutter + gravel in front
    lin(c, 0, 1780, 0, 1860, [(0, (0.30, 0.30, 0.30)), (1, (0.42, 0.42, 0.41))]); c.rectangle(0, 1780, W, 80); c.fill()
    c.set_source_rgba(0.55, 0.70, 0.75, 0.35); c.rectangle(40, 1800, W - 80, 24); c.fill()
    lin(c, 0, 1860, 0, H, [(0, (0.70, 0.68, 0.64)), (1, (0.56, 0.54, 0.50))]); c.rectangle(0, 1860, W, 60); c.fill()
    for _ in range(420):
        x = rnd.uniform(0, W); y = rnd.uniform(1862, H)
        c.set_source_rgba(*rnd.choice([(0.85, 0.83, 0.80), (0.45, 0.44, 0.42), (0.65, 0.63, 0.60)]), 0.9); c.save(); c.translate(x, y); c.scale(1, 0.6); c.arc(0, 0, rnd.uniform(4, 9), 0, TWO_PI); c.restore(); c.fill()
    K.glow(c, 140, 120, 900, (1, 0.93, 0.78), 0.18)
    K.vignette(c, 0.42)

def ladle(c, cx, cy, phi, s=1.0, tilt=0.0, fill=0.0, rest=False):
    """Wooden hishaku: cup centre cx,cy; the handle runs from the cup in direction phi (length 380*s). tilt rotates the
    cup (pouring). fill 0..1 shows water in the cup. rest = lying upside down on the rails."""
    L = 380 * s
    gx, gy = cx + L * math.cos(phi), cy + L * math.sin(phi)
    c.save(); c.set_source_rgba(0, 0, 0, 0.18); c.set_line_width(16 * s); c.move_to(cx + 8, cy + 14); c.line_to(gx + 8, gy + 14); c.stroke(); c.restore()
    c.set_line_cap(1)
    lin(c, cx, cy - 8 * s, cx, cy + 8 * s, [(0, (0.95, 0.83, 0.62)), (1, (0.72, 0.56, 0.36))]); c.set_line_width(16 * s); c.move_to(cx, cy); c.line_to(gx, gy); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(4 * s); c.move_to(cx + 4 * s * math.sin(phi), cy - 5 * s); c.line_to(gx, gy - 5 * s); c.stroke()
    c.set_line_cap(0)
    c.save(); c.translate(cx, cy); c.rotate(tilt); c.scale(s, s)
    r, h = 62, 74
    c.set_source_rgba(0, 0, 0, 0.20); rrect(c, -r + 8, -h / 2 + 12, 2 * r, h, 14); c.fill()
    lin(c, -r, 0, r, 0, [(0, (0.66, 0.50, 0.30)), (0.4, HINOKI), (1, (0.60, 0.44, 0.26))]); rrect(c, -r, -h / 2, 2 * r, h, 12); c.fill()
    c.set_source_rgb(0.42, 0.44, 0.46); c.rectangle(-r, -h / 2 + 8, 2 * r, 7); c.fill(); c.rectangle(-r, h / 2 - 15, 2 * r, 7); c.fill()
    if not rest:
        c.set_source_rgb(0.55, 0.40, 0.24); c.save(); c.translate(0, -h / 2); c.scale(1, 0.28); c.arc(0, 0, r, 0, TWO_PI); c.restore(); c.fill()
        if fill > 0:
            c.set_source_rgba(0.55, 0.80, 0.88, 0.9 * fill); c.save(); c.translate(0, -h / 2 + 4); c.scale(1, 0.24); c.arc(0, 0, r - 10, 0, TWO_PI); c.restore(); c.fill()
            c.set_source_rgba(1, 1, 1, 0.6 * fill); c.save(); c.translate(-16, -h / 2 + 2); c.scale(1, 0.2); c.arc(0, 0, 16, 0, TWO_PI); c.restore(); c.fill()
    else:
        c.set_source_rgb(0.50, 0.36, 0.22); c.save(); c.translate(0, h / 2); c.scale(1, 0.28); c.arc(0, 0, r, 0, TWO_PI); c.restore(); c.fill()
    c.restore()
    return gx, gy

def lip(cx, cy, s, tilt, side):
    """Pouring lip position of a tilted cup (side -1 = left rim, +1 = right rim)."""
    x, y = side * 62 * s, -37 * s
    return cx + x * math.cos(tilt) - y * math.sin(tilt), cy + x * math.sin(tilt) + y * math.cos(tilt)

def hand(c, x, y, ang, s=1.0, cup=False):
    c.save(); c.translate(x, y); c.scale(s, s); K.hand(c, 0, 0, ang, SLEEVE, SKIN)
    if cup:                                                   # cupped palm: a shaded hollow + rim light
        c.save(); c.rotate(ang); c.set_source_rgba(0.75, 0.55, 0.42, 0.8); c.save(); c.translate(0, -10); c.scale(1, 0.45); c.arc(0, 0, 58, 0, TWO_PI); c.restore(); c.fill(); c.restore()
    c.restore()

def stream(c, t, x0, y0, x1, y1, n=18, w=9):
    for i in range(n):
        ph = (t * 3.2 + i / n) % 1
        disc(c, lerp(x0, x1, ph) + math.sin(i * 1.7 + t * 9) * 5, lerp(y0, y1, ph * ph), w * (1 - 0.35 * ph), (0.72, 0.88, 0.96), 0.9 * (1 - 0.3 * ph))
    c.set_source_rgba(0.75, 0.90, 0.97, 0.45); c.set_line_width(w * 0.9); c.move_to(x0, y0); c.curve_to(x0, y0 + 30, x1, y1 - 40, x1, y1); c.stroke()

def splash(c, t, t0, x, y):
    for k, (vx, vy) in enumerate([(-120, -200), (-50, -260), (40, -250), (110, -190), (0, -300), (-160, -120), (150, -130)]):
        ph = ((t - t0) * 2.2 + k * 0.13) % 1
        disc(c, x + vx * ph, y + vy * ph + 380 * ph * ph, 8 * (1 - 0.5 * ph), (0.80, 0.92, 0.98), 0.8 * (1 - ph))

def ripples(c, t, x, y, k=0.0):
    for i in range(3):
        ph = (t * 0.7 + i / 3) % 1
        c.set_source_rgba(0.85, 0.95, 1.0, (0.35 + 0.3 * k) * (1 - ph)); c.set_line_width(3); c.save(); c.translate(x, y); c.scale(1, 0.25); c.arc(0, 0, 20 + 120 * ph, 0, TWO_PI); c.restore(); c.stroke()

def snow(c, t):
    rnd = random.Random(21)
    for i in range(46):
        x0 = rnd.uniform(0, W); sp = rnd.uniform(60, 130); r = rnd.uniform(3, 8); off = rnd.uniform(0, 2000)
        y = (off + t * sp) % 2000 - 60; x = x0 + math.sin(t * 0.8 + i) * 22
        disc(c, x, y, r, (1, 1, 1), 0.75 if y < 1300 else 0.0)

def shide(c, t):
    for i, x in enumerate((210, 430, 650, 870)):
        y0 = 268 + 22 * math.sin(math.pi * x / W) + 26
        sw = math.sin(t * 1.6 + i * 1.3) * 0.10
        c.save(); c.translate(x, y0); c.rotate(sw)
        c.set_source_rgba(0, 0, 0, 0.12); c.save(); c.translate(6, 8)
        c.move_to(-18, 0); c.line_to(18, 0); c.line_to(18, 50); c.line_to(-18, 70); c.line_to(-18, 120); c.line_to(18, 140); c.line_to(18, 190); c.line_to(-18, 200); c.close_path(); c.fill(); c.restore()
        lin(c, -18, 0, 18, 0, [(0, (0.90, 0.90, 0.88)), (0.5, (1, 1, 1)), (1, (0.86, 0.86, 0.84))])
        c.move_to(-18, 0); c.line_to(18, 0); c.line_to(18, 50); c.line_to(-18, 70); c.line_to(-18, 120); c.line_to(18, 140); c.line_to(18, 190); c.line_to(-18, 200); c.close_path(); c.fill()
        c.restore()

# poses for the DO part: cup centre, handle angle, which hand holds
PA = (410, 1230, -0.25)        # right hand holds, cup over the left hand
PB = (670, 1230, math.pi + 0.25)   # left hand holds, cup over the right hand

def scene(c, t):
    shide(c, t)
    stream(c, t, 870, 1290, 860, 1395, 10, 7); ripples(c, t, 860, 1400)          # spout dripping into the basin
    if t < 6.2:
        # 0-1.2 right hand comes in and takes the ladle · 1.2-2.2 dips it, it fills · 2.2-3.4 brings it to the mouth
        # (towards the camera) · 3.4-4.0 tips it, water at the lens · 4.0 DON'T · 4.0-6.0 red pulse, wobble
        a = ease(seg(t, 0.0, 1.2)); b = ease(seg(t, 1.2, 2.2)); m = ease(seg(t, 2.2, 3.4)); d = ease(seg(t, 3.4, 4.0))
        if t < 1.25:
            gx, gy = ladle(c, 770, 1470, 0.0, 1.0, math.pi * (1 - ease(seg(t, 1.0, 1.25))), 0.0, rest=t < 1.0)
            hand(c, lerp(1150, 1150, a) if a < 0 else lerp(1200, gx, a), lerp(2200, gy + 40, a), -0.40)
        else:
            cx = lerp(lerp(770, 470, b), 540, m); cy = lerp(lerp(1470, 1415, b), 1640, m)
            s = lerp(1.0, 2.4, m); phi = lerp(lerp(0.0, -0.45, b), -0.95, m)
            wob = math.sin(t * 26) * 0.05 * seg(t, 4.0, 4.3) * (1 - seg(t, 4.3, 5.2))
            tilt = lerp(0, 1.15, d) + wob
            gx, gy = ladle(c, cx, cy, phi, s, tilt, min(1.0, seg(t, 1.7, 2.2)) * (1 - 0.7 * d))
            hand(c, gx, gy + 30 * s, -0.40, s)
            if 1.6 < t < 2.4: ripples(c, t, 470, 1420, 1.0)
            if 3.5 < t < 4.6: splash(c, t, 3.5, 540, 1600)
            if 3.8 <= t < 6.2:                                                          # drops on the "lens"
                rnd = random.Random(4)
                for i in range(12):
                    x = rnd.uniform(160, 920); y = rnd.uniform(1450, 1900) + 40 * seg(t, 3.8, 6.0)
                    c.set_source_rgba(0.85, 0.95, 1.0, 0.45); c.arc(x, y, rnd.uniform(10, 24), 0, TWO_PI); c.fill()
                    c.set_source_rgba(1, 1, 1, 0.7); c.arc(x - 5, y - 6, 4, 0, TWO_PI); c.fill()
            K.pulse(c, t, 4.0, 6.1, 360, 1450, 360, 330, 40, K.RED)
    else:
        u = t - 6.2
        # 6.4-7.0 right hand scoops · 7.0-8.0 pours on the left hand · 8.0-8.5 switch hands · 8.6-9.5 pours on the
        # right hand · 9.6-10.0 back to the right hand · 10.0-10.7 a little water into the cupped left hand ·
        # 10.9-11.6 that hand goes to the mouth (towards the camera) · 12.0-12.8 water falls into the gutter beside
        if t < 8.0:
            cx, cy, phi = PA; left = (360, 1450, 0.45); right = None
            tilt = -1.0 * ease(seg(t, 7.0, 7.35)) * (1 - ease(seg(t, 7.8, 8.0)))
            gx, gy = ladle(c, cx, cy, phi, 1.0, tilt, 1.0 - 0.8 * seg(t, 7.0, 7.9))
            hand(c, *left, 1.0); hand(c, gx, gy + 30, -0.40)
            if 7.15 < t < 7.9:
                lx, ly = lip(cx, cy, 1.0, tilt, -1); stream(c, t, lx, ly, 360, 1390); splash(c, t, 7.15, 360, 1400)
        elif t < 9.6:
            k = ease(seg(t, 8.0, 8.5))
            cx = lerp(PA[0], PB[0], k); cy = lerp(PA[1], PB[1], k) - 60 * math.sin(math.pi * k); phi = lerp(PA[2], PB[2], k)
            tilt = 1.0 * ease(seg(t, 8.6, 8.95)) * (1 - ease(seg(t, 9.35, 9.6)))
            gx, gy = ladle(c, cx, cy, phi, 1.0, tilt, 1.0 - 0.8 * seg(t, 8.6, 9.5) if t > 8.5 else 0.6 + 0.4 * k)
            hand(c, gx, gy + 30, 0.40)
            hand(c, lerp(1150, 720, ease(seg(t, 8.0, 8.4))), 1450, -0.45)
            if 8.75 < t < 9.5:
                lx, ly = lip(cx, cy, 1.0, tilt, 1); stream(c, t, lx, ly, 720, 1390); splash(c, t, 8.75, 720, 1400)
        else:
            k = ease(seg(t, 9.6, 10.0))
            cx = lerp(PB[0], PA[0], k); cy = lerp(PB[1], PA[1], k) - 60 * math.sin(math.pi * k); phi = lerp(PB[2], PA[2], k)
            tilt = -0.8 * ease(seg(t, 10.0, 10.25)) * (1 - ease(seg(t, 10.6, 10.8)))
            up = ease(seg(t, 10.9, 11.6)) * (1 - ease(seg(t, 11.9, 12.3)))
            hx = lerp(360, 520, up); hy = lerp(1450, 1720, up); hs = lerp(1.0, 1.7, up)
            if t < 12.3 or True:
                gx, gy = ladle(c, cx, cy, phi, 1.0, tilt, 0.3)
                hand(c, gx, gy + 30, -0.40 if k > 0.5 else 0.40)
            hand(c, hx, hy, 0.45 - 0.3 * up, hs, cup=True)
            if 10.15 < t < 10.7:
                lx, ly = lip(cx, cy, 1.0, tilt, -1); stream(c, t, lx, ly, 360, 1420, 10, 7)
            if 11.9 < t < 12.9:                                                       # spit falls into the gutter beside the basin
                for i in range(9):
                    ph = clampf((t - 11.95 - i * 0.04) / 0.6)
                    if 0 < ph < 1: disc(c, lerp(520 + i * 10, 300 + i * 18, ph), lerp(1880, 1790, ph) - 160 * math.sin(math.pi * ph), 10 * (1 - 0.4 * ph), (0.80, 0.92, 0.98), 0.9)
                ripples(c, t, 330, 1812, 1.0)
            if t > 12.5: K.ring(c, t, 12.5, 330, 1810)
            K.pulse(c, t, 10.9, 11.9, 300, 1480, 400, 380, 44, K.GREEN)
    snow(c, t)
    if 6.05 <= t < 6.35:
        c.set_source_rgba(1, 1, 1, 0.85 * (1 - abs((t - 6.2) / 0.15))); c.paint()
    if 4.0 <= t < 6.1: K.stamp(c, t, "DON'T", K.RED, 4.0)
    if t >= 6.4: K.stamp(c, t, "DO THIS", K.GREEN, 6.4)
    K.card(c, t, ["The water basin."], 0.2, 2.0, 420)
    K.card(c, t, ["Drink from it?"], 2.3, 3.9, 420)
    K.card(c, t, ["Left hand, right hand."], 7.0, 9.5, 900)
    K.card(c, t, ["Rinse from your hand."], 10.0, 13.0, 900)

def clampf(x): return max(0.0, min(1.0, x))

K.run(scene, draw_bg, stamps=(4.0, 6.4), dur=13.0, stills=[0.8, 1.9, 3.2, 3.9, 4.6, 7.5, 9.1, 10.4, 11.5, 12.4])
