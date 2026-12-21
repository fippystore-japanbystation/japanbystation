"""kinetic.py — "shopkinetic" Reels (Ling 21 Dec 23:28): kinetic typography over moving shopping-street footage.
Big words pop in on the voice (1-2 words per line), numbers count up, key words change colour, guide phone pages
slide in near the end. Voice + word timing come from reelkit.voice (same voice as every Reel).

Spec (reel/specs/<slug>.json): the usual scenes/clauses (hook, k1.., cta) for voice + grader, plus
  "bg": [[clip, seconds], ...]   moving street clips in clipdir, played in order (dark + soft blur under the text)
  "phones": {"from": <seconds before the end>, "imgs": [path, ...]}   guide page screenshots that slide in
  "colors": {"word": "sun|mint|coral|...", ...}   key words (lower-case, punctuation stripped)
  "lines": optional per-clause layout: list of lists of words per line (default: 2 words per line)
Usage: python3 kinetic.py specs/<slug>.json [--stills]
"""
import json, os, re, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reelkit as K

W, H, FPS = K.W, K.H, K.FPS

def num_of(w):
    m = re.fullmatch(r"([^\d]*)(\d[\d,]*)([^\d]*)", w)
    if not m: return None
    return m.group(1), int(m.group(2).replace(",", "")), m.group(3), "," in m.group(2)

def fmt(n, comma): return f"{n:,}" if comma else str(n)

def phone(img_path, w=430):
    im = Image.open(img_path).convert("RGB"); h = int(w * im.height / im.width)
    im = im.resize((w, h), Image.LANCZOS)
    pad = 16; fr = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(fr)
    d.rounded_rectangle((0, 0, w + 2 * pad - 1, h + 2 * pad - 1), radius=54, fill=(18, 18, 22, 255))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=40, fill=255)
    fr.paste(im, (pad, pad), m)
    sh = Image.new("RGBA", (fr.width + 80, fr.height + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((40, 50, fr.width + 40, fr.height + 50), radius=60, fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(22)); sh.alpha_composite(fr, (40, 40)); return sh

def main():
    sp = json.load(open(sys.argv[1])); stills = "--stills" in sys.argv
    os.chdir(K.HERE); wd = os.path.join("work", sp["slug"]) + "/"; os.makedirs(wd, exist_ok=True)
    tj = K.voice(sp, wd); END = round(tj["end"] + 0.9, 2)
    words = tj["words"]; clauses = tj["clauses"]
    # attach words to clauses
    for c in clauses: c["words"] = [w for w in words if c["s"] - 0.005 <= w["s"] < c["e"] - 0.005]
    cols = {k: K.COL[v] for k, v in sp.get("colors", {}).items()}
    fbig = K.F(170, "Bold"); fmid = K.F(132, "Bold")
    ph = sp.get("phones", {}); ph_from = END - ph.get("from", 6) if ph else 1e9
    phs = [phone(p) for p in ph.get("imgs", [])]
    # background: clips in order, cover 9:16, dark + slight blur, slow push
    cd = sp.get("clipdir", "air/"); parts = []; t = 0
    for i, (c, d) in enumerate(sp["bg"]):
        d = min(d, END - t) if i == len(sp["bg"]) - 1 else d
        if i == len(sp["bg"]) - 1: d = END - t
        subprocess.run(f"ffmpeg -y -loglevel error -stream_loop -1 -i {cd}{c} -t {d:.3f} -an -vf \"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},eq=brightness=-0.10:saturation=1.05,boxblur=2:1\" -c:v libx264 -preset veryfast -crf 20 {wd}bg{i}.mp4", shell=True, check=True)
        parts.append(f"{wd}bg{i}.mp4"); t += d
        if t >= END: break
    open(wd + "bg.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    subprocess.run(f"ffmpeg -y -loglevel error -f concat -safe 0 -i {wd}bg.txt -c copy {wd}bg.mp4", shell=True, check=True)

    def layout(ci):
        c = clauses[ci]; ws = [w["w"] for w in c["words"]]
        lay = (sp.get("lines") or {}).get(str(ci))
        if lay: return lay
        out = []; cur = []
        for w in ws:
            cur.append(w)
            if len(cur) == 2 or len(" ".join(cur)) > 11: out.append(cur); cur = []
        if cur: out.append(cur)
        return out

    def frame(t):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        # vignette band behind text
        ci = max([i for i, c in enumerate(clauses) if c["s"] - 0.05 <= t] or [0])
        c = clauses[ci]; lines = layout(ci); wl = c["words"]
        top = t >= ph_from
        yc = 470 if top else 900
        cap = 150 if top else 240
        fonts = []
        for line in lines:
            w100 = K.F(100, "Bold").getlength(" ".join(line))
            fonts.append(K.F(int(max(90, min(cap, 100 * 940 / max(1, w100)))), "Bold"))
        lhs = [int(f_.size * 1.08) for f_ in fonts]; y = yc - sum(lhs) // 2
        k = 0
        for li, line in enumerate(lines):
            f = fonts[li]
            pieces = []
            for w in line:
                wt = wl[k] if k < len(wl) else {"s": c["s"], "w": w}; k += 1
                p = (t - wt["s"]) / 0.2
                if p < 0: pieces.append(None); continue
                txt = w; nm = num_of(w)
                if nm:
                    q = min(1, (t - wt["s"]) / 0.65); txt = nm[0] + fmt(int(round(nm[1] * K.ease(q))), nm[3]) + nm[2]
                key = re.sub(r"[^a-z0-9]", "", w.lower())
                col = K.COL["sun"] if nm else cols.get(key, K.WHITE)
                pieces.append((txt, w, col, K.back(p)))
            full = [f.getlength(w) for w in line]; sp_ = f.getlength(" ")
            x = (W - (sum(full) + sp_ * (len(line) - 1))) / 2
            for (pc, fw) in zip(pieces, full):
                if pc:
                    txt, w, col, s = pc
                    s = max(0.05, s); tw = f.getlength(txt)
                    tile = Image.new("RGBA", (int(tw + 40), int(f.size * 1.4)), (0, 0, 0, 0)); td = ImageDraw.Draw(tile)
                    td.text((20, 0), txt, font=f, fill=col + (255,), stroke_width=max(6, f.size // 22), stroke_fill=(20, 16, 36, 255))
                    if s != 1:
                        tile = tile.resize((max(1, int(tile.width * s)), max(1, int(tile.height * s))), Image.BICUBIC)
                    cx = x + fw / 2; cy = y + f.size * 0.7
                    im.alpha_composite(tile, (int(cx - tile.width / 2), int(cy - tile.height / 2)))
                x += fw + sp_
            y += lhs[li]
        # brand pill
        bf = K.F(34, "Bold"); bw = bf.getlength("Japan by Station") + 48
        d.rounded_rectangle(((W - bw) / 2, 90, (W + bw) / 2, 150), radius=30, fill=(255, 255, 255, 230))
        d.text(((W - bf.getlength("Japan by Station")) / 2, 99), "Japan by Station", font=bf, fill=K.INK + (255,))
        # phones slide in from the bottom, fanned
        if top and phs:
            n = len(phs)
            for i, p in enumerate(phs):
                st = ph_from + 0.25 * i; q = K.ease((t - st) / 0.5)
                if q <= 0: continue
                ang = (i - (n - 1) / 2) * 9
                pr = p.rotate(-ang, expand=True, resample=Image.BICUBIC)
                cx = W / 2 + (i - (n - 1) / 2) * 250; cy = 1330 + (1 - q) * 900 + abs(i - (n - 1) / 2) * 40
                im.alpha_composite(pr, (int(cx - pr.width / 2), int(cy - pr.height / 2)))
        # CTA pill on the last clause
        if ci == len(clauses) - 1:
            cf = K.F(40, "Bold"); txt = "COMMENT DM"; cw = cf.getlength(txt) + 60
            d.rounded_rectangle(((W - cw) / 2, 1760, (W + cw) / 2, 1830), radius=35, fill=K.COL["coral"] + (255,))
            d.text(((W - cf.getlength(txt)) / 2, 1772), txt, font=cf, fill=(255, 255, 255, 255))
        return im

    if stills:
        ts = [0.3, 1.0] + [c["s"] + 0.6 for c in clauses[1:]][:6] + [END - 1.0]
        tiles = []
        for t in ts:
            subprocess.run(f"ffmpeg -y -loglevel error -ss {t:.2f} -i {wd}bg.mp4 -frames:v 1 {wd}b.png", shell=True, check=True)
            b = Image.open(wd + "b.png").convert("RGBA"); b.alpha_composite(frame(t)); tiles.append(b.convert("RGB").resize((270, 480)))
        sheet = Image.new("RGB", (270 * len(tiles), 480)); [sheet.paste(x, (270 * i, 0)) for i, x in enumerate(tiles)]
        sheet.save(wd + "sheet.jpg", quality=85); print(wd + "sheet.jpg", END); return
    out = os.path.join(sp.get("outdir", "out/"), sp["slug"] + ".mp4"); os.makedirs(os.path.dirname(out), exist_ok=True)
    mus = os.path.join("music", sp.get("music", "m_tokyostroll.mp3"))
    cmd = (f"ffmpeg -y -loglevel error -i {wd}bg.mp4 -f rawvideo -pix_fmt rgba -s {W}x{H} -r {FPS} -i - -i {wd}voice.wav -stream_loop -1 -i {mus} "
           f"-filter_complex \"[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v];[3:a]volume=0.16,afade=t=out:st={END-1.2}:d=1.2[m];[2:a][m]amix=inputs=2:duration=first:normalize=0[a]\" "
           f"-map [v] -map [a] -t {END} -c:v libx264 -preset medium -crf 19 -c:a aac -b:a 160k -movflags +faststart {out}")
    p = subprocess.Popen(cmd, shell=True, stdin=subprocess.PIPE)
    for i in range(int(END * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    # cover: frame at 1.4 s
    subprocess.run(f"ffmpeg -y -loglevel error -ss 1.4 -i {out} -frames:v 1 -q:v 2 {os.path.splitext(out)[0]}.jpg", shell=True, check=True)
    print(out, END)

if __name__ == "__main__": main()
