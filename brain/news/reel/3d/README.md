# 3D Reel kit (model since 26 Dec 2026)
script.py -> dub.py -> check_voice.py -> align.py (writes web/timing.json; edit SP number map + GAP) -> audio.py (new SFX section per Reel) -> stills (`node film.mjs stills t1,t2 prefix`, sheet.py) -> `bash run.sh` (film in parts) -> ffmpeg concat + mix.wav + loudnorm -14.
web: `npm i` (three 0.170, playwright-core), textures/fonts folder `web/a` = the one made by ../tex.py (cocoa/wedding kits use the same).
robot.js: ceramic robot; pose(), set({mode}) eyes, tint(). film.js: SH = one function per spoken line; bg scene is rendered small and blurred, `mid` text layer behind the robot, fg scene, then `top` text and captions.
Rule: top 600 px for big words; look at one still per caption.
