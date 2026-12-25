# News Reel kit (SAMPLE, 25 Dec 2026): not approved yet, do not run daily
Style: torn paper, stamps, real Pexels footage, paper-texture charts and map, film grain. 1080x1920, 30 fps, sample 1:56 (Ling: real content, under 3 minutes, fully automatic voice).
Order: script.py -> tts.py (Qwen3-TTS 1.7B, narrator uncle_fu; neighbour = VoiceDesign, Taiwanese uncle) -> align.py (tightens pauses, times captions with SenseVoice) -> tex.py (textures) -> dl.py (Pexels clips by id) -> web/map.mjs -> web/film.mjs -> audio.py (music, effects, mix) -> ffmpeg.
Web files belong in a web/ folder with d3-geo, topojson-client, world-atlas, playwright-core and @fontsource/lxgw-wenkai-tc. Models and media are not in the repo.

## Voice rules (Ling, 25 Dec 2026)
- MANDARIN only. Feed the voice model SIMPLIFIED text: Traditional text made Qwen3-TTS speak CANTONESE and Ling rejected it. Captions stay Traditional.
- Not uncle_fu (sounds mainland). Narrator: young man, neutral standard Mandarin like Douyin/CapCut explainers. Neighbour: an older man. CHOSEN 25 Dec 23:44: narrator = voice-narrator.wav (AI-made, no real person); clone it with Qwen3-TTS-12Hz-1.7B-Base for every line (dub.py; reference text is in the file). Neighbour = voice-neighbour.wav, used in the sample, Ling has not commented on it yet.
- Run check_voice.py on every clip: lang must be <|zh|> in all three parts and no Cantonese characters; otherwise remake it. Never send Ling a clip that fails.
- BreezyVoice was tried: words came out wrong, do not use.
