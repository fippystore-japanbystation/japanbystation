# DO / DON'T cutaway: Japanese local bus with a numbered ticket (get on at the back, take a ticket, pay the fare shown
# for your number when you get off; don't pay when you get on). Built with cutkit.
# Facts: japan-guide.com/e/e2015.html (read 23 Dec 2026): enter through the back door, take a numbered ticket, a display
# above the driver shows the fares for each number, put ticket + exact fare in the box by the driver when getting off;
# change machine next to the driver; IC cards: touch the reader.
import math, random
import cutkit as K
from cutkit import W, H, seg, ease, back, lerp, rrect, text, lin, disc, TWO_PI

FLOOR = 1800            # bus floor line (people stand here)
ROOF = 1360             # inner roof line (keep the action below the pop captions at 1200-1330)
SX, SY, SW, SH = 70, 1385, 520, 120          # fare screen above the driver (front = left)
BOXX = 230              # fare box by the driver
TIX = 905               # ticket machine by the back door (right)
FARES = ["¥180", "¥200", "¥240", "¥260", "¥300"]

def draw_bg(c):
    # outside: street through the windows (upper part), bus body below
    lin(c, 0, 0, 0, ROOF, [(0, (0.62, 0.78, 0.92)), (1, (0.88, 0.92, 0.95))]); c.rectangle(0, 0, W, ROOF); c.fill()
    rnd = random.Random(3); x = -20
    while x < W:
        bw = rnd.randint(160, 240); bh = rnd.randint(300, 620); c.set_source_rgb(*rnd.choice([(0.80, 0.78, 0.74), (0.72, 0.74, 0.77), (0.86, 0.82, 0.76)]))
        c.rectangle(x, 1100 - bh, bw, bh); c.fill()
        for wy in range(1100 - bh + 36, 1060, 60):
            for wx in range(x + 18, x + bw - 30, 44): c.set_source_rgba(0.35, 0.45, 0.55, 0.5); rrect(c, wx, wy, 24, 32, 4); c.fill()
        x += bw + 8
    c.set_source_rgb(0.55, 0.55, 0.57); c.rectangle(0, 1100, W, 60); c.fill()
    # bus body: cream interior wall band + floor
    lin(c, 0, 1160, 0, ROOF, [(0, (0.93, 0.92, 0.88)), (1, (0.86, 0.85, 0.80))]); c.rectangle(0, 1160, W, ROOF - 1160); c.fill()
    lin(c, 0, ROOF, 0, H, [(0, (0.80, 0.79, 0.75)), (1, (0.70, 0.69, 0.66))]); c.rectangle(0, ROOF, W, H - ROOF); c.fill()
    c.set_source_rgb(0.30, 0.32, 0.36); c.rectangle(0, FLOOR, W, H - FLOOR); c.fill()
    for i in range(0, W, 60): c.set_source_rgba(1, 1, 1, 0.05); c.rectangle(i, FLOOR, 4, H - FLOOR); c.fill()
    # window pillars + hand straps
    c.set_source_rgb(0.86, 0.85, 0.80); c.rectangle(0, 0, W, 60); c.fill()       # bus ceiling strip
    for px in (0, 345, 700, W):
        c.set_source_rgb(0.86, 0.85, 0.80); c.rectangle(px - 34, 0, 68, 1160); c.fill()
    for x0 in (34, 379, 734):                                                      # rubber window frames
        c.set_source_rgb(0.18, 0.18, 0.20); c.set_line_width(16); rrect(c, x0, 68, 312 if x0 < 700 else 312, 1080, 40); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.18); c.move_to(x0 + 60, 140); c.line_to(x0 + 200, 140 + 300); c.set_line_width(26); c.stroke()
    c.set_source_rgb(0.85, 0.55, 0.15); c.rectangle(0, 1170, W, 14); c.fill()
    for hx in range(120, W, 140):
        c.set_source_rgb(0.25, 0.25, 0.28); c.rectangle(hx - 4, 1184, 8, 60); c.fill(); c.set_source_rgb(0.98, 0.84, 0.25); c.set_line_width(12); c.arc(hx, 1268, 26, 0, TWO_PI); c.stroke()
    # back door (right) with steps, front area (left) with driver seat
    c.set_source_rgb(0.45, 0.55, 0.62); rrect(c, 960, ROOF + 10, 110, FLOOR - ROOF - 10, 10); c.fill()
    c.set_source_rgba(1, 1, 1, 0.35); rrect(c, 975, ROOF + 30, 80, 200, 8); c.fill()
    c.set_source_rgb(0.20, 0.25, 0.32); rrect(c, 20, 1560, 150, 220, 30); c.fill()          # driver seat back
    disc(c, 95, 1500, 46, (0.12, 0.12, 0.15)); c.set_source_rgb(0.92, 0.92, 0.95); c.arc(95, 1480, 48, math.pi, TWO_PI); c.fill()   # driver (cap)
    # seats in the middle
    for sx in (420, 640):
        c.set_source_rgb(0.20, 0.36, 0.58); rrect(c, sx, 1580, 170, 120, 24); c.fill(); rrect(c, sx + 120, 1440, 50, 200, 20); c.fill()
        c.set_source_rgb(0.35, 0.35, 0.38); c.rectangle(sx + 20, 1700, 14, 100); c.fill(); c.rectangle(sx + 136, 1700, 14, 100); c.fill()
    # fare box on a stand by the driver
    c.set_source_rgb(0.35, 0.36, 0.40); c.rectangle(BOXX - 10, 1660, 20, 140); c.fill()
    lin(c, BOXX - 80, 0, BOXX + 80, 0, [(0, (0.55, 0.57, 0.62)), (0.5, (0.78, 0.80, 0.84)), (1, (0.52, 0.54, 0.58))]); rrect(c, BOXX - 80, 1520, 160, 150, 18); c.fill()
    c.set_source_rgb(0.15, 0.15, 0.18); rrect(c, BOXX - 50, 1540, 100, 20, 8); c.fill()
    K.label(c, "FARE BOX", BOXX + 20, 1690, 220)
    # ticket machine by the back door
    c.set_source_rgb(0.35, 0.36, 0.40); c.rectangle(TIX - 8, 1600, 16, 200); c.fill()
    c.set_source_rgb(0.85, 0.30, 0.25); rrect(c, TIX - 60, 1480, 120, 130, 16); c.fill()
    c.set_source_rgb(0.15, 0.15, 0.18); rrect(c, TIX - 36, 1580, 72, 14, 6); c.fill()
    K.label(c, "TICKET", TIX - 60, 1700, 190)
    K.vignette(c, 0.28)

def screen(c, t, hi=-1, flash=0.0):
    """Fare screen: number row + fare row; hi = index to highlight."""
    c.set_source_rgba(0, 0, 0, 0.25); rrect(c, SX + 6, SY + 10, SW, SH, 14); c.fill()
    c.set_source_rgb(0.08, 0.08, 0.10); rrect(c, SX, SY, SW, SH, 14); c.fill()
    cw = SW / 5
    for i in range(5):
        x = SX + cw * i + cw / 2; on = (i == hi)
        if on:
            c.set_source_rgba(*K.GREEN, 0.6 + 0.4 * flash); rrect(c, SX + cw * i + 6, SY + 6, cw - 12, SH - 12, 10); c.fill()
        text(c, str(i + 1), x, SY + 48, 36, (1, 0.85, 0.3) if not on else K.CREAM)
        text(c, FARES[i], x, SY + 100, 34, (1, 0.6, 0.3) if not on else K.CREAM)

def ticket(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-0.12)
    c.set_source_rgba(0, 0, 0, 0.2 * a); rrect(c, -40 + 4, -56 + 6, 80, 112, 8); c.fill()
    c.set_source_rgba(0.98, 0.97, 0.92, a); rrect(c, -40, -56, 80, 112, 8); c.fill(); text(c, "3", 0, 22, 66, K.INK, alpha=a); c.restore()

def coins(c, x, y, n=3):
    for k in range(n): disc(c, x + k * 16, y - k * 6, 22, (0.85, 0.70, 0.30)); disc(c, x + k * 16, y - k * 6, 14, (0.95, 0.82, 0.42))

def scene(c, t):
    S = 0.56
    walk = False; hi = -1; flash = 0.5 + 0.5 * math.sin(t * 7)
    if t < 12.6:
        if t < 2.6: px = lerp(1250, 860, ease(seg(t, 0.4, 2.2))); walk = 0.4 < t < 2.2
        elif t < 8.0: px = 860
        else: px = lerp(860, 330, ease(seg(t, 8.0, 9.6))); walk = 8.0 <= t < 9.6
        hi = 2 if 5.4 <= t < 8.0 else -1
        screen(c, t, hi, flash)
        if 5.4 <= t < 8.0: K.pulse(c, t, 5.4, 8.0, SX, SY, SW, SH, 16, K.GREEN)
        K.person(c, px, FEET, S, bob=math.sin(t * 14) * 6 * walk, coat=(0.93, 0.80, 0.52), hair=(0.30, 0.20, 0.14))
        c.set_source_rgb(0.80, 0.22, 0.20); rrect(c, px + 40 * S, FEET - 540 * S, 70 * S, 230 * S, 26 * S); c.fill()
        if 2.6 <= t < 8.0:                                          # ticket pops out of the machine and into the hand
            k = back(seg(t, 2.7, 3.3)); ticket(c, lerp(TIX, TIX - 70, k), lerp(1595, 1480, k), lerp(0.4, 1.3, k))
        if t >= 8.0:
            ticket(c, px - 40, FEET - 330, 1.0)
            if t > 9.4:                                             # tries to pay now, at the start of the ride
                coins(c, BOXX - 30, 1500 - 30 * abs(math.sin((t - 9.4) * 6)))
                K.drops(c, t, 9.8, BOXX, 1500, (0.9, 0.2, 0.2))
        if t >= 10.6: K.pulse(c, t, 10.6, 12.5, SX, SY, SW, SH, 16, K.RED)
    else:
        u = t - 12.6
        hi = 2 if u > 0.6 else -1
        screen(c, t, hi, flash)
        if 0.6 <= u < 3.0: K.pulse(c, t, 13.2, 15.6, SX, SY, SW, SH, 16, K.GREEN)
        px = 860 if u < 1.0 else lerp(860, 340, ease(seg(u, 1.0, 2.6))); walk = 1.0 <= u < 2.6
        if u > 3.6: px = lerp(340, -240, ease(seg(u, 3.8, 4.8))); walk = u > 3.8
        K.person(c, px, FEET, S, bob=math.sin(t * 14) * 6 * walk, coat=(0.93, 0.80, 0.52), hair=(0.30, 0.20, 0.14))
        c.set_source_rgb(0.80, 0.22, 0.20); rrect(c, px + 40 * S, FEET - 540 * S, 70 * S, 230 * S, 26 * S); c.fill()
        if u < 2.7: ticket(c, px - 40, FEET - 330, 1.0)
        if 2.6 <= u < 3.4:                                          # ticket + coins drop into the box
            k = ease(seg(u, 2.6, 3.2)); ticket(c, lerp(300, BOXX, k), lerp(1470, 1545, k), lerp(1.0, 0.3, k), 1 - k * 0.8)
            coins(c, BOXX - 20, lerp(1440, 1540, k))
        if u > 3.2: K.ring(c, t, 15.9, BOXX, 1580)
    if 12.45 <= t < 12.75:
        c.set_source_rgba(1, 1, 1, 0.85 * (1 - abs((t - 12.6) / 0.15))); c.paint()
    K.ring(c, t, 13.0, W / 2, 660 if K.PLAIN else 520)
    if 10.6 <= t < 12.5: K.stamp(c, t, "DON'T", K.RED, 10.6)
    if t >= 13.0: K.stamp(c, t, "DO THIS", K.GREEN, 13.0)
    K.card(c, t, ["Back door.", "Take a ticket."], 2.8, 5.2, 420)
    K.card(c, t, ["Find your number."], 5.5, 7.9, 420)
    K.card(c, t, ["Don't pay now."], 8.2, 10.4, 420)
    K.card(c, t, ["Pay the fare", "when you get off."], 13.5, 99, 900)

FEET = 1830
K.run(scene, draw_bg, stamps=(10.6, 13.0), dur=18.0, stills=[1.5, 3.4, 6.5, 9.9, 11.2, 13.6, 15.4, 17.4])
