# DO / DON'T cutaway: street touts in Dotonbori (don't follow a stranger to a bar; pick the place yourself).
# Built with cutkit (Ling 23 Dec 18:02: tourist-trap topics). Facts for the Reel: Osaka City's 2014 ordinance bans
# touting in designated areas incl. Dotonbori and Shinsaibashisuji (city.osaka.lg.jp notices, checked 23 Dec 2026).
import math, random
import cutkit as K
from cutkit import W, H, seg, ease, back, lerp, rrect, text, lin, disc, TWO_PI

STREET = 1100          # where the buildings meet the street
FEET = 1820            # characters stand low in the frame: reelkit's pop captions sit around y 1200-1330
TOURIST = dict(coat=(0.93, 0.80, 0.52), hair=(0.30, 0.20, 0.14))
TOUT = dict(coat=(0.46, 0.30, 0.62), hair=(0.10, 0.09, 0.10))

def draw_bg(c):
    rnd = random.Random(5)
    lin(c, 0, 0, 0, STREET, [(0, (0.04, 0.06, 0.15)), (1, (0.16, 0.13, 0.27))]); c.rectangle(0, 0, W, STREET); c.fill()
    for _ in range(70): disc(c, rnd.uniform(0, W), rnd.uniform(0, 520), rnd.uniform(1.2, 3), (1, 1, 1), rnd.uniform(0.2, 0.7))
    x = -20                                                     # row of buildings with lit windows
    while x < W:
        bw = rnd.randint(150, 240); bh = rnd.randint(420, 760); col = rnd.choice([(0.10, 0.11, 0.19), (0.13, 0.12, 0.22), (0.09, 0.10, 0.16)])
        c.set_source_rgb(*col); c.rectangle(x, STREET - bh, bw, bh); c.fill()
        for wy in range(STREET - bh + 40, STREET - 90, 70):
            for wx in range(x + 22, x + bw - 40, 52):
                if rnd.random() < 0.55: c.set_source_rgba(1.0, 0.86, 0.50, rnd.uniform(0.5, 0.95)); rrect(c, wx, wy, 30, 40, 5); c.fill()
        x += bw + 6
    for (nx, ny, nw, nh, col) in [(60, 470, 120, 300, (1.0, 0.25, 0.45)), (330, 380, 150, 190, (0.20, 0.85, 0.95)), (560, 520, 110, 260, (1.0, 0.80, 0.20)), (880, 330, 150, 150, (0.55, 0.95, 0.45))]:
        g = K.cairo.RadialGradient(nx + nw / 2, ny + nh / 2, 10, nx + nw / 2, ny + nh / 2, max(nw, nh) * 1.5)       # neon signs: plain bars, no real text
        g.add_color_stop_rgba(0, *col, 0.45); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.paint()
        c.set_source_rgb(0.06, 0.06, 0.10); rrect(c, nx - 8, ny - 8, nw + 16, nh + 16, 18); c.fill()
        c.set_source_rgb(*col); rrect(c, nx, ny, nw, nh, 12); c.fill()
        for k in range(3): c.set_source_rgba(1, 1, 1, 0.85); rrect(c, nx + 18, ny + 26 + k * (nh - 60) / 3, nw - 36, 16, 8); c.fill()
    # dark side alley on the left
    lin(c, 0, 640, 0, STREET + 120, [(0, (0.02, 0.02, 0.04)), (1, (0.05, 0.05, 0.08))]); c.rectangle(0, 640, 240, STREET + 120 - 640); c.fill()
    c.set_source_rgba(1.0, 0.25, 0.45, 0.55); rrect(c, 60, 700, 120, 46, 10); c.fill()
    # honest shop front on the right: warm wood, noren, light, menu stand with prices
    lin(c, 700, 560, 1080, 560, [(0, (0.55, 0.36, 0.20)), (1, (0.46, 0.29, 0.16))]); c.rectangle(700, 560, 380, STREET - 560); c.fill()
    c.set_source_rgb(0.30, 0.19, 0.11); c.rectangle(700, 540, 380, 30); c.fill()
    c.set_source_rgb(1.0, 0.88, 0.60); rrect(c, 790, 720, 220, STREET - 720, 8); c.fill()
    for i in range(3): c.set_source_rgb(*K.NAVY); rrect(c, 786 + i * 76, 700, 72, 170, 10); c.fill(); disc(c, 822 + i * 76, 770, 22, K.CREAM)
    for lx in (740, 1045): disc(c, lx, 660, 30, (0.95, 0.30, 0.22)); c.set_source_rgb(0.2, 0.12, 0.08); c.rectangle(lx - 14, 624, 28, 10); c.fill(); c.rectangle(lx - 14, 686, 28, 10); c.fill()
    K.glow(c, 900, 900, 520, (1, 0.82, 0.5), 0.35)
    # street: dark paving with tile lines and neon reflections
    lin(c, 0, STREET, 0, H, [(0, (0.22, 0.21, 0.27)), (1, (0.11, 0.11, 0.15))]); c.rectangle(0, STREET, W, H - STREET); c.fill()
    for i in range(1, 9):
        y = STREET + (H - STREET) * (i / 9) ** 1.6; c.set_source_rgba(1, 1, 1, 0.05); c.rectangle(0, y, W, 3); c.fill()
    for (rx, col) in [(120, (1.0, 0.25, 0.45)), (400, (0.20, 0.85, 0.95)), (610, (1.0, 0.80, 0.20)), (900, (1, 0.82, 0.5))]:
        g = K.cairo.LinearGradient(0, STREET, 0, STREET + 500); g.add_color_stop_rgba(0, *col, 0.22); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.rectangle(rx - 70, STREET, 140, 500); c.fill()
    # A-frame menu board with prices, lit from the shop
    mx, my = 880, 1500
    c.set_source_rgba(0, 0, 0, 0.3); c.save(); c.translate(mx, my + 300); c.scale(1, 0.22); c.arc(0, 0, 150, 0, TWO_PI); c.restore(); c.fill()
    c.set_source_rgb(0.30, 0.19, 0.11); rrect(c, mx - 128, my - 10, 256, 320, 16); c.fill()
    c.set_source_rgb(*K.CREAM); rrect(c, mx - 110, my + 8, 220, 270, 10); c.fill()
    text(c, "MENU", mx, my + 62, 44, K.RED)
    for k in range(4):
        c.set_source_rgb(0.25, 0.25, 0.28); rrect(c, mx - 88, my + 92 + k * 44, 96, 14, 7); c.fill(); text(c, "¥", mx + 62, my + 110 + k * 44, 34, K.INK)
    K.label(c, "PRICES AT THE DOOR", mx - 30, my + 330, 420)
    K.vignette(c, 0.38)

def bubble(c, t, s, x, y, t0, t1, col=K.CREAM, ink=K.INK, tail=-1):
    if K.PLAIN or not (t0 <= t < t1): return   # inside a Reel the pop captions sit exactly here, and the voice says it
    p = back(seg(t, t0, t0 + 0.25)) if t < t0 + 0.25 else 1
    c.select_font_face("Poppins", K.cairo.FONT_SLANT_NORMAL, K.cairo.FONT_WEIGHT_BOLD); c.set_font_size(50)
    w = c.text_extents(s)[2] + 70
    c.save(); c.translate(x, y); c.scale(p, p)
    c.set_source_rgba(0, 0, 0, 0.25); rrect(c, -w / 2 + 6, -52 + 10, w, 104, 40); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -52, w, 104, 40); c.fill()
    c.move_to(tail * 40, 46); c.line_to(tail * 80, 100); c.line_to(tail * 10, 50); c.close_path(); c.fill()
    text(c, s, 0, 18, 50, ink); c.restore()

def signboard(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(0.75, 0.62, 0.40); c.rectangle(-8, 0, 16, 260); c.fill()
    c.set_source_rgba(0, 0, 0, 0.25); rrect(c, -150 + 8, -190 + 10, 300, 200, 20); c.fill()
    c.set_source_rgb(1.0, 0.85, 0.20); rrect(c, -150, -190, 300, 200, 20); c.fill()
    text(c, "50% OFF", 0, -95, 60, K.RED); text(c, "CHEAP DRINKS", 0, -32, 32, K.INK); c.restore()

def scene(c, t):
    S = 0.7
    # --- positions ---
    if t < 12.6:
        if t < 2.5:   tx = lerp(1180, 600, ease(seg(t, 0.2, 2.2))); ty = FEET; ts = S          # tourist strolls in from the right
        elif t < 8.0: tx, ty, ts = 600, FEET, S
        else:         k = ease(seg(t, 8.0, 10.6)); tx = lerp(600, 330, k); ty = lerp(FEET, 1500, k); ts = lerp(S, 0.52, k)   # follows him towards the alley
        if t < 2.5:   ox, oy, os_ = -200, FEET, S
        elif t < 8.0: ox = lerp(-200, 330, back(seg(t, 2.5, 3.6)) if t < 3.6 else 1); oy, os_ = FEET, S
        else:         k = ease(seg(t, 8.0, 10.6)); ox = lerp(330, 150, k); oy = lerp(FEET, 1330, k); os_ = lerp(S, 0.42, k)
    else:
        u = t - 12.6
        tx = 600 if u < 2.4 else lerp(600, 720, ease(seg(u, 2.4, 3.8))); ty, ts = FEET, S
        if u > 4.4: k = ease(seg(u, 4.4, 5.4)); tx = lerp(720, 890, k); ty = lerp(FEET, 1330, k); ts = lerp(S, 0.45, k)     # walks into the shop
        ox = 330 if u < 1.6 else lerp(330, -260, ease(seg(u, 1.6, 2.8))); oy, os_ = FEET, S
    walk_t = (t < 2.3) or (8.0 <= t < 10.6) or (15.0 <= t < 16.4) or (t >= 17.0)
    walk_o = (2.5 <= t < 3.6) or (8.0 <= t < 10.6) or (14.2 <= t < 15.4)
    # draw the one further back first
    def tout():
        fade = 1.0
        K.person(c, ox, oy, os_, bob=math.sin(t * 14) * 6 * walk_o, **TOUT)
        if t < 12.6 or t - 12.6 < 2.8: signboard(c, ox + 120 * os_, oy - 560 * os_, os_)
    def tourist():
        K.person(c, tx, ty, ts, bob=math.sin(t * 14 + 1) * 6 * walk_t, **TOURIST)
        c.set_source_rgb(0.80, 0.22, 0.20); rrect(c, tx + 62 * ts, ty - 540 * ts, 70 * ts, 230 * ts, 26 * ts); c.fill()   # red backpack
    if oy < ty: tout(); tourist()
    else: tourist(); tout()
    # alley swallows them a little as they go in
    if 8.0 <= t < 12.6:
        c.set_source_rgba(0.02, 0.02, 0.04, 0.55 * ease(seg(t, 9.2, 10.6))); c.rectangle(0, 640, 420, 900); c.fill()
    # --- talk and signs ---
    bubble(c, t, "Cheap drinks! Follow me!", 470, 1210, 3.7, 8.0, tail=-1)
    if 5.4 <= t < 8.0:                                   # "this is banned here": red no-entry ring on the tout
        p = back(seg(t, 5.4, 5.75)) if t < 5.75 else 1
        c.save(); c.translate(330, FEET - 330); c.scale(p, p); c.set_source_rgba(*K.RED, 0.95); c.set_line_width(34); c.arc(0, 0, 250, 0, TWO_PI); c.stroke()
        c.move_to(-176, -176); c.line_to(176, 176); c.stroke(); c.restore()
    if 12.45 <= t < 12.75:                               # quick rewind wipe back to the start position
        c.set_source_rgba(1, 1, 1, 0.85 * (1 - abs((t - 12.6) / 0.15))); c.paint()
    bubble(c, t, "No, thanks.", 700, 1230, 13.4, 15.2, tail=-1)
    K.pulse(c, t, 15.4, 17.6, 880 - 128, 1490, 256, 320, 20, K.GREEN)
    K.ring(c, t, 13.0, W / 2, 660 if K.PLAIN else 520)
    # --- stamps and (preview only) teaching cards ---
    if 10.6 <= t < 12.5: K.stamp(c, t, "DON'T", K.RED, 10.6)
    if t >= 13.0: K.stamp(c, t, "DO THIS", K.GREEN, 13.0)
    K.card(c, t, ["A stranger walks up", "with a cheap offer."], 2.8, 5.2, 420)
    K.card(c, t, ["This is banned here."], 5.5, 7.9, 420)
    K.card(c, t, ["Don't follow him."], 8.2, 10.4, 420)
    K.card(c, t, ["Say no thanks.", "Pick the place yourself."], 13.5, 99, 880)

K.run(scene, draw_bg, stamps=(10.6, 13.0), dur=18.0, stills=[1.5, 4.5, 6.5, 9.8, 11.2, 14.0, 16.2, 17.6])
