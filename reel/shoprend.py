"""Shopping promo Reel renderer (Ling 20 Dec): animated US vs Japan price cards over our CC street photos,
word-by-word captions with yellow keywords (his reference style), voice from reelkit.voice().
Usage: python3 shoprend.py <slug> [--stills]"""
import json, os, re, sys, subprocess, math
import numpy as np, cv2, cairocffi as cairo

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
W, H, FPS = 1080, 1920, 30
IMG = os.path.join(ROOT, "site", "shopping-guide", "branded-luxury", "img")
YEL, WHITE, RED, GREEN, GREY = (1, .82, .25), (1, 1, 1), (.93, .29, .21), (.31, .78, .54), (.66, .62, .56)

def ease(x): x = max(0., min(1., x)); return 1 - (1 - x) ** 3
def pop(x): x = max(0., min(1., x)); return 1 + 0.18 * math.sin(math.pi * x) * (1 - x) if x < 1 else 1

def load_bg(name):
    im = cv2.imread(os.path.join(IMG, name))
    h, w = im.shape[:2]; s = max(W / w, H / h) * 1.12
    im = cv2.resize(im, (int(w * s), int(h * s)), interpolation=cv2.INTER_AREA)
    return im

def bg_frame(im, t, dur, dirn=1):
    h, w = im.shape[:2]; k = 1 + 0.06 * (t / max(dur, .1)) if dirn > 0 else 1.06 - 0.06 * (t / max(dur, .1))
    cx, cy = w / 2, h / 2
    M = np.float32([[k, 0, W / 2 - cx * k], [0, k, H / 2 - cy * k]])
    out = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return cv2.addWeighted(out, 0.42, np.zeros_like(out), 0.58, 0)

class VidBG:
    """Video-background mode (20 Dec, VIRAL SHOPPING CHECKLIST #2): spec "bg_videos" = one reel/air clip per scene
    (hook, k1.., cta, in scene order; loops if a scene is longer), cover-cropped to 9:16, slow zoom, darkened."""
    def __init__(self, names, dim=0.5):
        self.names, self.dim, self.caps = names, dim, {}
    def frame(self, idx, lt):
        name = self.names[idx % len(self.names)]
        cap, last = self.caps.get(name, (None, -9))
        if cap is None: cap = cv2.VideoCapture(os.path.join(HERE, "air", name))
        fps = cap.get(cv2.CAP_PROP_FPS) or 30; n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 1)
        want = int(lt * fps) % max(n - 1, 1)
        if want != last + 1: cap.set(cv2.CAP_PROP_POS_FRAMES, want)
        ok, im = cap.read()
        if not ok: cap.set(cv2.CAP_PROP_POS_FRAMES, 0); ok, im = cap.read(); want = 0
        self.caps[name] = (cap, want)
        h, w = im.shape[:2]; k = max(W / w, H / h) * (1.02 + 0.03 * min(lt / 4, 1))
        im = cv2.resize(im, (int(w * k) + 1, int(h * k) + 1), interpolation=cv2.INTER_LINEAR)
        y0, x0 = (im.shape[0] - H) // 2, (im.shape[1] - W) // 2
        im = im[y0:y0 + H, x0:x0 + W]
        return cv2.addWeighted(im, self.dim, np.zeros_like(im), 1 - self.dim, 0)

def font(ctx, size, weight="ExtraBold"):
    ctx.select_font_face("Inter " + weight if weight != "Regular" else "Inter", cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if weight != "Regular" else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)

def text(ctx, s, x, y, size, col=WHITE, weight="ExtraBold", anchor="l", stroke=0, alpha=1):
    font(ctx, size, weight); e = ctx.text_extents(s)
    if anchor == "c": x -= e[4] / 2
    elif anchor == "r": x -= e[4]
    ctx.move_to(x, y); ctx.text_path(s)
    if stroke: ctx.set_source_rgba(0, 0, 0, .85 * alpha); ctx.set_line_width(stroke); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
    ctx.set_source_rgba(*col, alpha); ctx.fill()
    return e[4]

def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()

def usd(n): return "$" + f"{round(n):,}"

def wrap(ctx, s, size, maxw, weight="ExtraBold"):
    font(ctx, size, weight); out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if ctx.text_extents(t)[4] > maxw and cur: out.append(cur); cur = w
        else: cur = t
    return out + ([cur] if cur else [])

def draw_item(ctx, it, n, tot, t, rate):
    b, name, yen, us = it; jp = yen / rate; pct = round((us - jp) / us * 100)
    a = ease(t / .35)
    ctx.save(); ctx.translate(0, 60 * (1 - a))
    x0, y0, cw, ch = 70, 430, W - 140, 880
    rrect(ctx, x0, y0, cw, ch, 44); ctx.set_source_rgba(.08, .07, .06, .78 * a); ctx.fill()
    text(ctx, f"{n}/{tot}", x0 + 50, y0 + 92, 40, YEL, alpha=a)
    text(ctx, b.upper(), x0 + 50, y0 + 170, 40, GREY, "Bold", alpha=a)
    yy = y0 + 250
    for ln in wrap(ctx, name, 64, cw - 100)[:2]:
        text(ctx, ln, x0 + 50, yy, 64, WHITE, alpha=a); yy += 76
    bx, bw = x0 + 50, cw - 100 - 210
    for k, (lab, val, col, d) in enumerate([("US PRICE", us, GREY, .25), ("JAPAN PRICE", jp, RED, .55)]):
        by = y0 + 450 + k * 120
        text(ctx, lab, bx, by - 16, 30, (.85, .82, .77), "Bold", alpha=a)
        g = ease((t - d) / .5); ww = bw * (val / us) * g
        if ww > 2: rrect(ctx, bx, by, ww, 56, 12); ctx.set_source_rgba(*col, a); ctx.fill()
        if g > .05: text(ctx, usd(val), bx + ww + 18, by + 44, 46, WHITE, alpha=min(a, g * 1.5))
    # the saving: a big green pill under the bars
    g = (t - .75) / .4
    if g > 0:
        sc_ = pop(g); al = min(1, g * 2)
        ctx.save(); ctx.translate(x0 + cw / 2, y0 + 765); ctx.scale(sc_, sc_)
        rrect(ctx, -(cw - 100) / 2, -62, cw - 100, 116, 58); ctx.set_source_rgba(*GREEN, al); ctx.fill()
        text(ctx, f"{pct}% LESS IN JAPAN", 0, 24, 66, WHITE, anchor="c", alpha=al); ctx.restore()
    ctx.restore()

def draw_cat(ctx, it, n, tot, t):
    """Ling 20 Dec 13:50: no SKU names in Reels, only a general category + brands + the best saving in the free guide."""
    a = ease(t / .35)
    ctx.save(); ctx.translate(0, 60 * (1 - a))
    x0, y0, cw, ch = 70, 470, W - 140, 760
    rrect(ctx, x0, y0, cw, ch, 44); ctx.set_source_rgba(.08, .07, .06, .78 * a); ctx.fill()
    text(ctx, f"{n}/{tot}", x0 + 50, y0 + 92, 40, YEL, alpha=a)
    text(ctx, it["cat"], x0 + 50, y0 + 215, 104, WHITE, alpha=a)
    yy = y0 + 300
    for ln in wrap(ctx, it["brands"], 44, cw - 100, "Bold")[:2]:
        text(ctx, ln, x0 + 50, yy, 44, GREY, "Bold", alpha=a); yy += 58
    g = (t - .45) / .4
    if g > 0:
        sc_ = pop(g); al = min(1, g * 2)
        ctx.save(); ctx.translate(x0 + cw / 2, y0 + 520); ctx.scale(sc_, sc_)
        rrect(ctx, -(cw - 100) / 2, -66, cw - 100, 124, 62); ctx.set_source_rgba(*GREEN, al); ctx.fill()
        text(ctx, it["big"], 0, 26, 70, WHITE, anchor="c", alpha=al); ctx.restore()
    g2 = (t - .8) / .4
    if g2 > 0 and it.get("small"):
        text(ctx, it["small"], x0 + cw / 2, y0 + 668, 46, YEL, "Bold", anchor="c", alpha=min(a, g2 * 2))
    ctx.restore()

def _groups(words):
    """Chunks of up to 3 words that never cross a sentence end."""
    gs, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        if len(cur) == 3 or re.search(r"[.?!]$", w["w"]): gs.append(cur); cur = []
    if cur: gs.append(cur)
    return gs

def caption(ctx, words, t):
    """Up to 3 words at a time, the spoken word pops; numbers, $ and CAPS words in yellow."""
    cur = [i for i, w in enumerate(words) if w["s"] <= t < w["e"] + 0.25]
    if not cur: return
    i = cur[-1]
    if not hasattr(caption, "_g") or caption._n != len(words): caption._g = _groups(words); caption._n = len(words)
    grp = next(g for g in caption._g if i in g)
    font(ctx, 78); sp = ctx.text_extents("a a")[4] - ctx.text_extents("aa")[4]
    sizes = [78 * (1.0 + (0.08 * pop((t - words[j]["s"]) / .2) if j == i else 0)) for j in grp]
    advs = []
    for j, s_ in zip(grp, sizes):
        font(ctx, s_); advs.append(ctx.text_extents(words[j]["w"])[4])
    x = W / 2 - (sum(advs) + sp * (len(grp) - 1)) / 2; y = 1640
    for j, s_, a_ in zip(grp, sizes, advs):
        w = words[j]["w"]
        col = YEL if re.search(r"[\d$%]", w) or (w.strip(".,!?").isupper() and len(w) > 2) else WHITE
        text(ctx, w, x, y, s_, col, stroke=14); x += a_ + sp

def render(slug, stills=False):
    sp = json.load(open(os.path.join(HERE, "specs", slug + ".json")))
    wd = os.path.join(HERE, "work", sp.get("work", slug)) + "/"
    tj = json.load(open(wd + "timing.json"))
    rate = sp.get("rate", 161.5); items = sp["items"]
    vbg = VidBG(sp["bg_videos"], sp.get("bg_dim", 0.5)) if sp.get("bg_videos") else None
    bgs = [] if vbg else [load_bg(n) for n in sp.get("bgs", ["ginza.jpg", "shinsaibashi-gate.jpg", "midosuji.jpg", "ginza-lights.jpg", "shinsaibashi-night.jpg", "shinsaibashi-day.jpg"])]
    sc = {s["id"]: s for s in tj["scenes"]}; order = [s["id"] for s in tj["scenes"]]
    end = tj["end"] + 0.6; N = int(end * FPS)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    shots = [sc[k]["start"] + .9 for k in order] if stills else None
    if not stills:
        tmp = wd + slug + ".tmp.mp4"
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "warning", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                               "-i", wd + "voice.wav", "-stream_loop", "-1", "-i", os.path.join(HERE, "music", sp.get("music", "m_tokyostroll.mp3")),
                               "-filter_complex", "[2:a]volume=0.12,afade=t=out:st=%.2f:d=0.6[m];[1:a]apad[v];[v][m]amix=inputs=2:duration=first:dropout_transition=0,volume=2[a]" % (end - .7),
                               "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
                               "-c:a", "aac", "-b:a", "160k", "-t", "%.3f" % end, "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    frames = [int(x * FPS) for x in shots] if stills else range(N)
    out_stills = []
    for f in frames:
        t = f / FPS
        cid = next((k for k in reversed(order) if sc[k]["start"] <= t), order[0]); s0 = sc[cid]["start"]; idx = order.index(cid)
        if vbg: bg = vbg.frame(idx, t - s0)
        else: bg = bg_frame(bgs[idx % len(bgs)], t - s0, sc[cid]["end"] - s0 + .3, 1 if idx % 2 == 0 else -1)
        if t - s0 < .18 and idx > 0 and not vbg:   # quick cut flash between scenes
            prev = bg_frame(bgs[(idx - 1) % len(bgs)], sc[order[idx - 1]]["end"] - sc[order[idx - 1]]["start"], 9, 1)
            bg = cv2.addWeighted(prev, 1 - (t - s0) / .18, bg, (t - s0) / .18, 0)
        rgba = cv2.cvtColor(bg, cv2.COLOR_BGR2BGRA)
        surf_data = np.ndarray((H, W, 4), np.uint8, buffer=surf.get_data()); surf_data[:] = rgba
        ctx = cairo.Context(surf); lt = t - s0
        # top tag
        rrect(ctx, 70, 120, 520, 64, 32); ctx.set_source_rgba(0, 0, 0, .55); ctx.fill()
        text(ctx, "JAPAN BY STATION · SHOPPING", 100, 163, 28, WHITE, "Bold")
        if cid == "hook":
            a = 1.0 if sp.get("hook_instant") else ease(lt / .3); y = sp.get("hook_y", 700)
            hl = sp.get("hook_lines") or [["5 things", 0, 150], ["way cheaper", 1, 150], ["in Japan", 0, 150]]   # [text, yellow?, size]
            for ln, yel, sz in hl:
                text(ctx, ln, W / 2, y + 40 * (1 - a), sz * (0.9 + .1 * a), YEL if yel else WHITE, anchor="c", stroke=16, alpha=a); y += int(sz * 1.17)
            text(ctx, sp.get("hook_sub", "than in the US"), W / 2, y + 10, 66, WHITE, "Bold", anchor="c", stroke=10, alpha=a)
        elif cid.startswith("k"):
            k = int(cid[1:]) - 1
            if k < len(items):
                if isinstance(items[k], dict): draw_cat(ctx, items[k], k + 1, len(items), lt)
                else: draw_item(ctx, items[k], k + 1, len(items), lt, rate)
        elif cid == "refund":
            a = ease(lt / .3); s = pop((lt - .1) / .4)
            text(ctx, "+9%", W / 2, 900, 300 * s, GREEN, anchor="c", stroke=18, alpha=a)
            text(ctx, "tax refund", W / 2, 1040, 96, WHITE, anchor="c", stroke=14, alpha=a)
            text(ctx, "on top of the lower price", W / 2, 1130, 54, WHITE, "Bold", anchor="c", stroke=10, alpha=a)
        elif cid == "cta":
            a = ease(lt / .3)
            ph = getattr(render, "_ph", None)
            if ph is None:
                p = cv2.imread(os.path.join(IMG, "free-cover.jpg")); p = cv2.resize(p, (380, int(380 * p.shape[0] / p.shape[1])), interpolation=cv2.INTER_AREA)
                render._ph = ph = cv2.cvtColor(p, cv2.COLOR_BGR2BGRA)
            ps = cairo.ImageSurface.create_for_data(bytearray(ph.tobytes()), cairo.FORMAT_ARGB32, ph.shape[1], ph.shape[0])
            ctx.save(); ctx.translate(W / 2 - 190, 330 + 80 * (1 - a)); ctx.rotate(-.04)
            rrect(ctx, -10, -10, 400, ph.shape[0] + 20, 34); ctx.set_source_rgba(.1, .1, .1, a); ctx.fill()
            rrect(ctx, 0, 0, 380, ph.shape[0], 26); ctx.clip(); ctx.set_source_surface(ps, 0, 0); ctx.paint_with_alpha(a); ctx.restore()
            g = (lt - .3) / .35
            if g > 0:
                ctx.save(); ctx.translate(W / 2, 1290); s = pop(g); ctx.scale(s, s)
                rrect(ctx, -330, -80, 660, 130, 30); ctx.set_source_rgba(*YEL, 1); ctx.fill()
                text(ctx, "Comment DM", 0, 22, 80, (.1, .08, .05), anchor="c"); ctx.restore()
                text(ctx, "for our FREE guide:", W / 2, 1420, 54, WHITE, "Bold", anchor="c", stroke=10, alpha=min(1, g * 2))
                text(ctx, "50 Things Cheaper in Japan", W / 2, 1495, 58, YEL, anchor="c", stroke=10, alpha=min(1, g * 2))
        if cid not in ("hook",): caption(ctx, tj["words"], t)
        surf.flush()
        buf = np.ndarray((H, W, 4), np.uint8, buffer=surf.get_data())
        if stills: out_stills.append(buf[:, :, :3].copy())
        else: ff.stdin.write(buf.tobytes())
    if stills:
        sm = [cv2.resize(x, (270, 480), interpolation=cv2.INTER_AREA) for x in out_stills]
        rows = [np.hstack(sm[i:i + 4] + [np.zeros_like(sm[0])] * (4 - len(sm[i:i + 4]))) for i in range(0, len(sm), 4)]
        cv2.imwrite(wd + "stills.jpg", np.vstack(rows)); print(wd + "stills.jpg")
    else:
        ff.stdin.close(); ff.wait()
        if ff.returncode == 0:
            os.makedirs(os.path.join(HERE, "out"), exist_ok=True); os.replace(tmp, os.path.join(HERE, "out", slug + ".mp4"))
            print(os.path.join(HERE, "out", slug + ".mp4"))

if __name__ == "__main__":
    render(sys.argv[1], "--stills" in sys.argv)
