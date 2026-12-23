# Code-drawn animated cutaway (our own flat "paper cut" look, no outlines) for the wrongway format.
# Sample: kushikatsu, no second dip. Ling 23 Dec 17:19: our own style, B-roll stays the base, never a copy of
# another account's full animation. Usage: python3 reel/cutaway_kushikatsu.py out.mp4 [--stills]
import sys, math, subprocess
import cairocffi as cairo

W, H, FPS, DUR = 1080, 1920, 30, 18.0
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

def scene(c, t):
    global BG_NOW
    wall = (0.957, 0.914, 0.847); BG_NOW = wall
    c.set_source_rgb(*wall); c.paint()
    # noren curtain strips at the top
    for i in range(5):
        c.set_source_rgb(0.11, 0.17, 0.27); rrect(c, 40 + i * 205, -30, 180, 250, 24); c.fill()
    c.set_source_rgb(0.72, 0.5, 0.3); c.rectangle(0, 1240, W, 680); c.fill()                   # counter
    c.set_source_rgb(0.80, 0.59, 0.37); c.rectangle(0, 1240, W, 36); c.fill()
    # sauce tray
    tx, ty, tw, th = 90, 1330, 520, 330
    shadow(c, tx, ty, tw, th, 40); c.set_source_rgb(0.80, 0.82, 0.84); rrect(c, tx, ty, tw, th, 40); c.fill()
    c.set_source_rgb(0.26, 0.13, 0.08); rrect(c, tx + 28, ty + 28, tw - 56, th - 56, 26); c.fill()
    c.set_source_rgba(1, 1, 1, 0.12); rrect(c, tx + 60, ty + 56, 170, 26, 13); c.fill()
    c.set_source_rgb(*CREAM); rrect(c, tx + 150, ty - 74, 220, 64, 14); c.fill(); text(c, "SAUCE", tx + 260, ty - 28, 38)
    # cabbage bowl
    bx, by = 830, 1500
    c.set_source_rgba(0, 0, 0, 0.16); c.arc(bx + 8, by + 30, 190, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(0.95, 0.94, 0.92); c.arc(bx, by, 190, 0, 2 * math.pi); c.fill()
    for i, (dx, dy, r, g) in enumerate([(-60, -30, 96, .62), (50, -50, 100, .70), (0, 40, 104, .66), (-80, 50, 74, .74), (84, 40, 78, .60)]):
        c.set_source_rgb(0.55, g, 0.36); c.arc(bx + dx, by + dy, r, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*CREAM); rrect(c, bx - 120, by - 290, 240, 64, 14); c.fill(); text(c, "CABBAGE", bx, by - 244, 36)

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
        p = seg(t, 13.0, 13.8); c.set_source_rgba(*GREEN, 0.5 * (1 - p)); c.set_line_width(18 * (1 - p) + 2); c.arc(W / 2, 520, 260 + 320 * ease(p), 0, 2 * math.pi); c.stroke()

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
        stamp("DON'T", RED, 10.6, 520); card(["Never dip again.", "Your mouth touched it."], 11.0, 12.6, 830)
    if t >= 13.0:
        stamp("DO THIS", GREEN, 13.0, 520)
        card(["Need more sauce?"], 13.4, 14.9, 1790); card(["Scoop it with cabbage.", "Pour it on."], 15.0, 99, 1800)

def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "cutaway.mp4"
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if "--stills" in sys.argv:
        for i, t in enumerate([1.5, 3.6, 6.2, 9.2, 11.6, 14.2, 15.2, 17.0]):
            scene(c, t); surf.write_to_png(f"/tmp/cut_{i}.png")
        return
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + ".tmp.mp4"], stdin=subprocess.PIPE)
    for f in range(int(DUR * FPS)):
        scene(c, f / FPS); surf.flush(); ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close()
    if ff.wait() == 0:
        import os; os.replace(out + ".tmp.mp4", out)

main()
