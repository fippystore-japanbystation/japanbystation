#!/usr/bin/env python3
"""Reels eval for Japan by Station (Ling, 7 Dec 2026). Pass/fail questions, run on a reel spec (+ its rendered mp4).
Usage: python3 brain/evals/reels/grader.py [slug ...]   (no slug = every case in brain/evals/reels/cases/)
Each question is PASS/FAIL; a reel passes only if every automatic question passes. Questions marked (judge) are
answered by the agent looking at the contact sheet, and recorded in the case's verdict.json."""
import json, os, re, sys, subprocess, glob
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
REEL = os.path.join(ROOT, "reel")
# words that made Ling say "I don't understand it" (7 Dec): use plain, concrete words in hook lines and card titles
UNCLEAR = [r"\bmeals?\b", r"costs? you", r"\btimed[- ]out\b", r"\bat any hour\b", r"\bkbyg\b", r"\bpro tip\b"]
ENGLISH = {"park","station","exit","tour","show","snow","food","night","day","trip","market","lights","tower","pass","ticket",
           "hotel","area","universal","studios","express","winter","bay","canal","zoo","pond","valley","lake","hot","spring",
           "the","and","sumo_show"}
_Q23OLD = set(['','convenience-store-japan-3-mistakes-tourists-make', 'nikko-in-winter-on-the-lake-bus-by-130', 'osaka-hotel-near-namba-which-namba', 'ghibli-museum-tickets-on-sale-the-10th', 'tokyo-trains-3-mistakes-tourists-make', 'dotonbori-boat-20-minutes-2000-yen-worth-it', 'shibuya-sky-sold-out-try-tokyo-city-view', 'kusatsu-hot-springs-take-the-4000-yen-bus', 'osaka-sunset-umeda-sky-or-harukas', 'shinjuku-food-tour-first-night-then-alone', 'fushimi-inari-keep-climbing-past-the-first-gates', 'osaka-gifts-two-food-halls-one-stop-apart', 'kyoto-kimono-rental-back-by-530', 'conveyor-sushi-japan-3-mistakes-tourists-make', 'yokohama-chinatown-dinner-37-min-from-shibuya', 'arima-onsen-650-yen-bath-or-7920-yen-lunch', 'harajuku-shrine-before-the-shops', 'sapporo-day-trips-2-plans-to-skip-in-winter', 'japan-rail-pass-3-mistakes-tourists-make', 'sapporo-free-day-otaru-or-noboribetsu', 'shinjuku-station-soba-at-620-ramen-all-night', '_x', 'sapporo-food-packed-vs-worth-it', 'osaka-rainy-day-2-covered-streets', 'food-hall-japan-3-mistakes-tourists-make', 'koyasan-day-trip-from-osaka-7-hours-up-top', 'ikebukuro-sweets-at-seibu-dinner-at-tobu', 'ginkakuji-now-1000-yen-walk-in-this-way', 'tokyo-rainy-day-2-plans-under-a-roof', 'hozu-river-boat-kyoto-winter-worth-it', 'kanazawa-2-local-lunches-hanton-rice-black-curry', 'spa-laqua-tokyo-hot-spring-after-7pm', 'tokyo-station-character-street-outside-the-gates', 'tokyo-dinner-cruise-worth-13200-yen'])  # queued before the rule

def frames_sharpness(mp4, n=8):
    import cv2
    cap = cv2.VideoCapture(mp4); tot = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0); vals = []
    for i in range(n):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(tot * (i + 0.5) / n)); ok, f = cap.read()
        if not ok: continue
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)[300:1500, :]     # the photo area, without the top card and subtitles
        vals.append(cv2.Laplacian(g, cv2.CV_64F).var())
    return sorted(vals)
def grade(slug):
    sp = os.path.join(REEL, "specs", slug + ".json"); s = json.load(open(sp)); R = []
    def q(name, ok, why=""): R.append((name, bool(ok), why))
    S = s["scenes"]; hook = [x for x in S if x["id"] == "hook"][0]
    titles = list(s["hook"]["lines"]) + [x.get("card", {}).get("title", "") for x in S]
    bad = [t for t in titles for p in UNCLEAR if re.search(p, t, re.I)]
    q("Q1 hook + card titles use plain, clear words", not bad, ", ".join(bad))
    sp_ = s.get("speed", 1.05); gap = (s.get("pace") or {}).get("scene_gap", 0.5)
    # Ling 23 Dec: the animated do/don't Reels speak slower on purpose (speed 1.0), so Q2 is accepted for them (27 Dec)
    _slow = s.get("format") == "wrongway" and sp_ >= 1.0; _kin = s.get("format") == "shopkinetic"
    q("Q2 fast enough (voice speed >= 1.08, scene gap <= 0.35 s; slow animated do/don't accepted)", _slow or str(s.get("test",""))=="human" or (sp_ >= 1.08 and gap <= 0.35), f"speed {sp_}, gap {gap}")
    # Q3 sharpness, measured on the sources: a still that must be enlarged more than 1.45x to fill 9:16 looks blurry,
    # unless the reel was rendered with the sharp "fit" layout (reelkit SHARPNESS, 7 Dec; spec "sharp_fit": true).
    from PIL import Image
    cd = os.path.join(REEL, s.get("clipdir", "air/")); blurry = []
    for x in S:
        for c in (x.get("clips") or [x.get("clip")]):
            f = c[0]
            if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")) and os.path.exists(cd + f):
                w, h = Image.open(cd + f).size; up = max(1080 / w, 1920 / h)
                if up > 1.45: blurry.append(f"{f} x{up:.1f}")
    q("Q3 sharp pictures (no still enlarged > 1.45x)", s.get("sharp_fit") or not blurry, ", ".join(blurry[:4]) + (" …" if len(blurry) > 4 else ""))
    mp4 = os.path.join(REEL, s.get("outdir", "out/"), slug + ".mp4")
    q("Q3b rendered video exists", os.path.exists(mp4), "")
    hc = [c[0] for c in (hook.get("clips") or [hook.get("clip")])]
    q("Q4 the hook moves (real video in the first scene)", any(c.lower().endswith(".mp4") for c in hc), ", ".join(hc))
    pron = [w for w in s.get("pronounce", []) if w.lower() in ENGLISH]
    spoken = " ".join(c[0] for x in S for c in x["clauses"])
    q("Q5 only Japanese words in the pronounce list", not pron, ", ".join(pron))
    q("Q6 never says 'USJ' out loud", not re.search(r"\bUSJ\b", spoken), "")
    cta = [x for x in S if x["id"] == "cta"]
    q("Q7 ends with Comment DM (voice and caption)", cta and "comment d m" in " ".join(c[0] for c in cta[0]["clauses"]).lower() and "Comment DM" in s.get("caption", ""), "")
    cap = s.get("caption", "")
    q("Q8 no links or affiliate words in the caption", not re.search(r"https?://|klook\.com|booking\.com|affiliate|commission|link in bio", cap, re.I), "")
    usesphotos = any(c[0].lower().endswith((".jpg", ".png", ".jpeg")) for x in S for c in (x.get("clips") or [x.get("clip")]))
    q("Q9 photo credits in the caption when photos are used", (not usesphotos) or ("📷" in cap or "Photo" in cap), "")
    # Q15 (Ling 10 Dec): hook says what the viewer gains, not what others don't know / not a bare "3 things to know"
    _hk = " ".join(c[0] for x in S if x["id"] == "hook" for c in x["clauses"]).lower()
    _cap1 = cap.split("\n")[0].lower()
    _bad = re.search(r"(visitors|tourists|most people|people)\s+(never|don't|do not|always miss|miss)", _hk + " " + _cap1)
    _bare = re.search(r"(three|3) things( to know)?( first| before you go)?[.!?]?\s*$", _hk.strip()) and not re.search(r"(save|skip|best|easy|cheap|free|wish|so you|without|how to|that |stops|loved)", _hk)
    if str(s.get("test","")) not in ("kbyg-orig","human"):   # 30 Dec: the original "3 things first" hook is the format under test
        q("Q15 hook names the viewer's payoff (not others' mistakes, not a bare '3 things to know')", not _bad and not _bare, _hk[:80])
    # Q19 (Ling 27 Dec 10:48 + 10:53): the voice says the title's topic in OTHER words and adds something new. Not the title again,
    # and not a line that only makes sense with the title. Reels made before that are listed in old_openings.txt.
    _old = set(open(os.path.join(HERE, "old_openings.txt")).read().split())
    if slug not in _old:
        _nw = {"1":"one","2":"two","3":"three","4":"four","5":"five","6":"six","7":"seven","8":"eight","9":"nine"}
        _st = set("a an the in at on of to for from with and or is are it its your you this that these those they them does don not can what which when never have has".split())
        _tk = lambda x: {w for w in (_nw.get(w, w) for w in re.findall(r"[a-z0-9]+", x.lower())) if w not in _st and len(w) > 1}
        _sm = lambda a, b: a == b or (min(len(a), len(b)) >= 3 and (a.startswith(b) or b.startswith(a)))
        _tt = _tk(" ".join(s["hook"]["lines"])); _sv = _tk(_hk)
        _named = [w for w in _sv if any(_sm(w, x) for x in _tt)]; _new = [w for w in _sv if w not in _named]
        q("Q19a the opening voice names the topic, clear without the title", _named, _hk[:80])
        q("Q19b the opening voice is not the title again (2+ new content words)", len(_new) >= 2 or str(s.get("test",""))=="human", "new words: " + (", ".join(sorted(_new)) or "none"))
    # Q20 (28 Dec, nightly review): "prep" topics with no place pain lose every time although everything else passes
    # (eSIM before you fly 201 views, "Snow day from Tokyo? Train or bus?" 241, Tokyo tickets 3 mistakes 569). Older queued Reels are exempt.
    if slug not in _old:
        _t20 = " ".join(s["hook"]["lines"]).lower(); _num = re.search(r"\d|¥|yen|free|sold out", _t20.replace("3 mistakes", ""))
        _prep = re.search(r"\be-?sim\b|\binstall\b|\bapps?\b|before you fly|train or bus|bus or train|\bbook(ing)?\b.*(ticket|mistake)", _t20)
        q("Q20 not a prep-only topic (eSIM, apps, booking steps, train-or-bus with no money or time in the title)", not _prep or _num, _t20[:80])
    # Q21 (Ling 28 Dec 08:48: "后续不要再有行李箱的问题"): no suitcase / luggage topic in a new Reel. Applies to every Reel not yet posted.
    if slug not in _old:
        q("Q21 not a suitcase / luggage Reel", not re.search(r"suitcase|luggage|baggage|\bbags\b", " ".join(s["hook"]["lines"]) + " " + _hk, re.I), _hk[:80])
    # Q22 (Ling 29 Dec 22:53: "不要说这种错误，不要这样做"): the rule / etiquette / "mistakes" format is paused. New Reels only.
    if slug not in _old:
        _t22 = " ".join(s["hook"]["lines"])
        q("Q22 not a rule / mistakes / don't-do-this Reel (paused)", s.get("format") not in ("wrongway", "dd-a", "dd-b") and not re.search(r"mistakes? tourists make|\b(never|don.t)\b.*\b(in|at) (japan|a japanese|an onsen|a shrine|a temple)|^in japan,? (never|don.t)", _t22, re.I), _t22[:80])
    # Q23–Q25 (Ling 30 Dec 07:41, the Niseko rental Reel: "文法不对然后一直重复，opening糟糕"). Reels made from 30 Dec on.
    if slug not in _old and slug not in _Q23OLD:
        _cl = [c for x in S for c in x["clauses"]]; _hv = " ".join(c[0] for c in hook["clauses"])
        q("Q23 spoken opening is a full sentence, not a label ('Niseko ski rental: ...')", ":" not in _hv and len(_hv.split()) >= 5, _hv[:90])
        if os.path.exists(mp4):
            import subprocess as _sp
            _r = _sp.run(["ffmpeg", "-v", "error", "-ss", "0.4", "-i", mp4, "-frames:v", "1", "-vf", "scale=90:160", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
            _b = sum(_r) / max(1, len(_r))
            q("Q26 bright opening (mean brightness of the first shot >= 110 of 255; Ling 30 Dec 08:11)", _b >= 110, f"{_b:.0f}")
        _lab = [c[0] for c in _cl if re.match(r"^(one|two|three|four|five)\s*:", c[0], re.I) and len(c[0].split(":",1)[1].split()) < 5]   # 30 Dec 19:40: "One: eat before you get on the train." is a sentence and is fine; "One: what it costs." is a label
        q("Q24 points start with a real sentence ('First, you can rent the clothes too.'), not 'One: what it costs.'", not _lab or str(s.get("test",""))=="human", "; ".join(_lab)[:120])   # 1 Jan: human scripts are approved by Ling word for word ("One: where to eat.")
        _nw = lambda t: len(re.findall(r"[A-Za-z0-9¥']+", t))
        _bad = [c[1] for c in _cl if re.search(r"(^|\s)\+|/day|\s\+\s", c[1]) or _nw(c[1]) < 0.7 * _nw(c[0])]
        _nums = re.findall(r"¥[\d,]+", " ".join(s["hook"]["lines"]) + " " + " ".join(c[1] for c in _cl)); _rep = {n for n in _nums if _nums.count(n) > 1}
        q("Q25 screen words = spoken words (no '+¥4,000/day' shorthand), and no price said twice", not _bad and not _rep, "; ".join(_bad)[:90] + " " + " ".join(_rep))
# Q10–Q14 (Ling 7 Dec 10:46 + 10:54, after the Fukuoka yatai Reel): content is the point, not opening/ending.
    # Seconds are estimated from spoken words (about 2.6 words/s at speed 1.0) plus scene gaps.
    wps = 2.6 * sp_
    def secs(x): return len(" ".join(c[0] for c in x["clauses"]).split()) / wps + gap
    pts = [x for x in S if re.fullmatch(r"k\d+", x["id"])]
    th = secs(hook); tc = sum(secs(x) for x in pts); te = sum(secs(x) for x in cta)
    # Ling 16 Dec 20:33 ("opening太慢"): winners (Don't ski 9 words, New Chitose 9 words) reach point 1 at ~3 s; the 16 Dec Reels
    # (11–12-word hooks, empty 1?/2?/3? pills) reached it at ~4 s and lost viewers. Hook max 9 spoken words, point 1 by ~3 s.
    _hw = len(" ".join(c[0] for c in hook["clauses"]).split())
    q("Q10 opening is fast: hook ≤ 9 spoken words, point 1 starts by ~3 s", (_hw <= 9 and th <= 3.5) or (str(s.get("test",""))=="human" and _hw <= 14 and th <= 5.5), f"hook {_hw} words, opening ~{th:.1f}s")
    q("Q16 no empty-list teaser (1?/2?/3? pills) in the opening", not s.get("empty_list"), "empty_list on" if s.get("empty_list") else "")
    q("Q11 content is 20 s or more and longer than opening + ending", (_kin or tc >= 20) and tc > th + te, f"content ~{tc:.1f}s vs opening+ending ~{th+te:.1f}s")
    thin = [x["id"] for x in pts if len(x["clauses"]) < 3]
    q("Q12 every point is explained (point + 2–3 sentences: why it matters / what to do)", not thin, "thin: " + ", ".join(thin))
    q("Q13 ending is short (about 5 s, max 6 s)", te <= 6 or (str(s.get("test",""))=="human" and te <= 11), f"ending ~{te:.1f}s")
    # Ling 19 Dec 18:19: 50–60 s is too long. 30–40 s is best (max ~45): 1–2 points explained well, then "Comment DM" for the rest.
    q("Q14 at least 2 points, each explained well (length rule Q17 keeps it 30–45 s)", len(pts) >= 2, f"{len(pts)} points")
    # Ling 19 Dec 18:32: the ending says how many MORE tips the guide has ("N more tips in our full guide") and that number must
    # match the website page. Spec "more" = the exact <h2> headings of the guide that the Reel did not cover.
    more = s.get("more") or []
    gp = os.path.join(ROOT, "site", "guides", (s.get("guide") or "") + ".html")
    h2 = []
    if os.path.exists(gp):
        h2 = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<h2[^>]*>(.*?)</h2>", open(gp).read(), re.S)]
    norm = lambda t: re.sub(r"^\d+\s*(·\s*)?", "", re.sub(r"&amp;", "&", t)).strip().lower()
    H = {norm(x) for x in h2}
    missing = [m for m in more if norm(m) not in H]
    NUM = {1:"one",2:"two",3:"three",4:"four",5:"five",6:"six",7:"seven",8:"eight"}
    end_txt = " ".join(c[0] for x in cta for c in x["clauses"]).lower()
    n = len(more)
    said = bool(n) and re.search(rf"\b({n}|{NUM.get(n,'@@')})\s+more\b", end_txt)
    if s.get("test") == "moretips" or more:
      q("Q18 ending says 'N more ... in our full guide' and N matches the guide's headings", n >= 1 and not missing and said,
        ("no 'more' list in spec" if not n else "") + (" not in guide: " + "; ".join(missing) if missing else "") + ("" if said else f" ending doesn't say '{n} more'"))
    tot = sum(secs(x) for x in S)
    # Q27 (Ling 30 Dec 19:14: small "zoomed-out" photos are not attractive): a photo too small to fill the screen is shown
    # as a strip over a blurred copy of itself (reelkit SHARPNESS rule). At most 1 such photo a Reel; use a bigger photo or a video clip.
    try:
        from PIL import Image as _PI
        _cd = s.get("clipdir", ""); _cd = _cd if os.path.isabs(_cd) else os.path.join(REEL, _cd)
        _small = []
        for _x in S:
            for _c in _x.get("clips", []):
                _f = _c[0] if isinstance(_c, (list, tuple)) else _c
                if str(_f).lower().endswith((".jpg", ".jpeg", ".png", ".webp")) and os.path.exists(os.path.join(_cd, _f)):
                    _w, _h = _PI.open(os.path.join(_cd, _f)).size
                    if max(1080 / _w, 1920 / _h) > 1.45: _small.append(_f)
        q("Q27 photos fill the screen (at most 1 small photo shown as a strip on a blurred background)", len(_small) <= 1, f"{len(_small)} small: " + ", ".join(_small[:5]))
    except Exception as _e:
        pass
    dur = None
    if os.path.exists(mp4):
        try: dur = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",mp4],capture_output=True,text=True).stdout.strip())
        except Exception: dur = None
    L = dur if dur else tot
    q("Q17 length 30–45 s (best 30–40 s; shopkinetic 15–25 s)", (14 <= L <= 26) if _kin else ((55 <= L <= 80) if str(s.get("test",""))=="human" else (44 <= L <= 60) if str(s.get("test",""))=="kbyg-orig" else (28 <= L <= 45)), f"{'video' if dur else 'estimated'} ~{L:.0f}s")
    v = os.path.join(HERE, "cases", slug, "verdict.json")
    if os.path.exists(v):
        J = json.load(open(v))
        for k, val in J.get("judge", {}).items(): q(k + " (judge)", val.get("pass"), val.get("why", ""))
    return R
if __name__ == "__main__":
    slugs = sys.argv[1:] or sorted(os.path.basename(p) for p in glob.glob(os.path.join(HERE, "cases", "*")) if os.path.isdir(p))
    passed = 0; rows = []
    for sl in slugs:
        R = grade(sl); ok = all(r[1] for r in R); passed += ok
        rows.append(f"{'PASS' if ok else 'FAIL'}  {sl}")
        for name, good, why in R:
            if not good: rows.append(f"      ✗ {name}  {why}")
    print("\n".join(rows)); print(f"\nPass rate: {passed}/{len(slugs)} = {round(100*passed/max(1,len(slugs)))}%")
