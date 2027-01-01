# Performance log (what works)
Snapshots: perf/<date>.json (from n8n read-only endpoint http://localhost:5678/webhook/jbs-stats-r2x — NEVER call the jbs-post-now webhook for stats). perf/2026-11-24-0526utc.json = the morning snapshot of the same day.
Rule: patterns need samples. Compare like with like (same format, similar posting slot, similar age ≥ 48 h). Call something a pattern only with ≥ 3 posts on each side; until then write "early signal".

## Goals (updated daily)
- **1 Jan 20:17 MYT: FB Page followers 44 / 5,000 (31 Dec: 43 → +1) · website: Cloudflare READ again (signed in today): last 24 h 75 visits / 121 page views / 1,000 (no CF number for 31 Dec to compare; GA4 31 Dec full day 46 sessions vs 29 on 30 Dec → +17): CF referrers direct 45, m.facebook.com 12, www.facebook.com 7, instagram.com 6, l.instagram.com 3; top paths /nara-local-food-chagayu-kakinoha 7, /hakone-freepass-ryokan-one-night 6, /new-chitose-airport-before-your-flight-home 5, /links 3, / 3. GA4 31 Dec: Direct 26 (30 s), Organic Social 16 (3 s = previews), AI Assistant 2, Organic Search 1 (1 min 05 s), Organic Shopping 1, Unassigned 1; 0 key events** · IG **1,258 followers** (31 Dec 1,233 → +25).
- Pace 1 Jan: 28 Feb checkpoint (FB 2,000 · web 1,000/day) needs FB ≈ +33/day for 58 days (actual +1) and web ×13 → OFF pace on both. Web bounced up after 4 falling days (GA4 29 → 46); FB referrers (19 CF visits) now beat IG (9), and the top 2 paths are the guides behind today's Nara and Hakone Reels.
- **31 Dec 20:30 MYT: FB Page followers 43 / 5,000 (30 Dec: 43 → ±0) · website: Cloudflare NOT read (dashboard signed out in the built-in browser; the run does not sign in) — GA4 30 Dec (full day): 29 sessions / 1,000 (29 Dec: 36 → −7, new LOWEST): Organic Social 14 (3 s = previews), Direct 9 (17 s), AI Assistant 5 (35 s), Organic Search 1 (2 min 58 s), Unassigned 1; 0 key events** · IG **1,233 followers** (30 Dec 1,212 → +21, slowest day since mid-Dec).
- Pace 31 Dec = CHECKPOINT DAY: FB 43 / 500 → MISSED (8.6 %). Web 29 GA4 sessions / 300 → MISSED (≈ 10 %), falling 4 days in a row (75 → 50 → 60 → 36 → 29). IG +21 (after +28, +32, +55) = still the only channel growing, slowing 4 days in a row. See "31 DEC CHECKPOINT" below.
- **30 Dec 20:20 MYT: FB Page followers 43 / 5,000 (29 Dec: 42 → +1) · website: Cloudflare NOT read (dashboard signed out in the built-in browser; the run does not sign in) — GA4 29 Dec (full day): 36 sessions / 1,000 (28 Dec: 60 → −24, LOWEST since GA4 tracking began in this log): Direct 20 (14 s), Organic Social 11 (7 s, the only key event), AI Assistant 4 (4 s), Unassigned 3 (1 min 53 s), Organic Search 1 (15 s); 1 key event** · IG **1,212 followers** (29 Dec 1,184 → +28, slowest day since 21 Dec).
- Pace 30 Dec: 31 Dec checkpoint (FB 500) needs +457 in 1 day → OFF pace (missed). Web 36 GA4 sessions → OFF pace (needs 300), and falling 3 days in a row (75 → 50 → 60 → 36 over 26–29 Dec; holiday week, but no source is growing). IG +28 (after +32, +55) = still the only channel growing, slowing for the 3rd day.
- **29 Dec 20:16 MYT: FB Page followers 42 / 5,000 (28 Dec: 40 → +2) · website: Cloudflare NOT read (dashboard signed out in the built-in browser; the run does not sign in) — GA4 28 Dec (full day): 60 sessions / 1,000 (27 Dec: 50 → +10): Direct 37 (8 s, the only key event), Organic Social 17 (76 % engaged but 2 s = previews), AI Assistant 4 (17 s), Organic Search 1 (1 min 28 s), Referral 1 (4 min 06 s), Unassigned 1; 1 key event** · IG **1,184 followers** (28 Dec 1,152 → +32, slowest day since 22 Dec).
- Pace 29 Dec: 31 Dec checkpoint (FB 500) needs ≈ +229/day for 2 days; actual +2 → OFF pace (not reachable). Web 60 GA4 sessions → OFF pace (needs 300). IG +32 (after +55) = still the only channel growing, slower today: 9 of the last 14 Reels are at 150–330 (5 of them still < 12 h).
- **28 Dec 20:20 MYT: FB Page followers 40 / 5,000 (27 Dec: 40 → ±0) · website: Cloudflare NOT read (dashboard signed out in the built-in browser; the run does not sign in) — GA4 27 Dec (full day): 50 sessions / 1,000 (26 Dec: 75 → −25, lowest since 18 Dec): Direct 33 (12 s), Organic Social 13 (85 % engaged, 18 s, 3 of the 4 key events), AI Assistant 3 (44 s), Unassigned 3 (1 min 33 s, 1 key event); 4 key events** · IG **1,152 followers** (27 Dec 1,097 → +55, best day since 23 Dec).
- Pace 28 Dec: 31 Dec checkpoint (FB 500) needs ≈ +153/day for 3 days; actual +0 → OFF pace (not reachable). Web 50 GA4 sessions → OFF pace (needs 300). IG +55 = the only channel growing (+38, +40, +37 before).
- **27 Dec 20:17 MYT: FB Page followers 40 / 5,000 (26 Dec: 39 → +1) · website: Cloudflare NOT read (dashboard signed out in the built-in browser; the run does not sign in) — GA4 26 Dec (full day): 75 sessions / 1,000 (25 Dec: 74 → +1): Direct 43 (7 s), Organic Social 22 (91 % engaged but 4 s = previews), AI Assistant 7 (22 s), Unassigned 5, Referral 2 (1 min 25 s), Organic Search 1; 0 key events** · IG **1,097 followers** (26 Dec 1,059 → +38).
- Pace 27 Dec: 31 Dec checkpoint (FB 500) needs ≈ +115/day for 4 days; actual +1 → OFF pace (not reachable). Web 75 GA4 sessions → OFF pace (needs 300). IG +38 = the only channel growing (+40, +37, +79 before).
- **26 Dec 20:25 MYT: FB Page followers 39 / 5,000 (25 Dec: 38 → +1) · website: Cloudflare NOT read (dashboard signed out in the built-in browser; the run does not sign in) — GA4 25 Dec (full day): 74 sessions / 1,000 (24 Dec: 77 → −3): Direct 46 (18 s), Organic Social 22 (6 s = mostly previews, but both key events), Unassigned 6, AI Assistant 2, Referral 2 (37 s); 2 key events** · IG **1,059 followers** (25 Dec 1,019 → +40).
- Pace 26 Dec: 31 Dec checkpoint (FB 500) needs ≈ +92/day for 5 days; actual +1 → OFF pace (not reachable). Web 74 GA4 sessions → OFF pace (needs 300). IG +40 = still the only channel growing (+37, +79, +46 before).
- **25 Dec 20:35 MYT: FB Page followers 38 / 5,000 (24 Dec: 36 → +2) · website: Cloudflare NOT read (dashboard signed out in the built-in browser; the run does not sign in) — GA4 24 Dec (full day): 77 sessions / 1,000 (23 Dec: 53 → +24, best since 20 Dec): Direct 52 (15 s), Organic Social 14 (93 % engaged, 29 s = readers), Unassigned 7 (3 min 20 s), AI Assistant 5 (31 s, the only key event), Organic Search 2, Referral 2 (1 min 32 s); 1 key event** · IG **1,019 followers** (24 Dec 982 → +37; first day over 1,000).
- Pace 25 Dec: 31 Dec checkpoint (FB 500) needs ≈ +77/day for 6 days; actual +2 → OFF pace (not reachable). Web 77 GA4 sessions → OFF pace (needs 300). IG +37 = still the only channel growing. 7-day first-user sources (GA4): direct 195, facebook/social 134, chatgpt 22, Instagram 45 (ig/dm 15 + ig/social 14 + instagram.com 11 + l.instagram.com 5).
- **24 Dec 20:30 MYT: FB Page followers 36 / 5,000 (23 Dec: 34 → +2) · website: Cloudflare NOT read (dashboard signed out in the built-in browser; the run does not sign in) — GA4 23 Dec (full day): 53 sessions / 1,000 (22 Dec: 63 → −10): Direct 27 (4 s), Organic Social 16 (2 s = previews/bounces), AI Assistant 6 (23 s, both key events), Unassigned 4, Referral 3 (1 min 17 s), Organic Search 1 (3 min 25 s); 2 key events** · IG 982 followers (23 Dec 903 → **+79 = best day since 12 Dec**; carried by the 2 crowd-contrast hits, Tokyo markets skip-3 + Osaka edition).
- Pace 24 Dec: 31 Dec checkpoint (FB 500) needs ≈ +66/day for 7 days; actual +2 → OFF pace (not reachable). Web 53 GA4 sessions → OFF pace (needs 300), lowest since 18 Dec. IG +79 = the only channel growing, and accelerating again.
- **23 Dec 20:17 MYT: FB Page followers 34 / 5,000 (22 Dec: 33 → +1) · website: Cloudflare NOT read (dashboard signed out in the built-in browser; the run does not sign in) — GA4 22 Dec (full day): 63 sessions / 1,000 (21 Dec: 62 → +1): Organic Social 37 (86 % engaged but 5 s average), Direct 22 (11 s), Unassigned 3, AI Assistant 1, Organic Search 1, Referral 1; 2 key events** · IG 903 followers (22 Dec 857 → **+46**, back up after 3 slower days; driven by "Packed vs worth it: Osaka edition").
- Pace 23 Dec: 31 Dec checkpoint (FB 500) needs ≈ +58/day for 8 days; actual +1 → OFF pace (not reachable). Web 63 GA4 sessions → OFF pace (needs 300); social visitors back to 5 s. IG +46 = the only channel growing; first day over 900.
- **22 Dec 20:15 MYT: FB Page followers 33 / 5,000 (21 Dec: 33 → ±0) · website: Cloudflare NOT read (dashboard signed out in the built-in browser; the run does not sign in) — GA4 21 Dec (full day): 62 sessions / 1,000 (20 Dec: 74 → −12): Direct 41 (9 s), Organic Social 20 (65 % engaged, 19 s, the only key event), Unassigned 2, AI Assistant 1; 1 key event** · IG 857 followers (21 Dec 836 → +21, slowest day since 7 Dec).
- Pace 22 Dec: 31 Dec checkpoint (FB 500) needs ≈ +52/day for 9 days; actual +0 → OFF pace (not reachable). Web 62 GA4 sessions → OFF pace (needs 300), lowest since 15 Dec. IG +21 (after +31, +37) = still the only channel growing, but slowing 3 days in a row.
- **21 Dec 20:16 MYT: FB Page followers 33 / 5,000 (20 Dec: 30 → +3, best day since 16 Dec) · website: Cloudflare NOT read (dashboard signed out in the built-in browser; the run does not sign in) — GA4 20 Dec (full day): 74 sessions / 1,000 (19 Dec: 68 → +6): Organic Social 35 (83 % engaged, 29 s average = 4× the 7 s of 19 Dec), Direct 26, Unassigned 7, AI Assistant 5, Referral 3 (1 min 13 s), Organic Search 2; 2 key events** · IG 836 followers (20 Dec 805 → +31).
- Pace 21 Dec: 31 Dec checkpoint (FB 500) needs ≈ +47/day for 10 days; actual +3 → OFF pace (not reachable). Web 74 GA4 sessions → OFF pace (needs 300), but social visitors read again (29 s). IG +31 (+37, +36 before) = still the only channel growing, slowing a little.
- **20 Dec 20:16 MYT: FB Page followers 30 / 5,000 (19 Dec: 30 → ±0, first flat day since 9 Dec) · website: Cloudflare NOT read (dashboard signed out in the built-in browser; the run does not sign in) — GA4 19 Dec (full day): 68 sessions / 1,000 (18 Dec: 52 → +16): Organic Social 43 (88 % engaged but 7 s average), Direct 19, AI Assistant 4 (1 min 02 s), Unassigned 2, Referral 1; 2 key events** · IG 805 followers (19 Dec 768 → +37).
- Pace 20 Dec: 31 Dec checkpoint (FB 500) needs ≈ +43/day for 11 days; actual +0 → OFF pace (not reachable). Web 68 GA4 sessions → OFF pace (needs 300); social visitors back to 7 s (22 s on 18 Dec). IG +37 (+36, +49 before) = the only channel growing.
- **19 Dec 20:15 MYT: FB Page followers 30 / 5,000 (18 Dec: 29 → +1) · website: Cloudflare NOT read (dashboard signed out in the built-in browser; the run does not sign in) — GA4 18 Dec (full day): 52 sessions / 1,000 (17 Dec: 73 → −21): Organic Social 30 (90 % engaged, 22 s average, both key events), Direct 16, AI Assistant 3, Referral 2, Unassigned 2; 2 key events** · IG 768 followers (18 Dec 732 → +36).
- Pace 19 Dec: 31 Dec checkpoint (FB 500) needs ≈ +39/day for 12 days; actual +1 → OFF pace (not reachable with the current levers). Web 52 GA4 sessions → OFF pace (needs 300); the social visitors that do come now read (22 s). IG +36 (after +46, +49) = still the only channel growing, slightly slower.
- **18 Dec 20:15 MYT: FB Page followers 29 / 5,000 (17 Dec: 28 → +1) · website: Cloudflare NOT read (dashboard signed out in the built-in browser; the run does not sign in) — GA4 17 Dec (full day): 73 sessions / 1,000 (16 Dec: 73 → ±0): Organic Social 38 (87 % engaged but 8 s average), Direct 26, AI Assistant 6, Unassigned 4, Referral 2; 1 key event** · IG 732 followers (17 Dec 683 → +49).
- Pace 18 Dec: 31 Dec checkpoint (FB 500) needs ≈ +36/day for 13 days; actual +1 → OFF pace (500 by 31 Dec is not reachable with the current levers). Web 73 GA4 sessions → OFF pace (needs 300). IG +49 = steady (+46, +49), the only channel growing.
- **17 Dec 20:35 MYT: FB Page followers 28 / 5,000 (16 Dec: 27 → +1) · website: Cloudflare READ: 170 visits / 242 page views in the last 24 h (bots excluded) / 1,000 (16 Dec: 103 → +67) — GA4 16 Dec (full day): 73 sessions (15 Dec: 56 → +17): Facebook 28 (0 s average = not readers), Direct 17, Instagram 13, AI assistants 12** · IG 683 followers (16 Dec 637 → +46).
- Pace 17 Dec: 31 Dec checkpoint (FB 500) needs ≈ +34/day for 14 days; actual +1 → OFF pace. Web 170 CF visits, but 64 carry a Facebook referrer that reads 0 s, and 66 are from Malaysia (partly us) → OFF pace (needs 300). IG +46 = best day since 12 Dec (+55).
- **16 Dec 20:15 MYT: FB Page followers 27 / 5,000 (15 Dec: 24 → +3) · website: Cloudflare READ again (signed in): 103 visits / 119 page views in the last 24 h (bots excluded) / 1,000 (last read 13 Dec: 84) — GA4 15 Dec (full day): 56 sessions (14 Dec: 62 → −6) — Direct 28, Organic Social 17, AI Assistant 8, Organic Search 0** · IG 637 followers (15 Dec 599 → +38).
- Pace 16 Dec: 31 Dec checkpoint (FB 500) needs ≈ +32/day for 15 days; actual +3 → OFF pace. Web 103 CF visits / 56 GA4 sessions → OFF pace (needs 300); see the 16 Dec snapshot: part of the Facebook visits look automated.
- **15 Dec 20:16 MYT: FB Page followers 24 / 5,000 (14 Dec: 23 → +1) · website: Cloudflare NOT read (signed out; the run does not sign in) — GA4 14 Dec (full day): 62 sessions / 1,000 (13 Dec: 59 → +3) — Organic Social 26 (92 % engaged, 24 s), Direct 21, AI Assistant 15, Organic Search 0** · IG 599 followers (14 Dec 565 → +34).
- Pace 15 Dec: 31 Dec checkpoint (FB 500) needs ≈ +30/day for 16 days; actual +1 → OFF pace. Web 62 GA4 sessions → OFF pace (needs 300). IG +34 = slowest day since 7 Dec (no Reel of the last 24 h is above 1,124 yet).
- December earnings goal ($50, Ling 15 Dec): $13.50 pending as logged in brain/decisions.md (first Klook booking, from a keyword DM); not re-read by this run.
- **14 Dec 20:15 MYT: FB Page followers 23 / 5,000 (13 Dec: 22 → +1) · website: Cloudflare NOT read (dashboard signed out again in the built-in browser; the run does not sign in) — GA4 13 Dec (full day): 59 sessions / 1,000 (10 Dec full day 58; 11–12 Dec not read) — Organic Social 22 (86 % engaged), Direct 21, AI Assistant 11, Organic Search 3** · IG 565 followers (13 Dec 524 → +41).
- Pace 14 Dec: 31 Dec checkpoint (FB 500) needs ≈ +28/day for 17 days; actual +1 → OFF pace. 9 FB Reels in 24 h: the 3 night ones (21:37, 01:13, 04:23 MYT) got 129–191 plays, the 2 daytime ones (07:37, 10:44) 2 each — and for the first time an EVENING one got stuck (Otaru with kids 23:29 MYT → 5 plays while it did 2,573 on IG). Web ~59 GA4 sessions/day → OFF pace (needs 300). IG +41/day.
- **13 Dec 20:20 MYT: FB Page followers 22 / 5,000 (12 Dec: 22 → +0) · website: Cloudflare READ (signed in): 84 visits / 99 page views in the last 24 h (bots excluded) / 1,000 (12 Dec: 113 → −29) — GA4 not read this run** · IG 524 followers (12 Dec 486 → +38).
- Pace 13 Dec: 31 Dec checkpoint (FB 500) needs ≈ +26.6/day for 18 days; actual +0 → OFF pace. 10 FB Reels in 24 h but 6 sat at 0–2 plays (4 in the 07:35–14:20 MYT window + Niseko/Sapporo 01:19 + Bullet train) → only 2 got a real test (Suica 198, Biei 144). Web: 84 CF visits → OFF pace (needs 300). IG +38/day (slowest since 7 Dec; no new Reel broke 3K).
- **12 Dec 20:20 MYT: FB Page followers 22 / 5,000 (11 Dec: 20 → +2) · website: Cloudflare READ (signed in): 113 visits / 131 page views in the last 24 h (bots excluded) / 1,000 (11 Dec: 91 → +22) — GA4 not read this run** · IG 486 followers (11 Dec 431 → +55).
- Pace 12 Dec: 31 Dec checkpoint (FB 500) needs ≈ +25/day for 19 days; actual +2 → OFF pace (×12 short). FB Reels ran all day (8 new) but 5 of them sat at 0–13 plays (07:40–14:14 MYT slot again + Hakone at 23:21). Web: 113 CF visits (Malaysia 49 = partly us) → OFF pace (needs 300). IG +55/day still the only steep curve (slower than +91/+93: no new Reel broke 5K today).
- **11 Dec 20:30 MYT: FB Page followers 20 / 5,000 (10 Dec: 19 → +1) · website: Cloudflare READ again (signed in): 91 visits / 108 page views in the last 24 h (bots excluded) / 1,000 — GA4 10 Dec (full day): 58 sessions (9 Dec: 55 → +3)** · IG 431 followers (10 Dec 338 → **+93, best day ever again**).
- Pace 11 Dec: 31 Dec checkpoint (FB 500) needs ≈ +24/day for 20 days; actual +1 → OFF pace (×24 short). FB Reels ran all day (7 new), evening/night ones 142–250 plays, the 14:11 MYT one stuck at 1 (P4 again). Web: CF 91 visits ≈ GA4 ~58 sessions → OFF pace (needs 300). IG +93/day is the only steep curve; IG→web is now visible (CF referrers l.instagram.com 8 + instagram.com 6 = 14 visits in 24 h).
- **10 Dec 20:30 MYT: FB Page followers 19 / 5,000 (9 Dec: 16 → +3, first rise in 3 days = first day FB Reels ran again) · website: Cloudflare NOT read (signed out again) — GA4 9 Dec (full day): 55 sessions / 1,000 (8 Dec: 37 → +18)** · IG 338 followers (9 Dec 247 → **+91, best day ever**).
- Pace 10 Dec: 31 Dec checkpoint (FB 500) needs ≈ +23/day for 21 days; actual +3 → OFF pace (×8 short). FB Reels back since 9 Dec 20:56 (light cross-post workflow): 10 new FB Reels in 24 h, evening/night ones all 144–197 plays, 07:00–15:00 MYT ones stuck again. Web 55 GA4 sessions/day → OFF pace (needs 300). IG +91/day is the only steep curve.
- **9 Dec 20:30 MYT: FB Page followers 16 / 5,000 (8 Dec: 16 → +0, 2nd flat day in a row) · website: Cloudflare NOT read (signed out again) — GA4 8 Dec (full day): 37 sessions / 1,000 (7 Dec: 44 → −7)** · IG 247 followers (8 Dec 200 → +47, new best day).
- Pace 9 Dec: 31 Dec checkpoint (FB 500) needs ≈ +22/day for 22 days; actual +0 for 2 days → OFF pace. Same cause as 8 Dec: no FB Reel since 7 Dec 10:44 MYT (cross-post step disabled); 3 new text posts today got 0–1 views. Web 37 GA4 sessions/day → OFF pace (needs 300). IG is the only channel growing (+45, +47).
- **8 Dec 20:30 MYT: FB Page followers 16 / 5,000 (7 Dec: 16 → +0, first flat day since 29 Nov) · website: Cloudflare NOT read (signed out again; run did not sign in) — GA4 7 Dec (full day): 44 sessions / 1,000 (6 Dec read ≈ 40–50/day); 8 Dec not processed yet** · IG 200 followers (7 Dec 155 → **+45, best day ever**).
- Pace 8 Dec: 31 Dec checkpoint (FB 500) needs ≈ +21/day for 23 days; actual +0 today → OFF pace. Cause is known: the FB Reel cross-post step has been DISABLED since 7 Dec 10:52 (brain/decisions.md, n8n timeouts/out-of-memory) → no FB Reel since 7 Dec 10:44 MYT; FB now only gets text posts (0–7 views each). Web 44 GA4 sessions/day → OFF pace (needs 300). IG is the only steep curve (+45/day).
- **7 Dec 20:20 MYT: FB Page followers 16 / 5,000 (6 Dec: 14 → +2) · website: Cloudflare NOT read (signed out again; run did not sign in) — GA4 6–7 Dec (7 Dec partial): 81 sessions ≈ 40–50/day / 1,000 (6 Dec read ≈ 55/day over 7 days incl. bots)** · IG 155 followers (6 Dec 135 → +20).
- Pace 7 Dec: 31 Dec checkpoint (FB 500) needs ≈ +20/day for 24 days; actual +2 today, +1.3/day over 4 days → OFF pace. Web ~40–50 GA4 sessions/day → OFF pace (needs 300). IG +20/day = the only steep curve.
- **6 Dec 20:15 MYT: FB Page followers 14 / 5,000 (3 Dec: 10 → +4 in 3 days; no runs 4–5 Dec) · website: Cloudflare NOT read (signed out again) — GA4 last 7 days ≈ 390 sessions ≈ 55/day / 1,000 (3 Dec ≈ 35–40/day); a real share is bots/previews (top cities Prineville 47 + Boardman 43 = data centres; commons.wikimedia.org 67 referral sessions at 0 s)** · IG 135 followers (3 Dec 45 → +90 in 3 days; 106 this morning).
- **3 Dec 20:15 MYT: FB Page followers 10 / 5,000 (2 Dec: 9 → +1) · website: Cloudflare NOT read (dashboard signed out again in the built-in browser) — GA4 2–3 Dec (3 Dec partial): 72 sessions ≈ 35–40/day / 1,000 (vs 48 for 1–2 Dec; GA4 counts fewer than Cloudflare)** · IG 45 followers (2 Dec 36 → +9, best day so far).
- 2 Dec 20:16 MYT: FB Page followers 9 / 5,000 (1 Dec: 6 → +3) · website: Cloudflare NOT read (dashboard signed out in the built-in browser; not signed in by the run) — GA4 1–2 Dec (2 Dec partial): 48 sessions ≈ 25–30/day / 1,000 (GA4 counts fewer than Cloudflare; 1 Dec Cloudflare 94 visits, not comparable)** · IG 36 followers (1 Dec 29 → +7, best day so far).
- 1 Dec: FB 6 · web 94 (CF) · IG 29. 30 Nov: FB 3 · web 104 · IG 25. 29 Nov: FB 2 · web 36 · IG 21. 26 Nov: FB 2 · web 65 · IG 15. 25 Nov: FB 1 · web 87 · IG 11.
- Checkpoint 31 Dec: FB 500 · web 300/day. 6 Dec: FB needs ≈ +19.4/day for 25 days; actual +1.3/day over 3 days (10 → 14), +1.7/day over 7 days (2 → 14) → OFF pace. Web ~55 GA4 sessions/day (incl. bots) → OFF pace. IG is the only channel on a steep curve. 3 Dec: needed FB pace ≈ +17.5/day for 28 days; actual +1 today, +2.3/day over 4 days → OFF pace. Web OFF pace (~35–40 GA4 sessions/day). (2 Dec note:) Needed FB pace ≈ +17/day for 29 days; actual +3/day for 3 days → OFF pace (but rising: +1, +3, +3). Web: OFF pace (~65–95/day incl. own checks; GA4 ~25–30 real sessions/day).

## Status (26 Nov, 20:17 MYT snapshot perf/2026-11-26.json)
- IG: 22 Reels, 15 followers. FB: 41 items (19 Reels, 22 text/photo posts), 2 followers.
- FB API now returns reactions, comments, post_media_view (views) and post_clicks; shares and reach (post_total_media_view_unique) are still NOT in the JSON (n8n not changed).
- fb-queue.json still has no "type"/"style" fields. Tagged by hand from the text: on 25–26 Nov the FIRST no-link posts ran (E5): 5 PLACE CARDS (-1 items: fb-odori-1, fb-joya-1, fb-nabana-1, fb-tenshiba-1, fb-gluhwein-1; ~270–380 characters, photo, question or follow line, no link) and 4 PRACTICAL-WITH-LINK (-2 items: fb-gluhwein-2, fb-tenshiba-2, fb-odori-2, fb-joya-2; ~930–1,030 characters + link). No guess-where yet.
- Website (Cloudflare, last 24 h, bots excluded): 65 visits, 69 page views. Referrers: direct 37, www.facebook.com 17, m.facebook.com 10, google 1. Top paths: / 16, kyoto-in-december-2026 8, osaka-christmas-markets-2026 6, tokyo-christmas-markets-2026 5, shinjuku-two-hours-before-dinner 4 (again = exactly the guides our newest FB posts link to). Countries: Malaysia 28, US 25, Ireland 6. Devices: Windows desktop 51 of 65.
- ⚠ FB→web is still UNVERIFIED and now looks mostly non-human: 27 "facebook.com" visits in 24 h, while the FB API shows 0–3 views and 0 clicks on every link post. GA4 (28 days to 25 Nov): 124 sessions; Organic Social 56 sessions with ~1 s average engagement; Organic Search 5 sessions, 10 s. A 1-second "visit" is a link-preview/scan or a bounce, not a reader. Malaysia (28) is probably our own team checking pages. Honest reading: real human visits are a small fraction of 65.
- Pinterest: no new data this run.

## 31 DEC CHECKPOINT (STRATEGY 7b: FB 500 · web 300/day) — Thu 31 Dec
- Result: FB 43 (missed ×11.6), web 29 GA4 sessions on 30 Dec (missed ×10), IG 1,233 (not a 7b goal; +≈ 37/day over December). Honest reading: Reels reach is real on IG, but neither FB follows (+0–2/day for 4 weeks) nor website visits (falling since 26 Dec, holiday week) respond to anything we changed in December. The 28 Feb checkpoint (FB 2,000 · web 1,000/day) is out of reach at today's slopes; the plan, not the facts, should change (needs Ling's view on the target dates).
- 2 levers for January: (1) FB: every IG Reel ≥ 1,300 at 20 h gets an FB copy in 18:00–01:30 MYT (E67, still only partly applied: today Daimaru 389 and Sapporo-food 355 plays in the evening slot v Tokyo hot spring 44 and Arashiyama 48 posted 09:09/14:19 MYT = P4 for the 5th week). (2) Web: Organic Search is 1 session/day; social visits are 3 s previews. Only search can lift web → Search Console check of the top 10 guides (indexed? impressions?) before any new page.

## WEEKLY REVIEW (Sun 27 Dec, vs STRATEGY 7b checkpoints)
- FB: 40 followers (20 Dec: 30) → +10 in a week (+1.4/day; +8 the two weeks before). 31 Dec checkpoint 500 → NOT on track and not reachable (needs +115/day for 4 days). Website: GA4 53–77 sessions/day all week (26 Dec 75), Organic Search 0–2 sessions/day, Cloudflare not read once this week (signed out) vs 300 → NOT on track (×4 short). IG: 805 → 1,097 (+292, ≈ +42/day, same as last week) = the only steep curve. The 28 Feb checkpoints (FB 2,000 · web 1,000/day) are out of reach at today's slopes (FB would need ≈ +31/day, web ×13) — the plan needs a new lever, not more of the same.
- What worked this week: P17 crowd contrast in big cities (Tokyo markets 16,324 = best Reel ever; Osaka 10,321; Fukuoka 4,286 / 180 saves; Sapporo 2,467), "don't" with one real moment + a cost (Bus 2,369, Taxi 1,595, pubs 1,772), NEW setting-specific "3 mistakes at <place>" (bullet train 2,344 / 69 saves in 13 h, ryokan 1,126). What didn't: smaller / less-searched cities in the contrast frame (Kanazawa 188, Okinawa 406), prep/logistics tips with no place pain (eSIM 168, snow day train or bus 187, Fuji tour 176), "yes it's fine" answers (Kinosaki 517), every FB text post (0–11 views).
- Lever 1 next week — FB FOLLOWS via FB-native Reel hooks: Hokkaido Local Guide (FB-first, 3 fixed slots a day, second-person "you're <doing X> wrong / the hard way" + the fix with a number) went 3.2K → 4.9K in 10 days while our ~4 FB Reels a day sit at a flat 150–290 plays and +1 follow/day. Test the second-person "You're <doing X> the hard way" hook on our next 6 FB Reel copies (E61 on video) and compare plays + follows with this week's 4-a-day baseline.
- Lever 2 next week — WEBSITE needs a non-social source: Organic Search is 0–2 sessions/day and social visitors read 4–7 s. The only readers are AI Assistant (22 s) and Referral. Re-check Search Console for the top 10 guides (indexed? impressions?) before writing more pages, and keep one guide link per winning Reel (P17 cities) in caption line 2.

## WEEKLY REVIEW (Sun 20 Dec, vs STRATEGY 7b checkpoints)
- FB: 30 followers (13 Dec: 22) → +8 in a week (+1.1/day, the same as last week); 31 Dec checkpoint 500 needs ≈ +43/day for 11 days → NOT on track (×40 short; 500 by 31 Dec is out of reach with the current levers). Website: GA4 52–73 sessions/day (68 on 19 Dec), Cloudflare 103–170 visits on the 2 days it was read, vs 300 → NOT on track (×4 short); much of "facebook/social" is still previews (7–8 s, data-centre cities). IG: 524 → 805 (+281, ≈ +40/day) = the only steep curve, but slower than the week before (+389).
- What worked this week: Hokkaido "what changed this year" (6,585 / 164 saves / 150 shares, still climbing at 56 h = E46 confirmed once), "pick one of 3" planning (How many days in Hokkaido 2,757; Jan or Feb 2,405), airport "don't" hook (New Chitose taxi 2,164 in 8 h), day-and-place food (Daimaru sushi on a Thursday 2,079 / 39 shares), practical winter (Osaka what to wear 1,961, 16.6 s watch). What didn't: process hooks without a pain ("how to see it in one day" Shirakawa-go 187, Jozankei "3 steps" 206), spring/summer plan-ahead (182–204), Japan-wide dated hooks (bullet train 561), every FB text post (0–5 views), every FB Reel posted 02:30–14:30 MYT.
- Lever 1 next week — FB SLOT, still the single biggest loss: in the last 24 h 9 of 9 FB Reels posted 02:41–14:19 MYT got 0–6 plays (incl. the 2 IG winners: New Chitose taxi 0, Daimaru sushi 1), while 16:16–21:34 MYT ones got 57–284. Third week in a row. Move every FB copy to 16:00–01:30 MYT (or post fewer FB Reels and only in that window: the 17 Dec proposal waits for Ling).
- Lever 2 next week — FB FOLLOWS FROM IG: IG gains ≈ 40/day, FB ≈ 1/day and FB posts give 0 follows. The only follower path that does not depend on FB's Reel test is our own audience: a "we also post on Facebook: Japan by Station" line on the IG end card / pinned comment of the 2 best Reels each day and the "Follow on Facebook" block on every guide (7b lever 3). Measure FB follows per day for 5 days.

## WEEKLY REVIEW (Sun 13 Dec, vs STRATEGY 7b checkpoints)
- FB: 22 followers (6 Dec: 14) → +8 in a week (+1.1/day); 31 Dec checkpoint 500 needs ~26.6/day for 18 days → NOT on track (×24 short; 500 by 31 Dec is no longer realistic with the current levers). Website: Cloudflare 84–113 visits/day (GA4 ~55–58 sessions; real readers ≈ 30–60) vs 300 → NOT on track (×3–4 short). IG: 135 → 524 in 7 days (3.9×) = the only channel on a steep curve.
- What worked this week: Hokkaido winter one-place "3 things" (P8; New Chitose 13,723 / 545 saves), Hokkaido food choice + money answers (Seafood breakfast 4,541 / 249 saves; rail pass 5,224 / 182 saves / 41 comments), big station/airport + one job (Osaka Station→airport 2,941, Sapporo Station dinners 3,164), and NEW: Tokyo practical money/time answers (Suica or ¥2,000 pass 1,995 / 14.9 s; Tsukiji right day and hour 2,627 / 74 saves). What didn't: promo hooks for our planner (2 of 2 at ~160 / < 2 s), booking verbs (7 of 7 < 610), diary "stops we loved" (Furano twice), non-Hokkaido pass/price (Hakone 190, Kobe 181), famous-sight lists without a pain (Senso-ji 158, Himeji 180), every FB text post (0–8 views).
- Lever 1 next week — FB DISTRIBUTION, for real: the 15:00/16:00–08:00 MYT cross-post rule (P4, 6 Dec) is STILL not applied: 8 of 8 FB Reels posted 07:35–14:20 MYT on 12–13 Dec got 0–7 plays, while 7 of 9 evening/night ones got 57–212. Half of all FB Reels this week were thrown away. Move the FB copy of every daytime Reel to the next 18:00–01:30 MYT slot, and re-run the IG winners that got stuck on FB (Seafood breakfast 4 plays, Tsukiji 2, Niseko 7, Osaka Station→airport never posted).
- Lever 2 next week — EVERY REEL ↔ ONE GUIDE PAGE: the CF top paths follow the Reels every single day (today snow monkeys 6, Tokyo markets 5, last train 4 = the 3 Reels of the day), but at only 4–9 visits each. Each Reel needs its own guide slug in the end card, caption line 2 and /links (not "link in bio" only), and the guide pages need a "Follow on Facebook" block (lever 3) — that is the only FB-follow path that doesn't depend on FB's Reel test.

## WEEKLY REVIEW (Sun 6 Dec, vs STRATEGY 7b checkpoints)
- FB: 14 followers (29 Nov: 2) → +12 in a week; the 31 Dec checkpoint (500) needs ~19/day → NOT on track (×11 short). Website: GA4 ~55 sessions/day incl. bots (29 Nov ~36) vs 300 → NOT on track. IG: 21 → 135 in 7 days (6×) = the only channel growing fast.
- What worked: one-place practical LISTs on IG — station "mistakes" (Osaka Station 1,842, Sapporo Station 1,862 in 9 h), station food/"4 meals" (Tokyo Station breakfasts 1,695, Shin-Osaka 1,526, Umeda 1,520), price-choice transport ("¥580 or ¥1,450?" 1,690 / 14 s watch; "¥410, ¥490 or ¥580?" 1,507 in 8 h), Namba 5 things 2,113 / 113 saves. What didn't: Kyoto topics (4 of 4 under 300), news/AI-word (166), Tokyo trains (191), reposts (stopped), every FB text post (0–6 views, ~60 posts now).
- Lever 1 next week — FB Reel DISTRIBUTION: every unstuck FB Reel gets a flat ~190–290-view test and none broke out this week, and 8 of 12 cross-posted 07:00–15:00 MYT got stuck (12:00–14:30 slot 6 of 6 stuck since 4 Dec). E13 (evening-only FB cross-posting) still has not started after 6 days — start it now; this alone recovers ~1/3 of FB Reels.
- Lever 2 next week — CONVERT IG momentum: IG gains ~30 followers/day but GA4 shows only 8 "ig/social" users in 7 days and FB +1–2/day. Put the Page name + "full map on japanbystation.com" on the end card and in the first caption line of the winning series (station mistakes, station eats, price-choice transport), and keep making those series (2–3/day), Osaka/Sapporo/Tokyo Station first, Kyoto last.

## Snapshot 1 Jan 20:17 MYT (perf/2027-01-01.json, stats webhook 12:16 UTC; the plain page load finished after ~4 min this time; compact form; follows per post NOT read)
| Reel (posted MYT) | type | age | IG reach | watch s | saves / shares | FB plays (slot) |
|---|---|---|---|---|---|---|
| **Sapporo in February? 3 things that change (21:37, 31 Dec)** | "what changes" season (signal 86/87) | 22.7 h | **1,974** | 10.0 | **50 / 30** | **257** (21:37) |
| **Hakone day trip from Tokyo? 2 things to know first (14:10)** | day trip "things to know" | **6 h** | **1,446** | 8.8 | 28 / 17 | 158 (14:11) |
| 3 mistakes tourists make in a Japanese food hall (23:30, 31 Dec) | setting "3 mistakes" | 20.8 h | 1,341 | 12.7 | 12 / 1 | – |
| HU1 Should you pack your Japan trip full, or leave it loose? (19:46, 31 Dec) | format "human" (60–75 s) | 24.5 h | 1,097 | **13.7** | 16 / 2 | – |
| HU Why does your first hour in Japan decide the whole trip? (02:52) | format "human" | 17.4 h | 685 | 12.5 | 9 / 0 | – |
| HU Why is the last day of every trip such a mess? (18:09) | format "human" | 2 h | 319 | 10.8 | 0 / 3 | 32 (18:09) |
| Kanazawa's 2 local lunches (04:30) | local food (smaller city) | 15.8 h | 444 | 4.4 | 1 / 0 | 238 (04:31) |
| Snow with Mt Fuji behind you? 2 places near Tokyo (01:17) · Skiing in Hokkaido with kids? 3 things (07:36) · Want snow near Osaka/Kyoto? 2 places (10:51) · Sapporo Snow Festival week? 3 things to book (12:28) · GALA Yuzawa 3 things (16:17) | SKI/SNOW logistics cluster | 19 · 12.7 · 9.4 · 7.8 · 4 h | 254 · 248 · 171 · 240 · 216 | 4.7 · 8.4 · 6.2 · 5.8 · 5.7 | 1/0 · 3/2 · 0/0 · 1/0 · 1/0 | – |
| Day trip to Nara? Eat these 2 local dishes (09:08) | local food (Kansai) | 11 h | 172 | 4.4 | 0 / 0 | **258** (09:09) |
| 24–48 h movers: Niseko/Furano/Sapporo ski base (28 h) 258 → **1,943 / 31 shares / 16.3 s** (ski exception: a CHOICE between 3 bases, not logistics) · Arashiyama (30 h) 512 → 936 · First trip to Kyoto 189 → 878 / 26 saves · Tokyo Station character shops 738 → 1,245 · Kobe day trip (40 h) **1,596 / 41 saves** · Packed vs worth it Sapporo food (43 h) **2,010 / 51 saves** · Powder in Sapporo 408 → 645 · Tokyo hot spring 451 → 588 · Karuizawa 206 → 361 · Ski day trip from Tokyo 231 → 252 (final-ish) | | | | | | |
- Best IG (last 24 h): "Sapporo in February? 3 things that change" 1,974 / 50 saves / 30 shares in 23 h; fastest: Hakone day trip 1,446 in 6 h (same "day trip, 2 things to know first" frame as Kobe 1,596 — 2 of 2). Worst IG ≥ 9 h: Nara 2 local dishes 172 / 4.4 s and "snow near Osaka or Kyoto" 171 / 6.2 s; the 5 snow/ski logistics Reels of the day all 171–254 (signal 89 holds: 11 of 12 ski-logistics Reels < 650; the exception is the 3-way base choice).
- "human" test (PLAYBOOK, judge 3 + 6 Jan): HU1 13.7 s, first-hour 12.5 s, last-day 10.8 s at 2 h = the 3 highest watch times of the day except 2 ski/food ones, but far from the 20 s target and reach 685–1,097 (mid). Early signal only (n = 3, 2 < 24 h).
- Best FB (last 24 h): Sapporo in February 274 views / 257 plays (21:37 MYT) and **Nara 2 local dishes 272 / 258 plays at 09:09 MYT** (a DAYTIME slot that worked, and the top CF path today, 7 visits), Kanazawa 247 (04:31 MYT). Worst: Arashiyama 61 (14:19) and Tokyo hot spring 59 (09:09), both final. Daytime slots today: 59, 61, 158, 258 v evening 32 (2 h), 132, 257 → P4 still holds on 5 weeks of data, but today was mixed (honest: n = 7).
- FB text posts: NONE since 29 Dec (5th day). E68 (weeks to avoid in 2027) still not posted, while Japan.tokyo.official's version grew 21 → 634 / 33 / 280 shares in 2 days (FB-STYLE 1 Jan).
- FB FOLLOWS: +1 (44). No per-post follow data. FB→web: 0 clicks on the last-24 h Reels in the API (post_clicks 0), but CF shows 19 facebook.com referrals in 24 h (m. 12 + www 7) → clicks are on older Reels / link posts (Daimaru 9, Sapporo food 7 clicks, final).

## Snapshot 31 Dec 20:30 MYT (perf/2026-12-31.json, stats webhook 12:19 UTC; plain page load stalls, so the same read-only URL was fetched inside a localhost tab (~9 min); compact form; follows per post NOT read)
| Reel (posted MYT) | type | age | IG reach | watch s | saves / shares | FB plays (slot) |
|---|---|---|---|---|---|---|
| **Packed vs worth it: Sapporo food (01:20)** | crowd contrast (P17) | 19 h | **1,647** | 10.5 | **44** / 11 | **355** (01:20) |
| **Kobe day trip from Osaka? 2 things to know first (04:26)** | day trip "things to know" (Kansai) | 16 h | 1,351 | **12.4** | 36 / **19** | – |
| Tokyo Station: 33 character shops outside the gates (12:27) | one-place shopping (Tokyo) | 8 h | 738 | 7.3 | 17 / 3 | – |
| Arashiyama: 3 things to know before you go (14:18) | place "3 things to know" (Kyoto) | 6 h | 512 | 9.0 | 10 / 0 | 48 (14:19) |
| A Tokyo hot spring, open till 9 am (09:08) | clock-time place, no pain | 11 h | 451 | 7.9 | 4 / 0 | 44 (09:09) |
| Powder, but staying in Sapporo? 3 resorts in a day (07:34) · First time skiing in Hokkaido? 3 things (21:37, 30 Dec) · Ski day trip from Tokyo? 3 places (02:51) · Karuizawa ski + outlet (10:40) · Niseko/Furano/Sapporo ski base (16:21) | SKI logistics cluster | 13 · 22.7 · 17.5 · 9.6 · 4 h | **408 · 530 · 231 · 206** · 258 | 9.1 · 12.4 · 6.3 · 7.8 · 9.8 | 5/2 · 8/2 · 1/1 · 1/0 · 5/1 | – |
| Tokyo in winter? Give it 5 days (23:26, 30 Dec) | how-many-days | 21 h | 526 | 7.6 | 2 / 3 | 197 (23:27) |
| First trip to Kyoto? 3 things (18:09) · Pack full or leave it loose? (19:46) | place "3 things" · planning question | 2 · 0.5 h | 189 · 6 | – | – | 28 · – |
| 24–48 h movers: Sapporo in January (30 h) 1,635 → **2,292 / 33 shares / 13.6 s** · Daimaru Sapporo (26 h) 321 → **1,714 / 37 shares** · Raining in Tokyo (24.5 h) 5 → **1,670 / 40 saves** · Raining in Osaka (35 h) **1,872 / 51 saves** · Ikebukuro (32 h) 1,377 / 43 saves · JR Pass 3 mistakes (43 h) 1,593 / 45 · Kawagoe 218 → 644 · Koyasan 189 and Niseko rental 271 = stayed low · ≥ 48 h final: conveyor sushi 1,713 / 13.2 s · Tokyo trains 1,639 · Osaka gifts 1,691 · Namba 1,833 · A-or-B batch 198–365 (see P18) | | | | | | |
- Best IG (last 24 h): "Packed vs worth it: Sapporo food" 1,647 / 44 saves in 19 h (P17 crowd contrast, 6th hit). Best watch: Kobe day trip 12.4 s / 19 shares. Worst IG ≥ 12 h: "Ski on a day trip from Tokyo? 3 places" 231 / 6.3 s (17.5 h), then Powder-in-Sapporo 408 (13 h) and Tokyo hot spring 451 / 0 shares.
- Best FB (last 24 h): Daimaru Sapporo food hall 389 plays / 426 views / **7 clicks** (18:10 MYT, 30 Dec) and Packed vs worth it Sapporo food 355 / 370 views / 5 clicks (01:20 MYT). Worst: Tokyo hot spring 44 plays (09:09 MYT) and Arashiyama 48 (14:19 MYT) = both daytime (P4 again). 6 FB Reels; none of Kobe, Raining Tokyo, Raining Osaka, Ikebukuro, JR Pass got an FB copy (E67 still not applied).
- FB text posts: NONE since 29 Dec 13:27 MYT (fb-isetan-2 3 views final). E68 (2027 weeks to avoid) not posted. 0 reactions on every FB item except 1-likes.
- FB FOLLOWS: ±0 (43). No per-post follow data. FB→web: only Reels carry clicks (Daimaru 7, Sapporo food 5, Tokyo winter 2); GA4 Organic Social 14 sessions at 3 s = previews, so these clicks rarely become reads.

## Snapshot 30 Dec 20:20 MYT (perf/2026-12-30.json, stats webhook 12:20 UTC; plain page load stalls, so the same read-only URL was fetched inside a localhost tab (~8 min); compact form; follows per post NOT read)
| Reel (posted MYT) | type | age | IG reach | watch s | saves / shares | FB plays (slot) |
|---|---|---|---|---|---|---|
| **Sapporo in January? 2 things that changed (14:15)** | "what changed" (Hokkaido) | 6 h | **1,635** | **12.8** | 17 / **22** | 120 (14:15) |
| **3 mistakes tourists make with the Japan Rail Pass (01:14)** | setting "3 mistakes" | 19 h | 1,550 | **13.2** | **46** / 7 | – (no FB copy) |
| Raining in Osaka? 2 covered shopping streets (09:09) | rainy-day plan in one city | 11 h | 1,438 | 9.6 | **40** / 12 | – |
| Shopping in Ikebukuro? Sweets at Seibu, dinner at Tobu (12:28) | food/shopping in one place (Tokyo) | 8 h | 1,131 | 8.8 | 28 / 12 | – |
| One free day in Sapporo? Otaru or Noboribetsu (02:49) · Day trips from Sapporo: 2 plans to skip in winter (23:26, 29 Dec) | Hokkaido choice / "skip" | 17.5 · 21 h | 861 · 905 | 7.9 · 9.0 | 11/5 · 13/3 | – |
| Daimaru Sapporo food hall? 2 sale days (18:10) · Kawagoe 2 ways in (16:21) · Raining in Tokyo? 2 plans under a roof (19:47) | day-and-place food · route by base · rainy-day plan | 2.2 · 4 · 0.5 h | 321 · 218 · 5 | 8.1 · 4.7 · – | 6/4 · 3/2 · 1/0 | 21 (18:10) · – · – |
| Hungry at Shinjuku Station? Soba at 6:20, ramen all night (04:20) · Renting skis in Niseko? 3 things (08:13) · Koyasan day trip? You get about 7 hours (10:47) | clock-time food · Niseko prep · day-trip time | 16 · 12 · 9.5 h | **164 · 235 · 173** | **4.0 · 6.2 · 4.0** | 1/0 · 0/1 · 0/0 | – · 124 (08:41) · – |
| 24–48 h movers: conveyor sushi 3 mistakes (30 h) 1,425 → **1,700 / 13.2 s** · Tokyo trains 3 mistakes (47 h) 1,597 → 1,632 · Osaka gifts (34 h) 1,311 → **1,646 / 38 saves** · Fushimi Inari keep climbing 323 → 743 · Yokohama Chinatown 304 → 687 · Harajuku shrine 7 → 506 · Namba (50 h) **1,810 / 38 saves** (final) · convenience store 3 mistakes (54 h) **1,953 / 16.1 s** (final) · 2 things you can't bring (67 h) **3,058 / 55 shares** (final) · A-or-B batch at 37–45 h: Umeda v Harukas 348, Shibuya Sky alt 276, Kusatsu bus 259, Dotonbori boat 243, Shinjuku food tour 238, Arima 187 (26 h) = stayed low | | | | | | |
- Best IG (last 24 h): "Sapporo in January? 2 things that changed" 1,635 reach / 12.8 s / 22 shares in 6 h (fastest start of the day; 2nd "what changed" Hokkaido winner after 6,585 on 14 Dec). Most saved: JR Pass "3 mistakes" 46 saves (7th setting ≥ 1,300) and "Raining in Osaka? 2 covered shopping streets" 40 saves in 11 h. Worst IG ≥ 12 h: "Hungry at Shinjuku Station? Soba at 6:20, ramen all night" 164 / 4.0 s (16 h), then Niseko ski rental 235 (12 h); Koyasan "you get about 7 hours" 173 / 4.0 s at 9.5 h looks the same.
- Best FB (last 24 h): Niseko ski rental "3 things" 124 plays (08:41 MYT) and "what it costs per day" 111 (07:38), Sapporo in January 120 at 6 h (14:15). Daimaru 21 at 2 h. 4 FB Reels, 3 of them daytime; of the 6 IG winners of the last 2 days only Sapporo-January got an FB copy (E67 not applied yet). Older: USJ 266 views, Namba 219.
- FB text posts (type · fb-queue id): "butter dorayaki only at Isetan Shinjuku" (practical-with-link · fb-isetan-2) **3 views final** · no new text post since 29 Dec 13:27 MYT. 0 reactions, 0 clicks. P2 unchanged.
- FB FOLLOWS: +1 (43). No per-post follow data. Website: GA4 29 Dec 36 sessions; the one key event came from Organic Social (7 s average), utm_campaign split not read; the readers were Unassigned (1 min 53 s).

## Snapshot 29 Dec 20:16 MYT (perf/2026-12-29.json, stats webhook 12:16 UTC; plain page load stalls, so the same read-only URL was fetched inside a localhost tab (~6 min); compact form; follows per post NOT read)
| Reel (posted MYT) | type | age | IG reach | watch s | saves / shares | FB plays (slot) |
|---|---|---|---|---|---|---|
| **3 mistakes tourists make on Tokyo's trains (21:32, 28 Dec)** | setting "3 mistakes" | 22.7 h | **1,597** | **12.0** | 25 / 3 | – (no FB copy) |
| **3 mistakes tourists make at conveyor-belt sushi (14:14)** | setting "3 mistakes" | 6 h | 1,425 | **13.1** | 4 / 1 | – |
| Gifts in Osaka? 2 food halls, 1 stop apart (10:43) | food/shopping in one place (Osaka) | 9.5 h | 1,311 | 9.3 | **32** / 9 | – |
| At Fushimi Inari, keep climbing past the first gates (09:09) | "go further" (Kyoto) | 11 h | 323 | 10.3 | 3 / 1 | – |
| Yokohama Chinatown 37 min from Shibuya (16:17) · Arima Onsen ¥650 bath or ¥7,920 lunch? (18:04) · Harajuku shrine before the shops (19:52) | day-trip time · A-or-B price · order of day | 4 · 2.2 · 0.4 h | 304 · 148 · 7 | 6.2 · 4.3 · – | 1/0 · 0/0 · – | – · 28 (18:04) · – |
| Osaka at sunset: Umeda Sky or Harukas? (04:23) · Kusatsu? take the ¥4,000 bus (02:54) · Shibuya Sky sold out? try Tokyo City View (01:14) · Dotonbori by boat: is ¥2,000 worth it? (23:29, 28 Dec) | A-or-B / "worth it?" choices with no pain | 15.9 · 17.4 · 19 · 20.8 h | **275 · 237 · 253 · 231** | 6.0 · 4.5 · 5.5 · 4.7 | 5/0 · 2/2 · 1/0 · 2/0 | – |
| Is a Shinjuku food tour worth it? (07:32) · Kyoto kimono rentals go back by 5:30 pm (12:30) | "worth it?" · rule with no cost | 12.7 · 7.8 h | **204** · 223 | **4.0** · 5.6 | 2/0 · 0/1 | 130 (07:32) · 72 (12:31) |
| 24–48 h movers: 2 things you can't bring (43 h) 2,726 → **3,014 / 55 shares** · convenience store 3 mistakes (30 h) 1,753 → **1,928 / 16.0 s** · which Namba? (26 h) 223 → **1,730 / 34 saves** · Ghibli tickets on sale the 10th (24 h) 2 → 1,301 / 27 saves · USJ Mario 1,535 / 25 shares · Kamakura pass 1,351 / **47 saves / 24 shares** · Fukuoka breakfast 533 → 818 · suitcases 779 → 1,085 · bullet train 3 mistakes (61 h) **2,548 / 81 saves** (final) | | | | | | |
- Best IG (last 24 h): "3 mistakes tourists make on Tokyo's trains" 1,597 reach / 12.0 s / 25 saves at 23 h (5th setting ≥ 1,300). Fastest: conveyor-belt sushi "3 mistakes" 1,425 / 13.1 s at 6 h (6th setting). Worst IG ≥ 12 h: "Is a Shinjuku food tour worth it?" 204 / 4.0 s, then 4 A-or-B "worth it / or" choices at 231–275 (15–21 h).
- Best FB (last 24 h): Shinjuku food tour 130 plays / 138 views (07:32 MYT); kimono 72 (12:31); Arima 28 at 2 h. Only 3 FB Reels again, and none of the 3 IG winners of the day (trains, conveyor sushi, Osaka gifts) has an FB copy. Older: USJ 247 plays, Namba 195.
- FB text posts (type · fb-queue id): "butter dorayaki only at Isetan Shinjuku" (practical-with-link, 2 links · fb-isetan-2, 13:27 MYT) **1 view at 7 h** · Fushimi Inari (fb-inari-2) 15 (final) · yatai 3 (final). 0 reactions, 0 clicks. P2 unchanged (8th week).
- FB FOLLOWS: +2 (42). No per-post follow data. Website: GA4 28 Dec 60 sessions; Organic Social 17 sessions at 2 s (previews), the 1 key event came from Direct; utm_campaign split not read.

## Snapshot 28 Dec 20:20 MYT (perf/2026-12-28.json, stats webhook 12:20 UTC; plain page load stalled again (> 8 min), so the same read-only URL was fetched inside a localhost tab (~2 min); compact form; follows per post NOT read)
| Reel (posted MYT) | type | age | IG reach | watch s | saves / shares | FB plays (slot) |
|---|---|---|---|---|---|---|
| **2 things you can't bring into Japan (01:15)** | border rule with a real cost (Japan-wide) | 19 h | **2,726** | **14.5** | 30 / **51** | – (no FB copy in the API) |
| **3 mistakes tourists make at a Japanese convenience store (14:12)** | setting "3 mistakes" | 6.1 h | 1,753 | **15.4** | 22 / 5 | – |
| Shibuya's food hall deli gets cheaper after 8 pm (04:28) | clock-time money (Tokyo) | 15.9 h | 1,724 | 8.0 | **44** / 10 | – |
| All-you-can-eat lamb in Sapporo: ¥4,500 (21:31, 27 Dec) | food price (Hokkaido) | 22.8 h | 1,569 | 7.3 | 22 / 13 | – |
| Your USJ ticket won't get you into Mario (10:50) | "don't"/money surprise (Osaka) | 9.5 h | 1,442 | 7.6 | 10 / 24 | **232** (10:50) |
| Kamakura and Enoshima in one day? Get the ¥1,640 pass (12:33) · Packed vs worth it: lunch in Osaka (02:54) | pass for a day trip · crowd contrast (Osaka) | 7.8 · 17.4 h | 1,126 · 1,081 | 8.8 · 7.8 | 34/14 · 17/1 | – |
| Will both suitcases open in your Tokyo hotel room? (07:34) | hotel-room reality (Tokyo) | 12.8 h | 779 | 6.6 | 1 / 0 | 160 (07:35) |
| Ramen and mentaiko in Fukuoka? Go at breakfast (09:08) · Old Tokyo sweets? 3 for under ¥1,200 (23:21, 27 Dec) | food timing · food price | 11.2 · 21 h | **533 · 527** | 7.8 · 6.9 | 3/1 · 5/1 | – |
| Nikko's shrines and frozen falls in one winter day (16:19) · Near Namba: which Namba? (18:03) · Ghibli Museum tickets on sale the 10th (19:51) | day route · hotel-area · dated booking | 4 · 2.3 · 0.5 h | 352 · 223 · 2 | 5.7 · 6.9 · – | 5/1 · 2/0 · – | – · 51 (18:03) · – |
| 24–48 h movers: **bullet train 3 mistakes (37 h) 2,533 / 80 saves** · Changing cities? Send your suitcase ahead (24.5 h) 3 → **1,480 / 17 shares** · Hiroshima + Miyajima (26 h) 635 → 1,533 · Restaurant 3 mistakes (32 h) 888 → 1,347 · ryokan (43 h) 1,323 · Hakone no suitcase (28 h) 303 → 1,082 · Okinawa skip-3 (33.5 h) 406 → 1,023 · Shopping skip the research (30 h) 356 → 813 · eSIM (35 h) 184 (final) · Snow day train or bus (40 h) 217 (final) | | | | | | |
- Best IG (last 24 h): "2 things you can't bring into Japan" 2,726 reach / 14.5 s / 51 shares (highest shares of the week) at 19 h. Fastest: convenience-store "3 mistakes" 1,753 / 15.4 s at 6 h (4th setting, all ≥ 10.5 s). Worst IG ≥ 7 h: "Old Tokyo sweets? 3 for under ¥1,200" 527 / 6.9 s at 21 h and "Ramen and mentaiko in Fukuoka? Go at breakfast" 533 at 11 h (food price/timing with no pain).
- Best FB (last 24 h): USJ Mario 232 plays / 248 views (10:50 MYT); suitcases 160 / 171 (07:35). Namba 51 at 2 h. Only 3 FB Reels again; all 3 got a test (signal 75, day 4). Nagoya skip-3 now 292 / 330 views, bullet train 268 / 297 (best FB Reels of the week, ~0 reactions).
- FB text posts (type · fb-queue id): Fushimi Inari "how far up is worth it" (practical-with-link, 2 links + guess-the-answer · fb-inari-2, 13:28 MYT) **1 view at 7 h** · Fukuoka yatai (fb-yatai-2) 3 (final). 0 reactions, 0 clicks. P2 unchanged (8th week).
- FB FOLLOWS: ±0 (40). No FB source today. IG +55 likely carried by "2 things you can't bring" (51 shares) + convenience store + Shibuya deli, unverified. Website: GA4 27 Dec 50 sessions; Organic Social 13 sessions carried 3 of 4 key events (18 s), utm_campaign split not read.

## Snapshot 27 Dec 20:17 MYT (perf/2026-12-27.json, stats webhook 12:17 UTC; plain page load stalled again, so the same read-only URL was fetched inside a localhost tab (~6 min); compact form; follows per post NOT read)
| Reel (posted MYT) | type | age | IG reach | watch s | saves / shares | FB plays (slot) |
|---|---|---|---|---|---|---|
| **3 mistakes tourists make on the bullet train (07:32)** | setting "3 mistakes" (Japan-wide, transport) | 12.7 h | **2,344** | **11.5** | **69** / 16 | **257** (07:32) |
| At a ramen shop, buy the ticket before you sit (26 Dec 23:26) · 3 mistakes at a ryokan (01:18) · Sushi: dip the fish, not the rice (21:37) | "don't"/etiquette · setting "3 mistakes" · etiquette | 20.9 · 19 · 22.7 h | 1,196 · 1,126 · 1,054 | 8.8 · 10.5 · 9.2 | 13/9 · 14/2 · 2/1 | – |
| 3 mistakes at a Japanese restaurant (12:33) | setting "3 mistakes" | 7.7 h | 888 | **10.9** | 8 / 0 | – |
| First time in Nagoya? Skip these 3, go here (02:53) | crowd contrast (Nagoya) | 17.4 h | 876 | 7.6 | 13 / 5 | **260** (02:53) |
| Packed vs worth it: Hiroshima + Miyajima (18:07) | crowd contrast (Hiroshima) | 2.2 h | 635 | 6.5 | 4 / 2 | – (too young) |
| Okinawa in winter? Skip these 3, go here (10:48) · Shopping in Japan? Skip the research (14:16) · One night in Hakone? Don't bring the suitcase (16:24) | contrast (Okinawa) · prep · logistics "don't" | 9.5 · 6 · 3.9 h | 406 · 356 · 303 | 8.6 · 5.0 · 5.6 | 3/1 · 2/1 · 1/0 | – |
| Snow day from Tokyo? Train or bus? (04:28) · Install your Japan eSIM before you fly (09:14) | A-or-B logistics · prep | 15.8 · 11 h | **187 · 168** | 4.8 · **3.7** | 0/1 · 1/0 | – · 53 (09:14) |
| 24–48 h movers: **Fukuoka skip-3 (50 h) 4,286 / 180 saves / 63 shares / 15.2 s** · Sapporo edition (72 h) 2,467 / 61 / 36 · Bus (31.5 h) 2,369 · Tokyo half days (30.6 h) 1,961 / 44 · Otaru (24 h) 1,780 / 37 / 20 · Hungry at Ueno (28 h) 1,568 / 33 · Landing in Tokyo 8 a.m. (24.5 h) 1,520 · **Kanazawa skip-3 (26 h) 188 (final-ish)** | | | | | | |
- Best IG (last 24 h): "3 mistakes tourists make on the bullet train" 2,344 reach / 11.5 s / 69 saves / 16 shares at 12.7 h. Overall star: Fukuoka skip-3 4,286 / 180 saves at 50 h. Worst IG ≥ 7 h: "Install your Japan eSIM before you fly" 168 / 3.7 s at 11 h, "Snow day from Tokyo? Train or bus?" 187 / 4.8 s at 15.8 h (prep / A-or-B logistics with no place and no pain).
- Best FB (last 24 h): Nagoya skip-3 260 plays / 294 views (02:53 MYT); bullet train 257 / 286 (07:32, 1 reaction, 1 comment). Worst FB: eSIM 53 / 56 (09:14, 1 click). Only 3 FB Reels in 24 h and all 3 got a test, incl. 07:32 and 09:14 MYT = 3rd day for signal 75.
- FB text posts (type · fb-queue id): Fukuoka yatai "5 small things" (practical-with-link · fb-yatai-2, 13:20 MYT) **0 views at 7 h** · Isetan prawn heads (deep informative + guide · fb-isetan-1) 3 (final) · Todaiji winter hours (fb-deer-1) 11 (final). 0 reactions, 0 clicks. P2 unchanged.
- FB FOLLOWS: +1 (39 → 40). Likely source: the Nagoya / bullet-train Reels (~260 plays each), unverified; text posts can't have. Website: GA4 26 Dec 75 sessions, 0 key events; Organic Social 22 at 4 s (previews); utm_campaign split not read.

## Snapshot 26 Dec 20:25 MYT (perf/2026-12-26.json, stats webhook 12:20 UTC; the plain page load stalled again, so the same read-only URL was fetched inside a localhost tab (~5 min); compact form; follows per post NOT read)
| Reel (posted MYT) | type | age | IG reach | watch s | saves / shares | FB plays (slot) |
|---|---|---|---|---|---|---|
| **Bus in Japan? Don't pay when you board (25 Dec 20:47)** | "don't" with a real moment (Japan-wide) | 23.5 h | **2,310** | **12.6** | 30 / 4 | – (no FB copy in the API) |
| Overhyped vs worth it: Tokyo half days (21:40) | crowd contrast (Tokyo) | 22.7 h | 1,904 | 12.6 | **43** / 13 | – |
| Japanese pubs charge for the dish nobody ordered (07:36) | money surprise (Japan-wide) | 12.7 h | 1,682 | **13.4** | 5 / 7 | – |
| Otaru is dark by 4 pm: ropeway first, then the canal boat (04:27) | order-of-day (Hokkaido) | 16 h | 1,586 | 8.0 | 31 / **16** | – |
| Overhyped vs worth it: Nara edition (02:54) · Old Tokyo with your parents? Walk it downhill (19:53) | contrast (Nara) · who-for route (Tokyo) | 17.5 · 24.5 h | 1,489 · 1,491 | 7.8 · 7.1 | 29/11 · 28/2 | **39** (02:54) · – |
| Paying by card? Always choose yen (12:31) · Asakusa: skip Nakamise, walk 10 min (09:14) · Sagano train off Jan–Feb (10:50) | money "don't" · contrast · dated closure | 7.8 · 11.1 · 9.5 h | 1,376 · 1,305 · 1,094 | 8.6 · 6.0 · 6.3 | 3/4 · 27/7 · 11/1 | – |
| Shoes off before the step (01:12) · ¥187 squid pancake (22:30) · Never stand chopsticks in rice (14:13) | etiquette · food price · etiquette | 19.2 · 22 · 6.2 h | 835 · 806 · 783 | 10.0 · 6.4 · 9.2 | 6/4 · 13/2 · 2/5 | **252** (01:12) · – · **123** (14:13) |
| Tattoos at an onsen? Kinosaki says yes (23:28) | permission answer (Kansai) | 21 h | **483** | **4.5** | 5 / 0 | – |
| Hungry at Ueno? Eat from ¥560 (16:22) · Kanazawa in winter? Skip these 3 (18:02) · Landing in Tokyo at 8 a.m.? (19:47) | food price · contrast · airport | 4 · 2.3 · 0.6 h | 782 · **142** · 11 | 5.6 · 4.8 · – | 14/0 · 2/0 | – · 61 (18:02) · – |
| 24–48 h movers: **Going to Fukuoka? Skip these 3 (26 h) 980 → 3,887 / 169 saves / 53 shares / 15.0 s** · Sapporo edition (40 h) 2,447 / 61 / 35 · New Year in Osaka skip 3 (52 h) 1,681 · Kyoto sights (46 h) 1,320 / 34 · Taxi (38 h) 1,586 | | | | | | |
- Best IG (last 24 h): "Bus in Japan? Don't pay when you board" 2,310 reach / 12.6 s / 30 saves at 23.5 h; "Overhyped vs worth it: Tokyo half days" 1,904 / 43 saves. Overall star of the day: Fukuoka skip-3 → 3,887 / 169 saves at 26 h (P17 crowd contrast, 8th city). Worst IG ≥ 7 h: "Tattoos at an onsen? Kinosaki says yes" 483 / 4.5 s at 21 h (an answer with no pain: "yes" removes the tension); then squid pancake 806 / shoes off 835.
- Best FB (last 24 h): Shoes off before the step 252 plays / 272 views / 1 click (01:12 MYT); Never stand chopsticks 123 / 135 (14:13); Kanazawa 61 at 2 h (18:02). Worst FB: Nara edition 39 / 41 (02:54). Again only 4 FB Reels in 24 h; the 14:13 one got a test (123) = 2nd day that a daytime FB copy is not stuck when there are only ~4 a day (signal 75, n = 2 days).
- FB text posts (type · fb-queue id): Isetan Shinjuku B1 prawn heads (deep informative + guide · fb-isetan-1, 13:21 MYT) 3 views at 7 h · Todaiji/Kasuga winter hours (fb-deer-1) 11 at 31 h (best text post in a week, still 0 reactions) · gift boxes / tax-free (fb-depachika-2) 4 (final). 0 reactions, 0 clicks. P2 unchanged.
- FB FOLLOWS: +1 (38 → 39). Likely source: the shoes-off (252) and chopsticks (123) Reels, unverified; text posts ≤ 11 views can't have. Website: GA4 25 Dec 74 sessions; Organic Social 22 at 6 s but it carried both key events; utm_campaign split not read.

## Snapshot 25 Dec 20:35 MYT (perf/2026-12-25.json, stats webhook 12:23 UTC; the plain page load stalled again (> 10 min), so the same read-only URL was fetched inside a localhost tab (~4 min); compact form; follows per post NOT read)
| Reel (posted MYT) | type | age | IG reach | watch s | saves / shares | FB plays (slot) |
|---|---|---|---|---|---|---|
| **Packed vs worth it: Sapporo edition (04:20)** | crowd contrast (Hokkaido) | 16 h | **2,127** | 11.3 | **42 / 33** | – (no FB copy in the API) |
| Taxi in Japan? Don't touch the door (06:03) | "don't" (Japan-wide etiquette) | 14.3 h | 1,526 | 11.0 | 15 / 8 | **204** (06:03) |
| Dotonbori at night? Don't follow strangers (02:54) · 2 Hiroshima foods besides okonomiyaki (01:12) · Packed vs worth it: Kyoto sights (24 Dec 22:34) | "don't" (Osaka) · food (Hiroshima) · contrast (Kyoto) | 17.5 · 19 · 21.8 h | 1,006 · 1,061 · 1,078 | 11.6 · 6.8 · (33.3, outlier) | 3/4 · 12/11 · 28/6 | – · – · – |
| Going to Fukuoka? Skip these 3, go here (18:07) | crowd contrast (Fukuoka) | 2.3 h | **980** | 7.8 | 23 / 11 | – (too young) |
| 2 Kyoto dishes besides matcha (07:33) · At a shrine, don't drink from the ladle (12:27) | food (Kyoto) · "don't" (etiquette) | 12.8 · 7.9 h | 525 · 413 | 6.1 · 9.0 | 4/0 · 3/0 | – · **163** (12:27) |
| In Japan, carry your passport (24 Dec 23:22) · Booking Tokyo tickets? 3 mistakes (09:11) · Winter Fuji tour? Skip the 5th Station (10:49) | rule · booking · tour | 21 · 11.2 · 9.6 h | **344 · 207 · 157** | 8.8 · 6.2 · 3.5 | 1/0 · 0/0 · 1/0 | – · 13 (09:12) · – |
| Visiting Gion? Don't walk the side lanes (14:17) · Sumo in Osaka? No tournament until March (16:15) · 3 temple mistakes (17:10) | "don't" / dated / mistakes | 6.1 · 4.1 · 3.2 h | 191 · 154 · 206 | 8.7 · 4.0 · 5.7 | 1/0 · 0/0 · 0/0 | **84** (14:17) · – · – |
| 48 h+ movers: Tokyo markets skip-3 (56 h) **16,324 / 805 saves / 287 shares** · Kyoto buses (52 h) 1,972 / 88 saves · Kuromon (48.6 h) 1,650 / 50 · Soup curry (41.5 h) 1,939 / 27 shares · Tokyo in Feb (40 h) 1,840 · Onsen don't (36.8 h) 1,526 · New Year in Osaka skip 3 (28 h) 1,645 · Snow Festival try 2 (24.5 h) 1,300 | | | | | | |
- Best IG (last 24 h): "Packed vs worth it: Sapporo edition" 2,127 / 42 saves / 33 shares at 16 h (contrast series, 7th edition). Fast start: "Going to Fukuoka? Skip these 3, go here" 980 / 23 saves in 2.3 h. Overall: Tokyo markets skip-3 now 16,324 reach = our BEST REEL EVER (passed New Chitose 13,723). Worst IG ≥ 7 h: "Winter Fuji tour? Skip the 5th Station" 157 / 3.5 s, "Booking Tokyo tickets? Skip these 3 mistakes" 207, "In Japan, carry your passport" 344 at 21 h (rule/booking hooks with no place pain, again).
- Best FB (last 24 h): Taxi don't touch the door 204 plays / 209 views (06:03 MYT), Shrine ladle 163 / 172 (12:27), Gion side lanes 84 / 93 (14:17, 1 reaction, 1 click). Worst FB: Booking Tokyo tickets 13 (09:12). NEW: only 4 FB Reels were posted in 24 h (v 9–15 a day before) and 3 of 4 got a real test in the 02:30–15:00 MYT window that gave 0–1 for 7 days. Fits signal 53/62 (a daily test budget for a small Page), not a pure clock rule. n = 1 day → signal 75.
- FB text posts (type · fb-queue id): Todaiji / Kasuga winter closing hours (practical, hours · fb-deer-1, 13:21 MYT) 4 at 7 h · gift boxes / tax-free (fb-depachika-2) 4 at 31 h · NYE Osaka (fb-sumiyoshi-1) 4 (final) · Nara deer count 2 (final) · Enoshima mistake 0 (final). 0 reactions, 0 clicks. P2 unchanged.
- FB FOLLOWS: +2 (36 → 38). Likely source: the 3 tested Reels (Taxi 204, Shrine ladle 163, Gion 84), unverified; text posts can't have brought them (≤ 4 views). Website: GA4 24 Dec 77 sessions; Organic Social 14 at 29 s (real readers today, not previews); 1 key event (AI Assistant); utm_campaign split not read.

## Snapshot 24 Dec 20:30 MYT (perf/2026-12-24.json, stats webhook 12:21 UTC; the plain page load stalled > 10 min (n8n /healthz ok), so the same read-only URL was fetched inside the browser tab (~3 min); compact form; follows per post NOT read)
| Reel (posted MYT) | type | age | IG reach | watch s | saves / shares | FB plays (slot) |
|---|---|---|---|---|---|---|
| Tokyo in February? Snow, then 20°C (04:24) | month planning / weather swing (Tokyo) | 16 h | **1,732** | **12.0** | 6 / **14** | – (no FB copy in the API) |
| Sapporo soup curry? Don't pour it on the rice (02:53) | animated "don't" (food, Hokkaido) | 17.5 h | 1,272 | 10.9 | 10 / 12 | – |
| Onsen? Don't do these 2 (07:34) | animated "don't" (etiquette, Japan-wide) | 12.8 h | 1,225 | 11.3 | 5 / 4 | **1** (07:35) |
| Overhyped vs worth it: Osaka night views (01:19) | crowd contrast (Osaka) | 19 h | 921 | 9.1 | **30** / 9 | **186** (01:19) |
| Nikko or Hakone? Winter changes the answer (23 Dec 23:29) | choice (Kanto) | 21 h | 877 | 9.7 | 9 / 2 | 65 (23:30) |
| Monjayaki? Don't pour it all in (10:44) · Kushikatsu? Don't do this (23 Dec 21:34) | animated "don't" (food) | 9.6 · 22.8 h | 509 · 496 | 8.0 · 10.3 | 1/0 · 1/1 | – · 117 (21:35) |
| Lake ice festival? Go on a weekday (09:07) · Osaka in February? Land on the 15th (12:35) | dated tip | 11 · 7.8 h | **258 · 170** | 5.4 · 4.4 | 4/2 · 0/0 | – |
| New Year in Osaka? Skip these 3 (16:26) · Hiroshima tram? Don't tap just once (18:09) · Sapporo Snow Festival packed? Try these 2 (19:54) | contrast / "don't" / contrast | 4 · 2.2 · 0.5 h | 372 · 189 · 10 | 6.7 · 7.3 · – | 2/2 · 0/0 | 9 (16:26) · – · – (too young) |
| 24–48 h movers: **Tokyo markets skip-3 (31.8 h) 13,049 / 670 saves / 228 shares / 15.3 s** · Osaka edition (48.5 h) 12,086 / 679 / 257 · Kyoto buses (28 h) 271 → **1,933 / 85 saves** · Kuromon too crowded (24.5 h) 0 → **1,503 / 46 saves / 12.0 s** · Penguin tour (26 h) 227 → 1,588 · Osaka in January (33.6 h) 1,630 | | | | | | |
- Best IG (last 24 h): "Tokyo in February? Snow, then 20°C" 1,732 reach / 12.0 s / 14 shares at 16 h. Overall star: "Tokyo markets: skip these 3, go here instead" 13,049 reach / 16,006 views / 670 saves at 32 h = 2nd-highest reach ever (New Chitose 13,723) and level with Osaka edition on saves. Worst IG ≥ 7 h: "Osaka in February? Land on the 15th" 170 / 4.4 s, "Lake ice festival? Go on a weekday" 258 / 5.4 s (dated tip without a pain, again), then the animated "don't" pair Kushikatsu 496 / Monjayaki 509.
- Best FB (last 24 h): Overhyped vs worth it: Osaka night views 186 plays / 202 views (01:19 MYT); Penguin tour 159 (18:02); Kushikatsu 117 (21:35); Nikko or Hakone 65 (23:30); Kuromon 56 (19:50). Worst FB: Onsen 1 (07:35), Passport in the hotel safe 0 (14:15, FB-only Reel). 7th day: 16:00–01:30 MYT 5 of 5 got 56–186; outside it 2 of 2 got 0–1.
- FB text posts (type · fb-queue id): gift boxes / new tax-free rules (practical-with-link, rule-change checklist · fb-depachika-2, 13:22) 1 view at 7 h · New Year's Eve in Osaka (fb-sumiyoshi-1) 3 at 25 h · Nara deer count (fb-deer-2) 2 at 31 h · Enoshima mistake (fb-enoshima-2) 0 at 33 h. 0 reactions, 0 clicks. P2 unchanged.
- FB FOLLOWS: +2 (34 → 36). Likely source: the 5 evening/night Reels (56–186 plays), unverified; text posts can't have brought them (≤ 3 views). Website: GA4 23 Dec 53 sessions; Organic Social 16 at 2 s (no readers); the 2 key events came from AI Assistant; utm_campaign split not read.

## Snapshot 23 Dec 20:17 MYT (perf/2026-12-23.json, stats webhook 12:15 UTC, ~2 min to answer; compact form; follows per post NOT read)
| Reel (posted MYT) | type | age | IG reach | watch s | saves / shares | FB plays (slot) |
|---|---|---|---|---|---|---|
| **Packed vs worth it: Osaka edition (22 Dec 19:51)** | crowd contrast / pick (Osaka) | 24.4 h | **10,321** (12,338 views) | **13.6** | **567 / 194** | **208** (19:52) |
| Tokyo markets: skip these 3, go here instead (12:32) | crowd contrast / "go here instead" (Tokyo) | 7.7 h | **2,840** | **14.0** | **131** / 36 | **1** (12:33) |
| Winter in Japan? It's dark by 4:30 pm (02:48) | timely fact / daylight (Japan-wide) | 17.5 h | 1,751 | 10.3 | 8 / **30** | 0 (02:49) |
| Packed vs worth it: Tokyo edition (22 Dec 14:16) | crowd contrast (Tokyo) | 30 h | 1,753 | 10.1 | 54 / 13 | 1 (14:17) |
| Osaka in January? Plan these 2 nights (10:46) | month planning (Osaka, E53-style) | 9.5 h | 1,364 | 7.4 | 12 / 10 | 0 (10:47) |
| Done with lamb BBQ? (22 Dec 16:22) · Nishiki don't eat while you walk (22 Dec 18:02) · Ginza roof garden (22 Dec 09:15) | food / "don't" / food | 26–35 h | 1,331 · 1,286 · 1,406 | 9.5 · 9.2 · 9.9 | 29/11 · 6/5 · 44/5 | 198 · 154 · 0 |
| Sapporo's night view? Be up by 4 pm (23:26) · Kyoto bus pass? Skip it under 5 rides (04:29) · New Year: these places close (14:13) | timing / money rule / dated closure | 6–21 h | 750 · 554 · 515 | 7.0 · 8.0 · 6.5 | 17/6 · 7/2 · 2/0 | **136** · 0 · 0 |
| Sapporo Beer Museum? Order the ¥450 one (09:12) · Osaka Amazing Pass? Only with 2 boats (01:19) | money pick | 11 · 19 h | 473 · 479 | 9.6 · 5.7 | 10/6 · 9/1 | 0 · 38 |
| Tokyo theatre? Passport saves ¥3,000 (21:36) · Tokyo New Year sales? Go on January 2 (07:33) | money / shopping date | 22.6 · 12.7 h | **313 · 165** | 4.9 · 4.7 | 1/1 · 1/0 | 47 · 1 |
| Packed vs worth it: Kyoto buses (16:18) · Penguin tour wrong route (18:01) · Kuromon too crowded? 3 markets locals use (19:49) | contrast / "don't book wrong" / contrast | 4 · 2.2 · 0.4 h | 271 · 227 · 0 | 8.5 · 6.0 · – | 5/0 · 5/2 | 31 · 40 · 0 (too young) |
| 48 h movers: Miso ramen (65 h) · Niseko bus (64 h) · Otaru 2 tips (80 h) · Sapporo→Hakodate (82 h) | | | 2,499 · 1,811 · 1,682 · 1,877 | | 67/36 · 11/12 · 34/28 · 10/7 | |
- Best IG (last 24 h): "Packed vs worth it: Osaka edition" 10,321 reach in 24 h, 567 saves, 194 shares, 13.6 s = our 2nd-best Reel ever (after New Chitose 13,723) and the best save count ever. Runner-up: "Tokyo markets: skip these 3, go here instead" 2,840 / 131 saves in 7.7 h. Worst IG ≥ 9 h: "Tokyo New Year sales? Go on January 2" 165 at 12.7 h, "Tokyo theatre? passport saves ¥3,000" 313 at 22.6 h, Beer Museum ¥450 473, Amazing Pass 479 (money picks for a single attraction/pass stay at 300–550).
- Best FB (last 24 h): Osaka packed vs worth it 208 plays / 219 views, 1 click (19:52 MYT); Lamb BBQ 198 (16:23); Nishiki 154 (18:03); Sapporo night view 136 (23:27). Worst FB: 9 Reels posted 02:49–14:14 MYT at 0–1 (incl. the 2 IG winners of today: Tokyo markets 1, Winter dark by 4:30 0). 6th day: evening 16:00–01:30 MYT 6 of 6 got 31–208; outside it 9 of 9 got 0–1.
- FB text posts (type · fb-queue id): New Year's Eve in Osaka (practical-with-link, dated · fb-sumiyoshi-1, 19:12) 0 at 1 h · Nara deer count (deep informative, number opener · fb-deer-2, 13:29) 1 at 7 h · Enoshima first-timer mistake (practical-with-link, mistake hook · fb-enoshima-2, 11:14) 0 at 9 h · Kamakura mistake 1 (final) · Enoshima escalator 1 · Hiroshima+Miyajima 0 · Miyajima torii doesn't always float (place card · fb-miyajima-1) **20 views / 2 clicks** at 63 h = best text post in 2 weeks (still n = 1). 0 reactions. P2 unchanged.
- FB FOLLOWS: +1 (33 → 34). Likely source: the 4 evening Reels (Osaka packed 208, Lamb BBQ 198, Nishiki 154, night view 136) — unverified. Text posts can't have brought it. Website: GA4 22 Dec 63 sessions; Organic Social 37 at 5 s (looks like previews again), 1 key event; utm_campaign split not read.

## Snapshot 22 Dec 20:15 MYT (perf/2026-12-22.json, stats webhook 12:15 UTC, ~3 min to answer; compact form; follows per post NOT read)
| Reel (posted MYT) | type | age | IG reach | watch s | saves / shares | FB plays (slot) |
|---|---|---|---|---|---|---|
| Packed vs worth it: Tokyo edition (14:16) | crowd contrast / pick (Tokyo) | 6 h | **1,608** | 9.9 | **49** / 12 | **0** (14:16) |
| Sapporo to Asahikawa: train or bus? (21 Dec 23:27) | choice (Hokkaido) | 20.8 h | 1,258 | 10.5 | 25 / 13 | 14 (23:28) |
| Snow monkeys? 3 mistakes get you sent out (01:15) | mistakes (Nagano) | 19 h | 1,127 | **11.3** | 3 / 5 | **251** (01:16) |
| Ice fishing near Sapporo? You eat your catch (02:51) | activity (Hokkaido) | 17.4 h | 1,122 | 8.3 | 8 / **20** | 1 (02:51) |
| Done with lamb BBQ? 3 Sapporo foods next (16:22) | food (Hokkaido) | 3.9 h | 568 | 7.2 | 15 / 6 | **126** (16:23) |
| Tax-free: do the kiosk BEFORE you check bags (21 Dec 21:38) | rule (Japan-wide, shopping) | 22.6 h | 305 | 5.8 | 6 / 0 | 11 (21:39) |
| Fuji tour from Tokyo? 8:00 or 8:30 pick-up (07:33) · Icebreaker: no passport, no boarding (10:42) · Ginza food halls roof garden (09:15) | tour / rule / food (Tokyo, Hokkaido) | 9.5–12.7 h | **294 · 270 · 242** | 7.0 · 6.3 · 6.6 | 2/0 · 4/5 · 7/0 | 0 · 0 · 0 |
| We checked 1,599 designer pieces (12:35) · Tokyo Station gifts: 180 shops inside the gates (04:22) | shopping (Japan-wide, Tokyo) | 7.7 · 16 h | **189 · 177** | 4.3 · (31.5, outlier) | 0/0 · 2/0 | 1 · 0 |
| Nishiki Market? Don't eat while you walk (18:02) · Packed vs worth it: Osaka (19:51) | "don't" (Kyoto) · contrast (Osaka) | 2.2 · 0.4 h | 247 · 3 | 7.8 · – | 0/0 · 2/0 | 91 · 0 (too young) |
| Movers (24 h gain): Miso ramen in Sapporo (41 h) · Niseko bus (40 h) · New Chitose taxi (56 h) · Daimaru sushi (61 h) | | | 2,425 (+698) · 1,784 (+424) · 2,977 (+212) · 2,950 | 9.1 · 9.1 · 12.4 · 12.1 | 65/36 · 11/12 · 49/21 · 87/**77** | 18 · 1 · 6 · – |
- Best IG (last 24 h): "Packed vs worth it: Tokyo edition" 1,608 in 6 h, 49 saves (crowded-vs-worth-it pick; n = 1, the Osaka edition is 20 min old). Worst IG ≥ 7 h: Tokyo Station gifts 177 at 16 h, 1,599 designer pieces 189, Ginza roof garden 242, Icebreaker 270, Fuji pick-up 294, tax-free kiosk 305 at 22.6 h. 6 of 13 Reels of the last 24 h are under 310 = the weakest day of the month by count; 4 of the 6 are shopping/gifts/tour-logistics topics, 0 of the 6 is a Hokkaido food/transport choice (confounded with footage; see the 21 Dec review).
- Best FB (last 24 h): Snow monkeys 3 mistakes 251 plays / 260 views (01:16 MYT), Done with lamb BBQ 126 in 4 h (16:23), Nishiki 91 in 2 h (18:02); Village on the sea 193 at 24 h (19:46). Worst FB: 7 Reels posted 02:51–14:16 MYT at 0–1 (incl. the IG winner Packed vs worth it Tokyo 0). NEW: the first 2 evening misses in 5 days — tax-free kiosk 11 (21:39) and Asahikawa 14 (23:28). Evening slot now 4 of 6 ≥ 80; daytime 7 of 7 ≤ 1.
- FB text posts (type · fb-queue id): Hiroshima + Miyajima in one day (practical-with-link, day plan · fb-miyajima-2, 11:14 MYT) 0 at 9 h · Enoshima ¥500 escalator (practical-with-link · fb-enoshima-1, 13:20) 0 at 7 h · Kamakura day-tripper mistake (practical-with-link, mistake hook · fb-kamakura-2, 19:16) 0 at 1 h · lead magnet 7 at 25 h · Miyajima torii 6 · Nara two stations 4 · Kansai+Kyoto hotel 4 (final) · Kansai 21:30 5 (final) · bamboo grove 0 (final). 0 reactions, 0 clicks. P2 unchanged.
- FB FOLLOWS: +0 (33) on a day with 4 FB Reels at 83–260 views → today the evening Reels brought no follows (n = 1 day; 21 Dec they likely brought +3). Website: GA4 21 Dec 62 sessions; Organic Social 20 at 19 s, 1 key event; Direct 41 at 9 s; utm_campaign split not read.

## Snapshot 21 Dec 20:16 MYT (perf/2026-12-21.json, stats webhook 12:15 UTC, ~2 min to answer; compact form; follows per post NOT read)
| Reel (posted MYT) | type | age | IG reach | watch s | saves / shares | FB plays (slot) |
|---|---|---|---|---|---|---|
| Miso ramen in Sapporo? 2 places to go (10:46) | food, 2 places (Hokkaido) | 9.5 h | **1,727** | 8.5 | **51** / 18 | 1 (10:46) |
| Shopping in Japan? Buy the Japanese brands (01:19) | money / shopping (Japan-wide) | 19 h | 1,632 | 8.8 | 30 / 9 | **80** (01:20) |
| Niseko bus from the airport: 90 minutes after landing (12:34) | airport access (Hokkaido) | 7.7 h | 1,360 | 8.9 | 9 / 10 | **0** (12:35) |
| Shopping in Japan? Tax-free works differently now (21:40, 20 Dec) | what changed (Japan-wide) | 22.6 h | 1,262 | 8.5 | 22 / 8 | **209** (21:40) |
| Furano in winter? Day tour or one night (23:28, 20 Dec) | choice (Hokkaido) | 20.8 h | 1,028 | 7.6 | 10 / 7 | **259** (23:29) |
| Snow monkeys from Tokyo? Take the tour (14:16) | tour (Tokyo/Nagano) | 6 h | 926 | 5.1 | 11 / 1 | 0 (14:16) |
| Kyoto in winter: 2 days or 3? (02:54) · 4 more things way cheaper than in the US (04:22) | choice (Kyoto) · sequel (money) | 17 · 16 h | **642 · 619** | 6.4 · 7.3 | 9/4 · 7/4 | 2 · 2 |
| Niseko powder day from your Sapporo hotel (16:24) · Depachika: go in the last hour (18:03) · Village on the sea from Osaka (19:45) | | 3.9 · 2.2 · 0.5 h | 609 · 171 · 2 | | 5/1 · 0/0 | 44 · 10 · 2 (all in the evening slot) |
| 20 Dec ones now 26–36 h: New Chitose taxi · 5 things cheaper · Sapporo→Hakodate · Otaru day trip · Sounkyo · Osaka 2 or 4 | | | 2,765 · 2,022 · 1,847 · **1,567 (from 3)** · 1,108 · 574 | 11.9 · 9.2 · 9.1 · 7.5 · 6.3 · 6.2 | 46/20 · 26/10 · 10/7 · 30/**27** · 10/3 · 6/2 | 5 · 4 · 198 · 85 · 3 · 125 |
| 48 h movers: Daimaru sushi on a Thursday (37 h) · How many days in Hokkaido (64 h) · Jan or Feb (58 h) | | | 2,884 · 2,904 · 2,528 | 12.0 · 15.3 · 14.2 | 86/**75** · 60/30 · 41/17 | 5 · – · 31 |
- Best IG (last 24 h): "Miso ramen in Sapporo? 2 places to go" 1,727 in 9.5 h, 51 saves (food + exactly 2 named places). Worst IG ≥ 9 h: "4 more things way cheaper than in the US" 619 (the original did 2,022 = sequel at 0.3×, n = 1) and "Kyoto in winter: 2 days or 3?" 642 (Kansai choice Reels: Osaka 574, Kyoto 642 v Hokkaido/Tokyo choices 1,659–2,904).
- Best FB (last 24 h): Furano day tour or one night 259 plays (23:28 MYT), Tax-free works differently 209 (21:40), Sapporo→Hakodate 198 (18:07), Osaka 2 or 4 125 (16:16). Worst FB: Niseko bus 0 and Snow monkeys 0 (12:34 / 14:16 MYT), Miso ramen 1 (10:46) — the best IG Reel of the day again lost on FB by slot. 4th day running: 6 of 6 FB Reels posted 16:00–01:30 MYT got 80–259 plays; 5 of 5 posted 02:30–14:30 MYT got 0–2.
- FB text posts (type · fb-queue id): Nara has two stations (place card · fb-kintetsu-1) 4 at 17 h · Miyajima torii doesn't always float (place card · fb-miyajima-1) 3 at 15 h · FREE DOWNLOAD WITHOUT EMAIL: 50 things cheaper (lead magnet with link · fb-shopping-free50-1) 0 at 1 h · Kansai with a Kyoto hotel (fb-haruka-1) 4 at 25 h · Kansai 21:30 (fb-haruka-2) 5 at 31 h · Kyoto Station→bamboo grove (fb-sagano-1) 0 at 33 h (final) · Tokyo Station lockers (fb-gransta-1) 3 at 49 h (final). 0 reactions, 0 clicks. P2 unchanged.
- FB FOLLOWS: +3 (30 → 33). Per-post follows not read; the only FB items with real distribution in the last 24 h were the 4 evening Reels (Furano, Tax-free, Hakodate, Osaka), so they are the likely source (unverified). Text posts can't have brought them (0–5 views). Website: GA4 20 Dec 74 sessions; Organic Social 35 at 29 s, Referral 3 at 1 min 13 s; utm_campaign split not read.

## Snapshot 20 Dec 20:16 MYT (perf/2026-12-20.json, stats webhook 12:16 UTC, ~1 min to answer; the webhook's raw shape changed today (objects, FB posts without shares/reach), transcribed in compact form; follows per post NOT read)
| Reel (posted MYT) | type | age | IG reach | watch s | saves / shares | FB plays (slot) |
|---|---|---|---|---|---|---|
| Landing at New Chitose? Don't take a taxi (20 Dec 12:28) | airport "don't" (Hokkaido, E43-style) | 7.8 h | **2,164** | 11.3 | 32 / 13 | **0** (12:29) |
| Sushi dinner in Sapporo? Go to Daimaru on a Thursday (07:33) | food day + place (Hokkaido) | 12.7 h | 2,079 | 10.0 | 51 / **39** | 1 (07:33) |
| 5 things way cheaper in Japan than in the US (14:18) | money comparison (Japan-wide, country) | 6 h | 1,736 | 8.8 | 20 / 8 | 1 (14:19; FB caption says "than International") |
| Mt Fuji in one day from Tokyo: go in this order (01:17) | day trip order (Tokyo) | 19 h | 1,749 | 7.9 | **58** / 13 | 73 (01:18) |
| How many days in Tokyo this winter? 3, 5 or 7 (19 Dec 21:34) | choice / planning (Tokyo) | 22.7 h | 1,624 | 9.7 | 19 / 12 | **190** (21:34) |
| One extra day in Sapporo? 3 places (19 Dec 23:30) | extra day (Hokkaido) | 20.8 h | 1,535 | 11.3 | 20 / 12 | 40 (23:31) |
| Sounkyo ice festival? 2 ways from Sapporo (09:08) | event access (Hokkaido) | 11 h | 763 | 5.9 | 5 / 3 | 1 (09:08) |
| Sapporo to Hakodate: train or bus? (18:07) / Osaka in winter: 2 days or 4? (16:16) | choice | 2.1 / 4 h | 669 / 429 | 8.3 / 5.4 | 4/0 · 4/2 | 52 / **99** |
| Early flight from Kansai? 2 ways to sleep longer (10:41) | airport (Osaka) | 9.6 h | **240** | 6.8 | 2 / 0 | 2 (10:41) |
| Jozankei hot springs by bus? 3 steps to stay after dark (19 Dec 02:52 UTC-day 20 MYT) · Shirakawa-go: how to see it in one day (04:28) | process "how to" | 16–17 h | **206 · 187** | 4.4 · 4.6 | 0/0 · 1/0 | 2 · 2 |
| 19 Dec ones now 24–36 h: Jan or Feb · Sapporo Station swaps · Osaka what to wear · Otaru candle · Driving · New Year plans · Bullet train | | 24–36 h | 2,405 · 2,149 · 1,961 · 1,937 · 1,732 · 1,267 · 561 | 14.1 · 13.1 · **16.6** · 8.9 · 11.5 · 8.2 · 5.4 | 39/14 · 52/12 · 24/18 · 53/30 · 23/18 · 5/6 · 1/1 | 29 · **271** · 1 · 28 · 2 · 6 · 4 |
| 48 h+ movers: 3 things changed this year (56 h) · How many days in Hokkaido (40 h) | | | **6,585 (+532)** · 2,757 (+520) | 19.0 · 15.1 | 164/150 · 55/29 | 5 · 3 |
- Best IG (last 24 h): "Landing at New Chitose? Don't take a taxi" 2,164 in 7.8 h, 32 saves (first hook that opens with "Don't"). Most shares: Daimaru sushi on a Thursday 39. Worst IG ≥ 9 h: Shirakawa-go one day 187 / 4.6 s and Jozankei "3 steps" 206 / 4.4 s (process hooks, no pain, no number), Early flight from Kansai 240.
- Best FB (last 24 h): Sapporo Station swaps 284 → 271 plays (19:49 MYT), How many days in Tokyo 201 (21:34), Osaka 2 days or 4 **104 in 4 h** (16:17). Worst FB: all 9 Reels posted 02:41–14:19 MYT at 0–6 (New Chitose taxi 0, Daimaru sushi 1, 5 things cheaper 1). Reactions: 1 each on Mt Fuji, One extra day in Sapporo, Jan or Feb. Clicks: 1 in total (Sapporo to Hakodate).
- FB text posts (type · fb-queue id): Kansai Airport with a Kyoto hotel (practical-with-link · fb-haruka-1) 1 at 1 h · Kansai 21:30 arrival (practical-with-link · fb-haruka-2) 5 at 7 h · Kyoto Station to the bamboo grove (practical-with-link · fb-sagano-1) 0 at 9 h · Tokyo Station lockers "Did you know?" (place card · fb-gransta-1) 3 at 25 h · Hakata breakfast (place card · fb-mentaiko-1) 2 at 31 h · Lake Kawaguchi bike or bus (fb-cycle-2) 2 at 33 h · Namba lockers (fb-nambalocker-1) 4 at 49 h (final) · Daimaru tuna (fb-daimaru-1) 0 at 55 h (final). 0 reactions, 0 clicks. P2 unchanged.
- FB FOLLOWS: +0 (30). No FB post type brought a follow today. Website: GA4 19 Dec 68 sessions; Organic Social 43 at 7 s (not readers), AI Assistant 4 at 1 min 02 s (the real readers again), 2 key events (1 social, 1 AI). utm_campaign split not read.

## Snapshot 19 Dec 20:15 MYT (perf/2026-12-19.json, stats webhook 12:15 UTC, ~3 min to answer; JSON transcribed in compact form; follows per post NOT read today)
| Reel (posted MYT) | type | age | IG reach | watch s | saves / shares | FB plays (slot) |
|---|---|---|---|---|---|---|
| How many days in Hokkaido this winter? 3, 5 or 7 (19 Dec 04:22) | choice / planning (Hokkaido) | 16 h | **2,237** | 14.2 | 44 / 24 | 2 (04:23) |
| Landing at Haneda at 11 pm? 3 ways into Tokyo (02:47) | airport (Tokyo) | 17.5 h | 1,526 | 11.7 | 19 / 4 | 1 (02:48) |
| Driving in Hokkaido in winter? 3 things before booking (12:35) | practical winter (Hokkaido) | 7.7 h | 1,171 | 11.2 | 19 / 14 | 0 (12:36) |
| Sapporo Snow Festival too busy? Try these 3 instead (07:31) | crowd contrast (Hokkaido) | 12.7 h | 1,125 | 8.0 | 13 / 10 | 2 (07:31) |
| Sapporo over New Year? 3 plans that change (10:42) | what changes / dated (Hokkaido) | 9.5 h | 1,108 | 8.2 | 4 / 5 | 3 (10:42) |
| Hokkaido in January or February? 3 weeks to pick (18:04) | month choice (Hokkaido) | 2.2 h | 878 | 11.1 | 12 / 4 | **27** (18:04) |
| Osaka this winter: what to wear at 3°C (14:16) | practical winter (Osaka) | 6 h | 481 | 13.0 | 6 / 2 | 0 (14:16) |
| Otaru in February? candle festival 3 tips (16:16) | dated event (Hokkaido) | 4 h | 474 | 7.7 | 5 / 3 | **23** (16:17) |
| New Year bullet train? 3 tips for a seat (09:09) | dated transport (Japan-wide) | 11 h | **416** | 5.5 | 0 / 1 | 2 (09:10) |
| Sapporo Station in winter? 3 time-saving swaps (19:48) | station (Hokkaido) | 0.4 h | 13 | — | — | 0 (too young) |
| 18 Dec daytime/evening (now 24–34 h): Tokyo→Sapporo plane or train · Suitcase at Sapporo Station · Hakodate Morning Market · Teine ski day · Tomamu · Hell Valley + Toya · Drift ice | | 27–34 h | 1,933 · 1,343 · 1,366 · 1,108 · 1,103 · 1,073 · **349** | 12.1 · 9.7 · 9.5 · 8.9 · 9.0 · 8.9 · 6.9 | | 109 · 71 · 35 · 36 · 86 · 4 · 102 |
| Movers (24 h gain): Going to Hokkaido? 3 things changed / Flying home from New Chitose / Half a day in Sapporo | | 40–62 h | **6,053 (+2,931)** / 7,501 (+496) / 1,885 | 18.8 / 19.5 / 13.2 | 148/142 · 305/266 · 59/26 | 4 · 9 · 69 |
- Best IG (last 24 h): "How many days in Hokkaido this winter? 3, 5 or 7" 2,237 in 16 h, 44 saves. Biggest mover: "Going to Hokkaido? 3 things changed this year" 3,122 → 6,053 (late climber, as E46 predicted). Worst IG ≥ 10 h: "New Year bullet train? 3 tips for a seat" 416 / 5.5 s / 0 saves (Japan-wide, no city in the hook = P9 again).
- Best FB (last 24 h): "Hokkaido in January or February?" 29 views in 2 h (18:04 MYT), Otaru candle festival 24 (16:17). Over 48 h: Tokyo→Sapporo 119, Drift ice 109, Tomamu 92, Suitcase 76 (all 16:19–21:41 MYT). Worst FB: every Reel posted 02:48 → 14:16 MYT today (7 of 7) at 0–3 views, incl. the IG winner of the day (How many days 2) and Driving 0.
- FB text posts (type · fb-queue id): Lake Kawaguchi bike or bus (practical price choice · fb-cycle-2) 0 at 9 h · Breakfast at Hakata Station (place card · fb-mentaiko-1) 1 at 7 h · Tokyo Station locker room "Did you know?" (place card · fb-gransta-1) 0 at 1 h · Namba lockers (fb-nambalocker-1) 4 at 25 h · Daimaru tuna (fb-daimaru-1) 0 at 31 h · Tokyo Station first meal (fb-ekiben-1) 25 at 49 h (final). 0 reactions, 0 clicks on all. P2 unchanged.
- FB FOLLOWS: +1 (30). Post attribution not read today (dashboard not opened). FB clicks: 0 on every post in the JSON → website visits are not coming from FB post clicks today.
- Website: Cloudflare not read (signed out). GA4 18 Dec: 52 sessions (−21 vs 17 Dec), Organic Social 30 at 22 s average and 90 % engaged = readers again (8 s on 17 Dec); 2 key events, both from social. Last 7 days by source: direct 146, facebook/social 119, chatgpt.com 65, instagram.com 31 + ig/social 18 + l.instagram.com 15 = IG 64. Top city 7 days: Prineville + Boardman (data centres) still high → part of "facebook/social" is still previews, not people. utm_campaign split not read.

## Snapshot 18 Dec 20:15 MYT (perf/2026-12-18.json, stats webhook 12:15 UTC, ~3 min to answer; JSON transcribed in compact form) + follows per post from the Business Dashboard Content Library
| Reel (posted MYT) | type | age | IG reach | watch s | saves / shares | IG follows | FB plays (slot) |
|---|---|---|---|---|---|---|---|
| Going to Hokkaido? 3 things changed this year (18 Dec 12:31) | what changed (Hokkaido) | 7.7 h | **3,122** | 16.7 | 58 / 60 | **6** | **0** (12:32) |
| Tokyo to Sapporo: plane or bullet train? (16:18) | choice (Hokkaido) | 4 h | 1,093 | 12.2 | 7 / 1 | 2 | 79 (16:19) |
| Landing at New Chitose after 10 pm? (09:14) | airport (Hokkaido) | 11 h | 1,014 | 13.6 | 13 / 8 | 0 | 7 (09:15) |
| Hell Valley + Lake Toya in one day (14:13) | day trip | 6 h | 665 | 7.5 | 9 / 4 | 0 | 1 (14:14) |
| Soup curry in Sapporo? 3 things before you queue (04:21) | food (Hokkaido) | 16 h | 631 | 13.0 | 14 / 6 | 0 | 1 (04:21) |
| Shibuya Sky at sunset ¥2,700 not ¥3,400 (01:17) | price (Tokyo) | 19 h | 1,076 | 8.4 | 16 / 19 | 0 | **110** (01:18) |
| Snow park + Otaru canal in one day (02:52) | day trip | 17 h | 207 | 7.0 | 2 / 1 | 0 | 2 (02:52) |
| Cherry blossoms without the crowds: 3 swaps (07:34) | spring | 12.7 h | **148** | 4.1 | 4 / 0 | 0 | 1 (07:35) |
| Hokkaido in June, July or August? (10:42) | summer | 9.5 h | 168 | 6.1 | 0 / 1 | 0 | 2 (10:43) |
| Drift ice from Sapporo (18:01) / Tomamu Ice Village (19:51) | Hokkaido winter | 2.2 / 0.4 h | 191 / 12 | 6.1 / 7.4 | 0 / 1 · 0 / 0 | 0 / 0 | 50 / 0 (too young) |
| 17 Dec evening ones: Hokkaido train cancelled by snow (21:36) · Ice fishing (23:26) · Snow Festival 3 sites (19:54) · Half a day in Sapporo (16:20) · Mt Fuji rules (18:01) | | 23–28 h | 811 · 1,357 · 1,702 · 1,811 · 281 | 10.4 · 20.8 · 8.3 · 12.9 · 7.8 | 12/14 · 13/36 · 22/28 · 55/26 · 3/4 | 0 · 1 · 0 · 2 · 1 | **200** · 27 · 75 · 67 · 6 |
| Movers (24 h gain): Flying home from New Chitose / Beer Museum / Suica in Hokkaido / First winter in Hokkaido | | 30–66 h | **7,005 (+4,370)** / 9,634 (+215) / 3,684 (+750) / 1,264 (+551) | 19.1 / 16.9 / 16.9 / 15.9 | 283/232 · 266/400 · 166/69 · 27/11 | — | 7 · 8 · 201 · 3 |
| Stayed low ≥ 40 h: One free day in Tokyo 241 · One free day in Osaka 231 · Cherry blossoms 2027 355 · Japan in February cherry 320 · Lavender 504 · Hiroshima 185 · Penguins + Blue Pond 211 | | 40–64 h | | 4.1–8.6 | | | |
- Best IG: "Going to Hokkaido? 3 things changed this year" (3,122 in 7.7 h, 16.7 s, 60 shares, **6 follows = most of any Reel today**). Biggest mover: "Flying home from New Chitose" 2,635 → 7,005. Worst IG ≥ 12 h: "Cherry blossoms without the crowds" 148 (4.1 s).
- Best FB: "Hokkaido train cancelled by snow" 214 views (posted 21:37 MYT), Shibuya Sky 119 (01:18). Worst FB: "3 things changed this year" 0 views at 7.7 h while it is the IG winner of the day; 8 of 13 FB Reels of the last 24 h got 0–7 views (every one posted 02:52 → 14:14 MYT, plus 19:51 too young).
- FB text posts (type · fb-queue id): Tokyo Station's first meal (place card · fb-ekiben-1) **25 views at 25 h** (15 viewers) = best text post since ~1 Dec · Kyoto Station eating day (practical-with-link · fb-tofu-2) 7 at 31 h · Sapporo mutton (deep informative · fb-jingisukan-1) 5 at 33 h · Daimaru tuna (deep informative · fb-daimaru-1) 0 at 6.8 h · Namba lockers (practical-with-link · fb-nambalocker-1) 0 at 1 h. 0 reactions on all. P2 unchanged.
- FB FOLLOWS: +1 (29). Content Library shows 0 follows on every FB post of the last 24 h → today's follow is not attributed to a post (profile/search?). IG follows attributed today: 12 of +49 (6 + 2 + 2 + 1 + 1); the rest are older Reels (New Chitose not loaded).
- Website: Cloudflare not read (signed out). GA4 17 Dec: 73 sessions = flat vs 16 Dec; Organic Social 38 sessions but 8 s average engagement → still mostly not readers; 1 key event. utm_campaign split (fb_post / fb_reel) not read today.

## Snapshot 17 Dec 20:35 MYT (perf/2026-12-17.json; from the Facebook Business Dashboard, because the n8n stats webhook gave no readable answer: first opened 20:15, reopened 20:27 and 20:37, waited up to 10 min each; n8n itself answers "status ok")
**New data source: facebook.com/professional_dashboard/content/content_library shows FB and IG posts together WITH FOLLOWS PER POST** (URL options: placement_type=INSTAGRAM or FACEBOOK, sort_by=VIEWS, sorting_method=METRICS_DESCENDING; scroll the list, about 5 rows load each time). It has no saves or shares. First time we see follows per Reel instead of guessing.
| Reel | type | posted | age | IG reach | watch s | follows | FB views |
|---|---|---|---|---|---|---|---|
| Suica to Hokkaido? 3 things before you tap | does X work in Y (Hokkaido) | 17 Dec 01:16 | 19 h | **2,934** | 17 | 7 | **209** |
| Flying home from New Chitose? Do this before security | airport (Hokkaido) | 17 Dec 14:12 | 6 h | **2,635** | 14 | 2 | 5 |
| Biei's snow tree in one day | day trip (Hokkaido) | 16 Dec 23:30 | 21 h | 1,454 | 11 | 1 | 145 |
| First winter in Hokkaido? Don't plan it like this | contrast (first v3 one) | 17 Dec 10:48 | 10 h | 713 | 15 | 0 | 1 |
| Half a day in Sapporo? 3 places | from-base (Hokkaido) | 17 Dec 16:20 | 4 h | 660 | 10 | 0 | 41 |
| Japan Rail Pass ¥50,000 | price, 30-s test | 16 Dec 21:36 | 23 h | 517 | 9 | 0 | 201 (1 follow) |
| Lavender in Hokkaido | summer | 17 Dec 07:34 | 13 h | 381 | 5 | 0 | 1 |
| Cherry blossoms 2027: 3 dates | spring | 17 Dec 02:47 | 18 h | 309 | 6 | 0 | 3 |
| Japan in February? Cherry blossoms already | spring | 17 Dec 12:27 | 8 h | 224 | 7 | 0 | 1 |
| One free day in Osaka? | from-base, 30-s test | 17 Dec 04:21 | 16 h | **192** | 6 | 0 | 3 |
| One free day in Tokyo? | from-base | 17 Dec 09:11 | 11 h | 184 | 8 | 0 | 2 |
| Climbing Mt Fuji? 3 rules / Snow Festival | summer / list | 17 Dec 18:01 / 19:54 | 2.5 / 0.7 h | 156 / 20 | 8 / 3 | 0 / 0 | 0 / 0 (too young) |
| Movers (24 h gain): Beer Museum / Kansai Airport by hotel / Hokkaido without a car / NYE Tokyo / Sapporo ice / Moiwa | | 15–16 Dec | 26–45 h | **9,419 (+5,409)** / 1,387 (+1,193) / 1,304 (+950) / 2,105 (+719) / 2,491 (+680) / 2,588 (+646) | 17 / 13 / 13 / 13 / 16 / 13 | 19 / 6 / 1 / 3 / 3 / 5 | 7 / 53 / 189 / 46 / 221 / 111 (16 Dec) |
| Stayed low at ≥ 24 h: Hiroshima + Miyajima 179 · Penguins + Blue Pond 196 | | 16 Dec | 32 / 25 h | 179 / 196 | 7 / 5 | 0 / 0 | 2 / 79 |
- Best IG: Beer Museum (#3 ever, 9,419). Best new: Suica in Hokkaido. Worst IG ≥ 12 h: One free day in Osaka 192.
- Best FB new: Suica 209 views. Worst FB: 8 of the 9 FB Reels posted 02:47 → 18:02 got 0–5 views, INCLUDING the night ones at 02:47 and 04:22 (3 each; that slot usually works). The only other one that moved was 16:21 (41). Both night misses came within 3 h of the Suica Reel → see signal 53.
- FB text posts (type · fb-queue id): Tokyo Station's first meal (place card · fb-ekiben-1) 1 at 1.5 h · Kyoto Station eating day (practical-with-link · fb-tofu-2) 2 at 7 h · Sapporo mutton (deep informative · fb-jingisukan-1) 2 at 9 h · Hakone ropeway (A/B/C · fb-ropeway-1) 3 at 25 h · Kyoto lockers (deep informative · fb-hachijo-1) 6 at 33 h. P2 unchanged.
- FB FOLLOWS, 30 days: 28 follows, 1 unfollow; 94 % of all FB views come from Reels, 2 % from the feed. 14 of the 28 follows sit on the 26 most-viewed items, all Reels: Shibuya Station 3 · Otaru 5 things 2 · Shibuya Crossing views 2 · Christmas lights 2 · five Reels with 1 each. The other 14 are not attributed in what we read. No text post was seen with a follow (only part of them read).
- Website (CF 24 h, 170 visits): direct 87, www.facebook 34, m.facebook 30, l.instagram 13, instagram 4. Paths: / 16, /links 15, then Suica / Kawazu blossom / Mt Fuji climb with EXACTLY 10 each, although their FB Reels had 209, 1 and 0 views. Same thing as the "6 each" on 16 Dec, and GA4 gives its 28 Facebook sessions 0 s → Facebook visits are very likely automated link checks. More Reels a day = more of them, so part of today's +67 is not people.
- Website readers who DO read (GA4 16 Dec): ig/social 7 sessions at 2 min 01 (1 key event), ChatGPT 11 at 54 s; /links 7 sessions at 2 min 04. → Instagram and AI assistants bring readers, Facebook does not yet.

## Snapshot 16 Dec 20:15 MYT (perf/2026-12-16.json, stats webhook 12:15 UTC; JSON transcribed in compact form)
Reels since the 15 Dec snapshot + movers (posted MYT · age · IG reach · watch s · saves · shares · FB plays):
| Reel | type | posted | age | IG reach | watch | saves | shares | FB plays |
|---|---|---|---|---|---|---|---|---|
| Sapporo Beer Museum isn't free anymore: do it like this | CHANGED RULE/PRICE + what to do (Hokkaido) | 16 Dec 10:42 | 9.5 h | **4,010** | 15.4 | 105 | **162** | 5 |
| Sapporo's night view from Mount Moiwa: 3 tips that save you an hour | one place, 3 tips (Hokkaido) | 15 Dec 23:28 | 21 h | 1,942 | 12.8 | 77 | 62 | 111 |
| Sapporo ice: 3 ways not to slip | PRACTICAL WINTER | 16 Dec 04:25 | 16 h | 1,811 | 15.2 | 23 | 34 | **199** (9.0 s; 219 views) |
| New Year's Eve in Tokyo: 3 things to plan | dated plan (Tokyo) | 16 Dec 01:20 | 19 h | 1,386 | 11.4 | 27 | 22 | 41 |
| Big suitcase at Tokyo Station? 3 places it can wait | question → answer (Tokyo station) | 16 Dec 07:40 | 13 h | 583 | 9.8 | 12 | 1 | 2 |
| Hokkaido without a car: 3 easy ways to get around | transport (Hokkaido) | 16 Dec 16:15 | 4 h | 354 | 11.2 | 9 | 0 | 103 |
| Kyoto Station to Kiyomizu-dera: 3 ways | A-to-B, empty list (Kyoto) | 15 Dec 21:37 | 23 h | **217** | 9.0 | 1 | 0 | 25 |
| Kansai Airport to Osaka: pick your train by your hotel | airport (Osaka) | 16 Dec 18:04 | 2 h | 194 | 7.5 | 6 | 1 | 23 (young) |
| Hiroshima + Miyajima in one day: check the tide first | day trip (non-Hokkaido) | 16 Dec 12:25 | 8 h | 161 | 5.6 | 0 | 1 | 1 |
| Penguins and the Blue Pond: 3 ways to see both | day trip (Hokkaido) | 16 Dec 19:46 | 0.5 h | 7 | – | 0 | 0 | 1 (too young) |
| Movers (24 h gain): Shiroi Koibito / Noboribetsu / Sapporo→Otaru 3 ways / Where to sleep in Sapporo / Umeda Sky | | 15 Dec | 26–34 h | 1,522 (+1,202) / 1,409 (+1,057) / 1,413 (+860) / 1,231 (+671) / 1,162 (+639) | 9.3 / 11.0 / 10.1 / 9.6 / 14.5 | 44 / 25 / 47 / 17 / 42 | 27 / 20 / 14 / 3 / 13 | 155 / 5 / 5 / 3 / 4 |
| Final ≥ 48 h: what to wear 4,443 / 46 saves / 106 shares · Tsukiji 3,802 / 115 · Otaru with kids 3,795 / 113 · 3 snow activities 3,041 / 80 · snow monkeys 1,897 · Chitose→Niseko 1,756 · Skytree or Tower 1,209 · Ningle (external) 770 · Asahiyama (external) 290 · "which ride are you picking?" 268 | | | | | | | | |
- Best IG: **Beer Museum "isn't free anymore" 4,010 in 9.5 h**, more shares (162) than saves (105). Worst IG ≥ 12 h: **Kyoto Station → Kiyomizu-dera 217 / 1 save at 23 h**. Hiroshima 161 is only 8 h old → no verdict.
- All five 15 Dec daytime Reels gained 640–1,200 reach overnight → "wait 24 h" held again (5 of 5).
- Best FB: Furano bus, still growing at 273 views (40 h); best NEW: Sapporo ice 219 views / 9.0 s. Worst FB: Hiroshima 1 and Tokyo suitcase 2. Daytime FB 07:40–12:25 = 2 / 5 / 1 plays (3 of 3), 15 Dec 18:05 → 16 Dec 04:25 = 25–199. For the record only (Ling keeps daytime FB posting).
- FB text posts (type · fb-queue id): Hakone bus or ropeway (A/B/C comparison · fb-ropeway-1) 0 at 1 h · Kyoto lockers on the Hachijo side (deep informative · fb-hachijo-1) 4 at 9 h · zangi (deep informative · fb-zangi-1) 10 at 25 h = best text post of the week · Namba breakfast 4, two ramen legends 4 at ~32 h. 0 reactions, 0 clicks. P2 unchanged.
- Follows: IG +38, most likely Beer Museum + the five 15 Dec movers (inferred; no per-Reel follow data). FB +3 on a day with 4 Reels at 100–200 plays (+ text posts at 0–10 views) → Reels remain the only plausible source, n small.
- Website (CF 24 h, 103 visits): direct 64, m.facebook 20, www.facebook 9, instagram.com 3, members.cj.com 2 (affiliate network). Countries: Malaysia 33 (partly us), US 32, Japan 11, Sweden 6. Paths: / 10, /guides 8, then Tokyo lockers 6, Moiwa 6, Kiyomizu 6.
- ⚠ FACEBOOK VISITS LOOK PARTLY AUTOMATED: the guide pages of three new Reels got EXACTLY 6 visits each although their FB Reels had 2, 111 and 25 plays; the FB API shows 0 clicks; GA4 shows 13 fb_reel sessions at **1 s** average. Likely Facebook's own link checks, not proven (CF path × referrer not read). → Don't count facebook visits as readers. Likely-human GA4 sessions on 15 Dec: up to ~40, not 56.
- GA4 15 Dec: facebook/social 13 (1 s), ChatGPT 7, Perplexity 4 (one read 3 min 52), Instagram 4 (2–11 s). Key events 1 (14 Dec: 7). utm: fb_reel 13, fb_post 0. Instagram sent 4 sessions v 15 on 14 Dec → yesterday's "Instagram sends the readers" was one good day, not a trend yet.
- Context: laptop offline 13:03–16:00 MYT today (self-review log), so the 14:10 Reel was not posted → one Reel fewer than planned.

## Snapshot 15 Dec 20:16 MYT (perf/2026-12-15.json, stats webhook 12:16 UTC; JSON transcribed in compact form)
Reels since the 14 Dec snapshot + movers (format from reel/specs · posted MYT · age · IG reach · watch s · saves · shares · FB plays):
| Reel | format | posted | age | IG reach | watch | saves | shares | FB plays |
|---|---|---|---|---|---|---|---|---|
| Osaka's fried skewers: 3 rules before you sit down | v3 (place rules) | 14 Dec 23:26 | 21 h | **1,124** | 12.4 | 23 | 2 | 143 |
| Flying into Hokkaido for Furano? Take the bus, not the train | v3 (question → answer) | 15 Dec 04:24 | 16 h | 734 | 11.7 | 10 | 4 | **240** (7.1 s; 251 views, 1 share = best FB) |
| One free day in Sapporo: which trip wins? | external | 15 Dec 01:16 | 19 h | 731 | 6.0 | 16 | 2 | 146 |
| Hokkaido without skiing: which one would you try? | external | 15 Dec 07:33 | 13 h | 577 | 6.2 | 9 | 5 | 1 |
| Where to sleep in Sapporo: 3 areas | planner topic as a normal tip Reel (TEST) | 15 Dec 16:16 | 4 h | 560 | 8.0 | 9 | 1 | 0 |
| Sapporo to Otaru: 3 ways | A-to-B + empty list | 15 Dec 14:16 | 6 h | 553 | 10.1 | 17 | 0 | 1 |
| Umeda Sky Building: 3 tips for the best view | v3 (one place) | 15 Dec 10:47 | 9.5 h | 523 | **18.6** | 20 | 9 | 1 |
| Noboribetsu from Sapporo: day trip (or one night) | v3 | 15 Dec 12:27 | 8 h | 352 | 9.1 | 5 | 5 | 1 |
| Shiroi Koibito Park: factory + free lights | empty list | 15 Dec 18:05 | 2 h | 320 | 6.0 | 7 | 0 | 27 (young) |
| It's snowing in Hokkaido: what are you eating first? | external | 14 Dec 21:33 | 23 h | **233** | 5.1 | 3 | 0 | 47 |
| Movers: what to wear at −7°C / Otaru with kids / Skytree or Tower / Ningle Terrace / 3 snow activities | v3 / v3 / v3 / external / empty list | 13–14 Dec | 26–47 h | **4,173 (+1,318)** / 3,595 (+1,022) / 1,187 (+514) / 749 (+552) / 2,988 (+401) | 19.1 / 11.9 / 7.5 / 4.6 / 12.4 | 43 / 105 / 16 / 8 / 77 | 98 / 84 / 5 / 3 / 66 | 193 / 5 / 11 / 55 / 130 |
| Stuck: Asahiyama ext / Teine ext | external | 14 Dec | 28 / 37 h | 276 / 259 | 3.1 / 4.5 | 0 / 1 | 1 / 0 | 133 / 2 |
| Final ≥ 48 h: Tsukiji 3,764 / 116 saves · Suica or ¥2,000 pass 2,147 / 73 · snow monkeys 1,885 · bullet train 1,619 · NYE Osaka 1,545 · Biei 1,533 · Tokyo nights 1,223 · rail pass 5,487 / 196 · seafood breakfast 5,257 / 284 | | | | | | | | |
- Posted 14 Dec: best = what to wear 4,173 / 19.1 s / 98 shares (more shares than its 85 likes); worst = "It's snowing in Hokkaido: what are you eating first?" 233 / 5.1 s at 23 h.
- **FORMAT REPORT (asked by Ling 14 Dec 09:01: new formats vs normal v3)**:
| Format | n | age | IG reach | avg watch | verdict |
|---|---|---|---|---|---|
| Normal v3 (posted 14 Dec 04:23 → 15 Dec 04:24, plus Otaru with kids) | 5 | 16–45 h | 734–4,173, median 1,187 | 7.5–19.1 s, median 11.9 | baseline |
| External videos | 6 | 13–37 h | 233–749, median ~427 | 3.1–6.2 s, median ~4.8 | clearly weaker: the best external watch time is below the worst v3 one. None ≥ 48 h yet. Agrees with Ling's 15 Dec decision to stop them |
| Planner screen recording | 5 | 67–78 h | 165–190, median 176 | 1.9–3.0 s | FAILED (pattern P10) |
| Planner topic as a normal tip Reel | 1 | 4 h | 560 | 8.0 s | already 3× the screen-recording version's final reach; n = 1, young |
| Empty list | 1 mature (+ 1 at 2 h) | 47 h | 2,988 | 12.4 s | promising, n = 1 |
| A-to-B "3 ways" | 2 | 43 h / 6 h | 1,727 / 553 | 8.9 / 10.1 s | as good as normal v3, n = 2 |
- FB Reels: evening/night 14 Dec 16:21 → 15 Dec 04:24 = 47–240 plays (6 of 6 moved); 15 Dec 07:33–14:16 = 1 play each (4 of 4); "Where to sleep" posted 16:16 still 0 at 4 h. For the record only: Ling decided on 14 Dec to keep daytime FB posting → not a to-do.
- FB text posts (type · fb-queue id): fried chicken "zangi" (deep informative · fb-zangi-1) 0 at 1 h · Namba breakfast (deep informative · fb-takoyaki-1) 0 at 7 h · two ramen legends (place card · fb-tofu-1) 0 at 9 h · Otaru six steps (practical-with-link · fb-otaru-2) 0 at 25 h · food alley (place card · fb-ekimae-1) 3 at 33 h. P2 unchanged. Clicks 0 on every post and Reel in the API.
- Follows: IG +34, most likely from the what-to-wear and Otaru-with-kids movers (+2,340 reach together; inferred, Instagram doesn't give follows per Reel here). FB +1 on a day with 3 Reels at 143+ plays; text posts 0 views, so they can't have brought it.
- Website (GA4 14 Dec, 62 sessions): Instagram 15 (instagram.com 8 · ig/social 4 · l.instagram 3), Facebook 11 (fb_reel 9 at 2 s average, fb_post 2 at 55 s), ChatGPT 13 + Perplexity 2. Landing pages: Otaru from Sapporo 6, Hokkaido planner 5 (31 s), /links 3 (1 min 56), **sapporo-winter-day-trips-to-book 3 sessions with 5 of the day's 7 key events**. Reading: Instagram sends the visitors who read; FB Reel visitors leave after ~2 s. One day, small n.
- CORRECTION to 13 Dec: the "render/opening alarm" is explained. All 5 Reels with 1.7–2.8 s watch are format planner_screen (screen recordings), not normal v3; the two 14 Dec suspects (Asahiyama, Ningle Terrace) are external videos. No sign of a fault in the v3 renderer.

## Snapshot 14 Dec 20:15 MYT (perf/2026-12-14.json, stats webhook 12:15 UTC, ~4 min to answer; JSON transcribed in compact form)
New Reels since 13 Dec snapshot + movers (posted MYT · age · IG reach · watch s · saves · shares · FB plays):
| Reel | type | posted | age | IG reach | watch | saves | shares | FB plays |
|---|---|---|---|---|---|---|---|---|
| Sapporo this winter: what to wear at −7°C | PACKING / one practical answer (Hokkaido) | 14 Dec 04:23 | 16 h | **2,855** | **17.3** | 29 | **74** | **191** (best FB, 7.9 s avg FB watch = our longest) |
| 3 snow activities in Sapporo, no skiing needed (best one last) | ONE-PLACE LIST (Hokkaido) | 13 Dec 21:37 | 22.6 h | 2,587 | 11.5 | 59 | 53 | 129 |
| Otaru with kids this winter: the aquarium plan | PLAN (Hokkaido, family) | 13 Dec 23:29 | 20.8 h | 2,573 | 11.3 | **73** | 68 | **5 (stuck at 23:29!)** |
| New Chitose to Niseko this winter: 3 ways | ROUTE "3 ways" (no prices in hook) | 14 Dec 01:13 | 19 h | 1,424 | 8.9 | 13 | 9 | 150 |
| Skytree or Tokyo Tower? Which one to pick (and pay less) | A-OR-B money choice (Tokyo) | 14 Dec 10:44 | 9.5 h | 673 | 7.3 | 11 | 3 | 2 (stuck, 10:44) |
| One snow day in Sapporo: which ride are you picking? | AUDIENCE QUESTION, no answer promised | 14 Dec 07:37 | 12.6 h | **187** | **4.5** | 0 | 0 | 2 (stuck, 07:37) |
| Asahiyama Zoo this winter: 3 things before you go | ONE-PLACE "3 things" (Hokkaido, P8 frame) | 14 Dec 16:21 | 4 h | 206 | **2.9** | 0 | 1 | 75 (young) |
| Want this shot at Ningle Terrace? Don't wait until dark | QUESTION → TIME answer (Hokkaido) | 14 Dec 18:09 | 2 h | 197 | 3.1 | 2 | 0 | 24 (young) |
| Movers: Tsukiji / snow monkeys / Tokyo nights / Bullet train / Biei / NYE | | 12–13 Dec | 31–45 h | 3,560 (+933) / 1,779 (+990) / 1,119 (+469) / 1,575 (+313) / 1,510 / 1,510 | 15.5 / 8.7 / 10.5 / 9.9 / 11.8 / 9.5 | 108 / 29 / 7 / 24 / 26 / 8 | 78 / 35 / 11 / 4 / 17 / 15 | 4 / 85 / 1 / 2 / 146 / 4 |
| Final ≥ 48 h: rail pass 5,381 · Seafood breakfast 4,848 / 262 saves · Niseko 3 things 2,325 · Suica/¥2,000 pass 2,110 (49 h) · Hokkaido-kids planner 171 · Niseko+Sapporo order 157 | | 11–12 Dec | 48–64 h | | | | | |
- Best IG (24 h): **Sapporo "what to wear at −7°C" 2,855 in 16 h / 17.3 s watch / 74 shares > 29 saves** (a send-it-to-your-travel-buddy Reel, like escalators signal 31); 3 snow activities 2,587 / 59 saves; Otaru with kids 2,573 / 73 saves. Biggest movers: snow monkeys +990 (the "Buy this ticket first" hook recovered from 789 at 4 h → 1,779; booking-verb signal 22 now has its first exception), Tsukiji +933 → 3,560 / 108 saves.
- Worst IG ≥ 12 h: **"One snow day in Sapporo: which ride are you picking?" 187 / 4.5 s / 0 saves** — the hook asks the viewer instead of promising an answer. Young watch alarm again: Asahiyama Zoo 2.9 s at 4 h (P8 frame, so the topic should work) and Ningle Terrace 3.1 s at 2 h — at the same age Snow monkeys had 7.7 s. Re-check both tomorrow; if they stay < 4 s the render/opening suspicion of signal 40 is back.
- Best FB: what to wear 191 plays (04:23 MYT), New Chitose→Niseko 150 (01:13), 3 snow activities 129 (21:37). Worst FB: Otaru with kids 5 at 23:29 MYT (1st evening-slot stick since 6 Dec), Skytree 2 (10:44), One snow day 2 (07:37) → P4 daytime 2 of 2 stuck again; Bullet train / Tsukiji / Tokyo nights / NYE all stayed 1–4.
- FB text posts (type · fb-queue id): "A food alley under Osaka's railway tracks" (place card · fb-ekimae-1) 1 view at 9 h · "Your Otaru afternoon, in six steps" (practical-with-link · fb-otaru-2) 0 at 1 h · depachika (deep informative) 1 at 25 h · coin lockers 0 · Shinjuku West Exit 0 · New Chitose 8 at 2.5 days. P2 unchanged (~85 text posts, max 32 views ever). FB clicks: 0 on every post and Reel.
- Follows: IG **+41** (524 → 565) — from the 3 Hokkaido winter practical Reels of the night (what to wear, snow activities, Otaru with kids, 2,573–2,855 each) + Tsukiji/snow monkeys movers. FB **+1** (22 → 23) on a day with 3 real FB tests (129–191). Post types that bring FB follows: only distributed FB Reels (text posts 0). Post types that bring website visits: Reels (GA4 Organic Social 22 sessions, 86 % engaged); AI assistants keep sending ~10/day (11, 18 s) with zero effort from us.
- Website: Cloudflare NOT read (signed out; run did not sign in). GA4 13 Dec full day: 59 sessions, 34 engaged; Organic Social 22 / Direct 21 / AI Assistant 11 / Unassigned 4 / Organic Search 3 / Referral 2; 2 key events. GA4 utm_campaign split (fb_post / fb_reel) not read this run.

## Snapshot 13 Dec 20:20 MYT (perf/2026-12-13.json, stats webhook 12:17 UTC, ~4 min to answer; JSON transcribed in compact form)
New Reels since 12 Dec snapshot + yesterday's 5 at ≥ 24 h + big movers (posted MYT · age · IG reach · watch s · saves · shares · FB plays):
| Reel | type | posted | age | IG reach | watch | saves | shares | FB plays |
|---|---|---|---|---|---|---|---|---|
| Tsukiji Market: the right day and hour | ONE ANSWER, time (Tokyo food market) | 13 Dec 07:35 | 12.7 h | **2,627** | **14.3** | **74** | 46 | **2 (stuck, 07:35)** |
| Tokyo trains: Suica or the ¥2,000 subway pass? | A-OR-B money choice (Tokyo transport) | 12 Dec 23:23 | 21 h | **1,995** | **14.9** | 65 | 13 | **198** (best FB today) |
| New Year's Eve in Osaka: plan your night like this | QUESTION→PLAN, dated (NYE) | 13 Dec 10:47 | 9.5 h | 1,384 | 9.6 | 8 | 14 | 2 (stuck) |
| Bullet train to Osaka: the easy way to your hotel | STATION → HOTEL how-to | 13 Dec 14:20 | 6 h | 1,262 | 9.4 | 20 | 4 | 0 (stuck) |
| Biei's Blue Pond this winter: plan it like this | PLAN IT LIKE THIS (Hokkaido) | 13 Dec 04:27 | 16 h | 1,238 | 11.6 | 22 | 11 | 144 |
| Snow monkeys from Tokyo this winter? Buy this ticket first | QUESTION → BUY (booking-type verb) | 13 Dec 16:24 | 4 h | 789 | 7.7 | 12 | 5 | 64 (young) |
| Tokyo nights: when the last train goes | ONE ANSWER, time (Tokyo transport) | 13 Dec 12:34 | 8 h | 650 | 9.4 | 3 | 8 | 0 (stuck) |
| Hokkaido with kids this winter? Plan it in a minute | PROMO (our planner) | 12 Dec 21:32 | 23 h | **159** | **1.7** | 1 | 0 | 19 |
| Niseko AND Sapporo in one trip? Here's the right order | ORDER/ROUTE (Hokkaido) | 13 Dec 01:19 | 19 h | **144** | **2.3** | 0 | 0 | 0 (stuck at night) |
| Free wine tasting… 3 Furano stops we loved | DIARY "we loved" (Hokkaido, repeat of the 9 Dec frame) | 13 Dec 18:10 | 2 h | 150 | 4.2 | 0 | 0 | 56 (young) |
| Yesterday's 5 at 24–34 h: car rental / Odori-Susukino / planner / Senso-ji / Himeji | warning · choice · promo · crowd · famous sight | 12 Dec 10:48–18:05 | 26–34 h | 148 / 171 / 164 / 158 / 180 | 2.6 / 2.8 / 2.0 / 5.3 / 6.5 | 0–3 | 0–1 | 60 / 62 / 0 / 0 / 1 |
| Hokkaido rail pass ¥11,000 (mover) | PASS-PAYS-OFF | 11 Dec 04:28 | 40 h | 5,224 (+1,623) | 16.4 | 182 | 62 | 197 |
| Niseko 3 things (mover) | ONE-PLACE LIST | 12 Dec 07:40 | 37 h | 2,222 (+763) | 14.5 | 23 | 30 | 7 |
| Seafood breakfast / Sapporo Station dinners / Osaka Station→airport (movers) | | 10–11 Dec | 51–69 h | 4,541 (+414) / 3,164 / 2,941 | 17.7 / 12.8 / 16.9 | 249 / 109 / 125 | 163 / 44 / 39 | 4 / 195 / – |
- Best IG (24 h): NEW **Tsukiji Market: the right day and hour 2,627 in 12.7 h / 14.3 s / 74 saves**; Tokyo "Suica or the ¥2,000 subway pass?" 1,995 / 14.9 s / 65 saves / 10 comments. Biggest mover: Hokkaido rail pass +1,623 → 5,224 (182 saves, 41 comments = most comments on any Reel this week).
- Worst IG ≥ 12 h: **Niseko AND Sapporo "here's the right order" 144 / 2.3 s**, Hokkaido-with-kids planner promo 159 / 1.7 s. Yesterday's 5 suspects all stayed < 200 at 24–34 h (148–180).
- ⚠ RENDER/OPENING ALARM: 5 consecutive Reels posted 12 Dec 14:14 → 13 Dec 01:19 MYT (planner promo, Odori/Susukino, car rental, kids planner, Niseko+Sapporo) all have **1.7–2.8 s average watch** = people leave in the first 2 seconds; every other Reel this week is 4–22 s. From 13 Dec 04:27 (Biei) watch is back to 9–15 s. Three of the five are planner-linked, two are not → content alone doesn't explain it; something in those renders (first frame, black/empty opening, audio) is the likelier cause. n = 5, cause unproven → Reels producer: open those 5 videos and check second 0–2 against Biei/Tsukiji.
- Best FB (24 h): Suica/¥2,000 pass 198 plays / 202 views (23:23 MYT), Biei 144 (04:27). Worst FB: Tsukiji 2 (07:35), NYE 2 (10:47), Tokyo nights 0 (12:34), Bullet train 0 (14:20) → P4 again 4 of 4 in 07:00–15:00 MYT; plus Niseko+Sapporo 0 at 01:19 (same Reel also failed on IG → content/render, not slot).
- FB text posts (type): "Under almost every big department store…" (deep informative, depachika) 0 at 1 h · "Sapporo Station has coin lockers" (practical) 0 at 7 h · "Two minutes from Shinjuku's West Exit" (place card) 0 at 9 h · New Chitose 8 at 31 h. P2 holds (~83 text posts, max 32 views ever). FB clicks: 0 on every post and Reel again.
- Follows: IG **+38** (486 → 524) — growth came from the rail pass (+1,623), Tsukiji and Suica Reels; slower than +55/+93/+91 because 7 of the last 13 Reels sank. FB **+0** (22 → 22) with 10 FB Reels, only 2 of which got the ~150–200 test. FB days with Reels: +3, +1, +2, +0 → "Reels bring FB follows" weakens; the condition is Reels that actually get distributed (2 today).
- Website: **Cloudflare (last 24 h, bots excluded): 84 visits, 99 page views** (12 Dec 113 / 131). Referrers: direct 39, m.facebook.com 16, www.facebook.com 8, instagram.com 5, l.instagram.com 5 → social 34 of 84. Top paths: / 7, **/jigokudani-snow-monkeys-from-tokyo 6**, **/tokyo-markets-tsukiji-ameyoko-togoshi-sunamachi 5**, **/tokyo-last-train-times-and-where-to-stay 4**, /links 4 → the 3 top guides = today's snow monkeys, Tsukiji and Tokyo nights Reels. Countries: US 19, Malaysia 15 (partly us), Japan 8, Sweden 8, Singapore 6. Mobile 51 / desktop 32.
- Verdicts: E20 (IG → web), judged today as planned: IG referrers 14 → 19 → 10 visits/day and /links 17 → 4 while IG followers grew 431 → 524 → the IG bio/caption path is REAL but small (~10–20 visits/day) and does not scale with IG followers by itself → needs a per-Reel guide line (weekly lever 2). Signal 35 (promo hooks) now 2 of 2 (planner 164 / 2.0 s; kids planner 159 / 1.7 s; FB 0 and 19). Diary frame "stops we loved" was made again (Furano, 150 at 2 h, 4.2 s) despite the 9 Dec Do-less.

## Snapshot 12 Dec 20:20 MYT (perf/2026-12-12.json, stats webhook 12:16 UTC, ~4 min to answer; JSON transcribed in compact form)
New Reels since 11 Dec snapshot + big movers (posted MYT · age · IG reach · watch s · saves · shares · FB plays):
| Reel | type | posted | age | IG reach | watch | saves | shares | FB plays |
|---|---|---|---|---|---|---|---|---|
| Hokkaido by train this winter: when the ¥11,000 pass pays off | PASS-PAYS-OFF (price in hook, Hokkaido) | 12 Dec 04:28 | 16 h | **3,601** | **15.8** | **115** | 39 | 193 (6 reactions = most on any FB Reel this week) |
| Niseko ski trip: 3 things that make it easy | ONE-PLACE LIST (Hokkaido) | 12 Dec 07:40 | 13 h | 1,459 | 13.2 | 16 | 23 | **4 (stuck, 07:40)** |
| Sapporo this winter: 3 foods to try besides lamb BBQ | FOOD LIST (Hokkaido) | 12 Dec 01:12 | 19 h | 1,294 | 14.6 | 38 | 10 | **202** (best FB today) |
| Hakone Freepass: when the ¥7,100 pass pays off | PASS-PAYS-OFF (non-Hokkaido) | 11 Dec 23:21 | 21 h | **180** | 4.8 | 0 | 0 | 13 |
| Kobe beef for ¥8,000: lunch or dinner? | A-OR-B price question (food) | 11 Dec 21:39 | 23 h | 172 | 6.1 | 2 | 1 | 39 |
| Himeji Castle from Osaka: 3 things that save your day | ONE-PLACE LIST (famous sight) | 12 Dec 10:48 | 9.5 h | 164 | 6.2 | 1 | 1 | 1 (stuck) |
| Planning Hokkaido this winter? We built a free trip planner | PROMO (our own planner) | 12 Dec 14:14 | 6 h | 150 | **1.7** | 0 | 0 | 0 (stuck) |
| Odori, Sapporo Station or Susukino? Where to sleep in Sapporo | CHOICE (where to stay) | 12 Dec 16:23 | 4 h | 149 | 2.7 | 2 | 0 | 55 (young) |
| Senso-ji without the crowds: 3 easy ways | CROWD-CONTRAST (famous sight) | 12 Dec 12:31 | 8 h | 145 | 4.4 | 0 | 0 | 0 (stuck) |
| Renting a car in Hokkaido this winter? Read the catch first | QUESTION → WARNING | 12 Dec 18:05 | 2 h | 131 | 1.5 | 0 | 0 | 26 (young) |
| Seafood breakfast in Sapporo: which market to pick (mover) | CHOICE / food (Hokkaido) | 11 Dec 14:11 | 30 h | **4,127 (+2,147)** | **17.4** | **224** | 148 | 3 (stuck since day 1) |
| Kuromon too crowded? 3 Osaka markets instead (mover) | CROWD-CONTRAST LIST | 11 Dec 18:09 | 26 h | 1,505 (+1,224) | 13.4 | 42 | 8 | 86 |
| First trip to Tokyo? Pick your hotel area like this (mover) | QUESTION → HOW | 11 Dec 16:24 | 28 h | 1,436 (+1,130) | 12.7 | 41 | 5 | 159 |
| Penguin walk / "Don't ski?" / New Chitose (movers) | Hokkaido | 9–10 Dec | 50–71 h | 6,869 (+830) / 6,700 (+759) / 13,057 (+807) | 15–22 | 191 / 239 / 527 | 186 / 233 / 594 | 159 / 203 / 146 |
- Best IG (24 h): **Seafood breakfast +2,147 → 4,127 / 224 saves / 17.4 s** (most saves of any Reel in its first 30 h). Best NEW: **"Hokkaido by train: when the ¥11,000 pass pays off" 3,601 in 16 h / 15.8 s / 115 saves / 25 comments** (most comments on a new Reel). Kuromon re-cut (281 at 2 h → 1,505) and Tokyo hotel area (306 at 4 h → 1,436) took off overnight → the "wait 24 h" rule held again.
- Worst IG ≥ 20 h: **Hakone Freepass "when the ¥7,100 pass pays off" 180 / 4.8 s** — the SAME frame as the Hokkaido pass (3,601) → the frame alone doesn't carry it; Kobe beef "lunch or dinner?" 172 / 6.1 s.
- ⚠ Today's 5 newest (10:48–18:05 MYT) all sit at 131–164 with 1.5–6.2 s watch. At the same ages Nara (1,128 at 7.7 h) and lamb (1,458 at 9.5 h) were far ahead. The planner PROMO Reel = 1.7 s, the car-rental warning 1.5 s = our lowest watch times ever. Possible causes: promo/warning hooks, famous-sight topics (Himeji, Senso-ji), or something in today's renders (first frame / audio). Too young for a verdict → re-check at the next run; if all 5 are still < 300 at 24 h, the Reels producer should open today's 5 videos and check the first second.
- Best FB (24 h): Sapporo 3 foods 202 plays / 211 views, Hokkaido rail pass 193 / 208 views / 6 reactions, Tokyo→Kyoto Fuji seat now 264 views, Dotonbori 245. Worst FB: Senso-ji 0, planner 0, Himeji 1, Niseko 4 (07:40 MYT — edge of the bad window), Hakone 13 (23:21 MYT = good slot → content). P4 again: 4 of 4 cross-posted 07:40–14:14 MYT stuck under 5 plays.
- FB text posts (type): fb "Just landed at New Chitose Airport?" (practical-with-link, question opener) 5 views at 7 h · Hokkaido planner post (promo) 0 at 9 h · "Kawaguchiko day booked, but the forecast says cloud?" (practical, pain opener) 0 at 1 h · fb-soupcurry-2 3 at 25 h. P2 holds (~80 text posts, max 32 views ever). FB clicks: 0 on every post and Reel today.
- Follows: IG **+55** (431 → 486): no new breakout, the gain came from the seafood breakfast (+2,147), the rail-pass Reel (3,601) and 4 older Hokkaido Reels adding 750–830 each. FB **+2** (20 → 22) on a day with 8 FB Reels (only 3 of them got ≥ 150 plays). FB days with Reels +3, +1, +2; without +0, +0 (n = 5 days, early signal).
- Website: **Cloudflare (last 24 h, bots excluded): 113 visits, 131 page views** (11 Dec 91 / 108). Referrers: direct 58, m.facebook.com 19, www.facebook.com 14, l.instagram.com 13, instagram.com 6 → social 52 of 113. Top paths: **/links 17** (the IG bio link page), / 13, **/plan/hokkaido-winter/ 9** (the new planner), **/hokkaido-rail-pass-which-one-pays 9** (= the rail-pass Reel of the same morning), /shop/hokkaido-winter/ 8. Countries: Malaysia 49 (partly us: today's planner/shop builds), US 22, Ireland 10, Singapore 7, Sweden 6. Mobile 67 / desktop 46. Honest: FB API shows 0 clicks while CF shows 33 facebook.com visits → most FB-referred visits are not from our posts' links (bio/about link, previews, our own checks); real reader visits ≈ 45–60.
- Verdicts: E20 (IG → web) — CF IG referrers 19 visits + /links 17 today (14 yesterday) → IG bio/caption traffic is real and rising; judge tomorrow as planned. The "<X> pass: when it pays off" frame: 1 hit (Hokkaido) v 1 miss (Hakone) → topic/region decides, not the frame (n = 1 v 1).

## Snapshot 11 Dec 20:30 MYT (perf/2026-12-11.json, stats webhook 12:16 UTC, ~4 min to answer; JSON transcribed in compact form)
New Reels since 10 Dec snapshot + big movers (posted MYT · age · IG reach · watch s · saves · shares · FB plays):
| Reel | type | posted | age | IG reach | watch | saves | shares | FB plays |
|---|---|---|---|---|---|---|---|---|
| Osaka Station to the airport: the easy way | STATION → AIRPORT how-to (no number) | 10 Dec 23:25 | 21 h | **2,572** | **14.6** | **109** | 39 | – (not on FB) |
| Sapporo Station: 3 dinners close to the gates | STATION FOOD LIST (Hokkaido) | 11 Dec 01:11 | 19 h | **2,480** | 12.3 | 81 | 25 | 190 |
| Seafood breakfast in Sapporo: which market to pick | CHOICE / food (Hokkaido) | 11 Dec 14:11 | 6 h | **1,980** | 12.9 | 102 | 59 | **1 (stuck, 14:11)** |
| Tokyo to Kyoto by bullet train: the seat that shows Mt Fuji | ONE ANSWER (transport, Fuji) | 10 Dec 21:38 | 23 h | 1,182 | 11.5 | 14 | 5 | **250** (best FB today) |
| Narita to Tokyo: ¥1,276, ¥2,470 or ¥3,140? Pick by your hotel | PRICE-CHOICE (P7) | 11 Dec 07:32 | 13 h | 1,119 | **13.2** | 42 | 4 | 142 |
| Cloudy Fuji forecast? 3 ways to save the day | QUESTION/PROBLEM → 3 WAYS | 11 Dec 04:30 | 16 h | 636 | 9.5 | 11 | 7 | 45 |
| First trip to Tokyo? Pick your hotel area like this | QUESTION → HOW (v3, where to stay) | 11 Dec 16:24 | 4 h | 306 | 9.9 | 4 | 1 | 71 (young) |
| Kuromon too crowded? Eat at these 3 Osaka markets instead | CROWD-CONTRAST LIST (re-cut of 1 Dec idea) | 11 Dec 18:09 | 2 h | 281 | 7.7 | 8 | 0 | 43 (young) |
| Penguin walk "Plan it like this" (mover) | QUESTION → PLAN (v3, Hokkaido) | 10 Dec 18:10 | 26 h | **6,039 (+5,425)** | 14.6 | 173 | 154 | 158 |
| "Don't ski? 3 ways…" (mover) | LIST, problem opener (Hokkaido) | 10 Dec 07:38 | 37 h | 5,941 (+3,315) | 15.3 | 220 | 207 | 199 |
| New Chitose Airport: 3 things (mover) | ONE-PLACE LIST | 9 Dec 21:33 | 47 h | 12,250 (+3,424) | 21.8 | 499 | 555 | 145 |
| Lamb BBQ "skip the queue" (mover) | QUESTION/PROBLEM → HOW | 10 Dec 10:44 | 33 h | 2,264 (+806) | 11.0 | 71 | 38 | 74 |
| Dotonbori "Exit 14" (mover, late bloomer) | QUESTION → ANSWER | 10 Dec 16:21 | 28 h | 1,185 (+978) | 11.6 | 41 | 10 | 227 |
- Best IG (24 h): **Penguin walk +5,425 → 6,039 / 173 saves / 154 shares** (2,600 at 2 h yesterday was misleading: it took off overnight). Best NEW: **Osaka Station to the airport 2,572 / 14.6 s / 109 saves** and Sapporo Station dinners 2,480; Seafood breakfast 1,980 in only 6 h (102 saves, 59 shares = fastest start of the day).
- Worst IG ≥ 12 h: Cloudy Fuji "3 ways to save the day" 636 / 9.5 s (16 h). Young and slow so far: Tokyo hotel area 306 (4 h), Kuromon re-cut 281 (2 h) — judge tomorrow. Yesterday's worst, Dotonbori "Exit 14", recovered to 1,185 (207 → 1,185), so the "bare exit answer" Do-less note is weaker than written; whisky "Book this first" stays the floor (197).
- Best FB (24 h): Tokyo→Kyoto Fuji seat 250 plays / 261 views (21:38 MYT), Dotonbori 227, Sapporo Station dinners 190, Narita price-choice 142. Worst FB: Seafood breakfast **1 play** at 14:11 MYT (P4: the only Reel cross-posted in 07:00–15:00 today, stuck again while it is the fastest IG starter of the day); Cloudy Fuji 45 at 04:30 MYT (not the bad slot → content/early-morning). Osaka Station to the airport was not cross-posted to FB at all.
- FB text posts (type): fb-soupcurry-2 "Soup curry or miso ramen…?" (practical-with-link, A-or-B question opener) 3 views at 1 h · fb-chikaho-2 Sapporo Station 5 things (practical-with-link) 0 at 25 h · fb-chikaho-1 Clock Tower (place card) 0 at 31 h · fb-hakata-2 2 at 33 h. P2 holds (~76 text posts, max 32 views ever). FB reactions on Reels: 1 each on 3 Reels; clicks 0 today.
- Follows: IG **+93** (338 → 431) on the day 3 older Reels each added 3,300–5,400 (penguin, "Don't ski?", New Chitose) and 3 new Reels passed 1,900. FB **+1** (19 → 20) with 7 new FB Reels. FB days with Reels +3, +1; without +0, +0 (n = 4 days, early signal).
- Website: **Cloudflare (last 24 h, bots excluded): 91 visits, 108 page views.** Referrers: direct 61, www.facebook.com 8, m.facebook.com 8, l.instagram.com 8, instagram.com 6. Top paths: / 12, new-chitose-airport-to-sapporo 9, hakata-to-nagasaki-relay-kamome 6, kawaguchiko-cloudy-fuji-forecast 6, tokyo-to-kyoto-osaka-shinkansen 4 → 3 of the top 4 guides = the Reels of the last 48 h (New Chitose, Cloudy Fuji, Fuji seat). Countries: Malaysia 24 (partly us), US 20, Japan 13, Singapore 8, Taiwan 5. Mobile 46 / desktop 44 (26 Nov: desktop 51 of 65 → more real phone visitors now). GA4 10 Dec (full day): **58 sessions**: Direct 28 (11 s), Organic Social 23 (**19 s avg, 74% engaged** — was 2–5 s on 6–9 Dec), AI Assistant 5, Unassigned 3, Referral 1. GA4 7-day first-user source: instagram.com/referral 33 users (+560%), facebook/social 81, chatgpt.com 35. Honest: ~25–35 real reader sessions a day, and social visitors now read (19 s) instead of bouncing.
- Verdicts: E25 → promoted (P8 below). Signal 27/28 (place-specific vs generic mistakes) → promoted (P9). v3 "Question? Do this" hooks at ≥ 24 h: penguin 6,039, lamb 2,264, Nara 1,416, Dotonbori 1,185 vs whisky "Book this first" 197 → 4 of 5 over 1,000; only the booking version failed (signal 32).

## Snapshot 10 Dec 20:30 MYT (perf/2026-12-10.json, stats webhook 12:15 UTC, ~4 min to answer; JSON transcribed in compact form)
New Reels since 9 Dec snapshot + big movers (posted MYT · age · IG reach · watch s · saves · shares · FB plays):
| Reel | type | posted | age | IG reach | watch | saves | shares | FB plays |
|---|---|---|---|---|---|---|---|---|
| New Chitose Airport: 3 things to know | ONE-PLACE LIST (Hokkaido airport) | 9 Dec 21:33 | 23 h | **8,826** | **21.6** | 384 | 338 | 144 |
| Don't ski? 3 ways to play in Sapporo's snow | LIST, "don't X?" problem opener (Hokkaido winter) | 10 Dec 07:38 | 13 h | **2,626** | 12.3 | 85 | 54 | 192 |
| Sapporo in winter: where to stay, 3 things to know | ONE-PLACE LIST (Hokkaido) | 10 Dec 01:13 | 19 h | 1,653 | 12.2 | 29 | 19 | 149 |
| Sapporo's lamb BBQ: how to skip the long queue | QUESTION/PROBLEM → HOW (v3, food) | 10 Dec 10:44 | 9.5 h | 1,458 | 10.0 | 46 | 22 | 64 (part-stuck) |
| Ueno Station: 3 things to know | STATION LIST | 10 Dec 04:27 | 16 h | 1,374 | **14.1** | 29 | 3 | 197 |
| Feeding Nara's deer? Do this so they don't mob you | QUESTION → RULE (v3) | 10 Dec 12:34 | 7.7 h | 1,128 | 12.0 | 20 | 7 | 3 (stuck) |
| Want to see the penguin walk in Hokkaido? Plan it like this | QUESTION → PLAN (v3, Hokkaido) | 10 Dec 18:10 | 2 h | 614 | 11.1 | 20 | 0 | 45 (young) |
| Going to Dotonbori? Exit 14 is the one you want | QUESTION → ANSWER (v3, station exit) | 10 Dec 16:21 | 4 h | 207 | 6.3 | 6 | 0 | 84 |
| Free whisky tasting near Otaru? Book this first | QUESTION → BOOK (v3, booking hook) | 10 Dec 14:15 | 6 h | **116** | 5.1 | 0 | 0 | 0 (stuck) |
| Shibuya Station: 3 things to know | STATION LIST | 9 Dec 23:24 | 21 h | **157** | 7.5 | 2 | 0 | 191 |
| Shinjuku Station: 3 things to know (mover) | STATION LIST | 9 Dec 16:25 | 28 h | 1,648 (+1,307) | 12.5 | 59 | 14 | – |
| Jozankei (mover) | ONE-PLACE LIST (Hokkaido) | 9 Dec 12:29 | 32 h | 2,930 (+1,160) | 14.0 | 84 | 41 | – |
| Otaru in winter (mover) | TIPS LIST | 7 Dec 23:25 | 69 h | 13,949 (+1,388) | 16.1 | 540 | 569 | – |
- Best IG (24 h): **New Chitose Airport: 3 things to know 8,826 in 23 h, 21.6 s avg watch = our longest watch ever** (old record Sapporo "wish I knew" 19.4 s), 384 saves / 338 shares → 2nd Reel over 8K, both Hokkaido winter "one place, 3 things". Runner-up "Don't ski? 3 ways to play in Sapporo's snow" 2,626 in 13 h.
- Worst IG: whisky tasting "Book this first" 116 at 6 h (5.1 s) → booking hook again (now 6 of 6 "book" hooks under 610); Shibuya Station 157 at 21 h vs Shinjuku 1,648 / Ueno 1,374 / Tokyo Station 1,526 → same frame, same week; Shibuya is the odd one (n = 1, cause unknown: cover? first shot?).
- Best FB (24 h): FB Reels are BACK (10 since 9 Dec 21:33). Ueno Station 197 plays / 7.9 s, "Don't ski?" 192, Shibuya 191, Sapporo stay 149, New Chitose 144 → the usual flat ~150–200 test, no breakout yet. Worst FB: whisky Reel 0 (14:15 MYT), Nara deer 3 (12:34 MYT) = both in the 07:00–15:00 window (P4 again: 2 stuck + 1 part-stuck of 3; all 6 posted 16:00–08:00 got 84–197).
- FB text posts (type): fb-chikaho-1 Clock Tower (place card) 0 at 7 h · fb-hakata-2 "Arriving at Hakata Station?" (practical-with-link, 5 things) 0 at 9 h · fb-chikaho-2 Sapporo Station 5 things (practical-with-link) 0 at 1 h · fb-naha-2 0 at 33 h. P2 holds (~75 text posts, max 32 views ever).
- Follows: IG **+91** (247 → 338) on the day New Chitose Airport went 0 → 8,826 and Jozankei/Shinjuku added 1,100–1,300 each. FB **+3** (16 → 19) on the first day with FB Reels again after 2 flat days without them → "FB follows come from Reels" now fits 3 of 3 days (+0, +0 without Reels; +3 with) — still an early signal (n = 3 days).
- Website: Cloudflare signed out → no visits/top pages/referrers. GA4 9 Dec full day: **55 sessions** (8 Dec 37): Organic Social 33 (avg 2 s), Direct 12 (11 s), AI Assistant 5 (1 m 03 s), Referral 3, Organic Search 2, Unassigned 2. By campaign: fb_reel 17 (avg 1 s = mostly previews/bounces), fb_post 1. 7-day first-user source: instagram.com/referral 28 users (+460% vs the week before) → the IG bio/caption link is starting to send people (E20 direction). Honest: ~20–25 real reader sessions a day.
- Verdicts: E25 (Hokkaido "<place>: 3 things/tips") now 5 of 6 hits (Otaru, Sapporo→Hakodate, Jozankei, Sapporo stay, New Chitose Airport; miss = Furano "we loved") → promote to P8 once ≥ 48 h on 3 (Jozankei and Hakodate pass 48 h tomorrow). New v3 "Question? Do this" hooks: 3 of 5 over 600 in < 10 h (lamb, Nara, penguin at 2 h), 2 misses are a booking hook and an exit-number answer.

## Snapshot 9 Dec 20:30 MYT (perf/2026-12-09.json, stats webhook 12:14 UTC, ~4 min to answer)
New Reels since 8 Dec snapshot + big movers (posted MYT · age · IG reach · watch s · saves · shares; FB plays = none, no FB cross-post since 7 Dec):
| Reel | type | posted | age | IG reach | watch | saves | shares |
|---|---|---|---|---|---|---|---|
| Sapporo to Hakodate: 3 things to know | TRANSPORT LIST (Hokkaido winter) | 9 Dec 04:23 | 16 h | **2,063** | 12.9 | 42 | 19 |
| Hot springs near Sapporo: 3 things before Jozankei | ONE-PLACE LIST (Hokkaido winter) | 9 Dec 12:29 | 8 h | **1,770** | 10.4 | 33 | 22 |
| Japan escalators: the rule changes by city | RULE / city contrast (generic) | 8 Dec 21:33 | 23 h | 1,479 | 8.1 | 11 | **28** |
| Tokyo Station: 3 mistakes to avoid | STATION MISTAKES | 8 Dec 23:23 | 21 h | 1,341 | 10.8 | 48 | 13 |
| Osaka: 3 dishes visitors never order | FOOD LIST (city) | 9 Dec 18:01 | 2 h | 627 | 8.3 | 8 | 2 |
| Japan onsen: 3 mistakes to avoid | MISTAKES (generic Japan) | 9 Dec 07:36 | 13 h | 592 | 8.6 | 4 | 0 |
| Osaka Castle: 3 things to know | ONE-PLACE LIST (famous sight) | 9 Dec 10:44 | 9 h | 386 | 10.4 | 9 | 4 |
| Shinjuku Station: 3 things to know | STATION LIST | 9 Dec 16:25 | 4 h | 341 | 10.6 | 12 | 1 |
| One stop from Osaka Station: where locals eat | FOOD / contrast, no number | 9 Dec 01:12 | 19 h | 217 | 7.0 | 6 | 0 |
| Furano this winter: 3 stops we loved | FIRST-PERSON "we loved" (Hokkaido) | 9 Dec 14:17 | 6 h | 202 | 5.8 | 2 | 1 |
| Otaru in winter: 3 tips (mover) | TIPS LIST | 7 Dec 23:25 | 45 h | **12,561 (+5,197)** | 15.9 | 488 | 513 |
| Sapporo "3 things I wish I knew" (mover) | FIRST-PERSON LIST | 8 Dec 04:26 | 40 h | 3,376 (+1,078) | **19.3** | 62 | 91 |
| Kyoto crowds: 3 smarter moves (mover) | CROWD-CONTRAST LIST (Kyoto) | 8 Dec 18:11 | 26 h | **1,343 (+1,064)** | 7.2 | 30 | 15 |
| New Chitose to Sapporo: ¥1,230 or ¥1,500? | PRICE-CHOICE | 7 Dec 16:20 | 52 h | 2,853 | 12.7 | 43 | 29 |
- Best IG (24 h): Sapporo→Hakodate 2,063 in 16 h (12.9 s) and Jozankei 1,770 in 8 h → Hokkaido winter keeps producing the top new Reel every day. Otaru is still growing (+5,197 today; 12,561 / 488 saves / 513 shares). Kyoto crowds 1,343 = FIRST Kyoto Reel over 1,000 (the crowd-contrast angle, not "Kyoto foods/exits").
- Worst IG ≥ 6 h: Furano "3 stops we loved" 202 / 5.8 s (6 h); "One stop from Osaka Station: where locals eat" 217 at 19 h; Osaka Castle 386 at 9 h.
- Best FB (24 h): nothing. No FB Reel posted since 7 Dec 10:44 MYT. Worst FB: all 3 new text posts 0–1 views (fb-naha-2 0 at 1 h, fb-hakata-1 0 at 7 h, fb-cycle-1 1 at 9 h); fb-fukuoka-2 2 at 25 h; fb-news-2026-12-08 0 at 33 h.
- FB text posts (type): fb-naha-2 (deep informative) 0 · fb-hakata-1 (practical-with-link, ¥260 / 5 min opener) 0 · fb-cycle-1 (practical-with-link, question opener) 1 · fb-fukuoka-2 (practical-with-link) 2 · fb-news-2026-12-08 (fun news) 0. P2 holds (~72 text posts, max 32 views ever).
- Follows: IG +47 (200 → 247) on a day with no single breakout but Otaru +5,197, Sapporo "wish I knew" +1,078, 2 new Hokkaido Reels at 1,770–2,063. FB +0 again (2nd day with no FB Reel) → "FB follows come only from Reels" now 2 of 2 flat days (still early: n = 2 days).
- Website: Cloudflare signed out → no visits/top pages/referrers. GA4 8 Dec (full day): 37 sessions: Direct 12 (18 s), Organic Social 11 (3 s, 2 key events), Referral 9 (0 s = previews/bots), AI Assistant 3 (15 s), Organic Search 2 (42 s), Unassigned 2. utm_campaign split not read. Honest: ~15–20 real reader sessions a day; with no FB Reels, the FB→web line is ~0.
- Verdicts: E23-style "dated peak" not posted yet. E25 (Hokkaido "<place> in winter: 3 tips") first 2 results: Jozankei 1,770 in 8 h ✔, Sapporo→Hakodate 2,063 ✔ (as "3 things to know"); Furano "3 stops we loved" 202 ✘ (different frame: "we loved" + no problem). E13/E19/E26 cannot run while the FB cross-post is off.

## Snapshot 8 Dec 20:30 MYT (perf/2026-12-08.json, stats webhook 12:14 UTC, ~4 min to answer)
New Reels since 7 Dec snapshot + big movers (posted MYT · age · IG reach · watch s · saves · shares · FB plays):
| Reel | type | posted | age | IG reach | watch | saves | shares | FB plays |
|---|---|---|---|---|---|---|---|---|
| Otaru in winter: 3 tips before you go | TIPS LIST (Hokkaido winter, one place) | 7 Dec 23:25 | 21 h | **7,364** | 14.6 | **323** | **301** | – (no FB cross-post) |
| Sapporo this winter: 3 things I wish I knew | FIRST-PERSON LIST (Hokkaido winter) | 8 Dec 04:26 | 16 h | **2,298** | **18.2** | 41 | 61 | – |
| Osaka Namba: 4 classics, bring cash | FOOD LIST + price/cash rule | 7 Dec 21:33 | 23 h | 1,410 | 10.6 | 50 | 15 | – |
| Sapporo: 3 foods locals eat every day | FOOD LIST (Hokkaido) | 8 Dec 07:33 | 13 h | 1,086 | 8.9 | 35 | 18 | – |
| Japan convenience stores: 3 mistakes | MISTAKES (generic Japan) | 8 Dec 12:25 | 8 h | 889 | 9.0 | 14 | 8 | – |
| Japan restaurants: 3 mistakes | MISTAKES (generic Japan) | 8 Dec 01:19 | 19 h | 760 | 11.3 | 4 | 1 | – |
| Kyoto crowds: 3 smarter moves | CROWD-CONTRAST LIST (Kyoto) | 8 Dec 18:11 | 2 h | 279 | 7.4 | 8 | 4 | – |
| Japan shrines: 3 mistakes | MISTAKES (generic Japan) | 7 Dec 18:02 | 26 h | 254 | 6.7 | 7 | 1 | – |
| Osaka aquarium: sea otters back after 9 years | FUN NEWS (cute, not practical) | 8 Dec 10:50 | 9 h | 151 | 8.2 | 1 | 0 | – |
| New Chitose to Sapporo: ¥1,230 or ¥1,500? (mover) | PRICE-CHOICE | 7 Dec 16:20 | 28 h | 2,687 (+1,380) | 12.6 | 41 | 27 | – |
| Japan trains: 3 rules locals notice (mover) | RULES (generic) | 7 Dec 14:19 | 30 h | 1,109 (+509) | 8.6 | 3 | 2 | – |
| Fukuoka yatai: 3 rules (mover) | RULES (food, city) | 7 Dec 10:44 | 33 h | 1,729 (+368) | 9.8 | 34 | 12 | 2 (stuck) |
| Sapporo Station: 3 winter mistakes | MISTAKES (station) | 6 Dec 10:47 | 57 h | 3,649 | 12.9 | 149 | 77 | 209 |
- Best IG (24 h): **Otaru in winter 7,364 reach / 323 saves / 301 shares in 21 h = our #1 Reel ever by 2×** (previous #1 Sapporo Station 3,649). Shares ≈ saves (301 v 323) is new: people send it to travel partners. Sapporo "3 things I wish I knew" 2,298 with **18.2 s avg watch = our longest ever** (first-person framing). Worst ≥ 9 h: Osaka aquarium sea-otter news 151; Japan shrines mistakes 254 at 26 h.
- Best FB (24 h): nothing new reached anyone. The newest FB Reel is 7 Dec 10:44 MYT (cross-post disabled, see Goals). Older Reels still the only FB reach (USJ 295 views, Tokyo Station breakfasts 290, Robin Hood 242). Worst FB: all 4 new text posts 0–2 views (fb-karasuma-1 0 at 25 h, fb-news-2026-12-08 Santa diver 0 at 9 h, fb-fukuoka-2 yatai question opener 0 at 1 h, fb-daruma-1 2 at 31 h).
- FB text posts (type from fb-queue text): fb-fukuoka-2 (practical-with-link) 0; fb-news-2026-12-08 (fun news) 0; fb-karasuma-1 (deep informative) 0; fb-daruma-1 (deep informative) 2; fb-news-2026-12-07 2; fb-ekimae-2 6; fb-gomasaba-1 7 (57 h, final-ish). P2 holds (~69 text posts, max 32 views ever).
- Follows: IG +45 (200) on the day Otaru went from 0 to 7,364 and New Chitose doubled → the follow spike tracks ONE breakout Reel. FB +0 = first day with no new FB Reel → consistent with "FB follows come only from Reels" (n = 1 day, early).
- Website: Cloudflare signed out → no visits/top pages/referrers. GA4 7 Dec full day: 44 sessions: Direct 12 (7 s, 1 key event), Referral 12 (0 s = previews/bots), AI Assistant 11 (10 s), Organic Social 8 (21 s avg — better than the ~5 s of 6 Dec), Unassigned 1. utm_campaign (fb_post / fb_reel) split not read. Honest: ~20 real reader sessions a day.
- Verdicts due: E13 (evening-only FB cross-posting) → CANNOT be judged: FB Reel cross-posting is off entirely since 7 Dec 10:52. E19 (FB-only re-posts of stuck winners) → not posted. E18 → still no result.

## Snapshot 7 Dec 20:20 MYT (perf/2026-12-07.json, stats webhook 12:15 UTC, ~4 min to answer)
New Reels since 6 Dec snapshot + big movers (posted MYT · age · IG reach · watch s · saves · shares · FB plays):
| Reel | type | posted | age | IG reach | watch | saves | shares | FB plays |
|---|---|---|---|---|---|---|---|---|
| New Chitose to Sapporo: ¥1,230 or ¥1,500? | PRICE-CHOICE transport | 7 Dec 16:20 | 4 h | **1,307** | 11.3 | 16 | 5 | (not in FB window yet) |
| Fukuoka yatai: 3 rules before you sit down | RULES (food, city) | 7 Dec 10:44 | 9.5 h | **1,361** | 9.8 | 28 | 10 | **2 (stuck, 10:44)** |
| Japan trains: 3 rules locals notice | RULES (general) | 7 Dec 14:19 | 6 h | 600 | 8.2 | 2 | 1 | – |
| Japan shrines: 3 mistakes to avoid | MISTAKES (general) | 7 Dec 18:02 | 2 h | 148 | 6.6 | 5 | 0 | – |
| Japan's "Robin Hood" supermarket | FUN NEWS (practical: cheap food) | 7 Dec 04:30 | 16 h | **1,700** | **12.7** | 20 | 4 | 215 |
| Sapporo this winter: 3 day trips worth booking | THINGS TO BOOK (activity test) | 7 Dec 07:37 | 21 h | 603 | 7.1 | 11 | 11 | 193 (1 click) |
| Tokyo this winter: 4 trips worth booking | THINGS TO BOOK | 7 Dec 09:45 | 10.5 h | 411 | 6.4 | 6 | 2 | **3 (stuck)** |
| Osaka this winter: 4 unique things to book (v2) | THINGS TO BOOK | 7 Dec 10:25 | 10 h | 172 | 5.4 | 2 | 1 | **3 (stuck)** |
| Tokyo winter: 4 unique things to book | THINGS TO BOOK | 7 Dec 01:13 | 27 h | 205 | 5.4 | 1 | 1 | **1 (stuck, night slot)** |
| Osaka winter: 4 unique things to book | THINGS TO BOOK | 6 Dec 21:31 | 31 h | 252 | 8.4 | 4 | 1 | 228 (1 click) |
| Sapporo Station: 3 winter mistakes (mover) | MISTAKES (station) | 6 Dec 10:47 | 33 h | **3,409** (+1,547) | 12.7 | **137** | **73** | 208 |
| Going to USJ? 4 things to know (mover) | LIST | 6 Dec 16:20 | 28 h | 1,647 (+1,360) | **15.3** | 31 | 30 | 276 |
| Going to Japan? skip / consider / book early (mover) | LIST (generic) | 6 Dec 18:10 | 26 h | 1,527 (+1,279) | **14.0** | 34 | 13 | 83 |
| Osaka to Kyoto: ¥410, ¥490 or ¥580? (mover) | PRICE-CHOICE | 6 Dec 12:34 | 32 h | 1,835 | 9.2 | 59 | 25 | 2 (stuck) |
| Japan streets: 3 rules tourists break (mover) | RULES (general) | 6 Dec 14:16 | 30 h | 1,470 (+541) | 8.8 | 6 | 4 | 2 (stuck) |
- Best IG (24 h): Robin Hood supermarket news 1,700 / 12.7 s watch in 16 h (2nd news hit after Doctor Yellow: "useful + surprising" news works, quirky-word news doesn't); New Chitose "¥1,230 or ¥1,500?" 1,307 in only 4 h (fastest start we have; 3rd price-choice hit of 3); Fukuoka yatai rules 1,361 / 28 saves in 9.5 h. Sapporo Station mistakes is now our #1 Reel ever (3,409 reach / 137 saves / 73 shares). Worst ≥ 10 h: the "things to book" Reels 172–252 (Osaka v2, Tokyo, Osaka) and Tokyo trips 411.
- Slow starters exist: "Going to Japan? skip/consider/book early" was 248 at 2 h → 1,527 at 26 h; USJ 287 at 4 h → 1,647. Don't judge Reels at < 24 h.
- Best FB (24 h): USJ 295 views; Tokyo Station breakfasts 290; Osaka winter "things to book" 236 views / 1 click; Robin Hood 233; Sapporo day trips 208 / 1 click. Worst FB: the 3 morning cross-posts of 7 Dec (09:45, 10:25, 10:44 MYT) at 2–4 plays and Tokyo winter (01:13 MYT) 1 play.
- FB text posts (type from fb-queue text; no type/style fields in the queue): fb-gomasaba-1 (deep informative, 33 h) 7 views; fb-ekimae-2 (deep informative, 25 h) 6; fb-otaru-1 (practical-with-link, 55 h) 6 / 1 reaction / 1 click; fb-daruma-1 (deep informative, 7 h) 2; fb-news-2026-12-06 Starbucks 2; fb-news-2026-12-07 kabuki haori 1; fb-karasuma-1 (1 h) 0. P2 holds (~65 text posts, max 32 views ever).
- FB slot running tally (P4): new since 6 Dec: 07:00–15:00 MYT 3 of 4 stuck (Sapporo 07:37 fine; Tokyo trips, Osaka v2, yatai stuck); other hours 1 of 3 (Tokyo winter 01:13). Total since 1 Dec: 22 of 30 stuck in 07–15 vs 8 of 43 elsewhere. E13 still NOT applied (3 cross-posts between 09:45 and 10:44 today).
- Follows: IG +20 (155) on a day when 4 older Reels each added 500–1,500 reach (Sapporo mistakes, USJ, Going to Japan, streets) + Robin Hood. FB +2 (16); no FB item above 300 views. No per-post follow data.
- Website: Cloudflare signed out → no visits/top pages/referrers. GA4 6–7 Dec (7 Dec partial): 81 sessions: Organic Social 28 (5 s avg), Direct 22 (37 s), Referral 18 (0 s = previews/bots), AI Assistant 10 (39 s), Unassigned 5, Organic Search 3 (1 m 31 s). utm_campaign split not read. Social still ~5 s → mostly preview/bounce; AI Assistant + Search are the engaged visitors.
- Verdicts due: E18 (first-person FB captions, due 7 Dec) → NO RESULT: no FB-only Reel with a first-person caption appeared in the API window. E19 (FB-only re-posts of stuck winners) → not posted yet.

## Snapshot 6 Dec 20:15 MYT (perf/2026-12-06.json, stats webhook 12:14 UTC, ~4 min to answer; no runs on 4–5 Dec)
New Reels since 3 Dec (posted MYT · age · IG reach · watch s · saves · shares · FB plays):
| Reel | type | posted | age | IG reach | watch | saves | shares | FB plays |
|---|---|---|---|---|---|---|---|---|
| Sapporo Station: 3 winter mistakes | MISTAKES (station) + winter | 6 Dec 10:47 | 9.5 h | **1,862** | 10.8 | 47 | **32** | 199 |
| Tokyo Station: 4 breakfasts before 8:00 | station-eats LIST | 6 Dec 07:33 | 13 h | **1,695** | 8.5 | 47 | 7 | 273 |
| Osaka to Kyoto: ¥410, ¥490 or ¥580? | PRICE-CHOICE transport | 6 Dec 12:34 | 8 h | **1,507** | 8.7 | 43 | 20 | **0 (stuck)** |
| Japan streets: 3 rules tourists break | RULES (general) | 6 Dec 14:16 | 6 h | 929 | 8.2 | 3 | 1 | **0 (stuck)** |
| Going to USJ? 4 things to know | LIST | 6 Dec 16:20 | 4 h | 287 | 10.4 | 5 | 1 | 265 |
| Going to Japan? skip / consider / book early | LIST (generic) | 6 Dec 18:10 | 2 h | 248 | 8.4 | 3 | 0 | 19 |
| Shin-Osaka is not Osaka Station | station confusion | 6 Dec 01:12 | 19 h | 1,554 | 9.2 | 13 | 14 | 187 |
| Fukuoka Hakata: 4 meals under ¥1,000 | station-eats + price | 5 Dec 23:24 | 21 h | 841 | 8.9 | 25 | 2 | 194 |
| Shin-Osaka: 4 eats before the Shinkansen | station-eats | 5 Dec 21:32 | 23 h | 1,526 | 8.8 | 36 | 11 | 195 |
| Tokyo Shibuya: 4 meals, any hour | area-eats | 5 Dec 18:03 | 26 h | 1,169 | 7.7 | 18 | 3 | 193 |
| Osaka Umeda: 4 meals under ¥1,000 | station-eats + price | 5 Dec 14:19 | 30 h | 1,520 | 9.4 | 17 | 12 | **1 (stuck)** |
| Kyoto Station: the wrong exit costs you time | station tip (Kyoto) | 5 Dec 12:29 | 32 h | 277 | 6.5 | 3 | 0 | **1 (stuck)** |
| Japan's word of 2026 = "AI took your job" | FUN NEWS | 5 Dec 10:43 | 34 h | 166 | 7.8 | 0 | 0 | 192 |
| Shinjuku: 4 meals at any hour | area-eats | 5 Dec 07:34 | 37 h | 288 | 10.9 | 7 | 0 | 200 |
| Osaka Namba: 4 stations, one name | station confusion | 5 Dec 01:21 | 43 h | 1,051 | 8.4 | 24 | 8 | 250 |
| Shin-Osaka to Kyoto: ¥580 or ¥1,450? | PRICE-CHOICE transport | 4 Dec 23:23 | 45 h | 1,690 | **14.0** | 36 | 16 | 197 |
| Sapporo: penguins, onsen or a snowy canal? | playful choice | 4 Dec 21:32 | 47 h | 319 | 7.3 | 5 | 3 | 237 |
| Tokyo trains: 3 money mistakes | MISTAKES (Tokyo) | 4 Dec 18:06 | 50 h | 191 | 5.5 | 0 | 0 | 202 |
| Kyoto Station: 4 foods before your train | station-eats (Kyoto) | 4 Dec 14:20 | 54 h | 158 | 5.8 | 0 | 0 | **0 (stuck)** |
| Hakone ropeway: 5 winter things to know | LIST + winter | 4 Dec 12:31 | 56 h | 1,310 | **17.1** | 15 | 14 | **4 (stuck)** |
| Osaka Station: 3 mistakes to avoid | MISTAKES (station) | 4 Dec 10:48 | 57 h | **1,842** | 10.0 | 51 | 17 | **2 (stuck)** |
| Sapporo: 5 foods without going outside | LIST + winter food | 4 Dec 07:34 | 61 h | 1,247 | 12.7 | 46 | 15 | **1 (stuck)** |
| Nagoya: 5 Christmas lights, 4 free | LIST + Christmas | 4 Dec 04:21 | 64 h | 183 | 6.0 | 3 | 3 | 5 (stuck) |
| Okinawa: Shuri Castle open again | news | 4 Dec 01:11 | 67 h | 141 | 3.6 | 0 | 0 | 46 |
| Japan's lucky yellow bullet train retiring | FUN NEWS | 3 Dec 23:22 | 69 h | 1,510 | 13.4 | 8 | 3 | 230 |
- Older finals: Namba 5 things 2,113 / 113 saves; Fukuoka 4 local rules 1,639 / 15.4 s; udon ice cream 691; Hokkaido lake 485; Tokyo Station food 5 things 397; Okinawa winter 383; Nagoya foods 218. Shibuya Crossing "5 views, 2 free" shows IG reach 5 (API glitch or the Reel was not distributed on IG; FB 246).
- Best IG (24 h): Sapporo Station "3 winter mistakes" 1,862 reach / 47 saves / 32 shares / 10 comments in 9.5 h; Tokyo Station breakfasts 1,695 / 47 saves; Osaka→Kyoto "¥410, ¥490 or ¥580?" 1,507 / 43 saves in 8 h. Worst ≥ 20 h: Kyoto wrong exit 277, AI word news 166 (0 saves), Shinjuku 4 meals 288.
- Best FB (24 h): Tokyo Station breakfasts 289 views; USJ 4 things 283 in 4 h; Sapporo Station mistakes 215 / 1 reaction. Worst FB: Osaka→Kyoto ¥410 0 and Japan streets 0 (both posted 12:34 / 14:16 MYT), Umeda 1, Kyoto exit 1. FB text posts 3–6 Dec (all DEEP INFORMATIVE, no link, 720–1,600 chars): fb-otaru-1 6 views / 1 reaction / 1 click (best), fb-gomasaba-1 2, fb-omiyage-2 1, fb-soupcurry-1 0, fb-kamakura-1 0, fb-ekimae-2 0 (1 h); news text posts (DisneySea capsule shop 3, Starbucks Frappuccino 1). P2 holds (~60 text posts, max 32 views ever).
- FB REEL SLOT (E13 still NOT started): since 4 Dec, FB cross-posts at 12:00–14:30 MYT stuck 6 of 6 (Kyoto foods 0, Hakone 4, Umeda 1, Kyoto exit 1, Osaka→Kyoto 0, streets 0) — including 3 of our best IG Reels (Hakone 1,310, Umeda 1,520, Osaka→Kyoto 1,507). 07:30–11:00: 2 of 6 stuck. 15:00–07:00: 2 of 15 (Nagoya lights 04:21 → 5, Shuri 01:11 → 46). Running total since 1 Dec (≥ 6 h): 19 of 26 stuck in 07–15 vs 7 of 40 elsewhere → P4 upgraded below.
- Follows: IG +90 in 3 days (~30/day; the best IG days had 3–4 Reels above 1,500 reach). FB +4 in 3 days with every unstuck Reel at ~190–290 views (none broke out). No per-post follow data on either platform.
- Website (GA4 only; Cloudflare signed out): last 7 days by session source: facebook/social 101 (= our utm links), (direct) 71, commons.wikimedia.org 67 (0 s, bots/image previews), m.facebook.com 35, facebook.com 34, google/organic 33, chatgpt.com 33, ig/social 8. Last 28 days 616 sessions: Organic Social 272 (7 s avg), Direct 129, Referral 109 (0 s), Organic Search 53 (37 s), AI Assistant 40 (33 s). Today's GA4 pages = Sapporo Station exits, Shin-Osaka vs Osaka, Tokyo Station food, Nara Station, Shin-Osaka food = the newest Reels' guides again. utm_campaign split (fb_post / fb_reel) not read this run.
- Weekly verdicts: E16 (FB-only "3 ways" Reels) — no new FB-only items found in the API window → no result. E11 (station rule) → folded into the MISTAKES series, which works on IG (Osaka 1,842, Sapporo 1,862) but NOT for Tokyo trains (191). E17 ("food: 4 local rules") → Fukuoka rules 1,639 final; no 2nd city made yet. E15 (price on screen) → "4 meals under ¥1,000": Umeda 1,520, Hakata 841 vs "4 meals any hour" Shibuya 1,169 / Shinjuku 288 → price helps a little at most (n = 2 v 2, mixed).

## Snapshot 3 Dec 20:15 MYT (perf/2026-12-03.json, stats webhook 12:15 UTC, ~4 min to answer)
New / changed since 2 Dec (age · IG reach · avg watch s · saves · shares · FB plays/views; slot = MYT):
| Reel | type | age | IG reach | watch | saves | shares | FB |
|---|---|---|---|---|---|---|---|
| Namba, Osaka: 5 things to know | LIST (area, station) | 21 h | **1,288** | **13.7** | **68** | 19 | 223 plays / 238 views (07:33) |
| Fukuoka food: 4 local rules | LIST + food "rules" | 8 h | **996** | **13.5** | 20 | 11 | **0** (stuck, 12:32) |
| Kansai Airport to Kyoto: 3 ways (re-post) | LIST "N ways" | 30 h | 492 (+96) | 7.2 | 3 | 0 | – |
| Narita to Tokyo: 3 ways (PACE B) | LIST "N ways" | 47 h | 543 (+181) | 8.2 | 15 | 5 | 212 / 234 |
| Tokyo: 3 Christmas markets that are free | LIST + Christmas | 51 h | 551 (+131) | 8.7 | 15 | 6 | 43 |
| Japan just made udon ice cream (FUN NEWS #1) | news | 4 h | 324 | 7.6 | 2 | 0 | 43 (16:22) |
| Tokyo Station food: 5 things to know (E14 #1) | station-inside LIST | 24 h | 296 | 10.1 | 3 | 0 | 190 / 197 (04:23) |
| Okinawa in winter: 5 things to know | LIST + winter | 27 h | 262 | 10.7 | 7 | 5 | 4 (stuck, 01:19) |
| Nagoya: 4 foods locals eat differently | LIST + food | 31 h | 194 | 10.0 | 2 | 3 | **412 plays / 437 views, 7 clicks** (21:39) |
| Osaka to Nara's deer: 3 ways | LIST "N ways" | 29 h | 170 | 7.5 | 4 | 3 | 128 (10:54) + duplicate 0 (13:24) |
| Hokkaido: the lake that doesn't freeze | single place + winter | 6 h | 169 | 6.2 | 0 | 2 | 1 (stuck?, 14:16) |
| Tokyo Christmas lights: you get 2 seconds (VIRAL REPOST #3, Keyakizaka) | repost | 18 h | 129 | 3.5 | 1 | 0 | 25 (FB posted 19:16, 1 h) |
| Tokyo's Shibuya Crossing: 5 views, 2 free | LIST (views) | 2 h | 0 (API lag?) | – | – | – | 44 (18:01) |
- Not yet on IG at snapshot: Doctor Yellow news Reel (expected 23:25 MYT).
- Best IG (24 h): Namba "5 things to know" 1,288 reach / 68 saves / 13.7 s in 21 h (2nd-best saves ever after Otaru 100) and Fukuoka "4 local rules" 996 / 13.5 s in only 8 h. Both are LISTs with ~13.5 s watch → the 13–15 s watch club now has 5 members (Otaru, Sapporo Dec, snow monkeys, Namba, Fukuoka rules) and it is NOT only winter: 2 of 5 are city/food. Worst ≥ 6 h: Keyakizaka repost 129 / 3.5 s; Hokkaido lake 169 / 0 saves (single place, no list); Nara deer 170.
- Best FB (24 h): Nagoya "4 foods locals eat differently" 437 views + **7 clicks** (most clicks of any FB item ever; its IG reach was only 194). Then Namba 238, Tokyo Station food 197. Worst FB: Fukuoka rules 0 (our 2nd-best IG Reel today), lake 1, Okinawa 4, Nara duplicate 0.
- ⚠ PIPELINE: 2 items went to FB TWICE on 3 Dec: "Osaka to Nara's deer: 3 ways" Reel (10:54 and 13:24 MYT; the 2nd got 0 plays) and the JR East soft-serve news text post (10:54 and 13:24 MYT, 1 view each). Ling / the poster should check the FB step of the post-now flow (read-only note; nothing changed).
- FB text/photo posts: fb-news-2026-12-02 (JR East soft serve, news, link) 1 + 1 view (duplicate); fb-news-2026-12-03 (Lawson lucky bag, news, link, 1 h) 0; fb-naha-1 3; fb-dinner-1 5; fb-sapporo-2 14 views / 2 clicks. P2 holds (~48 text posts, max 32 views).
- Website: Cloudflare signed out → no visits/top pages. GA4 Traffic acquisition 2–3 Dec: 72 sessions: Organic Social 39 (1 s avg), Referral 14 (0 s), Direct 9, AI Assistant 8 (22 s), Unassigned 3, Organic Search 2 (38 s). By session campaign: **fb_reel 18 sessions, fb_post 0** (the date filter of that view may have covered 2 Dec only; GA4 page titles in the last days = Hiroshima food, Okinawa winter, Nagoya food, Namba, Tokyo Christmas markets, Tokyo Station food = the newest Reels' guides). 4th day in a row: website visits follow REELS, not text posts. Engagement is still ~1 s for social → most "visits" are link-preview/bounce.
- Follows: IG +9 (best day) on the day Namba (+1,288) and Fukuoka rules (+996) were the fast-growing Reels → LISTs with 13+ s watch are the likely follow source (no per-post follow data). FB +1 on a day with only 1 FB item above 250 views (Nagoya 437).
- PACE TEST VERDICT (due 3 Dec): B wins 3 of 3 pairs, all ≥ 47 h: Kawaguchiko B 1,390 / 38 saves vs A 429 / 4 (3.2×); Narita B 543 / 15 vs A 209 / 2 (2.6×); KIX B 263 / 2 vs A 162 (1.6×; B re-post 492). → PATTERN P5 (below).
- VIRAL REPOSTS: 3 of 3 at 125–129 IG reach / 2.9–3.5 s watch vs same-day own LISTs 300–1,300 → stop (P6).
- FUN NEWS #1 (udon ice cream): 324 reach / 7.6 s in 4 h — mid-pack, better than reposts; judge at 48 h.
- E14 #1 (Tokyo Station food, station-inside LIST): 296 / 10.1 s / 3 saves at 24 h — below the LIST median (~800) on IG, fine on FB (197). n = 1.

## Snapshot 2 Dec 20:16 MYT (perf/2026-12-02.json, stats webhook 12:16 UTC, ~3 min to answer)
New / changed since 1 Dec (age · IG reach · avg watch s · saves · shares · FB plays/views; slot = MYT):
| Reel | type | age | IG reach | watch | saves | shares | FB |
|---|---|---|---|---|---|---|---|
| Sapporo in December: 4 things to know | LIST + winter | 34 h | **2,225** (+1,659) | **14.6** | **56** | **36** | 5 (stuck, posted 10:41) |
| Otaru, Japan: 5 things to know | LIST + winter | 40 h | **2,036** (+847) | **14.9** | **81** | 33 | 467 plays / 498 views |
| Tokyo: 3 Christmas markets that are free | LIST + Christmas | 19 h | 420 | 7.6 | 9 | 2 | 39 (stuck?, 01:12) |
| Kansai Airport to Kyoto: 3 ways (RE-POST of PACE B) | LIST "N ways" | 6 h | 396 | 6.9 | 1 | 0 | – (not cross-posted) |
| Narita to Tokyo: 3 ways (PACE B) | LIST "N ways" | 23 h | 362 | 8.2 | 10 | 1 | 206 / 228 views, 2 reactions |
| Fukuoka street-food stalls | LIST + food | 28 h | 208 | 9.8 | 5 | 2 | 127 |
| Osaka Christmas cake | LIST + Christmas | 26 h | 244 | 6.4 | 1 | 0 | 173 |
| Hiroshima: 4 foods besides okonomiyaki | LIST + food | 2 h | 132 | 5.2 | 1 | 0 | 80 (2 h) |
| 1 hour from Tokyo: sunset on Fuji's peak | single place | 13 h | 126 | 5.8 | 3 | 0 | 1 (stuck, 07:38) |
| Japan: coffee with a view of the Alps (VIRAL REPOST) | repost | 21 h | 125 | 2.8 | 1 | 2 | 3 (stuck, 23:25) |
| Japan's only log-raft river ride (VIRAL REPOST) | repost | 10 h | 124 | 3.3 | 0 | 0 | 1 (stuck, 10:44) |
| Japan's tunnel of lights: 3 ways to get there (FB only) | LIST "N ways" | 16 h | – | – | – | – | 164 / 175 views |
- Best IG (24 h): Sapporo December "4 things to know" 566 → 2,225 reach, 56 saves, 36 shares, 14 comments, 14.6 s watch = now our #1 Reel ever (Otaru #2 at 2,036 / 81 saves). Worst ≥ 10 h: the two viral reposts (125 and 124 reach, 2.8–3.3 s watch, 0–1 saves) and Fuji sunset 126.
- Best FB (24 h): Narita "3 ways" 228 views / 2 reactions; Tunnel of lights "3 ways to get there" 175; Otaru keeps growing (375 → 498). Shibuya Sky contrast flat at 2,039. Worst FB: Fuji sunset 1, log-raft repost 1, coffee repost 3, Sapporo December 5 (our best IG Reel ever!), Tokyo free markets 39.
- FB text/photo posts: fb-dinner-1 ("Staying at a Hakone ryokan with dinner?", practical-with-link, 7 h) 3 views; fb-naha-1 ("First trip to Okinawa? In Naha you don't need a car.", deep informative no link, 1 h) 0; fb-inari-1 2; fb-ropeway-2 0; fb-sapporo-2 12 views / 1 reaction / 2 clicks (still the only text post with clicks). P2 holds (now ~45 text posts).
- Website: Cloudflare dashboard was signed out → no visits/top pages/referrers this run (Ling: please sign in to Cloudflare once in the built-in browser). GA4 Traffic acquisition 1–2 Dec: 48 sessions; Referral 14 (0 s engagement → likely previews/bots), Organic Social 13 (5 s avg), AI Assistant 8 (1 m 11 s avg — first real AI-assistant referrals, best engagement of any channel), Unassigned 7, Direct 6, Organic Search 3 (43 s). utm_campaign split not read this run.
- Follows: IG +7 (best day) while Sapporo December (+1,659 reach) and Otaru (+847) were the only Reels growing fast → winter LIST Reels are the likely follow source (not proven, no per-post follow data). FB +3 with no FB item above 500 views today: the FB growth is spread across the ~200-view LIST Reels (Narita 3 ways, Tunnel 3 ways, Otaru).
- PACE TEST: Narita B 362 / 10 saves at 23 h vs A 206 / 2 saves final → B 1.8× reach, 5× saves. 3 of 3 pairs now favour B (Kawaguchiko 3.3×, Narita 1.8×, KIX 1.6×). The KIX B re-post got 396 reach in 6 h vs 260 for the first B post. Formal verdict 3 Dec.
- VIRAL REPOSTS (first 2): 125 and 124 reach vs same-day own LIST Reels 360–420 → below our own work on IG (n = 2, early) and both stuck on FB (3 and 1 plays).

## Snapshot 1 Dec 20:20 MYT (perf/2026-12-01.json, stats webhook 12:20 UTC — the webhook took ~2 min to answer today)
New / changed since 30 Nov (age · IG reach · avg watch s · saves · shares · FB plays/views):
| Reel | type | age | IG reach | watch | saves | shares | FB |
|---|---|---|---|---|---|---|---|
| Otaru, Japan: 5 things to know | LIST + winter | 16 h | **1,189** | **14.1** | **39** | 14 | 358 plays / 375 views, 2 reactions |
| Everyone goes to Kuromon. Go here instead (SPLIT) | CONTRAST pairs | 30 h | **1,440** (+833) | 5.9 | **39** | 14 | 3 (stuck) |
| Japan's Christmas chicken: 4 local picks | LIST + Christmas | 34 h | 1,273 | 8.0 | 12 | 10 | 21 (stuck) |
| Tokyo Christmas cake: 5 things to know | LIST + Christmas | 40 h | 1,505 | 8.8 | 13 | 13 | 192 |
| Sapporo in December: 4 things to know | LIST + winter | 10 h | 566 | **13.7** | 10 | 4 | 3 (stuck?) |
| Kyoto in December: 4 dates to plan around | LIST + season | 28 h | 310 | 9.3 | 5 | 1 | 173 |
| Japan's snow monkeys: 5 things to know | LIST + winter | 23 h | 264 | 13.9 | 4 | 1 | 261 |
| Everyone goes to Kiyomizu-dera. Go here instead (SPLIT) | CONTRAST pairs | 13 h | 255 | 5.8 | 7 | 0 | 1 (stuck) |
| Kyoto: 3 easy walks (ROUTE REEL) | route 9:16 | 19 h | 161 | 3.5 | 3 | 2 | 184 |
| Christmas Eve in Osaka: no booking needed | single answer + Christmas | 21 h | 152 | 5.9 | 1 | 0 | 43 |
| Japan's tunnel of lights: 5 things to know | LIST + season | 26 h | 131 | 4.0 | 4 | 0 | **360 / 388 views** |
| Fukuoka street-food stalls: 5 things to know | LIST + food | 4 h | 140 | 6.7 | 2 | 0 | 77 |
| Osaka Christmas cake: 5 things to know | LIST + Christmas | 2 h | 142 | 6.5 | 0 | 0 | 11 |
| Near Tokyo: the biggest Christmas market | single place + Christmas | 6 h | 122 | 3.7 | 0 | 0 | 1 (stuck?) |
- Best IG (24 h): Otaru "5 things to know" 1,189 reach / 39 saves / 14.1 s watch in 16 h = best watch time and best saves-per-hour we have had. Kuromon split grew to 1,440 / 39 saves. Worst ≥ 20 h: Tunnel of lights 131 (but 388 on FB), Christmas Eve Osaka 152, Kyoto walks 161.
- Best FB: "Everyone goes to Shibuya Sky" keeps growing: 1,075 → 2,025 views (1,811 plays) in 43 h, 8 reactions, 1 share. Then Tunnel of lights 388 and Otaru 375 (both ~2× the usual ~200 test). Worst FB: Kiyomizu split 1, Kuromon split 3, Near-Tokyo market 1, Sapporo December 3.
- FB text/photo posts: fb-excursion-2 (no link, "Going from Tokyo to Lake Kawaguchi?") 32 views (still our best text post); fb-sapporo-2 ("Sapporo in winter is magical… 4-step checklist", deep informative, no link) 10 views, 1 reaction, **2 clicks** (first clicks on a text post); fb-ropeway-2 ("The classic Hakone mistake?", mistake/fix, 7 h) 0; fb-inari-1 (Fushimi Inari dawn, 1 h) 0. fb-queue items still carry no "type"/"style" fields → tagged by hand (sapporo-2 / excursion-2 / ropeway-2 / inari-1 = deep informative, no link).
- Website (Cloudflare, 24 h, bots excluded): 94 visits / 98 page views. Referrers: direct 44, m.facebook.com 26, www.facebook.com 18, l.facebook.com 1, google 3. Countries: US 34, Malaysia 27, Ireland 8, Sweden 8, Canada 7, Japan 5. Devices: desktop 50, mobile 40, tablet 4. Top paths: minoh-falls-to-katsuoji-walk-or-bus 11 (Kiyomizu→Katsuo-ji split Reel, "Comment DARUMA"), fushimi-inari-dawn-day-or-after-dark 10, osaka-christmas-food-2026 9 (chicken / Christmas Eve / cake Reels), sapporo-in-december-2026 8 (Sapporo December Reel), fukuoka-yatai-how-they-work 7 (Fukuoka Reel, 4 h old). 3rd day in a row the top pages = the newest Reels' topics, while FB post_clicks stay 0–2 → website visits come from Reels (likely IG comment-keyword DMs / bio + FB in-app), not from text posts. GA4 not checked this run.
- Follows by post type (no per-post follow data): FB +3 on the day Shibuya Sky contrast went 1,075 → 2,025 and Otaru / Tunnel of lights reached ~380 each — the 3 biggest FB items. IG +4 while Otaru, Kuromon split and the Christmas LIST Reels each passed 1,000 reach. Likely, not proven.
- FB "stuck" Reels: now 8 of 27 Reels ≥ 8 h old under 50 plays. NEW early signal 9 (below): 6 of 10 FB Reels posted 07:00–15:00 MYT got stuck vs 2 of 17 posted at other times. Music is NOT the common factor (stuck and unstuck Reels share the same tracks, e.g. m_tokyostroll on both Shibuya split 1,811 and Kiyomizu split 1) → E12 answered for music.
- PACE TEST: KIX B 259 / 2 saves at 54 h vs A 162 final → B 1.6×. Kawaguchiko A 425 / 4 saves at 50 h vs B 1,394 / 38 → B 3.3×. 2 of 2 pairs favour B; Narita B not posted yet at snapshot (expected 21:35 MYT). Verdict 3 Dec.
- SPLIT TEST (3 pairs now): Tokyo/Shibuya Sky IG 203 / 5 saves but FB 2,025; Osaka/Kuromon IG 1,440 / 39 saves / 14 shares but FB 3; Kansai/Kiyomizu IG 255 / 7 saves at 13 h, FB 1. On IG 2 of 3 are above our usual; on FB 1 of 3 is our best item ever and 2 of 3 are stuck (both posted 07:30–14:30 MYT, see signal 9).

## Snapshot 30 Nov 20:17 MYT (perf/2026-11-30.json, stats webhook 12:17 UTC)
New / changed since 29 Nov (age at snapshot · IG reach · avg watch s · saves · shares · FB plays):
| Reel | type | age | IG reach | watch | saves | shares | FB plays |
|---|---|---|---|---|---|---|---|
| Osaka's 4 km street of Christmas lights is FREE (Ling's clip) | SEASON + free, real clip | 45 h | 1,826 (+908) | 5.5 | 33 | 29 | 16 (stuck) |
| Tokyo Christmas cake: 5 things to know | LIST + Christmas | 16 h | 1,345 | 8.8 | 13 | 11 | 189 |
| Japan's Christmas chicken: 4 local picks | LIST + Christmas | 9.5 h | 950 | 7.9 | 9 | 9 | 1 (stuck?) |
| Everyone goes to Kuromon. Go here instead (SPLIT) | CONTRAST pairs | 6 h | 607 | 4.6 | 15 | 8 | 0 (stuck?) |
| Tokyo to Kawaguchiko: bus less than half (PACE A) | single answer | 26 h | 417 | 6.3 | 4 | 1 | 184 |
| Kansai Airport to Kyoto: 3 ways (PACE B) | LIST "N ways" | 30 h | 249 | 5.5 | 2 | 0 | 183 |
| Osaka: 3 food walks (ROUTE REEL) | route 9:16 | 13 h | 202 | 4.0 | 7 | 0 | 219 |
| Narita to Tokyo: pick by hotel (PACE A) | single answer | 23 h | 201 | 6.8 | 2 | 0 | 245 |
| Everyone goes to Shibuya Sky. Go here instead (SPLIT) | CONTRAST pairs | 19 h | 196 | 4.1 | 6 | 1 | **961 plays / 1,075 views, 8 reactions, 1 share** |
| Kyoto in December: 4 dates to plan around | LIST + season | 4 h | 182 | 7.5 | 3 | 1 | 80 |
| Japan's tunnel of lights: 5 things to know | LIST + season | 2 h | 114 | 3.8 | 3 | 0 | 28 |
| Tokyo: 2 markets + lights in one evening (ROUTE) | route | 28 h | 123 | 2.8 | 0 | 0 | 59 |
- Best IG (24 h): Midosuji free lights 1,826 reach / 33 saves / 29 shares — now our #1 Reel ever. Best young: Christmas cake LIST 1,345 in 16 h. Worst ≥ 24 h: Tokyo route Reel 123 / 0 saves; Shinjuku tree 149.
- Best FB ever: "Everyone goes to Shibuya Sky. Go here instead" Reel 1,075 views, 8 reactions, 1 share (5× our usual ~200) while the same Reel got only 196 reach on IG. Worst FB: Christmas chicken Reel 1 play and Kuromon split 0 plays (both < 10 h; watch tomorrow — if still ~0 they join the stuck list → 9 of 34).
- FB text/photo posts 29–30 Nov: fb-excursion-2 (style B, no link, "Going from Tokyo to Lake Kawaguchi?") 25 views = our best text post since 24 Nov (n = 1); fb-excursion-1 (B, link) 2; fb-nabana-2 1; fb-sapporo-2 (B, no link) 1; fb-xmasosaka-1 1; fb-jidori-1 1. 0 reactions, 0 clicks on all. The "Me" post (27 Nov) is still on the Page.
- Website (Cloudflare, 24 h, bots excluded): 104 visits / 109 page views. Referrers: direct 39, m.facebook.com 30, www.facebook.com 26, google 5, instagram.com 3 (first IG referrals logged). Countries: US 54, Malaysia 29, Singapore 6, Japan 4, Sweden 4. Devices: desktop 60, MOBILE 44 (Android Chrome Mobile 35 — was ~0 before). Top paths: osaka-local-markets 14, / 13, tokyo-airport-which-train 12, food-near-namba-station 10, /hungry 9 = topics of the newest Reels (Kuromon split, Narita, Osaka food walks). FB API still shows 0–1 post_clicks per item, so the source can't be tied to a post; but 30 mobile facebook visits now look like real people in the FB in-app browser (previously mostly desktop). GA4 not checked this run.
- Follows by post type (no per-post follow data): FB +1 on the day the Shibuya Sky contrast Reel reached 1,075 (only FB item > 600 views) → likely, not proven. IG +4 on the day of the Midosuji + cake + chicken LIST/season Reels (950–1,826 reach). Website visits track the Reel topics (Kuromon/Osaka markets, Narita), not the text posts.
- PACE TEST update: Kawaguchiko B 1,392 / 38 saves (final) vs A 417 / 4 saves at 26 h → B ≈ 3× reach, 10× saves. KIX B 249 / 2 saves at 30 h vs A 161 / 1 final → B ahead, small gap. 2 of 2 pairs favour B; Narita B posts 1 Dec. Verdict 3 Dec.
- SPLIT TEST ("Everyone goes to X. Go here instead"): Tokyo/Shibuya Sky IG 196 / 6 saves (weak on IG) but FB 1,075 (best FB ever); Osaka/Kuromon IG 607 / 15 saves / 8 shares in 6 h (strong) but FB 0. Platform result flips per pair → n = 2, judge with the Kansai pair (≈ 1 Dec).

## WEEKLY REVIEW (Sun 29 Nov, vs STRATEGY 7b checkpoints)
- Off track on both: FB 2 followers (31 Dec needs 500), web ~36 visits/day incl. ~19 own (needs 300). IG is the only channel growing (11 → 21 in 5 days).
- What worked this week: LIST Reels (5 things / N ways) and Christmas topics on IG (800–1,400 reach, 8–38 saves); Ling's own Midosuji clip (918 reach, 12 shares). What didn't: every FB text/photo post (≈ 0 views all week, all 3 styles), single-place scenic Reels (~100–150), the route carousel (4).
- Lever 1 next week: FB REELS are the only thing that reaches people on FB (≈ 100–600 plays) — but 7 of 30 got stuck near 0, including both of Ling's real street clips this week (Osaka lights 4 plays vs 918 IG reach; Shinjuku tree 2). Hypothesis: background Christmas music in the street audio triggers FB's rights matching. Test: post Ling's clips to FB with original audio muted (voice/licensed music only) and check Meta Business Suite for a notice on the stuck Reels.
- Lever 2 next week: turn IG/FB Reel viewers into Page followers: every Reel ends with "follow the Page for one Japan tip a day"; LIST + crowd-contrast hooks (strongest pattern on 4 competitor accounts). Honest note for Ling: organic FB growth from 2 followers is very slow; a small paid boost of our best Reel is the only fast lever we haven't tried (his money, his call — not part of the plan unless he says so).

## Snapshot 29 Nov 20:15 MYT (perf/2026-11-29.json, stats webhook 12:15 UTC)
New since the 15:00 review (age at snapshot):
| Reel | type | IG reach | watch s | saves | shares | FB plays |
|---|---|---|---|---|---|---|
| Osaka's 4 km street of Christmas lights is FREE (Ling's Midosuji clip, 23 h) | SEASON + free, real clip | 918 | 5.3 | 11 | 12 | 4 (stuck) |
| A giant flower Christmas tree in Shinjuku (Ling's clip, 32 h) | SEASON single place, real clip | 147 | 5.5 | 1 | 0 | 2 (stuck) |
| Kansai Airport to Kyoto: 3 ways (PACE B, 6 h) | LIST "N ways" | 168 | 4.9 | 0 | 0 | 116 |
| Tokyo: 2 Christmas markets + a street of lights in one evening (ROUTE, 4 h) | route/itinerary | 121 | 2.8 | 0 | 0 | 43 |
| Tokyo to Kawaguchiko: bus costs less than half (PACE A, 2 h) | single answer | 176 | 4.9 | 2 | 0 | 37 |
- PACE TEST so far: Kawaguchiko B 1,390 (48 h+) vs A 176 (2 h, too young). KIX B 168 at 6 h vs A 161 final → B not clearly ahead yet; judge at 48 h (1 Dec) and final 3 Dec.
- FB text posts 27–29 Nov (9 incl. style-tagged fb-excursion-1 B link, fb-excursion-2 B no-link, fb-nabana-2): ALL 0–1 views, 0 reactions, 0 clicks. Style test on text posts gives no signal (P2 holds, now n = 31 text posts).
- ⚠ A post with the text "Me" went out on the Page on 27 Nov 06:27 UTC (0 views). Not in fb-queue; looks accidental — Ling should check and delete it if so.
- FB Reels stuck near 0 now 7 of 30 (Tokyo markets free/paid 15, Senso-ji v1 1, Sapporo suitcase 25, Tenma 6, Kyoto bell 45, Osaka lights 4, Shinjuku tree 2).
- Website (Cloudflare, 24 h, bots excluded): 36 visits / 37 page views. Malaysia 19, US 5. Referrers: direct 23, facebook 8 (www 4 + m 4), google 3, wikimedia 1. Top paths: /hungry 6, / 5, tokyo-christmas-markets-2026 4, nabana-no-sato-illumination-2026 4, tokyo-night-walks 2 (again = guides our newest posts link to, while the FB API shows 0 link clicks → FB→web still unverified). GA4 not checked this run.
- Follows by post type: no per-post follow data. IG +6 in 3 days while the LIST Christmas Reels and the Midosuji clip ran (the only Reels > 700 reach); FB +0. Website visits: tracked guide pages match the topics of the newest Reels/posts, but no click is attributable.

## 48 h REVIEW · HOOK GATE + PACE TEST (29 Nov 15:00 MYT; stats webhook snapshot 29 Nov 07:02 UTC; IG 20 followers, FB Page 2)
Post-HOOK-GATE Reels ≥24 h old (reach · avg watch s · saves · shares):
| Reel | format | reach | watch | saves | shares |
|---|---|---|---|---|---|
| Tokyo to Kawaguchiko: 2 ways (PACE B) | N ways, stack + pauses | 1,390 | 9.4 | 38 | 11 |
| Tokyo Christmas Market: 5 things to know | KNOW BEFORE YOU GO, stack | 800 | 9.0 | 14 | 10 |
| Osaka Christmas market: 5 things to know | KNOW BEFORE YOU GO, stack | 754 | 7.3 | 8 | 9 |
| Kansai Airport to Kyoto: visitors pay less (PACE A) | single answer | 160 | 4.7 | 1 | 0 |
| Skip midday at Tokyo's Senso-ji (v2) | "skip X" | 142 | 5.3 | 0 | 0 |
| Quiet mornings in Tokyo, still in Shibuya | stay-area | 138 | 6.5 | 3 | 0 |
| Ring a temple bell yourself in Kyoto | SCENIC single place | 128 | 4.3 | 0 | 2 |
| Sapporo has Japan's first winter light show | SCENIC/season single fact | 122 | 3.7 | 0 | 0 |
| Tokyo has a free city view, 202 m up | SCENIC single place | 100 | 3.9 | 0 | 0 |
| Tokyo after dark: 4 night walks (ROUTE carousel) | carousel | 3 | – | 1 | 0 |
Baseline 24–25 Nov (13 Reels): median reach ~170, median saves 1; two outliers (Christmas markets free or paid 1,043 / 18 saves; Sapporo airport queue 834 / 13).
Too young (<24 h): Midosuji lights (Ling's own clip) 473 / 7 saves in 7.5 h; Shinjuku tree (Ling's clip) 147; KIX→Kyoto 3 ways (PACE B) 87 in 0.7 h.
FB Reels: Kawaguchiko 548 views, Tokyo market 251, Osaka market 180; text posts still ~0.
READING (n small, but the gap is large and consistent): every LIST Reel ("N things to know", "N ways", stacked pills + pauses) beat every single-answer / single-place Reel by 5–10× on reach and 8–38× on saves, and they are the only ones people share. Single-place SCENIC and "skip X" hooks stayed at 100–160 reach, ~0 saves. The route CAROUSEL got 3 reach: carousels are shown to followers, and we have 20.
PACE TEST: Kawaguchiko B (1,390) vs KIX A (160) is the strongest single signal, but different topics. Same-topic pairs: KIX A 160 vs B posted today; Kawaguchiko A posts today 18:05; Narita A tonight, B 1 Dec. Final verdict 3 Dec.
DECISIONS (29 Nov, project lead):
1. LIST FIRST: about 5 of every 9 Reels use the list format (stack + pauses): "<Place>: N things to know before you go", "<A> to <B>: N ways", "N mistakes at <station>". Christmas topics first until 25 Dec.
2. SCENIC single-place Reels: down to max 1 a day, and only with a list angle ("3 things to do at…", "2 ways to see…").
3. ROUTE cards: stop posting them as carousels until IG has 1,000+ followers; post the 9:16 Reel version (routecard.py already renders it) instead.
4. Ling's own real clips (Midosuji, Shinjuku tree): early numbers good (Midosuji 473 in 7.5 h); keep posting any clip he sends, with the hook text in the middle.
5. Keep: HOOK GATE, Christmas focus, viral reposts (from 29 Nov, untested yet).

## IG Reels (26 Nov snapshot; reach · avg watch s · saves · shares · posted MYT · hook; v4 = FAST format from 25 Nov)
| Reel (spec) | age | reach | watch | saves | shares | posted | hook |
|---|---|---|---|---|---|---|---|
| Not sleeping early in Osaka? (osaka-night-owls) | 81 h | 1,286 | 9.5 | 16 | 9 | 23 Nov 11:01 | problem + "before you book" |
| Christmas markets in Tokyo: free or paid? (tokyo-christmas-markets-2026, v4) | 16 h | 817 | 6.4 | 13 | 9 | 26 Nov 04:25 | TIMELY seasonal + A-or-B with the answer |
| At Sapporo's airport, skip the ticket queue (new-chitose-airport-to-sapporo-v2, v4) | 13 h | 530 | 7.4 | 7 | 5 | 26 Nov 07:31 | "skip X" smart-travel, winter city |
| Staying in Namba? (namba) | 85 h | 406 | 11.7 | 14 | 3 | 23 Nov 07:00 | situation |
| First trip to Sapporo? Sleep in Odori (sapporo-where-to-stay-first-trip) | 43 h | 379 | 10.6 | 8 | 2 | 25 Nov 01:10 | first-timer + answer, winter city |
| Kuromon too crowded? (osaka-local-markets) | 73 h | 326 | 9.8 | 12 | 2 | 23 Nov 19:32 | problem + local alternative |
| Big suitcase into Sapporo? (new-chitose-airport-to-sapporo, v4) | 30 h | 312 | 9.1 | 4 | 1 | 25 Nov 14:19 | problem + answer, winter city |
| First time in Osaka? (osaka-where-to-stay) | 87 h | 260 | 6.1 | 2 | 1 | 23 Nov 05:01 | generic first-timer |
| Want local Osaka, not the neon? (osaka-live-like-a-local) | 60 h | 253 | 10.5 | 7 | 2 | 24 Nov 08:01 | contrast |
| Going to Sapporo before Christmas? (sapporo-in-december-2026, v4) | 23 h | 250 | 9.5 | 1 | 3 | 25 Nov 21:30 | timely seasonal question |
| Two of you, one afternoon: Minoh (minoh-falls-autumn-afternoon) | 47 h | 216 | 7.9 | 6 | 0 | 24 Nov 21:40 | situation + scenic place |
| Just landed at KIX? (kansai-airport-which-train) | 91 h | 188 | 7.5 | 4 | 0 | 23 Nov 01:10 | arrival situation |
| Solo on ¥5,000? (namba-5000-yen-private-room) | 54 h | 165 | 5.5 | 0 | 0 | 24 Nov 14:14 | budget number |
| Four friends: apartment or 2 rooms? (osaka-four-friends) | 83 h | 159 | 6.0 | 0 | 0 | 23 Nov 08:59 | A-or-B |
| Skip Shibuya Sky (shibuya-crossing-view) | 50 h | 158 | 7.5 | 1 | 0 | 24 Nov 18:08 | contrarian "skip X" |
| Skip midday at Senso-ji (sensoji-morning-or-evening, v4) | 26 h | 144 | 4.7 | 0 | 0 | 25 Nov 18:04 | "skip X" |
| Cup Noodles ¥500 (cup-noodles-museum-ikeda) | 57 h | 142 | 8.1 | 1 | 1 | 24 Nov 10:48 | attraction + price |
| Skip midday at Senso-ji, 2nd cut (sensoji-morning-or-evening-v2, v4) | 9 h | 138 | 5.1 | 0 | 0 | 26 Nov 10:48 | "skip X" |
| Quiet mornings near Shibuya (shibuya-quiet-base-yoyogi) | 37 h | 129 | 6.0 | 1 | 0 | 25 Nov 07:38 | stay-area |
| A few days in Kyoto? (kyoto-where-to-stay-first-trip) | 40 h | 124 | 4.7 | 1 | 0 | 25 Nov 04:22 | stay-area |
| Ring a temple bell in Kyoto (kyoto-in-december-2026, v4) | 6 h | 124 | 4.1 | 0 | 2 | 26 Nov 14:15 | timely seasonal, too young |
| Tokyo free city view 202 m (shinjuku-two-hours-before-dinner, v4) | 2 h | 83 | 3.9 | 0 | 0 | 26 Nov 18:06 | free + number, too young |

## FB (26 Nov snapshot; views = post_media_view)
- FB Reels ≥ 12 h old: most still get the ~190–235-view test (Kuromon 234, Kyoto 229, Sapporo Odori 222, Solo 213, Shinjuku 212, Shibuya Sky 209, Cup Noodles 209, Shibuya park 208, Sapporo airport v2 190, Sapporo Christmas 162). Avg watch 3–6 s. Reactions 0–2 (Kyoto 2).
- ⚠ 4 of 19 FB Reels got stuck near zero: Christmas markets 9 (while it is our #2 Reel on IG), Sapporo airport v1 22, Tenma 8, Senso-ji v1 0. No common cause visible in the data (slot, topic and length differ). Possible: FB processing/music/duplicate-content flag. Check in Meta Business Suite whether those Reels show a restriction notice.
- FB text/photo posts (22): 0–18 views, 0 reactions, 0 clicks, link or no link. New no-link PLACE CARDS (E5) got 0–3 views (odori-1 1, joya-1 2, nabana-1 1, tenshiba-1 3, gluhwein-1 0 at 1 h); same-day LINK posts got 0–2 (gluhwein-2 2, tenshiba-2 0, odori-2 2, joya-2 1). → With 2 followers, Facebook shows text/photo posts to almost nobody, whatever the style. The format test can't work until the Page has an audience (see Next experiments E7).
- New FB followers: +1 (2 total). Can't attribute it to a post (no per-post follow data); Reels are the only items that reached non-followers.

## Patterns (≥ 3 comparable posts per side, ≥ 48 h old)
P1 (25 Nov, IG Reels, old 33–40 s format, n = 3 v 3, weakest possible pattern): Reels whose hook names a SPECIFIC traveller problem/situation (night owls, staying in Namba, Kuromon too crowded) got 323–1,286 reach, 9.5–11.6 s watch, 11–16 saves. The generic first-timer, the A-or-B and the arrival-train Reels got 159–260 reach, 6.0–7.5 s, 0–4 saves. Confounds: all 6 are Osaka and posted 22–23 Nov; the night-owls outlier inflates reach. Saves track watch time on all 22 Reels. (26 Nov: numbers final, unchanged.)
P2 (26 Nov, FB, n = 22 text/photo posts v 15 unstuck Reels on the same Page, 23–26 Nov): on our Page, text/photo posts reach almost nobody (0–18 views; 9 new ones 0–3) while Reels get a ~200-view test. Holds for link AND no-link posts. This is a reach problem (2 followers), not a writing problem.

P3 (29 Nov, IG Reels, v4 format, posted 26–27 Nov, n = 3 LIST v 6 single-answer/single-place, all 47–70 h old; Tokyo market is 47 h, just under the 48 h bar): LIST Reels (Kawaguchiko "2 ways" 1,390 · Tokyo market "5 things" 803 · Osaka market "5 things" 762) vs single-answer/place Reels of the same days (KIX "visitors pay less" 161 · Shibuya quiet 138 · Kyoto bell 128 · Sapporo light show 123 · Senso-ji 143 · Tokyo free view 100). Reach 5–10× higher, saves 8–38 vs 0–3, shares 9–11 vs 0–2. Confound: 2 of 3 LIST Reels are Christmas topics (but so is the Sapporo light show, 123). FB plays agree (548/253/180 vs 45–214).

P4 (2 Dec, FB Reels, weakest possible pattern, n = 5 v 9 Reels ≥ 48 h old in the API window): FB Reels cross-posted 07:00–15:00 MYT got stuck under 50 plays 3 of 5 times (Kuromon split 3, Christmas chicken 22, Osaka lights 31; KIX 186 and Osaka food walks 226 were fine) vs 1 of 9 posted 15:00–07:00 MYT (Shinjuku tree 6). Including younger Reels (≥ 8 h): 8 of 10 vs 4 of 19. Confounds: 2 of the stuck are Ling's street clips; 2 of the 4 "other-slot" stuck are reposts/young. E13 (evening-only FB posting) is the real test — it has NOT started yet: Fuji 07:38 and log-raft 10:44 MYT were posted in the bad slot on 2 Dec and both got 1 play.

P5 (3 Dec, IG Reels, PACE TEST, n = 3 pairs, all ≥ 47 h): the B version (pauses + stacked list + "N ways" cover, 56–60 words) beat the A version (single answer, 68–78 words) 3 of 3 times: reach 1.6–3.2×, saves 2–10×. Same topic, so topic is controlled; posting slot and order differ (confound). → Transport/how-to Reels use the B format by default.
P4 UPDATE (6 Dec, now a real pattern, n = 26 v 40 FB Reels ≥ 6 h old, many ≥ 48 h): FB cross-posts 07:00–15:00 MYT got stuck under 50 plays 19 of 26 times vs 7 of 40 at 15:00–07:00 MYT; the 12:00–14:30 window was 6 of 6 stuck on 4–6 Dec. Same Reels do fine on IG (Hakone 1,310, Umeda 1,520), so it is not the content. → Cross-post Reels to FB ONLY 15:00–07:00 MYT (best 18:00–01:30).
P7 (9 Dec, IG Reels, n = 3 v 5, all ≥ 48 h): PRICE-CHOICE transport hook "<A> to <B>: ¥X or ¥Y?" (Shin-Osaka→Kyoto 1,690 · Osaka→Kyoto 1,877 / 60 saves · New Chitose→Sapporo 2,853 / 43 saves) vs other transport/station Reels of 4–7 Dec without a price in the hook (Tokyo trains money mistakes ~190 · Kyoto wrong exit 288 · Namba 4 stations 1,051 · Japan trains 3 rules 1,138 · Shin-Osaka is not Osaka 1,641): median 1,877 v 1,051 reach, saves 43–60 v 3–14, watch 9.2–14.0 s v 6.9–9.3 s (overlap). Confounds: 1 of 3 is Hokkaido winter; slots differ. → Every A-to-B transport Reel leads with the 2–3 prices.
P6 (3 Dec, IG + FB Reels, n = 3 reposts v ≥ 3 same-day own LIST Reels): viral reposts of other creators' clips got 125 / 126 / 129 IG reach and 2.9–3.5 s watch vs 300–1,300 for our own LISTs the same days; on FB 3–5 plays (stuck) for the first 2. → Stop reposts.
P8 (11 Dec, IG Reels, n = 6 v 5, all ≥ 48 h): HOKKAIDO WINTER one-place "<place>: 3 things / tips" (Otaru 14,689 · Sapporo "wish I knew" 3,712 · Jozankei 3,079 · Sapporo→Hakodate 2,501 · Sapporo 3 foods 1,428 · Furano "stops we loved" 501) vs non-Hokkaido one-place lists of the same days (Shinjuku Station 1,705 · Tokyo Station mistakes 1,541 · Osaka 3 dishes 1,223 · Osaka Castle 1,169 · Japan onsen 731): median ~2,800 v ~1,220 reach, saves 47–568 v 5–62, shares 24–584 v 3–20. Confounds: slot and day differ; Furano (diary frame) is the miss inside Hokkaido. New Chitose Airport (12,250 at 47 h) would join tomorrow. → Keep 1–2 Hokkaido one-place "3 things" Reels a day while winter lasts; the frame must be "things to know/tips", not "stops we loved".
P9 (11 Dec, IG Reels, n = 4 v 5, all ≥ 48 h): PLACE-SPECIFIC mistakes/rules (Sapporo Station 3,7xx · Osaka Station ~1,850 · Fukuoka yatai 1,791 / 35 saves · Tokyo Station 1,541 / 56 saves) beat GENERIC "Japan <thing>: 3 mistakes/rules" (convenience stores 1,434 / 21 · trains 1,154 / 5 · restaurants 887 / 7 · onsen 731 / 5 · shrines 276 / 7): median ~1,820 v 887 reach and saves 35–152 v 5–21. → Always name a station/city in a mistakes/rules hook.

P10 (15 Dec, IG Reels, n = 5 v 12, all ≥ 48 h, posted 12–13 Dec): PLANNER SCREEN RECORDINGS (165 · 166 · 176 · 180 · 190 reach; 1.9–3.0 s watch; 0–3 saves) vs the v3 Reels of the same two days (177–5,487, median ~1,590; 5.8–16.4 s watch). → No screen-recording Reels; the planner lives in the CTA of a normal tip Reel.
P11 (15 Dec, IG Reels, n = 4 v 3, all ≥ 48 h): TOKYO with a money/time answer (Tsukiji right day and hour 3,764 / 116 saves · Suica or ¥2,000 pass 2,147 / 73 · hotel area 1,497 / 41 · last train 1,223 / 8) vs Tokyo without a specific job (Shibuya Station 196 · Tokyo trains mistakes 191 · Senso-ji crowds 177). Confound: two of the three weak ones are older (early Dec). → For Tokyo, the hook gives the day, hour or price that saves a wasted trip.
P12 (16 Dec, IG Reels, n = 4 v 6, all posted 4–6 Dec, all ≥ 48 h; last logged reach): KYOTO practical topics (Station foods 160 · 4 meals ~154 · mistakes ~266 · wrong exit 288) vs OSAKA station/transport topics (Osaka Station mistakes 1,847 · Shin-Osaka→Kyoto price 1,714 · Shin-Osaka is not Osaka 1,641 · Shin-Osaka eats 1,571 · Umeda meals 1,550 · Namba 4 stations 1,056): every Osaka Reel beat every Kyoto one, ~4× or more. Kiyomizu "3 ways" (217 at 23 h) fits. What DID work with Kyoto in it: crowd contrast (1,426) and getting there from Osaka by price (1,877). → Kyoto only as crowd contrast or as a price choice from Osaka; no Kyoto Station/bus how-tos as Reels.

P13 (17 Dec, IG Reels, n = 7 v 21, all ≥ 48 h; FIRST pattern on FOLLOWS, from the dashboard): BIG STATION / AIRPORT Reels turn viewers into followers best: follows per 1,000 reached = New Chitose Airport 5.7 · Osaka Station mistakes 5.2 · Sapporo Station mistakes 4.6 · Osaka Station→airport 4.5 · Shinjuku Station 4.0 · Sapporo Station dinners 3.0 · Tokyo Station breakfasts 1.6 → median 4.5, v median 2.5 for 21 sight/food/activity Reels (Seafood breakfast 5.0, Otaru 4.1, penguin 3.9, no-ski 3.6 … 3 snow activities 0.9, USJ 0.6, yatai 0). Osaka↔Kyoto by price also converts (6.1 and 5.1), but the same price hook from New Chitose gave 1.5 (n = 3, mixed). Limits: only Reels above ~1,950 views were read (the losers are missing), small follow counts (2–90). → When the goal is followers, make station/airport Reels; when it is reach, Hokkaido winter.
P16 (20 Dec, closes signals 59 + 63; IG Reels, n = 3 v 4, all Hokkaido, all ≥ 48 h): "WHAT CHANGED THIS YEAR / does it still work" (3 things changed this year 6,585 / 164 saves / 150 shares · Beer Museum 9,634 · Suica in Hokkaido 3,776) v Hokkaido practical Reels of the same days (Tokyo→Sapporo plane or train 1,977 · Tomamu 1,154 · Hell Valley + Toya 1,088 · Drift ice 364): median 6,585 v 1,121, and they keep climbing after 24 h (E46). Confound: all Hokkaido, one season; the "outside Hokkaido" test (tax-free since 1 Nov) is still not made. → One "what changed" Reel every 2–3 days while there are real, sourced changes; judge at 48 h.
P15 (19 Dec, closes signals 56 + 60; IG Reels, n = 5 v 5, all ≥ 48 h, posted 16–17 Dec): SPRING / SUMMER plan-ahead and "ONE FREE DAY in <big city>" (Japan in February cherry 326 · Cherry blossoms 2027 366 · Lavender in Hokkaido 515 · One free day Tokyo 248 · One free day Osaka 235; 5.6–8.7 s watch; 1–6 saves) v Hokkaido winter Reels of the same two days (Flying home from New Chitose 7,501 · Suica in Hokkaido 3,776 · Half a day in Sapporo 1,885 · Biei snow tree 1,656 · First winter in Hokkaido 1,299; 11–19.5 s; 25–305 saves): median 326 v 1,885 reach. Confound: season = topic (winter content in winter). → Until ~February, no spring/summer plan-ahead and no "one free day in <city>" Reels; a dated spring teaser ("forecast already out?", Tokyo Cheapo 10×) is the only spring test left.
P14 (17 Dec, closes signal 45; IG Reels, n = 3 v 5, posted 13–14 Dec, all ≥ 48 h at the 16 Dec reading): EXTERNAL VIDEOS (which ride 268 · Asahiyama 290 · Ningle Terrace 770; 3.7–4.6 s watch) v our v3 Reels of the same two days (Skytree 1,209 · Chitose→Niseko 1,756 · 3 snow activities 3,041 · Otaru with kids 3,795 · what to wear 4,443; 7.6–19.3 s). → Stay stopped (Ling 15 Dec).

P17 (25 Dec, closes signals 69 + 72; IG Reels, n = 5 v 11, all ≥ 48 h, posted 22–23 Dec): CROWD CONTRAST in one city ("Packed vs worth it: <city>" / "<famous place> too crowded? N places locals use" / "skip these 3, go here instead") — Tokyo markets 16,324 / 805 saves · Osaka edition 12,086+ / 679 · Kyoto buses 1,972 / 88 · Tokyo edition 1,779 / 54 · Kuromon 1,650 / 50 — v the other Reels of the same 2 days (New Year closures 806 · Osaka in January 1,650 · Beer Museum 1,193 · Penguin 1,634 · Kushikatsu 529 · Nikko/Hakone 988 · NY sales 219 · Kyoto bus pass 663 · dark by 4:30 1,803 · Amazing Pass 569 · night view 887; median ~890, saves 2–21). Median reach 1,972 v ~890 (2.2×) and saves 50–805 v 2–21 (≥ 2.4× on every pair). Competitors agree (COMPETITORS "overtourism / crowd contrast" = strongest competitor pattern since 29 Nov). PATTERN. Caveat: 2 of 5 are outliers; the 3 "normal" ones are still above the median. Keep own places + own footage per city (Ling 22 Dec).

P18 (31 Dec, closes signals 84 + 85; IG Reels, n = 6 v 6, all ≥ 48 h, posted 28–29 Dec): A-OR-B / "IS IT WORTH IT?" choices with no pain (Umeda Sky or Harukas 365 · Shibuya Sky alt 286 · Kusatsu ¥4,000 bus 270 · Dotonbori boat 252 · Shinjuku food tour 246 · Arima ¥650 or ¥7,920 198; 4.6–6.6 s watch; 1–5 saves) v setting "3 mistakes" Reels ≥ 48 h of the same week (bullet train 2,548 · convenience store 1,953 · conveyor sushi 1,713 · Tokyo trains 1,639 · restaurant 1,380 · ryokan 1,328; 10.6–16 s; 5–81 saves): median 261 v 1,676 (6.4×), no overlap. Confound: different days/slots, but 6 v 6 with zero overlap. Ling already stopped the format (30 Dec); this confirms it. → No A-or-B / "worth it?" Reels; a choice only inside a "3 mistakes"/"skip" frame with a cost.

## Early signals (not patterns yet)
89. (31 Dec) SKI LOGISTICS Reels sink as a cluster: Ski day trip from Tokyo 231 (17.5 h) · Powder staying in Sapporo 408 (13 h) · First time skiing in Hokkaido 530 (23 h, but 12.4 s watch) · Karuizawa ski + outlet 206 (9.6 h) · plus Niseko ski rental 271 (36 h) — v the Hokkaido "what changed"/food Reels of the same days (1,647–2,292). Same family as signal 80 (prep with no place pain) and the Niseko note. n = 3 judged ≥ 13 h (样本还少 on age) → re-judge 1 Jan; if all stay < 600, pause ski-prep Reels and keep Hokkaido to "what changed", food and crowd contrast.
88. (31 Dec) RAINY-DAY PLAN in ONE big city is 2 for 2: Raining in Osaka? 2 covered shopping streets 1,872 / 51 saves (35 h) · Raining in Tokyo? 2 plans under a roof 1,670 / 40 saves (24.5 h; 5 at 30 min → late climber). Saves ≈ 2.5–3 % of reach, close to the "3 mistakes" Reels. n = 2 → a 3rd city (Sapporo snowstorm day? Kyoto rain) then judge at 48 h.
87. (31 Dec) SIGNAL 86 HOLDS at 30 h: Sapporo in January? 2 things that changed 2,292 / 33 shares / 13.6 s (still climbing, 1,635 at 6 h) → "what changed" Hokkaido 2 of 2 (6,585 · 2,292). Next: the "outside Hokkaido" test (Tokyo/Osaka "what changes on 1 Jan 2027", official sources only) — Hokkaido Local Guide's year-end post leans on the same hook ("its rule changes tomorrow, 1 Jan").
86. (30 Dec) "WHAT CHANGED THIS <month/season>" (Hokkaido) is 2 for 2: Sapporo in January? 2 things that changed 1,635 / 12.8 s / 22 shares in 6 h (fastest start of the day) after Hokkaido "what changed this winter" 6,585 / 150 shares (14 Dec). Same news-for-travellers angle as HLG's dated posts. n = 2, the new one < 20 h → judge 31 Dec; if it holds, try Tokyo/Osaka "what changed in 2027" with official sources only.
85. (30 Dec) [CLOSED by Ling 30 Dec: format stopped, see Do less] RE-JUDGE OF SIGNAL 84 at 37–45 h: the A-or-B / "worth it?" batch stayed low (Umeda v Harukas 348, Shibuya Sky alt 276, Kusatsu 259, Dotonbori 243, Shinjuku food tour 238; Arima 187 at 26 h), all 4.7–6.4 s watch, while every setting "3 mistakes" Reel of the same days is 1,550–1,953 at 12–16 s. Clock-time/day-trip-time answers with no pain join them (Shinjuku Station soba 164 / 4.0 s, Koyasan "7 hours" 173 / 4.0 s). Signal 84 holds on 5 + 1; it reaches 48 h on 31 Dec → candidate for a pattern then (v "3 mistakes" ≥ 48 h: bullet train, restaurant, ryokan, convenience store = 4). Signal 83 itself still lacks a 3rd generic-mistakes post on the other side.
84. (29 Dec) A-OR-B / "IS IT WORTH IT?" CHOICES WITH NO PAIN sank as a batch: Dotonbori boat ¥2,000 231 (21 h) · Shibuya Sky sold out → Tokyo City View 253 (19 h) · Kusatsu ¥4,000 bus 237 (17 h) · Umeda Sky or Harukas 275 (16 h) · Shinjuku food tour 204 (13 h), all 4.0–6.0 s watch, v the "3 mistakes" Reels of the same day (1,425–1,597, 12–13 s). Same family as signal 80 (snow day train or bus 224). 样本还少 on age: only Dotonbori is ≥ 20 h (signal 81) → re-judge all 5 on 30 Dec before calling it; if they stay < 400 it is n = 6 (with snow day) and a P-candidate on 31 Dec.
83. (29 Dec) PATTERN CANDIDATE — signal 79 at 48 h: setting "3 mistakes" Reels ≥ 48 h old: bullet train 2,548 / 81 saves / 11.9 s · restaurant 1,380 / 11.4 s · ryokan 1,328 / 10.6 s (3) v generic "mistakes" lists ≥ 48 h: 3 temple mistakes 390 · Booking Tokyo tickets? 3 mistakes 512 (2). One side short of 3 → stays a signal; younger ones agree (convenience store 1,928 / 16.0 s, Tokyo trains 1,597 / 12.0 s, conveyor sushi 1,425 / 13.1 s at 6 h) = 6 of 6 settings ≥ 1,300 with ≥ 10.5 s watch. Promote to Patterns when one more generic "mistakes" list (no setting) reaches 48 h.
82. (28 Dec) BORDER / CUSTOMS RULE with a real cost = share magnet: "2 things you can't bring into Japan" 2,726 / 51 shares / 14.5 s at 19 h (shares 2× any Reel this week). Same family as HLG's power-bank rule (54 shares) and Lizq "rules for 2027" on FB. n = 1; next: "medicine you must declare" / "power bank rule on the way home" with official sources, judge at 48 h.
81. (28 Dec) HONESTY CHECK on signal 80: 3 of its 4 "losers" were judged too young. Hakone no-suitcase 303 → 1,082, shopping 356 → 813, Okinawa skip-3 406 → 1,023, suitcase-ahead 3 → 1,480 / 17 shares overnight. Only eSIM (184) and snow-day train or bus (217) stayed low. Rule for the perf run: call a Reel a loser only at ≥ 20 h. Signal 80 now = "prep with no place AND no pain" (eSIM, A-or-B with no cost), n = 2.
79. (27 Dec) SETTING-SPECIFIC "3 MISTAKES AT <a place everyone uses>" beats generic "mistakes" lists: bullet train 2,344 / 69 saves / 11.5 s at 13 h · ryokan 1,126 / 10.5 s · restaurant 888 / 10.9 s at 8 h, v "3 temple mistakes" 390 and "Booking Tokyo tickets? 3 mistakes" 512 (25 Dec). Watch time ≥ 10.5 s on all 3. n = 3 v 2, < 48 h → judge 29 Dec. 28 Dec: 4th setting (convenience store 1,753 / 15.4 s at 6 h), bullet train 2,533 / 80 saves at 37 h, restaurant 1,347, ryokan 1,323 → 4 of 4 ≥ 1,300 and ≥ 10.5 s; 3 reach 48 h on 29 Dec (then P-candidate).
80. (27 Dec) PREP / LOGISTICS tips with no place and no pain sink (eSIM before you fly 168 / 3.7 s, snow day train or bus 187, Hakone suitcase 303, shopping "skip the research" 356) — same family as signal 76 / P9. Signal 78 update: Kanazawa skip-3 stayed at 188 (26 h) and Okinawa 406 (9.5 h) v Fukuoka 4,286 → the contrast frame needs a city people already plan (n = 2 low v 4 high; Okinawa < 24 h).
77. (26 Dec) "DON'T" / MONEY hooks that name ONE REAL MOMENT with a cost beat "rule" hooks: Bus don't pay when you board 2,310 / 12.6 s · pubs charge for the dish nobody ordered 1,682 / 13.4 s · card: always choose yen 1,376 in 8 h, v rule/booking hooks of 25 Dec (Fuji 5th Station 172, passport 469, Tokyo tickets 507) and "Tattoos at an onsen? Kinosaki says yes" 483 / 4.5 s (an answer with no risk). Refines signal 76: the difference is a moment people will live (boarding, paying, a bill) + a small loss. 样本还少 (3 v 4, all < 48 h); judge on 28 Dec.
78. (26 Dec) CROWD CONTRAST in a SMALLER city starts slower: Kanazawa skip-3 142 reach at 2.3 h v Fukuoka skip-3 980 at the same age (now 3,887 at 26 h). n = 1; judge at 24 h before calling it a city-size effect.
75. (25 Dec) FB REELS AT 4 A DAY: with only 4 FB copies in 24 h, 3 of 4 posted 06:03–14:17 MYT got a real test (Taxi 204, Shrine ladle 163, Gion 84; only Tokyo tickets 13) — the window that gave 0–1 for 7 days while 9–15 a day were posted. Supports signal 53/62 (daily test budget for a ~40-follower Page) over a pure slot rule. n = 1 day; check 26–27 Dec whether the count stays at ~4 and the daytime copies keep getting tested.
76. (25 Dec) RULE / BOOKING hooks without a place pain sink again: Winter Fuji tour skip 5th Station 157 / 3.5 s, Booking Tokyo tickets 3 mistakes 207, carry your passport 344 at 21 h, v place-specific "don't" Reels of the same day (Taxi 1,526, Dotonbori 1,006). Same family as P9 / signal 70. n = 3 v 2.
72. (24 Dec, update of 69) CROWD CONTRAST, n = 6 now: Tokyo markets skip-3 13,049 / 670 saves (32 h) · Osaka edition 12,086 / 679 (48 h) · Kyoto buses 1,933 / 85 (28 h) · Tokyo edition 1,779 / 54 (54 h) · Kuromon too crowded 1,503 / 46 (24 h) · Osaka night views 921 / 30 (19 h). The 2 hits make the median, but even the 4 "normal" ones save at 30–44 per 1,000 reached v 5–15 for the same week's food/"don't"/money Reels. Only 2 are ≥ 48 h → becomes a pattern at tomorrow's run if Tokyo markets + Kyoto buses hold (3 v 3 needed).
73. (24 Dec) ANIMATED "DON'T" (50-facts series) n = 4, 10–23 h: soup curry 1,272 · onsen 1,225 · monjayaki 509 · kushikatsu 496; watch is good (8–11 s) but saves are low (1–10) → people watch, few keep it. 样本还少; judge at 48 h v the footage "don't" Reels (New Chitose taxi 2,164).
74. (24 Dec) DATED TIP without a pain sinks again: "Osaka in February? Land on the 15th" 170 / 4.4 s, "Lake ice festival? Go on a weekday" 258 / 5.4 s, v "Tokyo in February? Snow, then 20°C" 1,732 / 14 shares (a surprising weather swing = a consequence). Same family as 67 + 70. n = 2 v 1.
69. (23 Dec) CROWD CONTRAST in one city ("Packed vs worth it" / "skip these 3, go here instead") is now our strongest format of the week: Osaka edition 10,321 / 567 saves / 194 shares at 24 h, Tokyo markets skip-3 2,840 / 131 saves at 7.7 h, Tokyo edition 1,753 / 54 saves at 30 h. 3 of 3 above the week's median (~1,250) — but only 0 are ≥ 48 h, so PATTERN check on 25 Dec (Kyoto buses and Kuromon editions are the next 2 data points). Competitors agree: @tabimawari "a day trip from Kyoto that isn't Nara or Osaka" 20.1K and "3 places near Kyoto most tourists miss" 26.5K (≈ 4–8× her usual), @mainichilatte, @maynardinmotion (COMPETITORS pattern).
70. (23 Dec) MONEY PICK for ONE attraction/pass sinks: Tokyo theatre passport ¥3,000 313, Beer Museum ¥450 473, Amazing Pass 2 boats 479, Kyoto bus pass under 5 rides 554 (11–23 h), v the price-choice transport Reels of early Dec (1,500–1,700). n = 4 v older; the difference is "which ticket" for something few viewers plan, not a trip-level choice.
71. (23 Dec) TIMELY daylight fact "It's dark by 4:30 pm" 1,751 / 30 shares (shares > saves = sent to a travel buddy), same family as HLG's "your Sapporo day ends at <sunset time>" (29 → 140 / 14 shares). n = 1 ours + 1 competitor.
66. (20 Dec) "DON'T" HOOK (E43 first run): "Landing at New Chitose? Don't take a taxi" 2,164 / 32 saves in 7.8 h = best Reel of the day, v the same airport with "3 ways to get to bed" 1,199 at 59 h. n = 1 v 1, young → judge at 48 h.
67. (20 Dec) PROCESS HOOKS SINK: "how to see it in one day" (Shirakawa-go 187) and "3 steps to stay after dark" (Jozankei 206), both 4.4–4.6 s watch, 0–1 saves at 16–17 h, posted in a slot where Mt Fuji "go in this order" got 1,749. n = 2; fits P1 (no specific pain).
68. (20 Dec) FB first flat day since 9 Dec (30 → 30) with ~4 evening FB Reels tested (57–284 plays): FB follows don't follow FB plays at this size. n = 1 day.
62. (19 Dec, update of 53/58) FB REELS AT 13 A DAY, DAY 3: 7 of 7 posted 02:48 → 14:16 MYT at 0–3 views; tested only 16:17 (24), 18:04 (29 at 2 h) and, from last night, 23:30 (37) and 01:12 (37). 3 days in a row now: after ~4 tested Reels in the evening/night, every later one gets nothing, whatever its IG result (How many days 2,237 IG → 2 FB). Not a slot rule only: it looks like a daily test budget for a 30-follower Page. Ling's 14 Dec decision (keep daytime posting) stands; the 17 Dec proposal (3 FB Reels a day, evening only, for 5 days) still waits for his yes.
63. (19 Dec, update of 59) "WHAT CHANGED THIS YEAR" keeps climbing: 3,122 (7.7 h) → 6,053 (40 h), 148 saves / 142 shares. Pattern check tomorrow (20 Dec) when it is ≥ 48 h: then 3 of 3 ≥ 48 h (Beer Museum 9.6K, Suica 3,776, this one) — but all Hokkaido, so the comparison side must be other Hokkaido practical Reels of the same days.
64. (19 Dec) DATED NEW-YEAR Reels start weak-to-mid: New Year bullet train (Japan-wide) 416 / 5.5 s / 0 saves v Sapporo over New Year 1,108 / 4 saves (9–11 h). Same date hook, the one without a city sank (fits P9). n = 1 v 1.
65. (19 Dec) A CHOICE of trip LENGTH ("3, 5 or 7 days") = best new Reel of the day (2,237 / 44 saves / 24 shares, 14.2 s at 16 h). Same "pick one of 3" family as P7 price choices and "January or February? 3 weeks to pick" (878 at 2 h). n = 1–2.
58. (18 Dec, update of 53) FB REELS AT 13 A DAY, DAY 2: same shape as 17 Dec. Tested: 21:37 (214), 01:18 (119), 16:19 (88), 19:55 (84 on 17 Dec), 18:01 (50 at 2 h); stuck: 02:52, 04:21, 07:35, 09:15, 10:43, 12:32, 14:14 (0–7 each). So after the evening/night run of 3–4 tested Reels, every Reel until ~16:00 MYT dies, and on both days the usually good 02:45–04:30 slot died too. n = 2 days, consistent → still the strongest reason for Ling's decision on fewer FB Reels a day (proposal of 17 Dec). The IG winner of the day got 0 FB views because of its slot, not its content.
59. (18 Dec, update of 55) "WHAT CHANGED / DOES IT STILL WORK" 3 of 3 on IG: Beer Museum 9,634 (66 h), Suica in Hokkaido 3,684 (43 h), "Going to Hokkaido? 3 things changed this year" 3,122 in 7.7 h with 6 follows (best follow count of the day). All Hokkaido. Becomes a PATTERN on 20 Dec if the third holds ≥ 48 h (then ≥ 3 vs the same-day Hokkaido how-to median ~1,000–1,800). Still untested outside Hokkaido.
60. (18 Dec, update of 56) SPRING / SUMMER + "ONE FREE DAY" stay low: 7 of 7 at 148–504 reach (12–64 h), 4–8.6 s watch, vs winter Hokkaido Reels of the same days mostly 600–7,000. Only 2 are ≥ 48 h, so not a pattern yet; judge 20 Dec. Competitor contrast: Tokyo Cheapo's early-sakura teaser on FB got 495 / 36 / 147 shares (~10× its usual) → spring can work, but as a dated "forecast/too soon?" teaser, not as a plan-ahead list.
61. (18 Dec) AIRPORT keeps winning the long tail: "Flying home from New Chitose? Do this before security" +4,370 in 24 h to 7,005, 283 saves / 232 shares, 19.1 s watch (our best watch of the week). Fits P13 (big station/airport + one job).
53. (17 Dec) FB REELS AT 13 A DAY: today only 2 of the 10 posted up to 18:02 passed 5 views; on 16 Dec, with 10 a day, 7 of 10 passed 40. Today the usually good 02:47 and 04:22 slots failed too, right after a Reel that was being tested. Possible: Facebook tests only a few Reels a day from a 28-follower Page. Unproven, n = 1 day; compare again on 18–19 Dec.
54. (17 Dec) A NEW PAGE CAN GROW FAST ON FACEBOOK WITH OUR TOPIC: "Hokkaido Local Guide" (Page created 9 Dec) has 3.2K followers after 8 days; nearly all of its 25 Reels have 2.4K–126K views (one shows 84), about 2–3 a day (COMPETITORS.md 17 Dec). So topic and Page age are not our limit. What differs from us: far fewer posts, "You're doing X wrong" as the first words, a 2–3 line caption, a place tag. Which of these matters is unknown; earlier paid boosts can't be ruled out (no ads running now).
55. (17 Dec, update of 49) "DOES IT STILL WORK / WHAT CHANGED" 2 of 2: Beer Museum 9,419 (34 h), Suica in Hokkaido 2,934 (19 h, 17 s watch, 16 comments). Both Hokkaido. But Beer Museum brings reach more than followers (2.0 per 1,000).
56. (17 Dec) SPRING / SUMMER and "ONE FREE DAY" start weak: 309 / 224 / 381 and 192 / 184 reach at 8–18 h, 5–8 s watch. Nothing ≥ 24 h yet; late starters exist (Kansai Airport 194 at 2 h → 1,387). Judge on 19 Dec. "Half a day in Sapporo" has the same frame and 660 at 4 h → place may matter more than frame.
57. (17 Dec) First v3 CONTRAST Reel 713 at 10 h with 15 s watch: holds attention, reach open.
49. (16 Dec) CHANGED RULE/PRICE + what to do now: "Sapporo Beer Museum isn't free anymore: do it like this" 4,010 in 9.5 h, 162 shares > 105 saves. Same idea as FB hook E (rule change wins comments/shares on 3 competitor pages). n = 1, and it is also Hokkaido → test once outside Hokkaido before trusting it.
50. (16 Dec) PRACTICAL WINTER = shares > saves, now 2 of 2 of ours: what to wear 106 v 46, ice 34 v 23; also the two longest real FB watch times (7.9 s, 9.0 s). n = 2; a 3rd ≥ 48 h sample makes it a pattern with the competitors.
51. (16 Dec, closes 48) No Hokkaido fatigue: new Hokkaido Reels 1,942 / 1,811 / 4,010 at 9–21 h. The soft spot of 14–15 Dec was the external format + young age. Non-Hokkaido Reels of 15–16 Dec are the weaker side (Tokyo NYE 1,386, Umeda 1,162, Tokyo suitcase 583, Kiyomizu 217), different ages.
52. (16 Dec, update of 47) Umeda Sky: reach doubled to 1,162 / 42 saves but watch fell 18.6 → 14.5 s. Early watch time drops as reach grows → don't compare watch at < 12 h with older Reels.
45. (15 Dec) EXTERNAL list-overlay videos: 6 of 6 at 3.1–6.2 s watch vs 7.5–19.1 s for the 5 v3 Reels of the same days; median reach ~427 vs 1,187 (13–45 h). Confound: 4 of the 6 also use a "which one would you…?" hook (signal 41). Pattern check on 17 Dec when all are ≥ 48 h.
46. (15 Dec) PACKING / WHAT TO WEAR = sends, now on 4 accounts: ours 98 shares v 85 likes (4,173 reach); @sho.luxuwell.japan 170K (~20× its usual) with 2,837 sends v 2,083 likes; @1hourtravelguides 2,022 sends v 1,101 likes; FB page Let's Explore 265 shares (~7× its usual). Our own n is still 1 → the practical winter series is the test.
47. (15 Dec) Umeda Sky "3 tips": 18.6 s watch and 20 saves on only 523 reach (9.5 h, daytime) = our 2nd-best watch time this week. Osaka v3 one-place tips hold attention; re-check reach tomorrow.
48. (15 Dec) HOKKAIDO SHARE: 12 of the 15 Reels since 14 Dec 04:00 MYT are Hokkaido, and none of the 10 newest passed 1,124 at 2–23 h. Could be format (4 external), age or topic fatigue; unproven. Watch whether Tokyo/Osaka v3 Reels of 16–17 Dec do better.
41. (14 Dec) AUDIENCE-QUESTION hooks with no promised answer sink: "One snow day in Sapporo: which ride are you picking?" 187 / 4.5 s / 0 saves (12.6 h) — same family as "Hokkaido with kids? Plan it in a minute" 171 and the competitor "Ready to see…?" openers (visitjapanjp low). Our winning questions promise the answer ("Want to see the penguin walk? Plan it like this" 7,508). n = 1 own + competitor support.
42. (14 Dec) PACKING / WHAT-TO-WEAR = shares engine: "Sapporo: what to wear at −7°C" 74 shares v 29 saves, 17.3 s watch (our 3rd-longest ever), and FB 191 plays with 7.9 s avg FB watch (FB Reels usually 1.4–5.5 s). Shares > saves = people send it to the person they travel with. n = 1 (16 h).
43. (14 Dec) First EVENING FB stick since 6 Dec: Otaru with kids (23:29 MYT) 5 FB plays vs 2,573 IG. P4 still holds overall (today daytime 2 of 2 stuck, night 3 of 4 fine), but the slot is not the only cause — watch whether family/kids Reels get a weaker FB test (Hokkaido-kids planner 19 plays, also evening). n = 2.
44. (14 Dec) "Buy this ticket first" (snow monkeys) went 789 at 4 h → 1,779 at 36 h / 29 saves / 35 shares = first booking-verb hook above 610 (signal 22, now 1 of 8). Late climber again (signal 32): don't judge before 24 h. Topic (snow monkeys from Tokyo, winter) probably carried it.
38. (13 Dec) TOKYO works when the hook is a money/time ANSWER with a job: Tsukiji "the right day and hour" 2,627 / 74 saves (12.7 h), "Suica or the ¥2,000 subway pass?" 1,995 / 65 saves, Tokyo hotel area 1,482, Ueno 1,693, Shinjuku 1,726 vs Tokyo famous sights without a job (Senso-ji 158, Shibuya Station 196) and generic Tokyo trains money (191, 6 Dec). n = 5 v 3, 2 of the winners < 24 h → early signal; updates signal 17 ("Tokyo mixed").
39. (13 Dec) "<X>: the right day and hour" / "when the last train goes" = TIME answers: Tsukiji 2,627 (14.3 s) vs Tokyo nights 650 (9.4 s, 8 h) → the time answer works when it saves a wasted trip (market closed days), less when it is a general fact. n = 1 v 1, young.
40. (13 Dec) 1.7–2.8 s average watch on 5 consecutive Reels (12 Dec 14:14 → 13 Dec 01:19 MYT) vs 4–22 s on all others this week → suspect render/first-second problem (see 13 Dec snapshot). n = 5, unexplained.
35. (12 Dec) PROMOTING OUR OWN TOOL in the hook fails: "We built a free trip planner" Reel 150 IG reach / 1.7 s watch / 0 saves, 0 FB plays, and the FB promo text post 0 views. Same as the competitor PATTERN "selling = lowest views" (6 accounts). n = 1 (young, 6 h) — put the planner in the end card / caption / bio, not in the hook.
36. (12 Dec) Same hook frame, opposite results: "<pass>: when the ¥X pass pays off" Hokkaido 3,601 / 115 saves vs Hakone 180 / 0 saves (both ~16–21 h). Hokkaido-winter topics keep lifting weak frames; non-Hokkaido price/pass Reels this week (Hakone 180, Kobe beef 172) sank. n = 1 v 2.
37. (12 Dec) FB Reels from the 07:00–15:00 MYT window: 4 of 4 stuck today (Niseko 07:40 → 4, Himeji 1, Senso-ji 0, planner 0) → P4 now ~23 of 30 stuck in that window. The cross-post slot rule from 6 Dec is still not applied.
32. (11 Dec) v3 "Question? Do this" hooks, ≥ 24 h: penguin walk 6,039 · lamb BBQ 2,264 · Nara deer 1,416 · Dotonbori exit 1,185 vs whisky "Book this first" 197. 4 of 5 > 1,000; the miss is the BOOKING verb again (7 of 7 booking hooks < 610). Several took off late (penguin 614 at 2 h → 6,039; Dotonbori 207 at 4 h → 1,185) → don't judge a Reel before ~24 h. None ≥ 48 h yet.
33. (11 Dec) STATION + AIRPORT / station-food Reels keep landing 2,000+ fast: Osaka Station to the airport 2,572 / 14.6 s / 109 saves (21 h), Sapporo Station 3 dinners 2,480 (19 h), New Chitose Airport 12,250. Common factor = a big station or airport + one practical job (get to the plane, eat near the gates). n = 3 new, young.
34. (11 Dec) Social visitors to the website now READ: GA4 Organic Social 19 s avg / 74 % engaged on 10 Dec vs 2–5 s on 6–9 Dec; CF referrers IG 14 + FB 16 in 24 h; the top guide pages match the last 48 h of Reels. n = 1 day.
29. (9 Dec) KYOTO can work with the crowd-contrast angle: "Kyoto crowds: 3 smarter moves" 1,343 / 30 saves at 26 h vs 4 of 4 earlier Kyoto Reels under 300 (foods, meals, mistakes, wrong exit). n = 1 → updates signal 17: it was the angle, not the city.
30. (9 Dec) "we loved / stops we loved" (Furano 202 / 5.8 s) and "where locals eat" with no number (217) are the weakest new frames; both lack a problem or a number. First-person works when it promises a lesson ("I wish I knew" 19.3 s), not a diary ("we loved"). n = 1 each.
31. (9 Dec) SHARES > SAVES on a "rule differs by city" Reel (escalators 28 shares v 11 saves; Otaru 513 v 488 is the only other one): a fact people argue about or send to a friend drives shares. n = 1.
28. (9 Dec, update of 27) GENERIC "Japan <thing>: 3 mistakes" now 5 of 5 below the place-specific versions of the same days: onsen 592 / 4 saves at 13 h, shrines 264, restaurants 860, trains 1,138, streets 1,509 vs Tokyo Station mistakes 1,341 / 48 saves in 21 h, Sapporo Station 3,764, Fukuoka yatai 1,769, Osaka Station ~1,850. Saves 4–7 vs 35–152. Generic ≥ 48 h: 4; place-specific ≥ 48 h: 3 → promote on 10 Dec if Tokyo Station stays ≥ 1,300 at 48 h.
27. (8 Dec) PLACE-SPECIFIC beats GENERIC "Japan <thing>: 3 mistakes/rules": generic Japan-wide versions 254 / 760 / 889 / 1,109 / 1,502 (shrines, restaurants, convenience stores, trains, streets; 8–54 h) vs place-specific mistakes/rules 1,729 / 1,847 / 3,649 (Fukuoka yatai, Osaka Station, Sapporo Station). Generic ones also get few saves (3–14 vs 34–149). Only 2 v 2 ≥ 48 h → early signal.
26. (8 Dec) FIRST-PERSON hook on IG: "Sapporo this winter: 3 things I wish I knew" = 18.2 s avg watch (our longest; next best 17.0 s Hakone) and 61 shares in 16 h. n = 1. Matches FB-STYLE rule 8 (first-person + concrete fact: japan-guide Ozu ~4×, JapanTravel "one stop early" 523).
25. (8 Dec) HOKKAIDO WINTER makes our outliers: the 4 biggest Reels ever are all Hokkaido winter (Otaru winter tips 7,364; Sapporo Station mistakes 3,649; New Chitose price-choice 2,687; Sapporo "wish I knew" 2,298). But the MEDIAN Hokkaido Reel ≈ the median other-city LIST (~1,250 for Reels posted 3–6 Dec, ≥ 48 h; Sapporo penguins/onsen choice 328 is the miss) → winter Hokkaido raises the ceiling, not the floor. Not a pattern yet.
22. (7 Dec) "THINGS TO BOOK" framing is weak on IG: 5 of 5 at 172–603 reach (Osaka 252, Tokyo 205, Sapporo 603, Tokyo trips 411, Osaka v2 172; 10–31 h old) vs 600–1,700 for the practical Reels posted the same 24 h; watch 5.4–8.4 s vs 9–15 s. Matches the 7 Dec IG insights median 266 for "things to book". None ≥ 48 h yet → early signal (strong). Booking intent belongs on the website pages, not in the hook; for the 3-city activity test, judge the pages by Travelpayouts clicks, not Reel reach.
23. (7 Dec) PRICE-CHOICE hook now 3 of 3: New Chitose→Sapporo 1,307 in 4 h, Osaka→Kyoto 1,835 / 59 saves, Shin-Osaka→Kyoto 1,710 / 13.9 s. Only 1 is ≥ 48 h → promote to a pattern on 9 Dec if New Chitose holds above ~1,000.
24. (7 Dec) News split, n = 5: "useful/iconic" news wins (Robin Hood cheap supermarket 1,700 / 12.7 s; Doctor Yellow 1,512) vs "quirky" (AI word 170, Shuri 142, udon ice cream 692).
17. (6 Dec) KYOTO topics are weak, OSAKA station topics strong: Kyoto 4 of 4 under 300 (Kyoto Station foods 158, Kyoto 4 meals 154, Kyoto mistakes 266, Kyoto wrong exit 277) vs Osaka station topics 6 of 6 over 1,000 (Osaka Station mistakes 1,842, Namba 5 things 2,113, Shin-Osaka not Osaka 1,554, Shin-Osaka eats 1,526, Umeda 1,520, Namba 4 stations 1,051). Only 2 v 2 are ≥ 48 h → near-pattern, not promoted. Tokyo is mixed (Tokyo Station breakfasts 1,695 vs Tokyo trains 191, Shinjuku 288).
18. (6 Dec) PRICE-CHOICE hook ("<A> to <B>: ¥X or ¥Y?") = 2 of 2 strong: Shin-Osaka→Kyoto 1,690 / 14.0 s watch, Osaka→Kyoto (3 prices) 1,507 / 43 saves in 8 h. n = 2.
19. (6 Dec) MISTAKES series works for stations in Osaka/Sapporo (1,842 / 1,862, 47–51 saves, 17–32 shares), not for Tokyo trains (191 / 0 saves) or Kyoto (266). n = 2 v 2.
20. (6 Dec) FB gives every unstuck Reel a flat ~190–290-view test regardless of its IG result (Sapporo mistakes 199 vs IG 1,862; AI-word news 192 vs IG 166). FB distribution is not following quality yet → slot + FB-native hooks are the levers, not more of the same.
21. (6 Dec) News Reels split: Doctor Yellow 1,510 / 13.4 s (emotional, iconic train) vs AI word 166, Shuri reopening 141, udon ice cream 691. n = 4; "beloved thing ending/limited" beats "quirky word/food".
1. WINTER / CHRISTMAS / SAPPORO is our strongest topic now: the 5 winter Reels posted 24–26 Nov got 250–817 reach (median 379); the 9 non-winter Reels of the same days (≥ 20 h old) got 124–253 (median 144). Only 1 winter Reel is ≥ 48 h old, so this is still an early signal, but a strong one. Competitors agree (japan_walker_ Hokkaido 5.5×; Tokyo Cheapo dated illumination list).
2. TIMELY hook (E1) first result: "Christmas markets in Tokyo: free or paid?" = 817 reach, 13 saves, 9 shares in 16 h — our best Reel at that age. n = 1.
3. Senso-ji "skip midday" twice (two cuts) = 144 and 138 reach, 4.7–5.1 s, 0 saves. A famous-sight timing tip doesn't hook (n = 2, same topic).
4. "Where to stay in <area>" with no problem in the hook stays lowest on watch time (Kyoto 4.7 s, Shibuya park 6.0 s, Solo ¥5,000 5.5 s). n = 3.
5. v4 FAST format: 8 Reels so far; the 6 that are ≥ 9 h old have median reach ~280 vs ~200 for the 14 older-format Reels, but watch time is lower (4.7–9.5 s vs 5.5–11.7 s) and topics differ (most v4 Reels are winter). Can't separate format from topic yet; compare on 28 Nov.
6. FB Reels: 4 of 19 stuck near 0 views (see FB). Unexplained. (30 Nov: 7 of 32 stuck + 2 young candidates.)
7. (30 Nov) CONTRAST pair on FB: "Everyone goes to Shibuya Sky. Go here instead" = 1,075 FB views / 8 reactions vs ~200 for every other unstuck FB Reel (n = 1). Same idea is the strongest competitor pattern (4 accounts). The IG result of the same Reel was weak (196) → the platforms may reward different hooks.
8. (30 Nov) LIST + Christmas keeps repeating on IG: 5 of 5 Christmas "N things / N picks" Reels at 769–1,345 reach (2 still < 24 h). Close to a pattern (P3 confound: topic and format move together).
9. (1 Dec) FB Reel POSTING SLOT: 6 of 10 FB Reels posted 07:00–15:00 MYT got stuck under 50 plays (Kiyomizu split 1, Sapporo Dec 3, Kuromon split 3, chicken 21, Osaka lights 25, temple bell 49) vs 2 of 17 posted 15:00–07:00 MYT (Shinjuku tree 6, Christmas Eve 43). Music track is not the common factor. Confounds: 2 of the 6 are Ling's clips / splits; small n. Early signal only; tested in E13.
11. (2 Dec) VIRAL REPOSTS of other creators' clips: 2 of 2 at ~125 IG reach / ~3 s watch (vs 360–420 for same-day own LIST Reels) and both stuck on FB (3 and 1 plays). Possible FB "unoriginal content" filter on reposted footage. n = 2; the Keyakizaka repost (3 Dec) is the 3rd sample.
12. (2 Dec) Re-posting a winning LIST Reel works: KIX→Kyoto "3 ways" re-post 396 reach in 6 h vs 260 for the same Reel's first post (n = 1).
13. (2 Dec) GA4: AI-assistant referrals (8 sessions in 2 days, 71 s avg engagement) out-engage every other channel; Organic Social sessions average 5 s. n small.
14. (3 Dec) WATCH TIME ≥ 13 s is not only winter: Namba "5 things" 13.7 s / 68 saves and Fukuoka "4 local rules" 13.5 s join Otaru, Sapporo Dec, snow monkeys. Common factor = LIST of practical "things to know / rules" for ONE place, 4–5 items. n = 5 (2 non-winter).
15. (3 Dec) FB CLICKS come from FOOD LIST Reels: Nagoya foods 7 clicks, Hiroshima foods 1, Tunnel "3 ways" 2; every text post 0–2. GA4 3 Dec: fb_reel 18 sessions vs fb_post 0. Website visits = Reel links (n small, but 4 days in a row).
16. (3 Dec) FB slot, more data: 3 of 4 FB Reels posted 07:00–15:00 MYT on 3 Dec at 0–1 plays (Fukuoka rules 8 h, lake 6 h, Nara duplicate 7 h; Nara first post 128 = fine) vs 1 of 6 in other slots (Okinawa 01:19 → 4). Running total ≥ 6 h old: 11 of 14 stuck in 07–15 vs 5 of 25 elsewhere. E13 (evening-only) has still NOT started.
10. (1 Dec; 2 Dec: Sapporo 2,225 / 56 saves, Otaru 2,036 / 81 saves, both 14.6–14.9 s — now our 2 best Reels ever; snow monkeys 280 is the miss) WINTER / HOKKAIDO LIST Reels hold attention best: Otaru 14.1 s, snow monkeys 13.9 s, Sapporo December 13.7 s avg watch vs 4–9 s for everything else (n = 3, all "N things to know" + snow). Reach still mixed (1,189 / 264 / 566 at 10 h). Competitor agrees (@tokyo.explores Hokkaido winter repost 402K ≈ 6.5×).

## Do more / Do less / Next experiments (read by the Reels and Facebook producers)
Do more (1 Jan update first)
- "Day trip from <big base>? 2 things to know first": Kobe 1,596 / 41 saves, Hakone 1,446 in 6 h (2 of 2 ≥ 1,400). Next: Nikko, Kamakura, Nara (as a day trip, not food), Himeji, Otaru from Sapporo.
- "<City> in <month>? N things that change / changed" (Sapporo January 2,366, Sapporo February 1,974 / 30 shares; signal 86–87 → 3 of 3 Hokkaido). Try it for Tokyo and Osaka in February (official sources only).
- For ski: only the CHOICE frame ("Niseko, Furano or Sapporo? pick your base" 1,943 / 16.3 s); drop ski logistics.
- FB: E68 "weeks to avoid in 2027" text post NOW (Japan.tokyo.official 634 / 280 shares on the same idea), no link, save close.
Do less (1 Jan)
- Ski/snow logistics lists (5 more today at 171–254; signal 89 = 11 of 12 under 650) and smaller-city or "eat these 2 dishes" food Reels with 4.4 s watch (Kanazawa 444, Nara 172 on IG — though Nara did 258 on FB and 7 site visits).
Next experiments (1 Jan)
- E72 (Reels, from @tokyo.explores DhijgXvBkz1 189K ≈ 3× its ~64K median with SENDS 6.5K > likes 4.5K: a purely human caption about sharing a place with someone, no info): fits our "human" test; when judging HU1–HU3 on 3/6 Jan, also read SHARES per 1,000 reach (HU1 2 / 1,097 so far) — a "human" Reel that wins should win on sends, not saves.
- E73 (FB text, from Let's Explore "over 40 and heading to Japan? don't pack the wrong walking shoes" 117 / 111 / 25 and Ankona "Japan with kids in 2027? save before you book flights"): an AUDIENCE-NAMED first line ("Travelling Japan with your parents this year?" / "First Japan trip with kids?") + 3 numbered concrete facts, no link. We already proved "with kids/parents" is a search need on the site; test 1 text post v the next E68/E71 post.
Do more (31 Dec update first)
- P17 crowd contrast in a city people already plan: "Packed vs worth it: Sapporo food" 1,647 / 44 saves in 19 h and 355 FB plays (best FB Reel of the day after Daimaru).
- Day trip "2 things to know first" from a big base with a real catch (Kobe from Osaka 1,351 / 12.4 s / 19 shares in 16 h).
- "What changed" + rainy-day plans (signals 87, 88) and one-place food/shopping with a reason to save (Daimaru 37 shares, Ikebukuro 43 saves, Tokyo Station character shops 17 saves at 8 h).
- FB: apply E67 for real: Kobe, Raining Tokyo, Raining Osaka, Ikebukuro, JR Pass 3 mistakes all ≥ 1,300 on IG with no FB copy; the 2 evening FB copies (Daimaru 389, Sapporo food 355) were the only ones that passed 300 and the only ones with ≥ 5 clicks.
Do less (31 Dec)
- A-or-B / "is it worth it?" choices: now PATTERN P18 (6 v 6, no overlap).
- Ski logistics Reels (signal 89: 206–530) and clock-time places with no pain (Tokyo hot spring "open till 9 am" 451 / 0 shares; Koyasan 189).
- FB Reels posted 07:00–15:00 MYT (Tokyo hot spring 44, Arashiyama 48 today; P4 week 5).
Next experiments (31 Dec)
- E70 (Reels + FB text, from Hokkaido Local Guide's "your most-saved tips of 2026, top 5 countdown — No.1 was saved 2,162 times and its rule changes 1 Jan" and @japan_walker_'s two "2026 scenery roundup" Reels 338K (~2.6× its ~130K median) and 162K): "Our 5 most-saved Japan tips of 2026" — a countdown of OUR OWN winners with their real save counts (Tokyo markets 805, Osaka crowd contrast 679, New Chitose 545, Otaru, Hokkaido what-changed), own footage only, first week of January (the frame is dated). FB version = text list, one line per tip, save close, no link, 18:00–21:00 MYT. Key metrics: IG saves/shares at 48 h v the P17 median; FB shares at 7 days.
- E71 (FB text, from Tessomewhere "I've planned 7 Japan trips since 2013; for a first trip in 2027 this is the order I'd do it in" 45 / 9 / 11 and Let's Explore's "don't wing the Shinkansen" 215 / 41 / 32): "First Japan trip in 2027? Book things in this order" — 5 numbered steps with the real date/cost each (e.g. Ghibli tickets on sale the 10th, which our Reel already proved: 1,331 / 28 saves), save close, no link. Replaces fb-isetan-style practical-with-link posts. Judge reactions + shares at 48 h v our best text post (Miyajima 20 views) — honest caveat: P2 (no text reach at 43 followers) still applies.
Do more (30 Dec update first)
- "3 mistakes tourists make at/on/with <setting>": 7 of 7 ≥ 1,300 (JR Pass 1,550 / 46 saves / 13.2 s). Still ~2 a day; next: onsen changing room, subway ticket gate, airport limousine bus, hotel check-in.
- "What changed in <place> this <month>" for Hokkaido (Sapporo in January 1,635 / 22 shares in 6 h; signal 86) — official sources only.
- Rainy-day plan in ONE big city (Osaka covered shopping streets 40 saves in 11 h): Tokyo version posted 19:47, judge 31 Dec.
- FB: apply E67 — none of JR Pass, Osaka rain, Ikebukuro, conveyor sushi, Tokyo trains got an FB copy; Sapporo January did (120 at 6 h, daytime slot).
Do less (30 Dec)
- **STOP (Ling, 30 Dec 20:4x MYT): no more A-or-B / "is it worth it?" choice Reels.** They stayed at 187–348 with 4.7–6.4 s watch even at 37–45 h (signal 85), so 2 days was enough to decide; don't wait for the formal pattern gate. Same for clock-time answers with no pain (Shinjuku Station soba 164, Koyasan "7 hours" 173). Replace those slots with setting "3 mistakes", "what changed", rainy-day plans or one-place food/shopping.
- Niseko-only prep (ski rental 235 on IG; FB 111–124 is just the flat test).
- FB text posts with a link (fb-isetan-2: 3 views final). Next text post = E66 or E68 below, no link.
Next experiments (30 Dec)
- E68 (FB text/photo, 3rd source for the same frame today: Rachael Learns the World "choosing when to visit Japan in 2027? start with the weeks to avoid" 605 / 19 / 95, Hey Dr Nic "dates to avoid in Japan 2027, save before you book flights" 110 / 7 / 14, Toida's 2027 calendar 398 / 21 / 164): this upgrades E66 — run it on 31 Dec or 1 Jan as "Japan 2027: the weeks to avoid (and the quiet weeks right after them)", one image + one line per period, "Save this before you book flights" close, no link, 18:00–21:00 MYT. Dates only from official sources checked that day. Key metric = shares at 7 days.
- E69 (Reels, from Hokkaido Local Guide "you can miss Otaru's best night by arriving too early" 31 → 321 / 5 / 25 in a day): "Arriving at <place> too early ruins it" — one clock time (lights on / sunset / last ropeway) + the right arrival time, second person. Otaru or Hakodate first. 1 Reel; judge at 48 h v the "3 mistakes" median.
Do more (29 Dec update first)
- "3 mistakes tourists make at/on <setting>": 6 of 6 ≥ 1,300 with 10.5–16 s watch (Tokyo trains 1,597, conveyor sushi 1,425 at 6 h). Next settings: onsen changing room, subway ticket gate, airport limousine bus, hotel check-in, izakaya (signal 83). Keep it to ~2 a day so it doesn't wear out.
- Shopping/food in ONE place with a reason to save (Osaka gifts: 2 food halls 1 stop apart, 32 saves in 9.5 h; Shibuya deli after 8 pm 44 saves).
- FB: cross-post the day's IG winners to FB in the 18:00–23:00 MYT slot — today none of the 3 winners got an FB copy while 2 sinkers did.
Do less (29 Dec)
- A-or-B / "is it worth it?" choices with no pain or cost to avoid (Dotonbori boat, Shibuya Sky alternative, Kusatsu bus, Umeda v Harukas, Shinjuku food tour: 204–275, 4–6 s watch; signal 84, re-judge 30 Dec).
- FB practical-with-link text posts (fb-isetan-2 1 view at 7 h; 3rd in a row ≤ 15). Use E61/E62/E64/E66 no-link formats instead.
Next experiments (29 Dec)
- E66 (FB text/photo, from Toida Japan Travel "planning a 2027 Japan trip? save this calendar" 398 / 21 / 164 shares and DocSammy Travels' "8-day Sapporo & Hokkaido complete itinerary" 67 / 3 / 79 shares = shares ≥ reactions on both): ONE image "Japan 2027 at a glance: the busy weeks to avoid" (New Year 1–3 Jan, Chinese New Year week, sakura window, Golden Week, Obon, autumn leaves; one line each), close "Save this for your planning", no link, 18:00–21:00 MYT. Dates only from official sources checked that day. Key metric = shares at 7 days v our best text post (Miyajima 20 views).
- E67 (FB Reels distribution): for 5 days, every IG Reel with ≥ 1,300 reach at 20 h gets an FB copy in the next 18:00–23:00 MYT slot (re-cut caption line 1 in second person per E61). Compare FB plays and FB follows/day v this week's 3-a-day baseline (130–250 plays, +0–2 follows).
Do more (28 Dec update first)
- "3 mistakes tourists make at <setting>": 4 of 4 now ≥ 1,300 with ≥ 10.5 s watch (convenience store 15.4 s). Next: subway ticket gate, onsen changing room, airport limousine bus, hotel check-in (signal 79).
- Rule/customs facts with a real cost (what you can't bring in, what gets taken on the way out): 51 shares in 19 h (signal 82). Official sources only.
- Clock-time money in one place (Shibuya deli cheaper after 8 pm: 44 saves).
Do less (28 Dec)
- Food price/timing with no pain ("Old Tokyo sweets under ¥1,200" 527, "Fukuoka ramen at breakfast" 533).
- FB text posts with 2 links + "guess the answer" (fb-inari-2: 1 view at 7 h). If text posts stay, use the E61/E62/E64 no-link formats.
- Don't judge Reels under 20 h (signal 81).
Next experiments (28 Dec)
- E64 (FB text, from Tokyo Cheapo's first 2027 sakura forecast 1.1K / 59 / 282 shares ≈ 50× its usual): "2027 cherry blossom: the first forecast dates" — line 1 = the date range, 4 cities one line each (Tokyo, Kyoto, Osaka, Sapporo), "it's only the first forecast, it moves" line, question close ("Which city are you aiming for?"), photo, no link, 18:00–21:00 MYT. Dates ONLY from the official forecaster's page checked that day. Judge shares at 48 h v our best text post (Miyajima 20 views).
- E65 (Reels, from JapanTravel "we got off the bullet train one stop before Kanazawa" 532 / 20 ≈ 2–3× its usual, and @japan_walker_ Etajima "looks like an anime" 229K ≈ 2.5× = 2nd "looks like" hit after Fukushu-en, see E58): "Get off one stop early: <station> before <famous city>" — what's there, minutes saved/crowds avoided, same ticket. 1 Reel; judge at 48 h v P17 median.
Do more (27 Dec update first)
- "3 mistakes tourists make <on/at a setting every visitor uses>" (bullet train 2,344 / 69 saves; ryokan 1,126; restaurant 888 at 8 h): next = the subway ticket gate, the convenience store, the onsen changing room, the airport limousine bus (signal 79).
- P17 crowd contrast, but only in cities people already plan (Tokyo, Osaka, Kyoto, Sapporo, Fukuoka, Hiroshima): Fukuoka 4,286 / 180 saves.
- FB: keep ~4 FB Reel copies a day; 3 of 3 got a test today (signal 75, day 3).
Do less (27 Dec)
- Prep tips with no place (eSIM 168 / 3.7 s, "skip the research" 356) and A-or-B logistics without a cost (snow day train or bus 187).
- Smaller cities in the skip-3 frame (Kanazawa 188, Okinawa 406) until a big-city version of the same idea wins.
Next experiments (27 Dec)
- E62 (FB text/photo, from Toida Japan Travel "Tokyo by area" 1.8K / 28 / 197 shares v the same page's repost 68): ONE map-card image "Osaka by area: where each one is for" (5 areas, one line each + nearest station), short text, question close ("Which one is your base?"), no link, 18:00–21:00 MYT. Judge shares at 7 days v our best text post (Miyajima 20 views).
- E63 (Reels, from @maynardinmotion: "Tokyo gets 8 cm of snow a year, <city> gets 567" 9,295 ≈ 3× his usual, 2nd number-contrast hit after 38.8K on 16 Dec): number-contrast hook with our footage — "Tokyo gets ~1 snow day, Sapporo ~X" or "Kyoto's sunset 16:50, Sapporo's 16:00" — on-screen number by second 2, how to get there in caption line 2. 1 Reel; judge at 48 h v the "don't" Reels.
Do more (26 Dec update first)
- P17 crowd contrast keeps carrying the account: Fukuoka skip-3 3,887 / 169 saves at 26 h, Tokyo half days 1,904 / 43 saves, Nara 1,489. Keep 1–2 a day, big or famous cities first (Kanazawa slow start, signal 78).
- "Don't" with one real moment + a cost (bus boarding, card in yen, the pub's table charge): 1,376–2,310 with 12–13 s watch (signal 77).
- Order-of-day with a clock time (Otaru dark by 4 pm → ropeway first: 31 saves / 16 shares).
Do less (26 Dec)
- Hooks that answer "yes, it's fine" (Kinosaki tattoos 483 / 4.5 s): no risk, no reason to watch.
- FB text posts as reach tools: 3–11 views again (P2). Keep them few and use the slot for Reels.
Next experiments (26 Dec)
- E60 (Reels, from @japan.explores DhZoLKON_JW 64.3K ≈ 2.7× its usual, 315 shares: a train POV "the next station is… <4 famous stops> on one line"): "Next station: <name>. Get off here for <one thing>" — 3–4 stops on ONE line (Osaka Loop Line, Yamanote, Sapporo Namboku), one job per stop, train-door/station-sign footage we can license, 25–30 s. This is our brand in one format. 1 Reel; compare 48 h reach/saves/shares with the P17 median.
- E61 (FB text, from Hokkaido Local Guide "you're crossing <city> the hard way" 50 → 252 / 7 / 30 in a day): "You're doing <route> the hard way" — one route visitors overpay or overtime (e.g. Kansai Airport → Kyoto, Tokyo Station → Asakusa), the easy way in 3 lines with time + fare, a question close, no link, photo, 18:00–21:00 MYT. Judge views/shares at 48 h v the best text post of the week (fb-deer-1, 11 views).
Do more (25 Dec update first)
- CROWD CONTRAST is now PATTERN P17 (5 v 11, ≥ 48 h; Tokyo markets 16,324 = best Reel ever). Keep 1–2 a day, a new city each (Sapporo edition 2,127 / 33 shares; Fukuoka 980 in 2.3 h), own places and own footage.
- Place-specific "don't" with a real-life situation (Taxi door 1,526 / 204 FB; Dotonbori strangers 1,006).
- FB: keep the FB copies at ~4 a day — today 3 of 4 got tested even in the daytime (signal 75, n = 1 day).
Do less (25 Dec)
- Rule / booking / tour hooks with no place pain (Fuji tour 5th Station 157, Tokyo tickets 207, passport 344).
- FB text posts that only list opening hours (Todaiji 4 views).
Next experiments (25 Dec)
- E58 (Reels, from @japan_walker_ Fukushu-en 496K ≈ 5× its usual: "a temple in Okinawa that looks like it's in China"): "This is in Japan? <place> looks like <other country>" + station + how long from the big city, own facts and footage. 1 Reel; compare 48 h reach/saves with the P17 median.
- E59 (FB text, from Rachael Learns the World 393 / 14 / 65 and Japan Cheapo 524 / 63 (24 Dec), Japan Rail Pass month-by-month 480 / 124 shares (23 Dec)): "Japan in 2027: the weeks to AVOID" — dates in line 1 (New Year 29 Dec–3 Jan, Golden Week, Obon), 1 line why each, no link in the body, photo, 18:00–21:00 MYT, before 31 Dec. Own dates checked on official calendars. Judge views/shares at 48 h v the place cards (max 20 views).
Do more (24 Dec update first)
- CROWD CONTRAST stays #1 (Tokyo markets skip-3 → 13,049 / 670 saves; Kyoto buses and Kuromon climbed overnight to 1,933 / 1,503 with the highest save rates of the week). Keep 1–2 a day, one city each, own places and footage, and post the FB copy 16:00–01:30 MYT (Osaka night views at 01:19 = best FB Reel of the day, 186).
- A weather/daylight SWING with a consequence ("Tokyo in February? Snow, then 20°C" 1,732 / 14 shares / 12.0 s, best new Reel of the day; "dark by 4:30 pm" 30 shares yesterday).
Do less (24 Dec)
- "Go on a weekday" / "land on the 15th" dated tips with no pain (170, 258).
- FB copies 02:30–15:00 MYT: 2 of 2 at 0–1 again (7th day; Onsen 07:35 got 1 play while it did 1,225 on IG).
- FB text posts that copy a Reel topic (gift boxes / tax-free 1 view, NYE Osaka 3): still no reach.
Next experiments (24 Dec)
- E56 (Reels, from @mainichilatte 1.8M views on a free character footbath, ~100× her usual, and her free stamp rally 523K): FREE + hands-on + exact opening hours + travel time from a big city + 1 "bring this" tip, all in caption/screen. 1 Reel on a free hands-on spot we can document with our own facts (official page checked); compare 48 h reach/saves with the crowd-contrast median.
- E57 (FB text, from HLG late-flight stranding 70 → 466 / 12 / 61 in a day and "wrong part of Sapporo for shopping" 1.3K / 172 shares): a CROWD-CONTRAST text post in our own words ("<famous market> packed? <N> places locals use" + 3 lines with the place and why), photo, no link, 18:00–21:00 MYT. First time our best Reel format is tried as a text post; judge views/shares at 48 h v the place cards (max 20 views).
Do more (23 Dec update first)
- CROWD CONTRAST in one city, every day for 1 week: "Packed vs worth it: <city/topic>" and "<famous place> too crowded? N places locals use" (Osaka edition 10,321 / 567 saves; Tokyo markets skip-3 2,840 / 131 saves in 7.7 h). Own places and footage each time (Ling's 22 Dec rule). Next: Sapporo, Kyoto temples, Hakone, Nara (one per day, not two of the same city back to back).
- Timely daylight/weather facts with a consequence ("dark by 4:30 pm" 30 shares). Pair with a city: "Sapporo: sunset 4:0x in January, plan museums after".
Do less (23 Dec)
- Money picks for one attraction or pass (theatre, Beer Museum glass, Amazing Pass, Kyoto bus pass: 313–554). Keep money hooks for trip-level choices (airport, intercity train v bus, length of stay).
- Dated shopping hooks without a city pain ("Tokyo New Year sales? Go on January 2" 165).
- FB copies 02:30–15:00 MYT: 9 of 9 at 0–1 again (6th day; today it threw away Tokyo markets and Winter dark by 4:30). If the FB copy can't move, skip the FB copy for daytime Reels and re-post the IG winner at 18:00–21:00 MYT the next evening.
Next experiments (23 Dec)
- E54 (Reels, from @tabimawari 20.1K "a day trip from Kyoto that isn't Nara or Osaka"): "Day trip from <city> that isn't <the 2 famous ones>" — 1 Reel (Sapporo: not Otaru or Asahikawa; or Osaka: not Kyoto or Nara), own places; compare 24 h reach/saves with the Packed vs worth it series.
- E55 (FB text, from HLG airport-overnight 70 / 15 shares in < 1 day, power bank 20 → 224 / 48 shares in a day, sunset time 29 → 140): "<exact clock time> + what it means for your plan" in line 1, photo, no link in the body, posted 18:00–21:00 MYT (e.g. "New Chitose: international terminal closes at <time> — where to wait for a 06:00 flight"). Own facts only, checked on the official site before writing.
Do more (22 Dec update first)
- "PACKED vs WORTH IT" in one city (Tokyo edition 1,608 / 49 saves in 6 h = best of the day; crowd-contrast is already a competitor PATTERN). Early signal, n = 1: judge the Osaka edition at 24–48 h before making a Sapporo edition.
- Hokkaido choice + activity Reels still carry the day (Asahikawa train or bus 1,258 / 25 saves; Ice fishing 20 shares; Miso ramen now 2,425 / 65 saves).
- Same-day FIRST SNOW / weather post (keiko.mtfuji "today the Fuji area got its first snow: 3 things you need to know" 416 likes / 199 shares; with japan_walker_ and the FB page "Japanese" that is 3 accounts → pattern in COMPETITORS). We missed Fuji's first snow on 20 Dec; E49 stands, trigger = first snow anywhere tourists go (Fuji 5 Lakes, Kyoto, Tokyo).
Do less (22 Dec)
- Shopping / gifts / tour-logistics hooks without a pain or a city choice (1,599 designer pieces 189, Tokyo Station gifts 177, Fuji pick-up time 294, tax-free kiosk 305). 4 of 4 under 310 today; with 21 Dec's food-hall 215 that is 5 → early signal, not yet a pattern (topics share stock footage).
- FB copies 02:30–15:00 MYT: 7 of 7 at 0–1 again (5th day).
Next experiments (22 Dec)
- RULE (Ling 22 Dec: "do it, but not with the same content"): E49, E52 and E53 go ahead, but every post must be our own new content. Don't reuse a competitor's facts, list or wording (keiko.mtfuji's first-snow 3 points, the Japanese / Let's Explore / Niño January posts = format only). Don't repeat our own earlier posts: each "Packed vs worth it" city gets its own places and its own footage, nothing carried over from the Tokyo edition, and E53 must not repeat the E47 New Year calendar or the 'what to wear' Reels.
- E52 (Reels, from today's winner): "Packed vs worth it: <city>" series — Osaka (posted 19:51) and one Sapporo edition; compare 24 h reach/saves with the same week's choice Reels (median ~1,250). Post the FB copy 16:00–20:00 MYT only (the Tokyo edition got 0 on FB at 14:16).
- E53 (FB text, from the page "Japanese" month-by-month 385 / 51 / 152 shares v ~25 usual, Let's Explore "Japan in January: wrong clothes is half the problem" 86 / 99 comments, Niño "10 things I wish I knew before Osaka in January" 603 / 102 shares): a "TOKYO IN JANUARY: what's closed 1–3 Jan + what to wear" photo post with dates in line 1, no link in the body, 18:00–21:00 MYT, before 28 Dec (merges with E47). Judge shares at 48 h v the place cards (max 7 views).
Do more (21 Dec update first)
- FOOD + exactly 2 named places in a Hokkaido city (Miso ramen 1,727 / 51 saves in 9.5 h; Daimaru sushi now 75 shares). Next: soup curry, Hakodate ramen, Otaru sushi street — 2 places each, with a day or an hour if the guide has one.
- Judge "Otaru day trip"-type Reels at 24 h, not at 1 h: 3 → 1,567 / 27 shares overnight.
Do less (21 Dec)
- Sequels of a winner the next day ("4 more things cheaper" 619 v the original 2,022, n = 1). Space them ≥ 5 days apart or change the angle.
- Kansai "2 days or N?" choice Reels for now (Osaka 574, Kyoto 642 v 1,659–2,904 for Hokkaido/Tokyo; early signal, 2 v 3+).
- Lead-magnet FB posts ("FREE DOWNLOAD…"): 0 views; selling/lead magnet is the lowest format on 6 competitor accounts too.
- FB copies between 02:30 and 15:00 MYT: 4th day, 5 of 5 at 0–2 today.
Next experiments (21 Dec)
- E51 (Reels + FB text, from Hokkaido Local Guide "Landing in Sapporo at night? the last train leaves at <exact time>" 102 / 11 / 7 and "Your Sapporo day ends at <exact sunset time> tomorrow" new): an EXACT CLOCK TIME in line 1 (last train, sunset, last ferry, shop closing). Make 2 Reels outside Hokkaido (Kansai Airport last train to Kyoto; Miyajima last ferry in winter) with the time from the official timetable on screen in second 0. Compare 48 h reach/saves with the same week's choice Reels.
- E47 moves UP: HLG's dated family calendar ("wrong days for kids over New Year") climbed 55 → 323 reactions / 55 shares in 3 days = its most-shared text post. Write ours for Tokyo or Osaka now (before 28 Dec, it expires), evening slot.
Do more (20 Dec update first)
- "DON'T" + place + one wrong choice in line 1 (signal 66, E43 first result): "Landing at New Chitose? Don't take a taxi" 2,164 in 8 h = best of the day. Next: Kansai Airport ("don't take a taxi to Namba"), Haneda late, Shin-Osaka ("don't change at Osaka Station"). Only where the guide proves it.
- DAY + PLACE food answers (Daimaru sushi "on a Thursday" 39 shares, Tsukiji right day earlier): a weekday or hour in the hook.
- Late climbers: judge 19 Dec winners at 48 h before copying (Osaka what to wear 481 → 1,961, 16.6 s).
Do less (20 Dec)
- Process hooks with no pain and no number ("how to see it in one day", "3 steps to stay after dark": 187 / 206, 4.5 s).
- FB copies of Reels between 02:30 and 15:00 MYT (9 of 9 at 0–6 today).
- FB captions that don't match the IG one: "5 products way cheaper in Japan than International" (typo-like wording) — keep the IG wording.
Next experiments (20 Dec)
- E49 (Reels + FB text, from @japan_walker_ "very rare heavy snowfall in Tokyo" 100K in < 1 day + the FB page "Japanese" "snow possible across Tokyo this weekend" ~1K / 31 / 191 v ~25 usual): RARE WEATHER IN A BIG CITY = same-day practical post: "Snow in Tokyo today: 3 things that change" (trains, shoes, where it looks best), facts from JR East / JMA only, our own or licensed footage only. Post within 24 h of the snow, 16:00–21:00 MYT; compare FB views and shares with the place cards (max 25).
- E50 (FB text, from Luisa Oliver's Hokkaido 7-day itinerary 37 / 66 v her usual ~8 / 2 / 4, and DocSammy's 8-day Sapporo itinerary 67 / 3 / 79 shares): a full N-day plan by station with ¥ per day as a photo post, no selling. Make 1 for Osaka in winter (4 days), post 18:00–21:00 MYT, judge shares at 48 h v the place cards.
Do more (19 Dec update first)
- "PICK ONE OF 3" planning choices for Hokkaido winter (signal 65): how many days (2,237), which weeks (878 at 2 h). Next: "Sapporo or Niseko as your base? 3 kinds of trip", "Hakodate: 1 night or 2?", "Otaru: day trip or stay the night?".
- "WHAT CHANGED" (signal 63, 6,053 and climbing): judge at 48 h (E46). Next outside Hokkaido: tax-free shopping since 1 Nov 2026 with ONE mistake in line 1 (the direct competitor's version is now 158 / 7 / 15 on FB, still climbing).
- Always a CITY in a dated hook (signal 64 + P9): "New Year in Tokyo: 3 trains that change", not "New Year bullet train".
Do less (19 Dec)
- Spring/summer plan-ahead and "one free day in <city>" Reels (now P15).
- Japan-wide hooks with no station or city (New Year bullet train 416).
Next experiments (19 Dec)
- E47 (FB text, from Hokkaido Local Guide "you're bringing your kids on the wrong days" 55 → 291 / 2 / 47 in one day = its best text post of the week, ~5× its usual on shares): a DATED family calendar — line 1 = "<city> with kids over New Year? These days are closed", line 2 = 3 dates with what is open. Write it for Osaka or Tokyo (Hokkaido is theirs), our calm tone, no selling. Post in the 18:00–21:00 MYT window and compare 48 h views and shares with the place cards (max 25 views).
- E48 (Reels, from @maynardinmotion "Skip <famous city>'s temples. <snow town>'s are buried in snow" 2,803 ≈ 2× his recent median, 4th contrast hit for him): the contrast hook works when the second place is shown IN SNOW from frame 1. For our next contrast Reel use a winter visual only Hokkaido has (snowed-in shrine, frozen lake) and a measurable reason by second 5 (E40). Ling's wording rule stays.
Do more (18 Dec update first)
- "WHAT CHANGED THIS YEAR" Reels (signal 59, 3 of 3, best follows): next ones outside Hokkaido to test it — Japan tax-free shopping since 1 Nov 2026 (lead with ONE mistake + its cost, Hokkaido Local Guide's version climbed from 15 to 102 reactions in a day), Tokyo or Osaka station/fare changes from the official source.
- AIRPORT "do this before/after" (signal 61): Haneda before security, Kansai late arrival, Narita last train.
Do less (18 Dec)
- Plan-ahead spring/summer lists and "one free day in <city>" until signal 60 is judged on 20 Dec (7 of 7 low).
- Posting FB Reels between 02:30 and 15:30 MYT at today's volume (signal 58): 2 days, 15 of 15 in that window at 0–7 views.
Next experiments (18 Dec)
- E45 (FB text, from Hokkaido Local Guide "You're getting to Sapporo airport wrong" 619 / 42 / 37): line 1 = the reader's money mistake on ONE route, line 2 = the number that proves it for a family or a group (e.g. per-person fare × 4 vs one flat price), then the honest choice for each case. No selling in line 1. Post 1 on our page in the 19:00–22:00 MYT window and compare 48 h views with the place cards.
- E46 (Reels, judge timing): for rule-change / "what changed" Reels, judge at 48 h, not the same evening — HLG's tax-free post went 15 → 102 reactions overnight; our Beer Museum went 4,010 → 9,634. Log 24 h and 48 h reach for every new one.
Do more (17 Dec update first)
- FOLLOWERS: one big station or airport Reel a day (P13). Next: Osaka Station again from a new angle, Shin-Osaka, Haneda or Narita, Hakata, Kansai Airport late arrival. Osaka station and Osaka↔Kyoto Reels convert at 4.5–6.1 per 1,000 although their reach is lower than Hokkaido's.
- REACH: "does it still work / what changed" (signal 55), official source only. Next: Japan's tax-refund change since 1 Nov 2026 (two competitor pages ran it this week with little response: 15 and 4 reactions, so lead with ONE mistake, not "the rules").
- Topic to check on the official site first: paying for Sapporo's subway by tapping a credit card, with a daily cap (the competitor's version got 131 reactions on FB and 6.0K views on IG, its best of the last 4 days there).
Do less (17 Dec)
- "One free day in <big city>" without a concrete problem (Osaka 192, Tokyo 184).
- Reading Facebook visits in Cloudflare as readers (0 s in GA4, the same number on every new guide).
Next experiments (17 Dec)
- E43 (Reels, from Hokkaido Local Guide): first words name the viewer's mistake and the place ("You're <doing X> in the wrong place in <city>"), in the middle of the frame from second 0; the right answer follows by second 3. Only where it is true and our guide proves it, friendly tone, real footage. Make 2 (one Sapporo, one Osaka station) and compare at 48 h with normal hooks of the same days: IG reach, follows per 1,000, FB views.
- E44 (FB, caption only, our posting times stay as Ling set them): for 3 FB Reels cut the caption to 2–3 lines + the guide link, photo credits at the very end. Compare FB views at 48 h with the normal long caption.
- PROPOSAL FOR LING, DO NOT START: 3 FB Reels a day instead of 13 for 5 days (signals 53 + 54). This changes his 14 Dec decision, so it waits for his yes.
Do more (16 Dec update first)
- CHANGED RULE/PRICE Reels (signal 49): one thing people still get wrong + what to do now, official source only. Test it outside Hokkaido: Japan's tax-refund system since 1 Nov 2026 is the obvious one (also strong on FB).
- PRACTICAL WINTER keeps earning shares and the best FB watch time (ice, what to wear). Next: heat packs, dark by 4 pm in Sapporo, shoes.
- One Hokkaido place + a time saving in the hook ("3 tips that save you an hour", Moiwa 1,942 / 77 saves).
Do less (16 Dec)
- Kyoto how-to Reels (P12): the answer belongs on the guide page.
- Judging daytime Reels the same evening: 5 of 5 gained 640–1,200 overnight.
Next experiments (16 Dec)
- E40 (Reels, for the new contrast slot; from @maynardinmotion, 226 followers: "Skip Hokkaido. Aomori gets more snow" 38.8K ≈ 18× its usual, v "Skip Fushimi Inari. Aomori has torii in snow" 4.1K ≈ 2×): the contrast hook carries ONE MEASURABLE reason (a number, minutes, yen), shown on screen by second 5. Ling's wording rule stays: never call X bad, X remains the fine second choice. Make 2 with a number and compare with the old contrast Reels without one (Shibuya Sky 206, Kiyomizu 305, Kuromon 1,452). Judge at 48 h on reach and shares. Caveat: his "3 hours from Tokyo, this is Aomori" got 39.6K with no contrast, so topic may explain much of it.
- E41 (Reels, from @keiko.mtfuji: "3 things before <place> in <month>" 198K, October tips 185K, January "read this first" 48K v a ~19K median): put the MONTH in the hook. "Sapporo in February: 3 things to know" v the same frame with "this winter". Key metric: saves at 48 h.
- E42 (FB, from Let's Explore and DiTour): first line names the cost or the moment of ONE mistake ("¥1,000", "on day 2"), and line 2 gives the answer, no teasing. Put it in a FB Reel caption (text posts get no reach, P2).
Do more (15 Dec update first)
- PRACTICAL WINTER SERIES (already Ling's rule, ~1 in 3): what to wear keeps climbing (4,173 / 98 shares). Best next from the PLAYBOOK list: Tokyo what to wear + dark by 4:30 pm, heat packs: where to buy and how to use, 3 things to pack.
- Tokyo day/hour/price answers (now P11) and Osaka one-place "3 tips" (Umeda Sky 18.6 s watch) between the Hokkaido Reels.
- Normal v3 with the topic and the gain in line 1; empty-list opening is fine (2,988).
- Booking goal: Reels whose guide leads to a day tour (sapporo-winter-day-trips-to-book: 5 key events from 3 sessions on 14 Dec).
Do less (15 Dec)
- Screen-recording Reels (P10) and external list-overlay videos (signal 45; already stopped by Ling).
- "Which one would you…?" hooks: 4 more misses or half-misses (233–731).
- NOTE: older lines below that say "move FB copies to the evening" are OVERRULED (Ling 14 Dec: keep daytime FB posting).
Next experiments (15 Dec)
- E38 (Reels, from @nomadishclub / @japan.pocket.guide / FB Let's Explore, who all correct "one winter wardrobe for all Japan"): "Tokyo and Sapporo in one trip: what changes in your suitcase", 2 columns, real January temperatures from JMA, 3 items. Key metric: shares ÷ likes (what to wear = 1.15).
- E39 (FB, from Let's Explore packing card 265 shares, Hokkaido itinerary posts 66–86 shares on tiny reactions): ONE reference-card post (our own calm design, "what to wear in Japan in January, city by city", everything on the image, no link). Compare shares with our text posts at 7 days. Expect little until the Page has reach (P2).
Do more (14 Dec update first)
- Hokkaido winter PRACTICAL answers that people forward: "what to wear at −7°C" 2,855 / 74 shares, "3 snow activities, no skiing needed" 2,587, "Otaru with kids: the aquarium plan" 2,573 / 73 saves. Next: "Sapporo Snow Festival: what to wear at night", "Niseko: what to pack (and rent there)", "Hakodate in winter: shoes that won't slip", "Tokyo in late December: what to wear".
- Keep Tokyo money/time answers (signal 38): Tsukiji 3,560 / 108 saves at 45 h; Suica/¥2,000 pass 2,110 final. → If Tsukiji holds ≥ 3,000 tomorrow (≥ 48 h) signal 38 becomes a pattern (3 v 3).
- When the hook is a question, the answer must be promised in the same line ("…? Plan it like this", "…? Do this"), never "which one are you picking?".
- FB: move every FB copy to 18:00–01:30 MYT (2 of 2 daytime stuck again today). Re-run on FB in the evening: Otaru with kids (5 FB plays, 2,573 IG), Tsukiji (4 FB, 3,560 IG), Seafood breakfast (5 FB, 4,848 IG).
Do less (14 Dec)
- Audience-poll hooks without an answer ("which ride are you picking?" 187 / 4.5 s).
- Publishing without checking second 0–2: Asahiyama Zoo 2.9 s and Ningle Terrace 3.1 s average watch at 2–4 h (signal 40 may be back) — Reels producer: compare their first frame with "what to wear".
Do more (13 Dec update first)
- TOKYO practical money/time answers (signal 38): "Tsukiji: the right day and hour" 2,627 / 74 saves, "Suica or the ¥2,000 subway pass?" 1,995 / 14.9 s. Next: "Toyosu tuna auction: the right day and hour", "Tokyo Metro 24/48/72 h pass: when it pays off", "Haneda or Narita for your hotel area?", "Shinjuku Gyoen: the closed day that catches people".
- Keep the Hokkaido winners (P8, food choice, rail pass 5,224 / 182 saves): Hakodate morning market vs Nijo, Sapporo subway day pass, Otaru sushi street.
- FB: EVERY daytime Reel's FB copy goes out 18:00–01:30 MYT (8 of 8 stuck on 12–13 Dec in 07:35–14:20). Evening re-runs on FB: Tsukiji (2 plays), Seafood breakfast (4), Niseko 3 things (7), Osaka Station→airport (never posted).
- Each Reel names ONE guide page (caption line 2 + end card + /links): CF top paths = the day's Reels again (snow monkeys 6, Tokyo markets 5, last train 4).
Do less (13 Dec)
- Planner / "plan it in a minute" promo hooks: 2 of 2 at ~160 reach / < 2 s watch → planner in end card, caption and /links only.
- Diary "<place> stops we loved" (Furano made again 13 Dec: 150 at 2 h, 4.2 s; first try 202) → STOP this frame.
- Reels team: before publishing, check second 0–2 of each render (5 in a row at 1.7–2.8 s watch, signal 40).
Do more (12 Dec update first)
- Hokkaido FOOD CHOICE and Hokkaido money answers: "Seafood breakfast: which market to pick" 4,127 / 224 saves; "Hokkaido by train: when the ¥11,000 pass pays off" 3,601 / 115 saves / 25 comments. Next: "Hakodate morning market or Nijo?", "Sapporo subway day pass: when it pays off", "Otaru sushi street: which counter to pick", "JR Hokkaido pass or bus to Furano?".
- CROWD-CONTRAST lists for food markets ("Kuromon too crowded? 3 markets instead" 1,505 / 13.4 s, re-cut of 1 Dec). Next: "Nishiki too crowded? 3 Kyoto markets instead", "Tsukiji outer market too crowded? …".
- FB: cross-post ONLY 16:00–08:00 MYT (4 of 4 stuck today in 07:40–14:14). Re-run on FB in the evening: Seafood breakfast (3 FB plays, 4,127 IG), Niseko, Osaka Station to the airport.
Do less (12 Dec)
- Promo hooks for our own products ("We built a free trip planner" 150 / 1.7 s; FB 0) → keep the planner in end card, first comment, bio and the /links page (CF /links 17 visits, /plan/hokkaido-winter 9).
- Non-Hokkaido pass/price questions this week (Hakone Freepass 180, Kobe beef "lunch or dinner?" 172): pair a price with a Hokkaido/station problem, or with a big city station.
- Famous-sight Reels without a specific traveller pain (Himeji 164, Senso-ji 145 at 8–10 h, young — confirm tomorrow).
Do more (11 Dec update first)
- Big STATION / AIRPORT + one job: "Osaka Station to the airport: the easy way" 2,572 / 109 saves, "Sapporo Station: 3 dinners close to the gates" 2,480, New Chitose 12,250. Next: Kyoto Station to KIX, Shinjuku to Narita/Haneda, Hakata to Fukuoka Airport, Sapporo Station breakfast near the gates, Hakodate Station morning market.
- Hokkaido winter one-place "3 things/tips" (now P8) and Hokkaido food CHOICE ("which market to pick" 1,980 / 102 saves in 6 h). Next: Hakodate morning market vs Nijo, Otaru sushi street, Asahikawa ramen.
- "Question? Do this" hooks (penguin, lamb, Nara, Dotonbori), never with "book".
- FB: cross-post EVERY Reel 16:00–08:00 MYT only (P4 hit the best IG starter today: Seafood breakfast 1 FB play at 14:11). Cross-post "Osaka Station to the airport" (skipped today) and the penguin walk again in the evening.
Do less (11 Dec)
- Booking verbs in hooks (7 of 7 < 610).
- Judging a Reel at 2–6 h: penguin (614 → 6,039) and Dotonbori (207 → 1,185) both took off overnight. Producers: wait 24 h before calling a miss.
- FB text posts as reach: 0–3 views again; 1 a day max.
Do more (10 Dec update first)
- HOKKAIDO "<one place>: 3 things to know" keeps winning (New Chitose Airport 8,826 / 21.6 s; Sapporo stay 1,653; "Don't ski? 3 ways" 2,626). Next: Hakodate, Noboribetsu, Biei/Asahikawa, Lake Shikotsu ice festival, Asahiyama Zoo penguin walk (as "3 things", not "plan it like this"), Sapporo Snow Festival 4–11 Feb.
- Airports + big stations as "3 things to know": New Chitose 8,826, Shinjuku 1,648, Ueno 1,374 (14.1 s). Next: Kansai Airport, Haneda, Narita, Hakodate airport, Osaka Station, Hakata.
- FB Reels: post the FB copy only 16:00–08:00 MYT (P4, again 2 of 3 daytime stuck today). First FB re-runs for the IG winners: Otaru winter, New Chitose Airport, Sapporo "wish I knew".
Do less (10 Dec)
- "Book this first" / "worth booking" hooks: whisky 116 (6 of 6 booking hooks < 610). Put booking on the page, not in the hook.
- Bare exit-number answer as the whole hook ("Exit 14 is the one you want" 207): give the problem first ("Dotonbori from Namba: 3 exits, 1 right one").
- FB text posts: still 0 views (P2). Keep them at the minimum; FB growth comes from Reels.
Do more (9 Dec update first)
- HOKKAIDO WINTER "3 things to know" for one place or one trip (Sapporo→Hakodate 2,063, Jozankei 1,770 in 8 h; Otaru now 12,561). Next: Noboribetsu, Asahikawa/Biei, Lake Shikotsu ice festival, Hakodate night view, Sapporo Snow Festival dates (4–11 Feb).
- PRICE-CHOICE in every A-to-B transport hook (now P7). Next: Kansai Airport→Namba, Narita→Ueno, Haneda→Shinjuku, Sapporo→Otaru, Hakodate airport→town.
- KYOTO only through the crowd-contrast angle ("Kyoto crowds: 3 smarter moves" 1,343 = first Kyoto > 1,000): try "Fushimi Inari: 3 smarter moves", "Arashiyama: 3 smarter moves".
- Station mistakes with the station name (Tokyo Station 1,341 / 48 saves in 21 h).
Do less (9 Dec)
- Generic "Japan <thing>: 3 mistakes" (onsen 592 / 4 saves) → always name a place ("Hakone onsen: 3 mistakes", "Beppu onsen: …").
- Diary framing "stops we loved" (Furano 202) and no-number "where locals eat" (217). Keep first-person only as "I wish I knew / I'd skip".
- Famous-sight "<sight>: 3 things to know" without a problem (Osaka Castle 386 at 9 h; Senso-ji, Shibuya Sky earlier).
FB BLOCKER (9 Dec, unchanged): 2 days with no FB Reel = 2 days at +0 followers. Text posts keep getting 0–1 views. Until the FB cross-post is rebuilt, the FB writer's time is better spent on FB-ready Reel captions (rule 2A/B hooks) for the backlog: Otaru winter, Sapporo "wish I knew", Sapporo→Hakodate, New Chitose, Jozankei.
Do more (8 Dec update first)
- HOKKAIDO WINTER one-place "3 tips before you go" (Otaru 7,364 / 323 saves / 301 shares = #1 ever). Next: Hakodate, Biei/Asahikawa, Noboribetsu, Lake Shikotsu ice festival, Sapporo Snow Festival (4–11 Feb). Same frame, one place each.
- First-person "3 things I wish I knew" framing on the best places (18.2 s watch). Try it on Osaka Station and Kyoto Station, not only Hokkaido.
- Keep price-choice transport (New Chitose 2,687 at 28 h, 3 of 3) and place-specific station mistakes.
Do less (8 Dec)
- GENERIC "Japan <thing>: 3 mistakes" (shrines 254, restaurants 760): name a station or city instead ("Kyoto shrines: …", "Shinjuku konbini: …").
- Cute/quirky news (sea otters 151, 2nd quirky news under 200 after AI word 166).
- FB text posts as a growth lever: 0–2 views each while no FB Reels run; they cost writing time for ~0 reach.
FB BLOCKER (8 Dec): with the FB Reel cross-post step disabled since 7 Dec 10:52, FB gets no new Reels and the Page went +0 today. Rebuilding the light FB cross-post workflow (decisions.md 7 Dec "to do") is now the single biggest FB lever; when it is back, post only 15:00–07:00 MYT (P4) and start with the IG winners Otaru winter, Sapporo "wish I knew", New Chitose.
Do more (7 Dec update first)
- PRICE-CHOICE transport "<A> to <B>: ¥X or ¥Y?" (3 of 3 hits; New Chitose 1,307 in 4 h). Next: Kansai Airport→Namba, Narita→Ueno, Hakata→Beppu, Sapporo→Otaru, Tokyo→Hakone, Kyoto→Nara.
- Station MISTAKES and city/food RULES (Sapporo Station 3,409 / 137 saves = #1 ever; Fukuoka yatai rules 1,361 in 9.5 h). Osaka/Sapporo/Fukuoka stations first.
- "Useful + surprising" news (cheap food, iconic train): Robin Hood 1,700 / 12.7 s.
Do less (7 Dec)
- "Things to book" / "worth booking" in the HOOK (5 of 5 under 610). Keep the activity pages, but lead the Reel with the place's practical angle ("Sapporo: 3 day trips by train, ¥X each") and leave booking to the page.
- Any FB cross-post 07:00–15:00 MYT: 3 of 4 stuck again today (22 of 30 since 1 Dec).
LING DECISION (24 Nov evening, permanent): Reels go to FAST + STRONG HOOK v4 (PLAYBOOK 3): 20–30 s, 50–70 words, hook in the first second with the answer, a new shot every 1.5–2.5 s.
Do more (6 Dec update first)
- MISTAKES at big stations: Osaka Station 1,842, Sapporo Station 1,862 in 9 h → next: Shin-Osaka, Umeda (Osaka vs Umeda), Hakata, Namba, Sapporo Odori/Susukino, New Chitose. Skip Kyoto and Tokyo-train money angles for now.
- PRICE-CHOICE transport hook "<A> to <B>: ¥X or ¥Y?" (2 of 2 at 1,500+; 14 s watch): Kansai Airport→Namba, Narita→Tokyo, Hakata→Beppu, Sapporo→Otaru, Tokyo→Hakone.
- Station "4 eats / breakfasts before <time>" (Tokyo Station breakfasts 1,695, Shin-Osaka 1,526, Umeda 1,520): Osaka Station, Hakata, Sapporo, Nagoya, Shinagawa.
Do less (6 Dec)
- Kyoto-topic Reels (4 of 4 under 300) until a Kyoto angle beats 500 — 1 test a week max.
- Quirky news Reels (AI word 166, Shuri 141); keep news only when it is iconic/emotional + practical (Doctor Yellow 1,510).
- ANY FB cross-post between 07:00 and 15:00 MYT (P4 now a pattern; 12:00–14:30 was 6 of 6 stuck).
Do more (3 Dec update)
- One-place PRACTICAL LISTs ("<area/city>: 5 things to know", "<city> food: 4 local rules"): Namba 1,288 / 68 saves, Fukuoka rules 996 in 8 h, both 13.5+ s watch. Do Umeda, Shinjuku, Kyoto Station area, Hakata, Sapporo Station next ("rules" framing for food: Osaka kushikatsu, Kyoto, Tokyo ramen tickets).
- Transport Reels: ALWAYS PACE B ("<A> to <B>: N ways", stacked list + pauses) — P5.
- Food LIST Reels on FB with the guide link: Nagoya 437 views / 7 clicks = our best FB→website item.
Do less (3 Dec)
- STOP viral reposts (P6, 3 of 3 at ~125 reach).
- Single-place scenic Reels without a list (Hokkaido lake 169 / 0 saves, Fuji sunset 134).
- FB cross-posts 07:00–15:00 MYT (11 of 14 stuck); also stop the duplicate FB posts (2 doubles on 3 Dec).
Do more (2 Dec update first)
- HOKKAIDO / snow "N things to know" Reels are now our 2 best Reels ever (Sapporo December 2,225 reach / 36 shares; Otaru 2,036 / 81 saves; 14.6–14.9 s watch). Make at least 1 a day this week (Hakodate, Biei/Asahikawa, Noboribetsu, Lake Shikotsu is queued, Sapporo Snow Festival dates, Niseko without skiing).
- "<A> to <B>: N ways" transport LISTs (PACE B style): 3 of 3 pairs beat the single-answer version; re-posting a winner works (KIX re-post 396 in 6 h).
- Food with a price on screen ("one dish + ¥ + where"): @kfclovesyou 6–7× her median with "<dish>, ¥880, 📍 <shop>" (2 Dec). Fits our "4 foods" LISTs — put the yen price on every pick.
- FB: cross-post Reels ONLY 15:00–07:00 MYT (E13 has not started; 2 Dec still had 07:38 and 10:44 posts, both 1 play).
Do less (2 Dec)
- Viral reposts of other creators' clips: 125 / 124 IG reach, stuck on FB. Pause after the 3rd (Keyakizaka, 3 Dec) unless it beats ~400.
- Single-place scenic Reels with no list (Fuji sunset 126).
Do more (1 Dec update first)
- Winter/Hokkaido "N things to know" Reels: Otaru 1,189 reach / 39 saves / 14 s watch in 16 h; Sapporo December 13.7 s. Make 2 more this week (Hakodate, Asahikawa/Biei, Noboribetsu, Sapporo snow festival dates).
- "Everyone goes to X. Go here instead": keep; IG Kuromon 1,440 / 39 saves, FB Shibuya Sky 2,025 (best FB item ever, still growing).
- Cross-post Reels to FB in the evening/night slots (15:00–07:00 MYT) until E13 says otherwise: stuck rate 2/17 vs 6/10.
- Station-inside lists: "N things inside <station>" with "inside / outside the ticket gates" on each pick (JapanTravel × Tokyo Station City vegan spots Reel 42K ≈ 3×). Our niche exactly → E14.
Do more (30 Nov update first)
- FB: "Everyone goes to X. Go here instead" CONTRAST Reels: 1,075 FB views (5× usual), our best FB item and the likely source of today's +1 follower. Make 2 more contrast-pair Reels this week (Kyoto, Sapporo) and post them to FB too.
- Christmas LIST Reels keep winning on IG: cake 1,345 in 16 h, chicken 950 in 9.5 h (both "N things / N picks" + Christmas). Keep LIST-first through 25 Dec.
- Station "rule nobody tells you" angle (japan-guide.com FB: crossing Tokyo Station on an IC card costs an admission fee = 996 reactions / 124 shares, ~25× its usual): we own this niche. See E11.
Do more (29 Nov update)
- LIST Reels ("N things to know", "N ways") + Christmas: our only repeatable 700–1,400 reach format (see 48 h review).
- CROWD-CONTRAST hooks ("away from the crowds", "expectation vs reality", "no 5 a.m. alarm", "no transfers"): today seen winning on 4 accounts (JapanTravel FB 28K + 1.2K; @tabimawari Kifune ~25×; @japan.explores crowd-reality repost ~5×). Combine with LIST: "Kyoto without the crowds: 3 places".
- Ling's real clips: yes on IG (918), but mute street audio for FB (stuck 4 and 2 plays).
- Problem-first hooks: name one specific annoyance or constraint (crowds, late nights, luggage, queues, closing times), then the fix (P1).
- Winter / Christmas / Hokkaido Reels through December, with dates and "free or paid?"-style answers in the hook (signals 1–2). Sapporo, Otaru, illuminations, Christmas markets first.
- "Crowd problem → quieter alternative" angle on Reels AND FB: now confirmed on 2 platforms at JapanTravel (FB 22.1K reactions; IG Reel 284K ≈ 16× usual).
- FREE things with a hands-on activity near Osaka/Kyoto (a competitor's free Katsuo-ji daruma stamp rally Reel = 292K, 4.5–16× usual on 2 accounts). We have fb-daruma / Minoh material: make a Reel of it.
- Put the save-worthy payoff in the first 3 s (saves track watch time on every Reel).
Do less
- (1 Dec) Single-place Christmas Reels with no list ("Near Tokyo: the biggest Christmas market" 122 / 0 saves; Christmas Eve Osaka 152 / 1 save) — keep the LIST angle even for one place ("<place>: 4 things to know").
- Famous-sight timing tips with no twist (Senso-ji ×2 at ~140).
- Plain "where to stay in <area>" Reels with no problem in the hook; generic "First time in X?" openers (keep ~1 in 5 as a control).
- FB: more text/photo posts will not grow the Page by themselves while it has 2 followers (P2). Keep the 70/30 queue running for the style test, but the growth lever on FB right now is Reels.
- Selling / sponsored / "comment KEYWORD" / AI-sounding "Unlock the best…" openers: lowest on every account checked (5 accounts now).
Next experiments
- E36 (Reels, NEW 14 Dec, from @japan.explores "<dish A> over <dish B>, I said what I said" opinion Reel 57K ≈ 2.2× its ~26K median, vs our own audience-poll miss "which ride are you picking?" 187): put OUR VERDICT in line 1 of A-or-B Reels — "Skytree or Tokyo Tower? We'd pick <X> (and pay less)" with the pick on screen in second 1 — vs the neutral "which one to pick" (Skytree 673 / 7.3 s at 9.5 h). Make 3 (Skytree/Tower, Nijo/Hakodate market, Suica/pass); compare reach, comments, watch at 48 h.
- E37 (Reels + FB, NEW 14 Dec, from our "what to wear at −7°C" 74 shares / 17.3 s IG and 191 plays / 7.9 s FB): a WHAT-TO-WEAR / WHAT-TO-PACK series for 3 cities in December (Tokyo, Osaka, Sapporo night festival), FB copy 19:00–23:00 MYT. Key metrics: IG shares and FB avg watch vs the other Reels of the same day.
- E34 (Reels, NEW 13 Dec, from our own Tsukiji 2,627 / 74 saves and japan-guide's Hikari unreserved-car change post 88 reactions / 15 shares / long comment thread): "<place>: the day it's closed and the hour it's best" — a TIME answer that prevents a wasted trip. Make 3: Toyosu (tuna viewing, closed days), Nishiki (closing time, closed days), Hakodate morning market (best early hour) — every day/hour from the official site, checked on the day. Judge at 24 h vs the 13 Dec median (~1,250).
- E35 (FB text, NEW 13 Dec, from FB-STYLE rule-change samples on 3 pages: japan-guide Hikari car change 15 shares + 2 long comment threads, Japan Travel Tips tax-refund FAQ 15 shares, Time Out fare news/hands-free gates = most comments of their week): "From <date>, <rule> changes at <station/line>: what it means for you" — one photo, the date in line 1, 3 short consequences, no link. 1 post this week (e.g. the Hikari unreserved-car change for Shin-Osaka/Kyoto users, rewritten from the official source, not from japan-guide). Judge at 7 days by comments + shares, not views.
- E20 VERDICT 13 Dec: IG → web is real but small (10–20 visits/day, not growing with followers) → replaced by weekly lever 2 (one guide per Reel).
- E32 (Reels, NEW 12 Dec, from @kfclovesyou "¥740 ≈ $4.60" one-meal Reel 67K ≈ 4× her median = 2nd price-line win on her account, and our own price-choice P7): YEN + HOME CURRENCY in line 1 of a station food Reel ("Sapporo Station: dinner for ¥1,100 (≈ US$7)"). Make 2 (Sapporo Station soup curry, Shin-Osaka kushikatsu); compare reach/saves with "Sapporo Station: 3 dinners" (3,054 / 106 saves) and "Osaka: 3 dishes" (1,234). Judge 48 h after posting.
- E33 (Reels, NEW 12 Dec, from @mainichilatte limited fandom week "POV: you're at <park> during <event>" 115K ≈ 12× and "<collab> is back" 36K ≈ 4×, both with ONE hard ticket rule in the caption — supports E21): "<limited thing> runs until <date>: the 1 rule to get in" for Sapporo Snow Festival (4–11 Feb 2027) and the Pokémon Center / Nintendo Museum lottery rule. Compare with the Hokkaido one-place lists (median ~2,000). Judge 48 h after posting.
- E20 status 12 Dec: CF l.instagram.com + instagram.com = 19 visits (11 Dec 14), /links 17 → judge tomorrow (13 Dec) as planned.
- E31 (Reels, NEW 11 Dec, from @japan.explores "The next station is… Osaka" montage 73.8K ≈ 3.5× its ~20K median, a train-announcement frame over city sights): "NEXT STOP: <station>" opener — on-screen announcement style "Next stop: Sapporo" + "3 things to know before you get off". Our brand name is literally this frame. Make 2 (Sapporo, Hakata); compare with the "<Station>: 3 things to know" median (~1,700). Judge 48 h after each.
- E30 STATUS 11 Dec: Time Out's Robin Hood store post grew 135 → 365 reactions / 23 comments / 46 shares (~10–30× its usual) → strongest FB text-post evidence this month; run the test this week (FB-only photo/video post 19:00–22:00 MYT: what · where · one price).
- E29 (Reels, NEW 10 Dec, from @colorcrrush "Japan winter itinerary + 2027 winter festival dates" ~100K likes / 62K saves-shares, and @aii.japan "take a screenshot and show it to the staff" pharmacy card 17K saves): SAVE-ME REFERENCE CARD: "Hokkaido winter festivals 2027: dates + nearest station" and "Show this to the staff: <ramen ticket machine / pharmacy / IC card top-up> phrases" — one 20 s Reel each, last frame is a readable card ("screenshot this"). Measure saves/reach vs our list average (~3%); win = saves ≥ 5% of reach.
- E30 (FB text, NEW 10 Dec, from Time Out Tokyo "Meet Robin Hood, Donki's new grocery store" 135 / 8 / 20 shares ≈ 3–10× its usual, and our own Robin Hood Reel 1,767 IG / 246 FB): USEFUL CHEAP-STORE NEWS on FB as a short native video or photo + 2 lines "what it is · where · price example" — 1 test this week, compare with our ~0-view text posts.
- E27 (Reels, NEW 9 Dec, from @kfclovesyou vending-machine corn soup "side quest, part 1" with a score /10 = ~2–3× her usual in 1 day, and @mainichilatte's numbered series 3×): a RANKED SERIES, one item a day with a score ("Station ekiben ranked, part 1: <name>, ¥X, 8/10"; "Hokkaido soft-serve ranked"). Same item format each day so people follow for the next part. Compare follows/day and saves with the LIST median (~1,300); judge after 3 parts.
- E28 (FB text, NEW 9 Dec, from Tabimawari FB: "beyond Kyoto's centre" video 44 reactions / 2 shares vs "comment GAIDO / PLAN JAPAN" lead magnets 1–7 on the same page, and Time Out's "look ma, no hands" ticket-gate post 8 / 3 shares): when FB Reels return, write FB captions as a "beyond the famous centre" contrast (style A) for Kyoto/Osaka Reels; never a comment-keyword CTA. Judge on reactions per 100 views vs the ~1/100 baseline.
- E25 (Reels, NEW 8 Dec, from our Otaru 7,364 + Sapporo "wish I knew" 18.2 s): HOKKAIDO "<place> in winter: 3 tips before you go" ×3 (Hakodate, Biei, Noboribetsu) plus 1 first-person "<city>: 3 things I wish I knew" outside Hokkaido (Osaka Station). Compare reach/saves/shares with the LIST median (~1,250); judge 48 h after each.
- E26 (FB, NEW 8 Dec, from JRailPass FB: 5 posts in exactly our hook styles — pain contrast, dated "hotels go fast", "don't open that bag" rule — all at ~0 reactions on an 11K page): hook style alone does not create FB reach for a small Page. When the FB cross-post is rebuilt, measure FB follows/day for 5 days with Reels vs the 8 Dec +0 day without; keep text posts to ≤ 1/day until the Page has ≥ 200 followers.
- E23 (Reels + FB, NEW 7 Dec, from 2 accounts: @japan.explores Kyorinbo repost 128K ≈ 3× and @japan_walker_ same temple 358K ≈ 3×): DATED PEAK of a lesser-known place: "<little-known place>, filmed <date>" on screen + caption block with season dates, opening hours, light-up times, price. Winter versions: Otaru Snow Light Path dates, Shirakawa-go light-up, Sapporo White Illumination, Hakodate. Compare reach/saves with the LIST median; judge 48 h after posting.
- E24 (FB text, NEW 7 Dec, from Tokyo Cheapo "the results are in: top words of 2026" 33 / 7 = its best recent text post, Time Out Tokyo ranking 54 on 6 Dec, Time Out "name the new mascot" 19 comments): RANKING / RESULTS post with a one-word pick question ("Japan's busiest stations, ranked. Which have you used?"). 2 posts 19:00–22:00 MYT; compare comments with deep-informative posts (0 comments). Judge 7 days after posting.
- E19 (FB, NEW 6 Dec): FB-ONLY re-post of 3 IG winners that got stuck on FB (Osaka→Kyoto ¥410/¥490/¥580, Umeda 4 meals, Hakone ropeway) at 19:00–23:30 MYT, new FB caption in FB-STYLE v1 (first-person concrete line or pain-named contrast). Compare plays with the ~200 baseline and with their stuck first post. Judge 48 h after each.
- E20 (IG → web/FB, NEW 6 Dec): on the 3 winning series, end card + first caption line name the Page and "full exit map on japanbystation.com". Measure GA4 ig/social sessions (8 in the last 7 days = baseline) and FB follower change. Judge 13 Dec.
- E21 (Reels, NEW 6 Dec, from @mainichilatte 11× / 3.3K shares): LIMITED-TIME EVENT + ONE HARD RULE: "<event> runs until <date>: the one rule to get in" (e.g. Sapporo Snow Festival dates + where to stay, Pokémon Center/USJ Nintendo timed-entry rule, New Year shrine queues). Event and date in the hook, the practical rule on screen and in caption line 1. Compare shares/saves with the LIST median. Judge 48 h after posting.
- E22 (FB text, NEW 6 Dec, from japan-guide 242–271 vs Tokyo Cheapo 8 on the same news): SEASONAL STATUS = place + date + 3–4 photos, 1–2 lines ("<place> is at peak today, <date>"). Make 2 this week (Osaka Midosuji lights, Sapporo snow), post 19:00–22:00 MYT; compare with the deep-informative posts (0–6 views).
- E13 STATUS 6 Dec: still not started (6 Dec cross-posts at 07:33, 10:47, 12:34, 14:16). P4 is now a pattern — please make it the posting rule, not an experiment.
- E17 (Reels, NEW 3 Dec): "<City> food: 4 local rules" series (Fukuoka rules 996 / 13.5 s in 8 h vs Fukuoka "5 things to know" stalls 212 / 9.8 s): make Osaka, Kyoto, Tokyo, Sapporo versions; compare reach/saves with the "4 foods" LISTs (Nagoya 194, Hiroshima 150). Judge 48 h after each.
- E18 (FB, NEW 3 Dec): FIRST-PERSON CONCRETE line as FB Reel caption / text-post opener ("Walking from our hotel to dinner in <town> took us through…") — japan-guide.com's first-person Ozu post 108 reactions / 9 shares in 9 h (~3× usual), JapanTravel "one stop early" still growing (235). Use on 2 FB-only Reels 18:00–23:30 MYT; compare reactions per 100 views with the ~1/100 baseline. Judge 7 Dec.
- E15 (Reels, NEW 2 Dec): PRICE-ON-SCREEN food LIST: "<City>: 4 foods under ¥1,000" with the yen price + station on each pick (competitor: @kfclovesyou single-dish + price 6–7× her median; @japan.explores cheap gyudon "¥740" repost 24.6K in hours). Compare with the Fukuoka/Hiroshima food LISTs (208 / 132). Judge 48 h after posting.
- E16 (FB, NEW 2 Dec): FB-ONLY "N ways to get there" Reel (Tunnel of lights "3 ways" got 175 FB views as a FB-only post): make 2 more FB-only transport LISTs posted 18:00–23:30 MYT and compare with the ~200 baseline. Judge 5 Dec.
- E13 (FB Reels, NEW 1 Dec): POSTING SLOT. For one week, cross-post every Reel to FB at 18:00–23:30 MYT only (IG can keep its slot); compare the stuck rate (< 50 plays at 8 h) with the 6/10 of the 07:00–15:00 slot. Judge 8 Dec. If the slot doesn't change it, check Meta Business Suite for notices on the stuck Reels.
- E14 (Reels + FB, NEW 1 Dec) — first Reel queued 2 Dec: food-near-tokyo-station "Tokyo Station food: 5 things to know" (expected ≈ 3 Dec 01:15 MYT). STATION-INSIDE LIST: "<Station>: 4 things inside (and which side of the gates)" — e.g. Tokyo Station, Kyoto Station, Osaka/Umeda, Hakata. Compare reach/saves with the "5 things to know" LIST median (~800) and post the FB version 18:00–23:30 MYT. Judge 48 h after posting.
- E12 answered (1 Dec): music is not why FB Reels get stuck (same tracks on stuck and unstuck Reels) → folded into E13.
- E11 (FB + Reels, NEW 30 Nov): STATION RULE posts — one surprising station rule/fee/exit fact with the answer in line 1 (e.g. "you can't walk through Tokyo Station's gates for free"). Facebook writer: 2 posts as FB Reels/video + 1 as photo text post. Compare FB views/reactions with the ~200 Reel baseline and the 1,075 contrast Reel. Judge 4 Dec.
- E12 (FB, NEW 30 Nov): check the 2 new stuck candidates (Christmas chicken 1 play, Kuromon split 0) at the next run; if still ~0, list what the 9 stuck Reels share (music track? Christmas audio? length?) from reel/specs.
- E9 (FB Reels, NEW 29 Nov): post Ling's next real clip to FB with original audio muted (voice/licensed track only); compare FB plays with the stuck Osaka lights (4) / Shinjuku tree (2) and with the usual ~200. Judge 2 Dec → 2 Dec: no new Ling clip was posted, so no result; keep open.
- E10 (Reels, NEW 29 Nov): LIST × CROWD-CONTRAST: "<City> without the crowds: 3 places / 3 times". Compare reach/saves with the "5 things to know" Reels (754–1,390). Judge 48 h after posting.
- E7 (FB, NEW, start 27 Nov): make FB style variants visible. Since text posts get ~0 views, put the A/B/C text styles into the CAPTIONS of FB Reels (which get ~200 views each) and also judge them on reactions-per-view. Keep the text-post variants running too, but don't expect a verdict from 0–3-view posts.
- E8 (Reels, NEW): one "free + hands-on" Reel near Osaka (Katsuo-ji daruma / Minoh) with "free" and the activity in the first second. Compare reach/saves with the Minoh scenic Reel (216).
- E1 (Reels, running, 1 result = 817): 2 more timely "this December / is back / free or paid" Reels this week (Osaka Christmas markets, Kyoto New Year bells) to see if it repeats.
- E5 (FB, running since 25 Nov): place cards vs link posts — both 0–3 views so far; let it run to 29 Nov but judge it on Reels (E7).
- E6 (Reels): one "Is <premium thing> worth ¥X?" verdict Reel (Green Car, rapi:t Super Seat).
- E2 (Reels): single striking place near Osaka — 1 try (Minoh 216 = mid-pack); fold into E8.
- E3 (FB): photo + text vs plain text — superseded by P2 until the Page has followers.
- E4 (FB): one "news you can use" post (rule/date/price that changes soon). Competitor evidence keeps growing (Tokyo Cheapo "it's back" 111 shares; Japan Travel Tips tax-refund FAQ).
- Check (Ling or next run, read-only): open the 4 stuck FB Reels in Meta Business Suite and look for a restriction or copyright notice.

## Pinterest (from Ling's screenshot, 25 Nov 15:11, account ~2 days old)
- Total: 75 impressions, 5 engagements, 0 outbound clicks, 0 saves. Top Pin by far: "Tenma, Osaka: where locals actually eat" (75); Hiroshima–Miyajima collage 3; Kyoto first-trip collage 3.
- Early signal only (new account; Pinterest usually takes weeks to start distributing): the one Pin that got shown is a FOOD + "where locals" + city keyword title. Keep practical, keyword-first titles; watch whether food/"where locals" Pins keep leading once there are 20+ Pins ≥ 7 days old.


## PACE TEST (A = current style, B = theluns-style pauses + stacked list + "N ways" cover; started 26 Nov)
| topic | variant | posted | reach 24h | watch 24h | saves | shares | reach 48h | watch 48h |
|---|---|---|---|---|---|---|---|---|
| kansai-airport-to-kyoto | A (-pa, "visitors pay less", 68 words) | expected 27 Nov ~01:15 MYT | | | | | | |
| kansai-airport-to-kyoto | B (-pb, "3 ways", 59 words, stack + pauses) | 29 Nov 14:18 MYT (~85 h after A) | 168 (6 h) | 4.9 | 2 | 0 | 259 (54 h) | 5.8 |
| tokyo-to-kawaguchiko | B (-pb, "2 ways", 60 words, stack + pauses; posts FIRST) | 27 Nov 10:47 MYT | | | 38 | 11 | 1,390 | 9.4 |
| tokyo-to-kawaguchiko | A (-pa, "bus for less than half", 68 words) | 29 Nov 18:01 MYT | 417 (26 h) | 6.3 | 4 | 1 | 425 (50 h) | 6.3 |

| tokyo-airport-which-train (Narita) | A (-pa, "pick by hotel, not speed", 78 words; posts FIRST) | 29 Nov 21:39 MYT | 201 (23 h) | 6.8 | 2 | 0 | | |
| tokyo-airport-which-train (Narita) | B (-pb, "3 ways", 56 words, stack + pauses) | 1 Dec 21:39 MYT | 362 (23 h; FB 228 views) | 8.2 | 10 | 1 | 543 (47 h; 15 saves, 5 shares; FB 234) | 8.2 |
- PACE VERDICT 3 Dec: B wins 3/3 pairs (1.6×, 2.6×, 3.2× reach) → PERF P5: B is the default for transport Reels.

## SPLIT TEST ("Everyone goes to / Go here instead", started 26 Nov; key metric = shares)
| slug | posted | reach 24h | watch 24h | saves | shares | reach 48h | shares 48h | same-day normal Reels avg shares |
|---|---|---|---|---|---|---|---|---|
| tokyo-everyone-vs-instead (4 pairs, Comment TOKYO) | 30 Nov 01:17 MYT | 196 (19 h; FB 1,075 views, 8 reactions) | 4.1 | 6 | 1 | 203 (43 h; FB 2,025 views) | 1 | ~3 (same-day list Reels 9–11) |
| osaka-everyone-vs-instead (4 pairs, Kuromon → Kizu first, Comment MARKET) | 30 Nov 14:17 MYT | 607 (6 h; FB 0) | 4.6 | 15 | 8 | 1,440 (30 h; 39 saves; FB 3) | 14 | |
| kansai-everyone-vs-instead (4 pairs, Kiyomizu → Katsuo-ji first, Comment DARUMA) | 1 Dec 07:31 MYT | 255 (13 h; FB 1, stuck) | 5.8 | 7 | 0 | | | |


## ROUTE TEST (route-card carousels, started 26 Nov; key metrics = saves + shares)
| slug | posted | reach 24h | saves | shares | reach 48h | saves 48h | shares 48h | same-day Reels avg saves/shares |
|---|---|---|---|---|---|---|---|---|
| tokyo-night-walks (4 routes, carousel) | 27 Nov 14:18 MYT | 4 | 1 | 0 | 5 | 1 | 0 | ~9 / ~9 |
| osaka-food-walks (3 routes, 9:16 ROUTE REEL, music only, 19 s, Comment TAKOYAKI) | 30 Nov 07:35 MYT | 202 (13 h; FB 219) | 7 | 0 | 276 (37 h; FB 225) | 9 | 0 | |
| kyoto-station-and-around (3 routes, 9:16 ROUTE REEL, music only, 19 s, Comment INARI) | 1 Dec 01:11 MYT | 161 (19 h; FB 184) | 3 | 2 | | | | |

## VIRAL REPOSTS (started 1 Dec; compare reach/saves/shares with same-day own Reels)
| slug | creator | posted | reach 24h | saves | shares | follows day |
|---|---|---|---|---|---|---|
| hakuba-alps-cafe-repost | @linds_wandering (IG, 12× outlier) | 1 Dec 23:25 MYT | 125 (21 h; FB 3 plays) | 1 | 2 | IG +7 that day (not from this) |
| kitayama-log-raft-repost | @alikainwanderlust (IG, 16.8× outlier) | 2 Dec 10:44 MYT | 124 (10 h; FB 1 play) | 0 | 0 | |
| tokyo-keyakizaka-lights-repost | @tokyo.journal (IG, 30× outlier; Christmas lights, Keyakizaka) | 3 Dec 10:42 MYT | 129 (18 h; 3.5 s; FB 25 plays at 1 h, FB posted 19:16) | 1 | 0 | IG +9 that day (not from this) |
- VERDICT 3 Dec: 3 of 3 reposts at 125–129 → STOP (PERF P6).

- (3 Dec 17:00 run) queued sapporo-3-snowy-day-trips (Hokkaido LIST, playful-choice hook) and shin-osaka-to-kyoto-580-or-1450 (transport LIST, money-contrast hook): log 24 h reach/watch/saves.

## JAPAN FUN NEWS (started 2 Dec; 1 news Reel + 1 news FB text post a day; compare reach/saves/shares/comments with same-day own Reels)
| slug | story | source | queued | posted | reach 24h | saves | shares | comments |
|---|---|---|---|---|---|---|---|---|
| japan-udon-ice-cream-news | Nissin Donbei fried-tofu ice cream at 7-Eleven (8 Dec, ¥228+tax) + hot canned Donbei broth | Nissin press release + SoraNews24 | 2 Dec ~21:15 MYT | expected ≈ 4 Dec 01:15 MYT | | | | |
| fb-news-2026-12-02 (FB text) | JR East NewDays soft serve ¥220, only at Nishi-Chiba so far | SoraNews24 | 2 Dec ~21:15 MYT (order 13) | | | | | |
| japan-doctor-yellow-retiring-news | Doctor Yellow (lucky yellow inspection Shinkansen) retiring: JR West's last set Jan 2027; Seiko 5,000-piece farewell watch | SoraNews24 + Jiji (nippon.com) | 3 Dec ~04:40 MYT | expected ≈ 3 Dec 23:25 MYT | | | | |
| fb-news-2026-12-03 (FB text) | Lawson ¥2,160 overstuffed lucky bag, 16 items, 2 kg+ | SoraNews24 | 3 Dec ~04:40 MYT (order 13.5, posts next) | | | | | |
| japan-word-of-2026-ai-news | Sanseido's new word of 2026 "gyurareru" (= replaced by AI, from "singularity"); No. 2 doparu, No. 9 obondama | SoraNews24 + nippon.com | 4 Dec ~04:30 MYT | expected ≈ 4 Dec 21:35 MYT | | | | |
| fb-news-2026-12-04 (FB text) | Tokyo DisneySea to open an all-capsule-toy shop (Lost River Delta, fall 2027) | SoraNews24 (Tokyo Disney Resort) | 4 Dec ~04:30 MYT (order 13.6, posts next) | | | | | |
| kfc-japan-quitting-christmas-news | KFC Japan ads 'We're quitting Christmas' = wordplay for 'starting early'; Flying Christmas packs to 18 Dec | SoraNews24 + Watch Impress | 6 Dec ~13:15 MYT (moved to 3rd in queue) | expected ≈ 6 Dec 18:05 MYT | | | | |
| fb-news-2026-12-06 (FB text) | Starbucks Japan Strawberry Rouge Frappuccino (red glaze, macarons) | SoraNews24 | 6 Dec ~13:15 MYT (order 12.9, posts next) | | | | | |
| japan-robin-hood-supermarket-news | Don Quijote's parent opens 'Robin Hood' supermarket in Tokyo (Kita-Shinjuku): app members can return food, ¥84 dashi onigiri, bentos under ¥600 | SoraNews24 + Impress Watch | 7 Dec ~04:20 MYT (3rd → 1st unposted after archive) | expected ≈ 7 Dec 07:35 MYT | | | | |
| fb-news-2026-12-07 (FB text) | Reversible kabuki-phoenix haori from 1925–39 programme covers (¥20,460, from 18 Dec) | SoraNews24 | 7 Dec ~04:20 MYT (order 12.8, posts next) | | | | | |
| osaka-kaiyukan-sea-otters-back-news | Osaka Aquarium Kaiyukan shows 4 rescued sea otter pups from Alaska, its first sea otters in 9 years (Japan had 122 in 1994) | Kyodo via The Mainichi + NHK | 8 Dec ~04:20 MYT (moved to 2nd in queue) | expected ≈ 8 Dec 07:35 MYT | | | | |
| fb-news-2026-12-08 (FB text) | Santa diver feeds the fish at Shimoda Aquarium's Aqua Dome Perry, daily 10:35 to 25 Dec | The Mainichi | 8 Dec ~04:20 MYT (order 12.7, posts next) | | | | | |

## SNAPSHOT 6 Dec 09:45 MYT (IG API, last 45 posts; followers 106, was ~50 on 1 Dec)
- Best: Otaru 5 things (2,513 reach / 116 saves / 51 shares), Sapporo in December (2,535 / 68 / 41), Namba 5 things (2,104 / 113 / 28), Osaka Station mistakes (1,837 / 51 / 17), Shin-Osaka→Kyoto ¥580 or ¥1,450 (1,662, watch 13.8 s), Fukuoka food rules (1,637), Dr Yellow news (1,503), Umeda 4 meals (1,485), Hakone ropeway (1,308, watch 17.1 s).
- Mistakes series: Osaka ones win (1,837 / 1,019 / 843); Kyoto 266, Tokyo trains 189 → more Osaka/Hokkaido mistakes, fewer Tokyo/Kyoto.
- Food "4 meals": Umeda 1,485 > Shin-Osaka 928 > Shibuya 785 > Hakata 449 > Shinjuku 263 > Kyoto 154.
- Weak: reposts (~130), Christmas lights (132–173), log raft / Alps café (~130), AI word news (164).
- Price-contrast hooks ("¥X or ¥Y?") keep people watching longest → use them for transport.
- Follow-line test: IG gives no per-Reel follows; the rotating fun/plain lines start with Mistakes #7 (queued). Judge by daily follower change vs which Reel posted.
- 6 Dec: made 10 Reels from this: Mistakes #17–20 (Nara deer, cloudy Fuji, Namba exit, Shinkansen), Osaka→Kyoto ¥410/¥490/¥580, New Chitose ¥1,230 or ¥1,500, Fukuoka yatai rules, Sapporo 3 foods, Sapporo where locals eat, Tenma.

## 3-city winter activity test (started 6 Dec 2026)
Pages (Klook via Travelpayouts, links auto-tracked by emrldtp): osaka-winter-unique-things-to-book (OSAKAWINTER/SUMO), tokyo-winter-unique-things-to-book (TOKYOWINTER/TOKYOSUMO), sapporo-winter-day-trips-to-book (SAPPOROWINTER/HOKKAIDOWINTER).
Reels: osaka-winter-4-unique-things, tokyo-winter-4-unique-things, sapporo-winter-3-day-trips (all Comment DM -> page).
Check after 7 and 14 days in Travelpayouts (Klook): clicks and bookings per activity. Rule (Ling): clicks + conversions -> keep rotating Japan activities by season; then Italy.

## Reels data, 7 Dec 12:55 (97 Reels, 22 Nov – 6 Dec, IG insights)
- Median 343 views (first week 260 → last 7 days 554). Best: Sapporo Station 3 winter mistakes 3,733 (123 saves, 60 shares, 12.4 s avg watch); Otaru 5 things to know 3,137; Sapporo in December 4 things 3,033; Namba 5 things 2,383 (113 saves).
- By format: "mistakes / rules / things to know" 19× median 1,445 · food lists 15× median 1,155 · Hokkaido 12× median 554 · Christmas/lights 16× median 340 · "things to book" 3× median 266.
- By hour (MYT, confounded with content): 12:00 med 1,835 · 10:00 1,413 · 04:00 1,207 · 23:00 1,155 · 18:00 209 · 01:00 255. → new-style slots moved to 04:20/10:40/12:25/23:20.
- Top Reels: 12–16 s average watch, 100+ saves, 50+ shares, 18–24 comments. Saves + shares + watch time = what to optimise.

## REVIEW 21 Dec 22:40 MYT (Ling 22:26: "today's video performance… almost nobody asked to DM, the worst")
- DMs sent 21 Dec: 14 (11 auto + 3 manual on the hidden-comment Japanese-brands Reel) vs 18 (20 Dec), 18 (19 Dec), 19 (18 Dec), 33 (17 Dec): lowest since 15 Dec.
- From 21 Dec's own Reels only ~7 DM asks; the 5 afternoon Reels (snow monkeys tour, Niseko powder, food halls, Ine village, tax-free v2) brought 1.
- Avg watch, median per posting day: 19 Dec 11.3 s · 20 Dec 7.6 s · 21 Dec 6.8 s. The 5 afternoon Reels: 5.2, 7.1, 5.3, 3.4, 4.8 s = the worst of the week (Jozankei 4.7 / Shirakawa 6.0 ended ~240 views).
- Views at the same age (20:15 snapshot, same-day posts) were NOT the collapse: median 748 vs 835 (20 Dec), 1,217 (19 Dec), 677 (18 Dec). The drop is watch time → saves → DM asks.
- Causes (confounded, all 5 afternoon Reels share them): rushed OLDCAPS remakes with generic Pexels footage (original clips gone), not the place itself; topic mix away from Hokkaido practical (today's 2 best = miso ramen 2,190 and Niseko bus 1,666, both Hokkaido practical, made before the remake); 4 shopping posts + 2 posts Ling deleted in the morning; generic DM endings ("our full Tokyo day trips guide") instead of a concrete thing.
- Pop captions alone can't be judged yet: every new-caption Reel also had stock footage.
- Action 22:40: queue reordered, Hokkaido practical first (Asahikawa train/bus, snow-monkey rules, ice fishing), Fuji/Kinosaki/gifts/food halls later and apart.

### DAILY REPORT 23 Dec 08:40 MYT (22 Dec posts)
- IG 883 followers (857 at 22 Dec 20:15). Reels 22 Dec: "Packed vs worth it: Osaka" **7,577 views / 13.0 s / 332 saves / 121 shares / 15 comments at 13 h** (best since "3 things changed"); Tokyo vs 1,949 / 9.9 s / 53 saves; snow monkeys 3 mistakes 1,379 / 11.3 s; ice fishing 1,432 / 20 shares; lamb alternatives 1,363 / 29 saves; Ginza roof garden 1,362 / 42 saves; Nishiki 1,263; Fuji pick-up 628; icebreaker 615; night view 508 (9 h); passport theatre 275; 1,599 kinetic 253 / 4.8 s; Tokyo Station gifts 236.
- DMs (unique, MYT): 16–22 Dec 19, 33, 19, 18, 18, 11, 11; 23 Dec already 11 by 08:40 (LOCAL 5 + 22 Dec LOCAL 3 + NIGHTWALKS 2 = 10 from the two vs Reels).
- Note: Ling changed the vs wording to A/D at 22 Dec 21:32, before these numbers were in; the "Packed" Reels are the baseline.

## 3-DAY TEST RESULT — 23 Dec 21:00 MYT (last 40 Reels = 75 h, followers 904; only Reels ≥ 24 h old judged; DMs from qFv4 sentTo by media id)
- vs ("Packed vs worth it" / skip-go): n 2 ≥24 h — median 7,220 views, 11.9 s, 43 saves/1k, 14 shares/1k, 0.97 DM/1k. Osaka edition 12,447 views / 571 saves / 194 shares / 12 DMs at 25 h; Tokyo edition 1,993 / 2 DMs. Young: Tokyo markets skip-3 3,397 at 8 h (14.0 s, 136 saves), Kyoto buses 316 at 4 h. WINNER by a wide margin.
- Food list (n 3): median 1,601, 19.9 saves/1k, 0.51 DM/1k (miso ramen 2 places 2,792 / 67 saves / 2 DMs).
- Hokkaido day trip (n 8): median 1,158, 7.1 s, 0.35 DM/1k. Transport a-or-b (n 2): 1,820, 0.27 DM/1k.
- Shopping-ending Reels (n 5): median 266 views, 0 DMs in total. Best views: "Buy the Japanese brands" 1,923 and "4 more things cheaper" 1,214 (both angles Ling retired on 21 Dec), still 0 DMs. Kinetic "we checked 1,599" 266 views / 4.8 s (n 1, 样本还少). Tokyo Station gifts 241 views but 27.4 s watch. Gumroad 20–23 Dec: 1 free unit, $0 paid.
- payoff1s (n 3 ≥24 h): median 1,401, 8.7 s vs day-trip 7.1 s; 0 DMs. Too early (young ones: Amazing Pass 528 / 2 DMs, passport 329, penguin 305, New Year closures 567).
- direct test (n 1 ≥24 h: snow monkeys tour 1,150, 0.87 DM/1k; young: Kyoto bus pass 619, beer museum ¥450 569). 样本还少.
- ctaplan/days (n 1): Kyoto 2 or 3 days 788 views, 2.54 DM/1k (matches the earlier ctaplan result).
- DMs per MYT day: 17 Dec 33, 18 Dec 19, 19–20 Dec 18, 21–22 Dec 11, 23 Dec 22 so far (the vs Reels).
- NOT DONE in this check: GA4 (shop_cta_click / shop_entry / shop_free_download, Pinterest sessions), cover contact-sheet research, volume check. Angles almost all n = 1, so no per-angle ranking is possible.


## ANIMATED REELS REPORTED (Ling 23 Dec 20:32: tell him when an animated do/don't Reel posts; never twice)
- kushikatsu-dont-dip-twice · posted 23 Dec (seen live 22:55 MYT) · https://www.instagram.com/reel/DhSvs8iONoq/ · reported 24 Dec ~00:15 by the Reels producer (push notification)
- sapporo-soup-curry-dont-pour-it · posted 24 Dec 02:53 MYT (IG time 18:53 UTC) · https://www.instagram.com/reel/DhTUPTnTp_f/ · reported 24 Dec ~03:55 by the Reels producer (message)
- onsen-first-time-wash-before-you-get-in · posted 24 Dec (seen live ~08:55 MYT) · https://www.instagram.com/reel/DhT0bKqBZg5/ · reported 24 Dec ~10:10 by the Reels producer (message)
- hiroshima-tram-tap-on-and-off · posted 24 Dec (~18:50 MYT) · https://www.instagram.com/reel/DhU9ABmM_02/ · 305 views when seen 25 Dec ~13:00 · reported 25 Dec ~14:20 by the Reels producer (message; missed by the runs of 24 Dec 20:51 and 25 Dec 10:51)
- dotonbori-dont-follow-touts · posted 25 Dec (morning MYT) · https://www.instagram.com/reel/DhV5HrONQpQ/ · 224 views when seen 25 Dec ~13:00 · reported 25 Dec ~14:20 by the Reels producer (message)

## 50-FACTS ROWS USED
- #1 chopsticks → chopsticks-japan-never-do-these-2 (23 Dec)
- #4 otoshi → izakaya-small-dish-isnt-free (23 Dec)
- #9 + #10 sushi (dip the fish, never put a plate back) → sushi-in-japan-dont-dip-the-rice (24 Dec)
- #45 first onsen (wash first, towel out of the water) → onsen-first-time-wash-before-you-get-in (24 Dec)
- #48 shrine (water basin, clap at shrines not temples) → shrine-in-japan-dont-drink-from-the-ladle (24 Dec)
- #49 slippers (no shoes on the raised floor, toilet slippers stay inside) → shoes-off-in-japan-dont-do-these-2 (24 Dec)
- #7 ramen ticket machine (+ spare "free water, self-service") → ramen-shop-japan-dont-sit-down-first (24 Dec)
- #28 pay in yen + #43 bring some cash (not animated, viral) → card-in-japan-choose-yen-carry-cash (24 Dec)
- #14 passport + #24 found a wallet (not animated, footage + stamps) → japan-passport-and-lost-wallet-2-rules (24 Dec)
- #13 medicines + #23 meat products (not animated, footage, viral with the shopping ending) → japan-customs-cold-pills-and-jerky (27 Dec)

## DISCOVER 7-DAY ANALYSIS + SITE FUNNEL, GA4 18–24 Dec (main chat, read 24 Dec 20:20 MYT; 23 Dec is polluted by our own checks, 24 Dec is a part day)
- Site: 379 sessions, 362 users, 568 views (1.5 views/session), engagement rate 65%, 17 s; baseline 10–16 Dec: 432 sessions, 549 views. Channels: Organic Social 183 (15 s, 6 key events), Direct 154 (11 s), AI Assistant 22 (29 s, 4 key events), Referral 10, Unassigned 10, Organic Search 4.
- Events: affiliate_click 12 (12 users) · ig_dm_landing 16 (15 users) · next_step_click 88 (21 users) · discover_view 140 from only 12 users · discover_region 13 (4 users) · discover_search 10 (1 user) · discover_save 1 · discover_guide_click 7 · discover_deep_guide 2 · guide_to_discover 2 · shop_entry 2, shop_cta_click 2, shop_free_download 2 · dv2_* events are our own V2 tests.
- Pages: /discover/ 108 views by 14 users (7.7 views each, 1 m 13 s) — a few heavy users, mostly us; / 27; /links 20 views, 5 key events (the best page for affiliate clicks); osaka-winter-lights 18; shopping-guide/branded-luxury 17 (0 key events); how-many-days-in-tokyo-winter 9 (42 s); jozankei bus 8 (2 key events).
- DM funnel: ~76 auto DMs were sent 18–22 Dec (while links still carried utm) and ig_dm_landing counted ≤ 16 → roughly 1 in 5 DMs ends in a visit. Since 23 Dec links have no utm, so ig_dm_landing undercounts; landings must be read from instagram.com / l.instagram.com referral sessions from now on.
- Not read: campaign split dm_guide / dm_guide_disc / dm_disc (sends were 97 / 13 / 1: too few Discover sends to judge anyway), search terms, per-place views (need Explore).
CONCLUSION: Discover has almost no real visitors yet (≈ 10 users in 7 days besides us), so the DM test cannot be judged; DMs to Discover place pages (124 keywords since 24 Dec) is now the test. The weak step of the funnel is DM → visit (~20%) and visit → affiliate click (12 clicks / 379 sessions = 3.2 per 100).

- RULE (29 Dec): Travelpayouts clicks are always reported twice: raw, and without China. GA4: read with a report comparison Country is not China (never a data filter). From 29 Dec also give Desktop / Mobile: most of our clicks are Desktop although readers are on phones, so some of the rest may be link-preview robots too.

## DISCOVER 14-DAY COMPARISON, GA4 18–31 Dec (main chat, read 31 Dec 20:20 MYT; 31 Dec is a part day; end of Ling's 2-week observation)
- Site, 14 days: 774 sessions, 720 users, 1,090 views, engagement 61.89%, 20 s, 20 key events (2.33% of sessions). Per week: ~387 sessions against the pre-launch baseline 10–16 Dec of 432 sessions / 549 views / 64.35% / 20 key events. Week 1 (18–24, final) 448 sessions / 665 views; week 2 (25–31, part) 326 sessions / 302 users / 425 views / 8 key events.
- Channels, 14 days: Direct 391 (43% engaged, 12 s, 1 key event; includes the data-centre visitors), Organic Social 294 (85%, 19 s, 13 key events), AI Assistant 50 (60%, 27 s, 4 key events = 8% of sessions), Referral 17 (2), Unassigned 12, Organic Search 10 (0).
- Discover pages, 14 days: 217 views by 44 users (6% of users), 54 s. Week 2: 68 views by 29 users (10% of users), 26 s, 30 different pages: /discover/ 18 views / 10 users / 31 s · /discover/tokyo/ 10 / 3 / 45 s · place pages 14 views on 14 places (1 each) · where-to-stay pages 10 views (Osaka 5 users, 1 s) · /c/ and /r/ pages 7 views at 0–1 s · /discover/hokkaido/ski/ and the other two ski pages: 0 views yet (live since 30 Dec evening).
- Events, week 2: next_step_click 53 (13 users) · world_dm_open 16 (11 users) · discover_view 15 (5) · ig_dm_landing 9 (4; undercounts, no utm since 23 Dec) · affiliate_click 8 (6) · world_enter 8 (6) · links_click 6 · world_play 6 · world_open 5 · world_swipe 3 · world_time 3 · discover_region 1 · discover_guide_click 1 · discover_affiliate_click 1 · discover_search 0 · discover_save 0. 14 days: affiliate_click 20 (18 users), next_step_click 146 (36 users), discover_search 10 (1 user, us), discover_save 1.
- /links: 14 views, 9 users, 2 of the week's 8 key events.
- Not read: per-place saves and search terms (there are none to read: 0 searches and 0 saves by real users in week 2).
CONCLUSION: Discover did not move the site numbers because almost nobody reaches it: 29 users in week 2. What is used: the Discover home, the Tokyo world, single place pages opened from a DM (world_dm_open 11 users = the main real entrance), "next step" links in guides, and /links. What is ignored: search, save, region and category pages, map / trip / saved, the time filter, the where-to-stay pages, most of the world drawing interactions. Next: no more Discover features; Discover work = DM landing pages ("which one fits you" pages, place pages) with one booking box at the top; DM -> visit is the step to lift (finger on the booking link since 31 Dec 09:07); /links gets the same top box; AI-assistant visitors convert best, so keep the guides factual.
