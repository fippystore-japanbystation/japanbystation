# DO / DON'T cutaway: Hiroshima's tram (Hiroden). With an IC card you tap the reader when you get ON and again when
# you get OFF (Hiroden "How to ride" page + 1 Jul 2026 IC notice, checked 23 Dec 2026). Our own paper-cut look (cutkit).
import math, random
import cutkit as K
from cutkit import W, H, seg, ease, back, lerp, rrect, text, lin, disc, TWO_PI

FLOOR = 1520            # where the tram floor starts
FEET = 1880             # characters low in the frame: reelkit's pop captions sit around y 1200-1330
S = 0.68
WIN_Y0, WIN_Y1 = 690, 1110
TOURIST = dict(coat=(0.93, 0.80, 0.52), hair=(0.30, 0.20, 0.14))
READ_A = 170            # reader by the boarding door (left)
READ_B = 900            # reader by the exit door (right, by the driver)
READ_Y = 1530           # top of the reader box

def city_strip(c, off):
    """Buildings passing the windows; off = scroll in px."""
    rnd = random.Random(21); x = -off % 2400 - 2400
    blocks = [(rnd.randint(120, 260), rnd.randint(120, 380), rnd.choice([(0.78, 0.80, 0.84), (0.70, 0.74, 0.80), (0.86, 0.83, 0.76), (0.62, 0.66, 0.74), (0.90, 0.88, 0.84)])) for _ in range(16)]
    for rep in range(3):
        xx = x + rep * 2400
        for bw, bh, col in blocks:
            if xx > W + 50: break
            c.set_source_rgb(*col); c.rectangle(xx, WIN_Y1 - bh, bw, bh); c.fill()
            for wy in range(int(WIN_Y1 - bh + 22), WIN_Y1 - 40, 46):
                for wx in range(int(xx + 16), int(xx + bw - 26), 38):
                    c.set_source_rgba(0.35, 0.45, 0.58, 0.55); c.rectangle(wx, wy, 20, 24); c.fill()
            xx += bw + 22
        # trees / poles at street level
    for k in range(-1, 8):
        px = (k * 190 - off * 1.6) % (W + 200) - 100
        c.set_source_rgb(0.30, 0.32, 0.36); c.rectangle(px, WIN_Y0 + 40, 10, WIN_Y1 - WIN_Y0); c.fill()

def draw_bg(c):
    # ceiling + upper wall (cream), lower wall (Hiroden green), grey floor
    lin(c, 0, 0, 0, WIN_Y0, [(0, (0.86, 0.84, 0.78)), (1, (0.95, 0.93, 0.88))]); c.rectangle(0, 0, W, WIN_Y0); c.fill()
    rnd = random.Random(4)
    for _ in range(1400):
        c.set_source_rgba(0.4, 0.35, 0.3, rnd.uniform(0.02, 0.06)); c.arc(rnd.uniform(0, W), rnd.uniform(0, WIN_Y0), rnd.uniform(1.5, 4), 0, TWO_PI); c.fill()
    for x in range(60, W, 120):                                   # ceiling light strip + hand straps
        c.set_source_rgba(1, 1, 0.92, 0.9); rrect(c, x, 70, 80, 18, 9); c.fill()
    c.set_source_rgb(0.72, 0.72, 0.74); c.rectangle(0, 250, W, 12); c.fill()
    for x in range(90, W, 150):
        c.set_source_rgb(0.80, 0.80, 0.82); c.rectangle(x - 4, 262, 8, 150); c.fill()
        c.set_source_rgb(0.98, 0.82, 0.20); c.set_line_width(14); c.arc(x, 450, 40, 0, TWO_PI); c.stroke()
    # (windows are drawn in scene(): the city moves)
    lin(c, 0, WIN_Y1, 0, FLOOR, [(0, (0.16, 0.48, 0.32)), (1, (0.10, 0.38, 0.25))]); c.rectangle(0, WIN_Y1, W, FLOOR - WIN_Y1); c.fill()
    c.set_source_rgb(0.95, 0.93, 0.88); c.rectangle(0, WIN_Y1, W, 26); c.fill()
    # seats along the wall
    for sx in (300, 520):
        c.set_source_rgba(0, 0, 0, 0.18); rrect(c, sx + 8, 1300 + 12, 190, 150, 22); c.fill()
        c.set_source_rgb(0.20, 0.30, 0.55); rrect(c, sx, 1300, 190, 150, 22); c.fill()
        c.set_source_rgb(0.26, 0.38, 0.66); rrect(c, sx + 10, 1310, 170, 40, 16); c.fill()
    # floor
    lin(c, 0, FLOOR, 0, H, [(0, (0.55, 0.55, 0.57)), (1, (0.38, 0.38, 0.41))]); c.rectangle(0, FLOOR, W, H - FLOOR); c.fill()
    for i in range(1, 7):
        y = FLOOR + (H - FLOOR) * (i / 7) ** 1.4; c.set_source_rgba(1, 1, 1, 0.06); c.rectangle(0, y, W, 3); c.fill()
    # doors (glass) on the left and right ends
    for dx in (0, 950):
        c.set_source_rgb(0.80, 0.80, 0.82); c.rectangle(dx, WIN_Y0 - 40, 130, FLOOR - WIN_Y0 + 40); c.fill()
        c.set_source_rgba(0.55, 0.72, 0.85, 0.85); rrect(c, dx + 18, WIN_Y0 - 10, 94, 520, 10); c.fill()
        c.set_source_rgba(1, 1, 1, 0.35); c.rectangle(dx + 30, WIN_Y0, 14, 500); c.fill()
    # reader posts: yellow pole + IC reader box (blue face, white card icon)
    for rx in (READ_A, READ_B):
        c.set_source_rgb(0.95, 0.78, 0.15); c.rectangle(rx - 9, 700, 18, FEET - 700 - 60); c.fill()
        c.set_source_rgba(0, 0, 0, 0.2); rrect(c, rx - 70 + 6, READ_Y + 10, 140, 120, 18); c.fill()
        c.set_source_rgb(0.22, 0.24, 0.30); rrect(c, rx - 70, READ_Y, 140, 120, 18); c.fill()
        c.set_source_rgb(0.20, 0.55, 0.85); rrect(c, rx - 52, READ_Y + 16, 104, 72, 12); c.fill()
        c.set_source_rgb(1, 1, 1); rrect(c, rx - 26, READ_Y + 30, 52, 36, 6); c.fill()
        c.set_source_rgb(0.20, 0.55, 0.85); c.rectangle(rx - 20, READ_Y + 38, 40, 5); c.fill()
    K.label(c, "IC READER", READ_B, READ_Y + 150, 230)
    K.label(c, "IC READER", READ_A, READ_Y + 150, 230)
    K.vignette(c, 0.30)

def windows(c, t):
    move = 0.0
    if 2.0 <= t < 7.0: move = (t - 2.0) * 260 - 130 * max(0, t - 6.0) ** 2      # tram moves, then stops ~7 s
    elif t >= 7.0: move = 5 * 260 - 130
    c.save(); c.rectangle(140, WIN_Y0, 800, WIN_Y1 - WIN_Y0); c.clip()
    lin(c, 0, WIN_Y0, 0, WIN_Y1, [(0, (0.62, 0.80, 0.95)), (1, (0.85, 0.92, 0.98))]); c.paint()
    city_strip(c, move)
    c.restore()
    for x in (140, 400, 670, 930):                                  # window frames
        c.set_source_rgb(0.90, 0.88, 0.84); c.rectangle(x - 10, WIN_Y0, 20, WIN_Y1 - WIN_Y0); c.fill()
    c.set_source_rgb(0.90, 0.88, 0.84); c.rectangle(130, WIN_Y0 - 12, 820, 16); c.fill()

def beep(c, t, t0, x, ok=True):
    """Reader reaction: green rings + tick when tapped."""
    if t0 <= t < t0 + 1.0:
        p = seg(t, t0, t0 + 1.0)
        for i in range(2):
            q = clamp(p * 1.4 - i * 0.3)
            if 0 < q < 1: c.set_source_rgba(*K.GREEN, 0.7 * (1 - q)); c.set_line_width(10); c.arc(x, READ_Y + 52, 70 + 120 * q, -math.pi, 0); c.stroke()
    if ok and t0 <= t < t0 + 1.2:
        c.set_source_rgb(*K.GREEN); rrect(c, x - 52, READ_Y + 16, 104, 72, 12); c.fill()
        c.set_source_rgb(1, 1, 1); c.set_line_width(12); c.move_to(x - 24, READ_Y + 52); c.line_to(x - 6, READ_Y + 70); c.line_to(x + 28, READ_Y + 32); c.stroke()

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))

def ic_card(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.rotate(math.radians(-12)); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.25); rrect(c, -46 + 4, -30 + 6, 92, 60, 9); c.fill()
    c.set_source_rgb(0.98, 0.60, 0.15); rrect(c, -46, -30, 92, 60, 9); c.fill()
    c.set_source_rgb(1, 1, 1); rrect(c, -36, -18, 40, 10, 5); c.fill(); c.restore()

def scene(c, t):
    windows(c, t)
    # tourist position
    if t < 12.6:
        if t < 1.2:   tx = lerp(-150, READ_A + 110, ease(seg(t, 0.0, 1.1)))          # steps in by the left door
        elif t < 5.4: tx = READ_A + 110 if t < 2.2 else lerp(READ_A + 110, 520, ease(seg(t, 2.2, 3.4)))
        elif t < 8.0: tx = lerp(520, READ_B - 140, ease(seg(t, 5.4, 7.0)))           # tram stops, walks to the front
        else:         tx = lerp(READ_B - 140, 1260, ease(seg(t, 8.2, 10.4)))         # walks straight out: no tap
    else:
        u = t - 12.6
        tx = READ_B - 140 if u < 3.0 else lerp(READ_B - 140, 1260, ease(seg(u, 3.2, 5.0)))
    walking = (t < 1.1) or (2.2 <= t < 3.4) or (5.4 <= t < 7.0) or (8.2 <= t < 10.4) or (t >= 15.8)
    K.person(c, tx, FEET, S, bob=math.sin(t * 14) * 6 * walking, **TOURIST)
    # card in hand: normal carry, or reaching to a reader
    hx, hy = tx + 70, FEET - 330 * S
    if 1.1 <= t < 2.1:                                              # tap on boarding
        k = ease(seg(t, 1.1, 1.4)) * (1 - ease(seg(t, 1.8, 2.1))); hx = lerp(hx, READ_A, k); hy = lerp(hy, READ_Y + 52, k)
    if t >= 12.6 and 13.1 <= t < 15.4:                              # tap on the way out (the right way)
        k = ease(seg(t, 13.1, 13.5)) * (1 - ease(seg(t, 14.6, 15.0))); hx = lerp(hx, READ_B, k); hy = lerp(hy, READ_Y + 52, k)
    if tx < 1150: ic_card(c, hx, hy)
    beep(c, t, 1.35, READ_A)
    if t >= 12.6: beep(c, t, 13.5, READ_B)
    # the missed tap: reader stays blue, a red question pulse on it
    if 8.6 <= t < 12.5:
        K.pulse(c, t, 8.6, 12.5, READ_B - 70, READ_Y, 140, 120, 20, K.RED)
    if 12.45 <= t < 12.75:
        c.set_source_rgba(1, 1, 1, 0.85 * (1 - abs((t - 12.6) / 0.15))); c.paint()
    K.ring(c, t, 13.0, W / 2, 660 if K.PLAIN else 520)
    if 10.6 <= t < 12.5: K.stamp(c, t, "DON'T", K.RED, 10.6)
    if t >= 13.0: K.stamp(c, t, "DO THIS", K.GREEN, 13.0)
    K.card(c, t, ["Tap when you get on."], 1.0, 3.4, 420, tag="STEP 1")
    K.card(c, t, ["Off you go..."], 7.6, 10.4, 420)
    K.card(c, t, ["Tap again", "when you get off."], 13.4, 99, 420, tag="STEP 2")

K.run(scene, draw_bg, stamps=(10.6, 13.0), dur=18.0, stills=[0.8, 1.6, 4.0, 7.5, 9.5, 11.2, 13.8, 16.5])
