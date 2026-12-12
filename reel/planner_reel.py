"""Planner promo Reels (Ling 12 Dec 10:28): real screen recording of /plan/hokkaido-winter/ + title, captions, COMMENT DM end card.
python3 planner_reel.py <name>   (configs below)  -> out/<slug>.mp4 + out/<slug>.jpg
"""
import sys, os, json, time, glob, shutil, subprocess, http.server, threading, functools
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, "..", "site")
F = os.path.join(HERE, "..", "fonts", "Poppins-Bold.ttf"); M = os.path.join(HERE, "..", "fonts", "Poppins-Medium.ttf")
L = "/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf"

# step: (values to tap, seconds to linger after the last tap so the viewer can read "Our take")
COVER = {"free": "Planning Hokkaido?|A few choices,|your [day-by-day plan]", "drive": "Renting a car|in Hokkaido?|Read [the catch] first", "family": "Hokkaido with kids:|plan it|[in a minute]", "ski": "Niseko AND Sapporo:|[the right order]|for one trip", "stay": "Where to stay|in Sapporo:|[3 areas] compared"}
R = {
 "free": dict(slug="hokkaido-free-trip-planner", bg="p39045643.jpg", music="m_tokyostroll.mp3",
   title=["Planning Hokkaido", "this winter?"],
   steps=[("5",.4),("train",.4),("couple",.4),("odori",.4),(["c","s"],.4),("zoo",.4),("easy",.4),("canal",.4)],
   fast=2.2, linger_steps=[],
   subs=[("start","We built a free trip planner"),("q1","A few quick choices, with our honest take"),("result","…and you get your own day-by-day plan")]),
 "drive": dict(slug="hokkaido-rent-a-car-winter-planner", bg="p35505746.jpg", music="m_kyotoriver.mp3",
   title=["Renting a car in", "Hokkaido this winter?"],
   steps=[("5",.2),(["train","charter","drive"],2.2),("first",.2),("station",.2),(["j"],.2),("biei",.2),("full",.2),("pond",.2)],
   fast=2.4, linger_steps=[1], scroll_to_day=4,
   subs=[("start","Our free planner shows you the catch"),("q2","Trains, a private driver, or driving yourself?"),("q3","Your plan, with the snow-road rules on the day"),("result","Studless tyres, the right permit, the road-edge arrows")]),
 "family": dict(slug="hokkaido-with-kids-winter-planner", bg="p30490313.jpg", music="m_japansnacks.mp3",
   title=["Hokkaido with kids", "this winter?"],
   steps=[("5",.2),("train",.2),("family",2.2),("station",.2),(["b","s"],.2),("zoo",1.6),("easy",1.6),("lights",.2)],
   fast=2.3, linger_steps=[2,5,6],
   subs=[("start","Plan it in a minute, free"),("q3","Snow play, animals, short travel days"),("result","A plan that leaves room for naps")]),
 "ski": dict(slug="niseko-and-sapporo-one-trip-planner", bg="p38501641.jpg", music="m_petals.mp3",
   title=["Niseko AND Sapporo", "in one trip?"],
   steps=[("7",.2),("train",.2),("ski",2.4),("susukino",.2),(["c","j"],.2),("zoo",.2),("full",.2),("lights",.2)],
   fast=2.3, linger_steps=[2],
   subs=[("start","Our free planner puts it in the right order"),("q3","Ski first, then the city"),("result","…and your last night near the airport train")]),
 "stay": dict(slug="sapporo-where-to-stay-planner", bg="p36053230.jpg", music="m_tokyostroll.mp3",
   title=["Odori, Sapporo Station", "or Susukino?"],
   steps=[("3",.2),("train",.2),("first",.2),(["station","susukino","odori"],2.0),(["s","b"],.2),("easy",.2),("lights",.2)],
   fast=2.3, linger_steps=[3],
   subs=[("start","Where to sleep in Sapporo, in 10 seconds"),("q4","The good part and the catch of each"),("result","Then the whole trip, planned for you")]),
}

INIT = """document.addEventListener('DOMContentLoaded',()=>{document.documentElement.style.zoom=2});
document.addEventListener('click',e=>{const z=2,d=document.createElement('div');d.style.cssText='position:fixed;z-index:99;left:'+(e.clientX/z-26)+'px;top:'+(e.clientY/z-26)+'px;width:52px;height:52px;border-radius:50%;background:rgba(255,255,255,.55);pointer-events:none;transition:transform .5s,opacity .5s';document.body.appendChild(d);requestAnimationFrame(()=>{d.style.transform='scale(1.8)';d.style.opacity='0'});setTimeout(()=>d.remove(),600)},true);"""

def record(c, work):
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(http.server.SimpleHTTPRequestHandler, directory=SITE))
    srv.RequestHandlerClass.log_message = lambda *a: None
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    port = srv.server_address[1]; marks = {}
    shutil.rmtree(os.path.join(work, "vid"), ignore_errors=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        cx = b.new_context(viewport={"width": 780, "height": 1520}, record_video_dir=os.path.join(work, "vid"), record_video_size={"width": 780, "height": 1520})
        pg = cx.new_page(); pg.add_init_script(INIT); t0 = time.time()
        pg.goto(f"http://127.0.0.1:{port}/plan/hokkaido-winter/index.html"); pg.wait_for_timeout(1800)
        marks["start"] = time.time() - t0
        pg.click('#go'); pg.wait_for_timeout(900)
        for i, (v, linger) in enumerate(c["steps"]):
            marks[f"q{i+1}"] = time.time() - t0
            vals = v if isinstance(v, list) else [v]
            for x in vals:
                loc = pg.locator(f'.opt[data-v="{x}"]'); loc.scroll_into_view_if_needed(); pg.wait_for_timeout(300); loc.click()
                pg.wait_for_timeout(450)
                if len(vals) > 1:
                    pg.locator('#take').scroll_into_view_if_needed(); pg.wait_for_timeout(int(1000 * linger))
            pg.wait_for_timeout(int(1000 * linger) if len(vals) == 1 else 300)
            marks[f"q{i+1}_end"] = time.time() - t0
            pg.click('#nx'); pg.wait_for_timeout(700)
        marks["result"] = time.time() - t0; pg.wait_for_timeout(1600)
        if c.get("scroll_to_day"):
            pg.evaluate(f"""()=>{{const el=document.querySelectorAll('.day')[{c['scroll_to_day']}];const H=el.getBoundingClientRect().top+scrollY-120,t0=performance.now(),D=4500;function f(n){{const k=Math.min(1,(n-t0)/D);scrollTo(0,H*k);if(k<1)requestAnimationFrame(f)}}requestAnimationFrame(f)}}""")
            pg.wait_for_timeout(4800); marks["scrolled"] = time.time() - t0; pg.wait_for_timeout(3500)
        else:
            pg.evaluate("""()=>{const H=document.documentElement.scrollHeight-innerHeight,t0=performance.now(),D=7000;function f(n){const k=Math.min(1,(n-t0)/D);scrollTo(0,H*k);if(k<1)requestAnimationFrame(f)}requestAnimationFrame(f)}""")
            pg.wait_for_timeout(8200)
        marks["end"] = time.time() - t0
        cx.close(); b.close()
    srv.shutdown()
    shutil.move(glob.glob(os.path.join(work, "vid", "*.webm"))[0], os.path.join(work, "raw.webm"))
    return marks

def esc(t): return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace(",", "\\,")

def compose(c, marks, work, out):
    # segments: intro normal, each step fast unless it is a linger step (slower), result a bit faster
    off = 0.6   # recorder starts a little before t0
    segs = [(marks["start"] - .8 + off, marks["q1"] + off, 1.0)]
    n = len(c["steps"])
    for i in range(n):
        a, b = marks[f"q{i+1}"] + off, (marks[f"q{i+2}"] if i + 1 < n else marks["result"]) + off
        segs.append((a, b, 1.25 if i in c.get("linger_steps", []) else c["fast"]))
    segs.append((marks["result"] + off, marks["end"] + off - .3, 1.2))
    def out_t(t):
        t += off; acc = 0
        for a, b, s in segs:
            if t <= b: return acc + max(0, t - a) / s
            acc += (b - a) / s
        return acc
    total = sum((b - a) / s for a, b, s in segs); END = 4.0
    fc = []; names = []
    for i, (a, b, s) in enumerate(segs):
        fc.append(f"[0:v]trim={a:.3f}:{b:.3f},setpts=(PTS-STARTPTS)/{s}[s{i}]"); names.append(f"[s{i}]")
    fc.append("".join(names) + f"concat=n={len(segs)}:v=1,fps=30,scale=660:-2:flags=lanczos,pad=iw+16:ih+16:8:8:color=0x0a0f1a,tpad=stop_mode=clone:stop_duration={END}[ph]")
    dt = [f"[1:v]fps=30[bg];[bg][ph]overlay=(W-w)/2:455:shortest=1"]
    t1, t2 = c["title"]
    dt.append(f"drawtext=fontfile={L}:text='{esc(t1)}':fontcolor=white:fontsize=80:x=(w-tw)/2:y=100:shadowcolor=black@0.5:shadowy=4")
    dt.append(f"drawtext=fontfile={L}:text='{esc(t2)}':fontcolor=0xffd98f:fontsize=80:x=(w-tw)/2:y=192:shadowcolor=black@0.5:shadowy=4")
    subs = c["subs"]
    for j, (mk, txt) in enumerate(subs):
        a = 0 if j == 0 else out_t(marks[mk]); b = out_t(marks[subs[j + 1][0]]) if j + 1 < len(subs) else total
        fs = 40 if len(txt) < 40 else (34 if len(txt) < 52 else 30)
        dt.append(f"drawtext=fontfile={M}:text='{esc(txt)}':fontcolor=white:fontsize={fs}:x=(w-tw)/2:y=332:enable='between(t,{a:.2f},{b:.2f})'")
    e = total
    dt[-1] += "[base]"
    dt.append(f"[3:v]fps=30,format=rgba,fade=t=in:st={e:.2f}:d=0.25:alpha=1[ec];[base][ec]overlay=0:0:shortest=1[v]")
    fc.append(",".join(dt[:-1])+";"+dt[-1])
    bg = os.path.join(work, "bg.jpg")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", os.path.join(HERE, "work", "dreamy", c["bg"]), "-vf",
                    "scale=-1:1920,crop=1080:1920,gblur=sigma=18,eq=brightness=-0.22:saturation=0.9", bg], check=True)
    dur = total + END
    tmp = out[:-4] + ".tmp.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", os.path.join(work, "raw.webm"), "-loop", "1", "-i", bg, "-ss", "6", "-i", os.path.join(HERE, "music", c["music"]), "-loop", "1", "-i", os.path.join(HERE, "work", "planner", "endcard.png"),
                    "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "2:a", "-t", f"{dur:.2f}",
                    "-af", f"afade=t=in:d=0.5,afade=t=out:st={dur-0.6:.2f}:d=0.6,volume=0.85",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, out)
    # cover in the shared title style (Ling 12 Dec: the screen-frame cover had no title)
    import cover
    _k=[k for k in R if R[k] is c][0]; cover.make(os.path.join(HERE, 'air', 'v_fur_29263635.mp4') if _k == 'free' else os.path.join(HERE, 'work', 'dreamy', c['bg']), 1 if _k == 'free' else 0, COVER[[k for k in R if R[k] is c][0]], 'HOKKAIDO THIS WINTER', 'sky', 'PLANNER', out[:-4] + '.jpg')
    return dur

if __name__ == "__main__":
    c = R[sys.argv[1]]; work = os.path.join(HERE, "work", "planner", c["slug"]); os.makedirs(work, exist_ok=True)
    marks = record(c, work); json.dump(marks, open(os.path.join(work, "marks.json"), "w"))
    out = os.path.join(HERE, "out", c["slug"] + ".mp4")
    print(c["slug"], round(compose(c, marks, work, out), 1), "s")
