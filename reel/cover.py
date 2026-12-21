"""Japan by Station Reel cover: same layout every time.
usage: python3 cover.py <video> <time> "<title line 1>|<line 2>" "<CATEGORY>" <color> <KEYWORD> <out.jpg>
Safe zone: everything important sits inside the centre 1080x1440 (profile grid crop is 3:4)."""
import sys, subprocess, io
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
W, H = 1080, 1920
import os as _os
FD = "/usr/share/fonts/truetype/google-fonts/" if _os.path.exists("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf") else _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "fonts") + "/"
def F(s, w="Bold"): return ImageFont.truetype(FD + f"Poppins-{w}.ttf", s)
INK = (59, 48, 96); CREAM = (255, 250, 243); WHITE = (255, 255, 255); STROKE = (40, 28, 70)
COL = {"coral": (255, 125, 94), "mint": (51, 195, 161), "sky": (90, 174, 255), "sun": (255, 194, 61), "lilac": (168, 139, 255), "pink": (255, 141, 182)}

def wrap(title, maxw=940, big=120, small=96, maxlines=4):
    """Ling 21 Dec 16:29 "Font is getting small!": long cover titles used to shrink to ~60 px on one line.
    Now each "|" line that doesn't fit is split, so the font stays BIG (120 → never under 96 px), up to 4 lines.
    The writer's own line breaks are kept; [brackets] (yellow key words) survive the split."""
    def toks(line, emph):
        out = []
        for part in line.split():
            if part.startswith("["): emph = True
            out.append((part.strip("[]"), emph))
            if part.endswith("]"): emph = False
        return out, emph
    src, emph = [], False
    for line in title.split("|"):
        t, emph = toks(line, emph); src.append(t)
    best = None
    for fs in range(big, small - 1, -4):   # 1st choice: the writer's own lines, if they fit big
        f = F(fs)
        if len(src) <= maxlines and all(f.getlength(" ".join(x for x, _ in t)) <= maxw for t in src):
            best = (src, fs); break
    for fs in (range(big, small - 1, -4) if best is None else []):
        f = F(fs); lines = []
        for t in src:
            cur = []
            for w, e in t:
                if cur and f.getlength(" ".join(x for x, _ in cur + [(w, e)])) > maxw: lines.append(cur); cur = []
                cur.append((w, e))
            lines.append(cur)
        ok = all(f.getlength(" ".join(x for x, _ in l)) <= maxw for l in lines)
        best = (lines, fs)
        if ok and len(lines) <= maxlines: break
    lines, fs = best
    out = []
    for l in lines:
        s, prev = "", False
        for w, e in l:
            if e and not prev: s += "["
            if not e and prev: s = s.rstrip() + "] "
            s += w + " "; prev = e
        out.append(s.rstrip() + ("]" if prev else ""))
    return out, fs

def make(video, t, title, cat, color, kw, out):
    seek = [] if video.lower().endswith((".jpg", ".jpeg", ".png", ".webp")) else ["-ss", str(t)]   # 4 Dec: -ss on a still image returns no frame
    b = subprocess.run(["ffmpeg", "-loglevel", "error", *seek, "-i", video, "-frames:v", "1", "-vf",
                        "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920", "-f", "image2pipe", "-vcodec", "png", "-"],
                       capture_output=True, check=True).stdout
    im = Image.open(io.BytesIO(b)).convert("RGB")
    im = ImageEnhance.Color(im).enhance(1.15)
    draw(im, title, cat, out)

def redo(old_cover, title, cat, out):
    """Re-letter an existing cover (its clip is gone): blur the old text band, draw the new big title."""
    im = Image.open(old_cover).convert("RGB").resize((W, H))
    band = im.crop((0, 520, W, 1400)).filter(ImageFilter.GaussianBlur(28))
    im.paste(band, (0, 520))
    draw(im, title, cat, out)

def draw(im, title, cat, out):
    ov = Image.new("RGBA", (W, H), (30, 22, 50, 70)); d = ImageDraw.Draw(ov)
    pass  # colour arg unused since the one-block layout
    # ONE centred block on the middle of the grid crop (y=960), logo colours, one pill only:
    #   coral "Japan by Station" pill  ->  title  ->  place in plain white text
    lines, fs = wrap(title)
    f = F(fs); lh = int(fs * 1.1)
    fb = F(54); bs = "Japan by Station"; bw = fb.getlength(bs); bh = 92
    fc = F(46); cw = fc.getlength(cat)
    g1, g2, ch = 30, 30, 60
    block = bh + g1 + lh * len(lines) + g2 + ch
    top = 960 - block // 2
    CORAL = (255, 125, 94)
    d.rounded_rectangle((W/2 - bw/2 - 40, top, W/2 + bw/2 + 40, top + bh), radius=46, fill=CORAL + (255,))
    d.text((W/2 - bw/2, top + 10), bs, font=fb, fill=CREAM)
    y = top + bh + g1
    d.rectangle((0, y - 20, W, y + lh * len(lines) + g2 + ch + 16), fill=(30, 22, 50, 95))
    SUN = (255, 214, 64)
    for l in lines:
        # words in [brackets] are the key words: drawn in yellow (Ling 12 Dec: make the point jump out)
        plain = l.replace("[", "").replace("]", "")
        x = (W - f.getlength(plain)) / 2
        for k, part in enumerate(l.replace("]", "[").split("[")):
            if not part: continue
            d.text((x, y), part, font=f, fill=SUN if k % 2 else WHITE, stroke_width=9, stroke_fill=STROKE)
            x += f.getlength(part)
        y += lh
    y += g2
    d.text(((W - cw) / 2, y), cat, font=fc, fill=CREAM, stroke_width=5, stroke_fill=STROKE)
    # no bottom pill (Ling, 23 Nov): natural sharing, no "DM us" on the cover
    im = im.convert("RGBA"); im.alpha_composite(ov); im.convert("RGB").save(out, quality=90)

if __name__ == "__main__":
    make(sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6], sys.argv[7])
