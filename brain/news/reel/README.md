# News Reel kit (SAMPLE, 25 Dec 2026): not approved yet, do not run daily
Style: torn paper, stamps, real Pexels footage, paper-texture charts and map, film grain. 1080x1920, 30 fps, sample 1:56 (Ling: real content, under 3 minutes, fully automatic voice).
Order: script.py -> tts.py (Qwen3-TTS 1.7B, narrator uncle_fu; neighbour = VoiceDesign, Taiwanese uncle) -> align.py (tightens pauses, times captions with SenseVoice) -> tex.py (textures) -> dl.py (Pexels clips by id) -> web/map.mjs -> web/film.mjs -> audio.py (music, effects, mix) -> ffmpeg.
Web files belong in a web/ folder with d3-geo, topojson-client, world-atlas, playwright-core and @fontsource/lxgw-wenkai-tc. Models and media are not in the repo.
