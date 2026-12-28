# DO / DON'T cutaway: 3 mistakes at a Japanese convenience store (dd-b, 28 Dec 2026). Drawn new for this Reel.
# Facts (read 28 Dec 2026): Time Out Tokyo "Stores in Japan will start charging a fee for plastic bags from July 1"
# (law from 1 Jul 2020, all supermarkets + convenience stores, min ¥1; big chains ¥3); Unseen Japan "konbini eat-in rules"
# (take-out taxed 8%, eating in 10%, the rate is set by what you tell the cashier); Time Out Tokyo "How to dispose of
# rubbish in Tokyo" (public bins scarce; convenience-store bins are mainly for what you buy there; hold on to rubbish).
# Scene times: 1 bag DON'T 0.0-2.2 / DO 2.4-4.6 · 2 eat-in DON'T 5.0-7.2 / DO 7.4-9.8 · 3 bin DON'T 10.0-12.2 / DO 12.4-14.8
import math, random
import cutkit as K
from cutkit import W, H, seg, ease, back, lerp, rrect, text, lin, disc, TWO_PI

TOP = 1400
BLUE = (0.16, 0.42, 0.78); SHELF = (0.93, 0.94, 0.96)

def draw_bg(c):
    # bright store: white wall, fluorescent strips, shelves of colourful packs (no brand, no text)
    lin(c, 0, 0, 0, TOP, [(0, (0.95, 0.96, 0.98)), (1, (0.88, 0.90, 0.93))]); c.rectangle(0, 0, W, TOP); c.fill()
    for x in (90, 560):
        c.set_source_rgb(1, 1, 1); rrect(c, x, 60, 430, 30, 15); c.fill()
        K.glow(c, x + 215, 90, 420, (0.85, 0.92, 1.0), 0.25)
    c.set_source_rgb(*BLUE); c.rectangle(0, 150, W, 26); c.fill(); c.set_source_rgb(0.2, 0.65, 0.35); c.rectangle(0, 176, W, 12); c.fill()
    rnd = random.Random(8)
    cols = [(0.95, 0.35, 0.3), (0.98, 0.78, 0.25), (0.35, 0.65, 0.95), (0.4, 0.78, 0.45), (0.95, 0.55, 0.75), (0.98, 0.95, 0.9)]
    for row in range(4):
        y = 300 + row * 200
        c.set_source_rgba(0, 0, 0, 0.12); c.rectangle(40, y + 150, W - 80, 14); c.fill()
        c.set_source_rgb(*SHELF); c.rectangle(40, y + 140, W - 80, 14); c.fill()
        x = 60
        while x < W - 120:
            w = rnd.uniform(60, 110); h = rnd.uniform(70, 130); col = rnd.choice(cols)
            c.set_source_rgba(0, 0, 0, 0.12); rrect(c, x + 4, y + 140 - h + 6, w, h, 10); c.fill()
            c.set_source_rgb(*col); rrect(c, x, y + 140 - h, w, h, 10); c.fill()
            c.set_source_rgba(1, 1, 1, 0.35); rrect(c, x + 8, y + 150 - h, w * 0.25, h - 30, 6); c.fill()
            x += w + rnd.uniform(10, 22)
    # counter
    lin(c, 0, TOP, 0, H, [(0, (0.97, 0.97, 0.98)), (1, (0.84, 0.86, 0.9))]); c.rectangle(0, TOP, W, H - TOP); c.fill()
    c.set_source_rgb(*BLUE); c.rectangle(0, TOP, W, 22); c.fill(); c.set_source_rgba(0, 0, 0, 0.14); c.rectangle(0, TOP + 22, W, 10); c.fill()
    K.vignette(c, 0.22)

def onigiri(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.18); c.move_to(-95, 70); c.line_to(105, 70); c.line_to(5, -95); c.close_path(); c.fill()
    c.set_source_rgb(0.99, 0.99, 0.97); c.move_to(-100, 60); c.line_to(100, 60); c.line_to(0, -105); c.close_path(); c.fill()
    c.set_source_rgb(0.12, 0.17, 0.13); rrect(c, -50, 0, 100, 60, 6); c.fill()
    c.set_source_rgb(0.9, 0.2, 0.2); c.rectangle(-4, -100, 8, 160); c.fill(); c.restore()

def drink(c, x, y):
    c.set_source_rgba(0, 0, 0, 0.18); rrect(c, x - 45 + 6, y - 230 + 10, 90, 230, 26); c.fill()
    c.set_source_rgb(0.75, 0.88, 0.97); rrect(c, x - 45, y - 230, 90, 230, 26); c.fill()
    c.set_source_rgb(0.3, 0.65, 0.4); rrect(c, x - 45, y - 150, 90, 70, 6); c.fill()
    c.set_source_rgb(0.95, 0.95, 0.95); rrect(c, x - 22, y - 262, 44, 40, 8); c.fill()

def plastic_bag(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0.86, 0.93, 1.0, 0.95 * a); c.move_to(-130, -150); c.line_to(130, -150); c.line_to(150, 150); c.line_to(-150, 150); c.close_path(); c.fill_preserve()
    c.set_source_rgba(0.45, 0.55, 0.68, 0.9 * a); c.set_line_width(8); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.6 * a); rrect(c, -100, -110, 40, 220, 18); c.fill()
    c.set_source_rgba(0.6, 0.65, 0.7, 0.8 * a); c.set_line_width(10)
    c.arc(-70, -150, 45, math.pi, TWO_PI); c.stroke(); c.arc(70, -150, 45, math.pi, TWO_PI); c.stroke()
    c.restore()

def tote(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.2); rrect(c, -140 + 8, -140 + 12, 280, 290, 20); c.fill()
    c.set_source_rgb(0.86, 0.78, 0.62); rrect(c, -140, -140, 280, 290, 20); c.fill()
    c.set_source_rgb(0.72, 0.62, 0.45); c.set_line_width(16); c.arc(-60, -140, 50, math.pi, TWO_PI); c.stroke(); c.arc(60, -140, 50, math.pi, TWO_PI); c.stroke()
    c.set_source_rgb(*K.GREEN); disc(c, 0, 10, 46, K.GREEN); c.restore()

def pricetag(c, t, t0, x, y, s, col=K.RED, size=70):
    if t < t0: return
    p = back(seg(t, t0, t0 + 0.3)) if t < t0 + 0.3 else 1
    c.save(); c.translate(x, y); c.scale(p, p); c.rotate(-0.06)
    c.select_font_face("Poppins", K.cairo.FONT_SLANT_NORMAL, K.cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); w = c.text_extents(s)[2] + 70
    c.set_source_rgba(0, 0, 0, 0.25); rrect(c, -w / 2 + 6, -55 + 10, w, 110, 22); c.fill()
    c.set_source_rgb(*col); rrect(c, -w / 2, -55, w, 110, 22); c.fill(); text(c, s, 0, 25, size, K.CREAM); c.restore()

def bubble(c, t, t0, x, y, s):
    if t < t0: return
    p = back(seg(t, t0, t0 + 0.3)) if t < t0 + 0.3 else 1
    c.save(); c.translate(x, y); c.scale(p, p)
    c.select_font_face("Poppins", K.cairo.FONT_SLANT_NORMAL, K.cairo.FONT_WEIGHT_BOLD); c.set_font_size(76); w = c.text_extents(s)[2] + 90
    c.set_source_rgba(0, 0, 0, 0.2); rrect(c, -w / 2 + 6, -70 + 10, w, 140, 60); c.fill()
    c.set_source_rgb(1, 1, 1); rrect(c, -w / 2, -70, w, 140, 60); c.fill()
    c.move_to(-40, 60); c.line_to(-90, 130); c.line_to(10, 66); c.close_path(); c.fill()
    text(c, s, 0, 26, 76, K.INK); c.restore()

def receipt(c, x, y, rate, hl):
    c.save(); c.translate(x, y); c.rotate(0.04)
    c.set_source_rgba(0, 0, 0, 0.22); rrect(c, -150 + 8, 12, 300, 380, 10); c.fill()
    c.set_source_rgb(0.99, 0.99, 0.97); rrect(c, -150, 0, 300, 380, 10); c.fill()
    for k in range(3): c.set_source_rgb(0.35, 0.35, 0.38); rrect(c, -110, 40 + k * 46, 140, 14, 7); c.fill()
    c.set_source_rgba(*(K.RED if rate == "8%" else K.GREEN), 0.18 + 0.3 * hl); rrect(c, -132, 200, 264, 150, 14); c.fill()
    text(c, "TAX", 0, 250, 44, K.INK); text(c, rate, 0, 330, 80, K.RED if rate == "8%" else K.GREEN); c.restore()

def seat(c, x, y):
    c.set_source_rgb(*BLUE); rrect(c, x - 150, y - 330, 300, 90, 18); c.fill(); text(c, "EAT-IN", x, y - 262, 56, K.CREAM)
    c.set_source_rgb(0.55, 0.38, 0.22); rrect(c, x - 180, y, 360, 30, 10); c.fill()
    c.set_source_rgb(0.3, 0.3, 0.33); c.rectangle(x - 10, y + 30, 20, 200); c.fill(); rrect(c, x - 70, y + 220, 140, 20, 10); c.fill()

def bin_icon(c, x, y, s=1.0, crossed=False, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0.35, 0.42, 0.5, a); rrect(c, -90, -120, 180, 240, 18); c.fill()
    c.set_source_rgba(0.25, 0.3, 0.36, a); rrect(c, -105, -150, 210, 40, 12); c.fill()
    for k in (-45, 0, 45): c.set_source_rgba(1, 1, 1, 0.25 * a); rrect(c, k - 8, -90, 16, 180, 8); c.fill()
    if crossed:
        c.set_source_rgba(*K.RED, a); c.set_line_width(26); c.arc(0, -10, 170, 0, TWO_PI); c.stroke()
        c.move_to(-120, -130); c.line_to(120, 110); c.stroke()
    c.restore()

def wrapper(c, x, y, r=0.0):
    c.save(); c.translate(x, y); c.rotate(r)
    c.set_source_rgba(0.85, 0.88, 0.92, 0.95); c.move_to(-60, -30); c.line_to(55, -45); c.line_to(65, 35); c.line_to(-50, 45); c.close_path(); c.fill()
    c.set_source_rgb(0.9, 0.2, 0.2); c.rectangle(-4, -40, 8, 80); c.fill(); c.restore()

def scene(c, t):
    # ---------- 1: the bag (0.0 - 4.6) ----------
    if t < 4.8:
        onigiri(c, 330, 1650); drink(c, 560, 1760)
        if t < 2.3:
            k = ease(seg(t, 0.15, 0.7))
            plastic_bag(c, lerp(1250, 820, k), 1640, 0.9)
            K.hand(c, lerp(1400, 980, k), lerp(1850, 1720, k), -0.9, sleeve=BLUE)
            pricetag(c, t, 0.7, 820, 1460, "BAG ¥3")
        else:
            u = t - 2.4
            plastic_bag(c, lerp(820, 1300, ease(seg(u, 0, 0.4))), 1640, 0.9, 1 - seg(u, 0, 0.4))
            k = back(seg(u, 0.15, 0.6)) if u < 0.6 else 1
            tote(c, lerp(-250, 800, k), 1700)
            if u > 0.6: K.hand(c, lerp(-200, 640, ease(seg(u, 0.6, 1.0))), 1820, 0.6)
            K.ring(c, t, 3.0, 800, 1700)
    # ---------- 2: eat-in (5.0 - 9.8) ----------
    elif t < 9.9:
        seat(c, 760, 1560)
        if t < 7.3:
            k = ease(seg(t, 5.0, 5.6)); onigiri(c, lerp(300, 760, ease(seg(t, 5.6, 6.2))), lerp(1650, 1490, ease(seg(t, 5.6, 6.2))), 0.9)
            receipt(c, lerp(-200, 260, k), 1460, "8%", 0.5 + 0.5 * math.sin(t * 9))
            pricetag(c, t, 5.7, 760, 1830, "TAKE-OUT PRICE")
        else:
            receipt(c, 260, 1460, "10%", 0.5 + 0.5 * math.sin(t * 9) if t > 7.9 else 0.3)
            onigiri(c, 760, 1490, 0.9)
            bubble(c, t, 7.45, 700, 1820, "EAT-IN, please")
            K.ring(c, t, 8.0, 260, 1650)
    # ---------- 3: the bin (10.0 - 14.8) ----------
    else:
        c.set_source_rgba(0.08, 0.1, 0.14, 0.35); c.paint()
        if t < 12.3:
            sway = math.sin((t - 10) * 3.2) * 180
            bin_icon(c, 540 + 260, 1620, 0.8, crossed=True, a=ease(seg(t, 10.2, 10.6)))
            K.hand(c, 380 + sway * 0.6, 1640, -0.1)
            wrapper(c, 380 + sway * 0.6, 1580, math.sin(t * 4) * 0.2)
            if t > 10.4: text(c, "?", 380 + sway * 0.6 + 130, 1500, 120, K.CREAM, alpha=ease(seg(t, 10.4, 10.7)))
        else:
            u = t - 12.4
            # a small pouch for rubbish, then the store's own bin for what you bought there
            k = back(seg(u, 0.0, 0.4)) if u < 0.4 else 1
            c.save(); c.translate(300, 1720); c.scale(k * 1.3, k * 1.3)
            c.set_source_rgba(0, 0, 0, 0.2); rrect(c, -110 + 6, -90 + 10, 220, 200, 30); c.fill()
            c.set_source_rgb(0.98, 0.98, 0.97); rrect(c, -110, -90, 220, 200, 30); c.fill()
            c.set_source_rgb(*K.GREEN); c.rectangle(-110, -90, 220, 26); c.fill(); c.restore()
            wy = lerp(1480, 1690, ease(seg(u, 0.4, 0.9))); wrapper(c, 300, wy, 0.3)
            if u < 1.1: K.hand(c, 470, lerp(1470, 1560, ease(seg(u, 0.4, 0.9))), -0.6)
            bin_icon(c, 790, 1640, 0.75, a=ease(seg(u, 1.0, 1.4)))
            if u > 1.2: pricetag(c, t, 13.6, 790, 1880, "BOUGHT HERE", K.GREEN, 54)
            K.ring(c, t, 12.9, 320, 1700)
    for t0, t1 in ((2.3, 2.45), (7.3, 7.45), (12.3, 12.45)):
        if t0 - 0.15 <= t < t1: c.set_source_rgba(1, 1, 1, 0.8 * (1 - abs((t - t0) / 0.15))); c.paint()
    if 1.2 <= t < 2.3: K.stamp(c, t, "DON'T", K.RED, 1.2)
    if 2.8 <= t < 4.8: K.stamp(c, t, "DO THIS", K.GREEN, 2.8)
    if 6.3 <= t < 7.3: K.stamp(c, t, "DON'T", K.RED, 6.3)
    if 7.9 <= t < 9.9: K.stamp(c, t, "DO THIS", K.GREEN, 7.9)
    if 11.0 <= t < 12.3: K.stamp(c, t, "DON'T", K.RED, 11.0)
    if t >= 12.8: K.stamp(c, t, "DO THIS", K.GREEN, 12.8)
    K.card(c, t, ["Bags cost a few yen."], 0.6, 2.2, 1000)
    K.card(c, t, ["Bring your own bag."], 2.9, 4.6, 1000)
    K.card(c, t, ["Take-out: 8% tax.", "Eat-in: 10%."], 5.6, 7.2, 1000)
    K.card(c, t, ["Say 'eat-in' at the till."], 8.0, 9.8, 1000)
    K.card(c, t, ["Few bins on the street."], 10.6, 12.2, 1000)
    K.card(c, t, ["Keep a rubbish bag."], 13.0, 99, 1000)

K.run(scene, draw_bg, stamps=(1.2, 2.8, 6.3, 7.9, 11.0, 12.8), dur=15.0, stills=[0.9, 1.6, 3.5, 6.6, 8.6, 11.3, 13.2, 14.5])
