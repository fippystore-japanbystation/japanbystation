"""cutkit: shared parts for Japan by Station's code-drawn DO / DON'T cutaways (our own flat paper-cut look).

Ling 23 Dec: B-roll stays the main body of a Reel; a cutaway only shows the small action footage can't show.
Look: no outlines, soft shadows, textured set (speckled wall, wood grain, lamp glow, vignette, film grain), small
props, cream / navy / our red and green, Poppins. Stamps say DON'T (red) and DO THIS (green) and land with a
shake + flash (sound comes from the Reel spec: "sfx": [[t, "stamp_no"], [t, "stamp_yes"]]).

A topic file (see cutaway_kushikatsu.py for a full hand-made example, cutaway_template.py for the kit way):

    import cutkit as K
    def draw_bg(c): ...            # static set, drawn once
    def scene(c, t): ...           # everything that moves at scene time t (seconds)
    K.run(scene, draw_bg, stamps=(10.6, 13.0), dur=18.0, stills=[1, 4, 8, 11, 14, 17])

CLI of every topic file:
    python3 cutaway_x.py out.mp4                 full preview with teaching cards
    python3 cutaway_x.py x --stills              /tmp/cut_<i>.png contact frames (look at them before rendering)
    python3 cutaway_x.py --plain --seg t0 t1 dur out.mp4     one beat stretched to a Reel slot, no cards
    python3 cutaway_x.py --plain --pw "l0:t0,l1:t1,..." out.mp4   piecewise local->scene time (from fit())
"""
import sys, math, random, subprocess
import cairocffi as cairo

W, H, FPS = 1080, 1920, 30
INK = (0.09, 0.14, 0.12); RED = (0.784, 0.063, 0.180); GREEN = (0.11, 0.48, 0.29); CREAM = (0.98, 0.97, 0.95)
NAVY = (0.11, 0.17, 0.27); SKIN = (0.95, 0.78, 0.63); WOOD = (0.72, 0.5, 0.3)
PLAIN = '--plain' in sys.argv      # no teaching cards (reelkit's pop captions carry the words); stamps stay
TWO_PI = 2 * math.pi

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def seg(t, a, b): return clamp((t - a) / (b - a))
def ease(x): return x * x * (3 - 2 * x)
def back(x):
    c = 1.70158; x -= 1; return 1 + (c + 1) * x ** 3 + c * x ** 2
def lerp(a, b, x): return a + (b - a) * x

def rrect(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()

def text(c, s, x, y, size, col=INK, center=True, alpha=1.0):
    c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    xb, yb, w, h, xa, ya = c.text_extents(s)
    c.move_to(x - (w / 2 + xb if center else 0), y); c.set_source_rgba(*col, alpha); c.show_text(s)
    return w

def shadow(c, x, y, w, h, r, a=0.16):
    c.set_source_rgba(0, 0, 0, a); rrect(c, x + 8, y + 14, w, h, r); c.fill()

def lin(c, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, col in stops: g.add_color_stop_rgba(o, *(col if len(col) == 4 else tuple(col) + (1,)))
    c.set_source(g)

def disc(c, x, y, r, col, a=1.0):
    c.set_source_rgba(*col, a); c.arc(x, y, r, 0, TWO_PI); c.fill()

# ---------- set dressing (call inside draw_bg) ----------
def wall(c, y1=1240, top=(0.93, 0.87, 0.78), bottom=(0.97, 0.93, 0.87), seed=7):
    """Plaster wall with speckle from y 0 to y1."""
    rnd = random.Random(seed); lin(c, 0, 0, 0, y1, [(0, top), (1, bottom)]); c.rectangle(0, 0, W, y1); c.fill()
    for _ in range(2600):
        x, y = rnd.uniform(0, W), rnd.uniform(0, y1)
        c.set_source_rgba(*((0.45, 0.33, 0.2) if rnd.random() < 0.6 else (1, 1, 1)), rnd.uniform(0.02, 0.07)); c.arc(x, y, rnd.uniform(1.5, 5), 0, TWO_PI); c.fill()

def wood(c, y0, y1=H, top=(0.76, 0.54, 0.33), bottom=(0.62, 0.42, 0.25), edge=True, seed=11):
    """Wood surface (counter, floor, table) with grain; `edge` adds the lit front lip."""
    rnd = random.Random(seed); lin(c, 0, y0, 0, y1, [(0, top), (1, bottom)]); c.rectangle(0, y0, W, y1 - y0); c.fill()
    for _ in range(int(46 * (y1 - y0) / 680)):
        y = rnd.uniform(y0 + 50, y1); x = rnd.uniform(-200, W); L = rnd.uniform(260, 900); wob = rnd.uniform(-14, 14)
        c.set_source_rgba(0.36, 0.22, 0.12, rnd.uniform(0.08, 0.20)); c.set_line_width(rnd.uniform(2, 5))
        c.move_to(x, y); c.curve_to(x + L * .3, y + wob, x + L * .6, y - wob, x + L, y + wob * .4); c.stroke()
    if edge:
        lin(c, 0, y0, 0, y0 + 44, [(0, (0.90, 0.71, 0.48)), (1, (0.78, 0.57, 0.36))]); c.rectangle(0, y0, W, 44); c.fill()
        c.set_source_rgba(1, 1, 1, 0.35); c.rectangle(0, y0, W, 5); c.fill(); c.set_source_rgba(0, 0, 0, 0.16); c.rectangle(0, y0 + 44, W, 8); c.fill()

def panels(c, y0, y1, step=135, top=(0.60, 0.40, 0.24), bottom=(0.50, 0.32, 0.19)):
    """Vertical wooden wall panels (wainscot) between y0 and y1."""
    lin(c, 0, y0, 0, y1, [(0, top), (1, bottom)]); c.rectangle(0, y0, W, y1 - y0); c.fill()
    for x in range(0, W, step):
        c.set_source_rgba(0, 0, 0, 0.16); c.rectangle(x, y0, 5, y1 - y0); c.fill(); c.set_source_rgba(1, 1, 1, 0.07); c.rectangle(x + 5, y0, 4, y1 - y0); c.fill()

def glow(c, x, y, r=560, col=(1, 0.86, 0.55), a=0.30):
    g = cairo.RadialGradient(x, y, 20, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.paint()

def vignette(c, a=0.32):
    g = cairo.RadialGradient(W / 2, H / 2, 600, W / 2, H / 2, 1250); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.15, 0.08, 0.02, a); c.set_source(g); c.paint()

def label(c, s, x, y, w=220):
    """Small cream name tag for a prop. Keep labels BELOW props: pop captions sit around y 1200-1330."""
    c.set_source_rgba(0, 0, 0, 0.18); rrect(c, x - w / 2 + 4, y + 6, w, 64, 14); c.fill()
    c.set_source_rgb(*CREAM); rrect(c, x - w / 2, y, w, 64, 14); c.fill(); text(c, s, x, y + 46, 36)

# ---------- actors ----------
def hand(c, x, y, ang, sleeve=NAVY, skin=SKIN):
    """Sleeve + mitten hand; x,y = grip point, the arm runs away along +y of the rotated frame."""
    c.save(); c.translate(x, y); c.rotate(ang)
    c.set_source_rgba(0, 0, 0, 0.15); rrect(c, -95 + 10, -40 + 16, 190, 900, 80); c.fill()
    c.set_source_rgb(*sleeve); rrect(c, -95, 60, 190, 800, 70); c.fill()
    c.set_source_rgb(0.96, 0.94, 0.90); rrect(c, -100, 60, 200, 46, 20); c.fill()
    c.set_source_rgb(*skin); rrect(c, -84, -70, 168, 170, 70); c.fill()
    c.set_source_rgb(skin[0] - 0.04, skin[1] - 0.06, skin[2] - 0.06); rrect(c, -108, -20, 70, 96, 34); c.fill()
    c.restore()

def person(c, x, y, s=1.0, coat=NAVY, skin=SKIN, hair=(0.16, 0.12, 0.10), bob=0.0, face=False):
    """Simple faceless standing figure (head, body, legs), feet at x,y. Our look: no outlines, no facial features."""
    c.save(); c.translate(x, y + bob); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.16); c.save(); c.scale(1, 0.25); c.arc(0, 0, 120, 0, TWO_PI); c.restore(); c.fill()
    c.set_source_rgb(0.18, 0.20, 0.25); rrect(c, -62, -250, 54, 250, 22); c.fill(); rrect(c, 8, -250, 54, 250, 22); c.fill()
    c.set_source_rgb(*coat); rrect(c, -100, -560, 200, 340, 70); c.fill()
    c.set_source_rgb(*skin); c.arc(0, -640, 78, 0, TWO_PI); c.fill()
    c.set_source_rgb(*hair); c.arc(0, -668, 80, math.pi, TWO_PI); c.fill()
    c.restore()

# ---------- effects ----------
def drops(c, t, t0, x, y, col=(0.26, 0.13, 0.08)):
    for vx, vy in [(-150, -330), (-60, -420), (70, -400), (160, -300), (10, -470)]:
        p = seg(t, t0, t0 + 0.5)
        if 0 < p < 1: c.set_source_rgba(*col, 1 - p); c.arc(x + vx * p, y + vy * p + 520 * p * p, 13 * (1 - 0.4 * p), 0, TWO_PI); c.fill()

def ring(c, t, t0, x, y, col=GREEN, dur=0.8):
    if t0 <= t < t0 + dur:
        c.new_path(); p = seg(t, t0, t0 + dur); c.set_source_rgba(*col, 0.5 * (1 - p)); c.set_line_width(18 * (1 - p) + 2); c.arc(x, y, 260 + 320 * ease(p), 0, TWO_PI); c.stroke()

def pulse(c, t, t0, t1, x, y, w, h, r=44, col=RED):
    """Attention frame pulsing around a prop while its sentence is spoken."""
    if not (t0 <= t < t1): return
    for i in range(2):
        ph = ((t - t0) * 0.9 + i * 0.5) % 1
        c.set_source_rgba(*col, 0.55 * (1 - ph)); c.set_line_width(12); rrect(c, x - 30 * ph - 8, y - 30 * ph - 8, w + 60 * ph + 16, h + 60 * ph + 16, r + 20 * ph); c.stroke()

def steam(c, t, x, y, n=3, gap=150):
    for i in range(n):
        ph = (t * 0.45 + i / n) % 1
        c.set_source_rgba(1, 1, 1, 0.20 * math.sin(ph * math.pi)); c.arc(x + i * gap + math.sin(t * 2 + i) * 14, y - ph * 170, 22 + 16 * ph, 0, TWO_PI); c.fill()

def stamp(c, t, word, col, t0, y=None):
    """DON'T / DO THIS: slams in from 2.6x with a tilt. Put t0 in run(stamps=...) so the shake + flash fire too."""
    if t < t0: return
    y = (660 if PLAIN else 520) if y is None else y
    p = seg(t, t0, t0 + 0.22); s = lerp(2.6, 1.0, ease(p)); a = clamp(p * 2)
    c.save(); c.translate(W / 2, y); c.rotate(math.radians(-7)); c.scale(s, s)
    c.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(150)
    w = c.text_extents(word)[2] + 120
    c.set_source_rgba(0, 0, 0, 0.22 * a); rrect(c, -w / 2 + 10, -120 + 18, w, 220, 34); c.fill()
    c.set_source_rgba(*CREAM, a); rrect(c, -w / 2, -120, w, 220, 34); c.fill()
    c.set_source_rgba(*col, a); c.set_line_width(14); rrect(c, -w / 2 + 16, -104, w - 32, 188, 24); c.stroke()
    text(c, word, 0, 44, 150, col, alpha=a); c.restore()

def card(c, t, lines, t0, t1, y, tag=None, tagcol=GREEN):
    """Teaching card for the standalone preview (hidden with --plain): ≤ 2 lines of ≤ 5 words, optional STEP tag."""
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

# ---------- render ----------
def _grain():
    import numpy as np
    n = np.random.default_rng(3).integers(0, 256, (H // 2, W // 2), dtype=np.uint8)
    a = np.zeros((H // 2, W // 2, 4), dtype=np.uint8); v = (n.astype(np.uint16) * 22 // 255).astype(np.uint8)
    a[..., 0] = v; a[..., 1] = v; a[..., 2] = v; a[..., 3] = 22
    buf = bytearray(a.tobytes()); return cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, W // 2, H // 2, (W // 2) * 4), buf

def run(scene, draw_bg, stamps=(), dur=18.0, stills=None):
    """Handle the CLI. scene(c, t) draws the moving parts over the cached draw_bg(c) set."""
    bg = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); draw_bg(cairo.Context(bg)); gr = _grain()
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    def frame(t):
        k = max([(1 - (t - s0) / 0.45) if s0 <= t < s0 + 0.45 else 0 for s0 in stamps] or [0])   # shake + punch-in when a stamp lands
        c.save()
        if k > 0:
            z = 1 + 0.035 * k; c.translate(W / 2 + math.sin(t * 95) * 16 * k, H / 2 + math.cos(t * 83) * 12 * k); c.scale(z, z); c.translate(-W / 2, -H / 2)
        c.set_source_surface(bg, 0, 0); c.paint(); scene(c, t); c.restore()
        if k > 0.55: c.set_source_rgba(1, 1, 1, 0.55 * (k - 0.55) / 0.45); c.paint()
        c.save(); c.scale(2, 2); c.set_source_surface(gr[0], 0, 0); c.get_source().set_filter(cairo.FILTER_NEAREST); c.paint(); c.restore()
        surf.flush()
    def encode(out, tmap, d):
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + ".tmp.mp4"], stdin=subprocess.PIPE)
        for f in range(int(round(d * FPS))): frame(tmap(f / FPS)); ff.stdin.write(bytes(surf.get_data()))
        ff.stdin.close()
        if ff.wait() == 0:
            import os; os.replace(out + ".tmp.mp4", out)
    a = sys.argv
    if "--stills" in a:
        for i, t in enumerate(stills or [dur * (k + 0.5) / 8 for k in range(8)]): frame(t); surf.write_to_png(f"/tmp/cut_{i}.png")
        return
    if "--seg" in a:
        i = a.index("--seg"); t0, t1, d = map(float, a[i + 1:i + 4]); return encode(a[i + 4], lambda x: t0 + (t1 - t0) * min(1.0, x / d), d + 0.25)
    if "--pw" in a:
        i = a.index("--pw"); pts = [tuple(map(float, x.split(":"))) for x in a[i + 1].split(",")]
        def tm(x):
            for (l0, t0), (l1, t1) in zip(pts, pts[1:]):
                if l1 > l0 and l0 <= x <= l1: return t0 + (t1 - t0) * (x - l0) / (l1 - l0)
            return pts[-1][1]
        return encode(a[i + 2], tm, pts[-1][0] + 0.25)
    encode(a[1] if len(a) > 1 and not a[1].startswith("--") else "cutaway.mp4", lambda x: x, dur)

# ---------- fitting a cutaway to a Reel's voice (run from reel/, after reelkit.voice) ----------
def slots(tj, i):
    """[(start, length)] of the clips reelkit will use in scene i (ceil(scene s / 2.5) clips, each ≤ 4 s)."""
    sc = tj["scenes"]; END = round(tj["end"] + 1.0, 2)
    a = 0 if i == 0 else sc[i]["start"] - 0.1; b = END if i == len(sc) - 1 else sc[i + 1]["start"] - 0.1
    n = max(int(math.ceil((b - a) / 4.0)), int(math.ceil((b - a) / 2.5))); return [(a + k * (b - a) / n, (b - a) / n) for k in range(n)]

def amap(anch, t):
    """anch = [(absolute Reel time, scene time), ...] sorted; piecewise-linear, clamped."""
    if t <= anch[0][0]: return anch[0][1]
    for (a0, t0), (a1, t1) in zip(anch, anch[1:]):
        if a0 <= t <= a1: return t0 + (t1 - t0) * (t - a0) / (a1 - a0) if a1 > a0 else t1
    return anch[-1][1]

def pw(anch, s0, d):
    """--pw string for the slot starting at absolute time s0 and lasting d."""
    n = int(d / 0.1) + 1; return ",".join(f"{min(d, k * 0.1):.2f}:{amap(anch, s0 + min(d, k * 0.1)):.3f}" for k in range(n + 1))

def when(anch, at):
    """Absolute Reel time at which the animation reaches scene time `at` (for spec "sfx")."""
    for (a0, t0), (a1, t1) in zip(anch, anch[1:]):
        if t1 > t0 and t0 <= at <= t1: return a0 + (a1 - a0) * (at - t0) / (t1 - t0)
