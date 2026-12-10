# Decisions (newest first). Format: date · decision · why · (approved / rejected)

- 2026-12-07 · Nightly review at ~03:00 MYT writes 3–5 proposals; Ling replies with the numbers he approves · keep Ling in control while improving every day · approved
- 2026-12-07 · Evals order: Reels first, then website pages, then DM replies · Ling's priority · approved
- 2026-12-07 · Home Google title "Japan by Station: Independent Guide to What to Do, Eat & Stay" · Ling wants "independent guide" + what to do / eat / stay · approved
- 2026-12-06 · No separate "Italy by Station" brand · Ling · approved (where Italy content lives: open)
- 2026-12-06 · Header "Food near me" + floating Hungry button replaced by "What to book" · nobody uses near-me; booking helps monetise · approved
- 2026-12-06 · Editorial design refresh (serif + sans, one accent colour, no stickers/emoji icons), not a full redesign · research report · approved
- 2026-12-06 · No Meta Verified blue tick for now · ~RM61/month, no reach benefit at 135 followers · Ling asked, advised to wait
- 2026-12-06 · DMs are answered by Ling himself; agents only draft · real conversations convert better · approved

- 2026-12-07 10:52 — FB Reel cross-post step ("FB reel" node in n8n YK10HTWzrsIIs2eJ) DISABLED with Ling's OK. Cause: it ran past 300 s on every post (task-runner timeout) and once crashed n8n out of memory, freezing all later posts. IG posting unchanged. To do: rebuild FB cross-post as a separate light workflow. Temporary 7 Dec slots removed from Run code + cron.

- 2026-12-07 12:49 — Ling: no other countries (Italy etc.) until Japan by Station actually makes money. Selling the IG/site is only a "later, if there's stable income" idea. Focus now: engagement (follows, comments, DMs) → clicks → first affiliate income.

- 2026-12-07 21:23 — Ling: a direct affiliate link in a DM is OK ONLY when the person asks for something bookable (e.g. Niza asked for an airport transfer quote). Otherwise DMs keep sending our own page. Use Travelpayouts-generated links (klook.tpx.lu, Sub ID "igdm"), never Klook app share links (no tracking). New Chitose transfers: https://klook.tpx.lu/gQYXhzQh. Make other links only when Ling asks.
- 2026-12-09 · GA4: our own visits are excluded by a browser flag, not an IP rule (home IP changes). Open https://japanbystation.com/?team=1 once on each of our devices/browsers → GA is disabled there (localStorage jbs_team); ?team=0 turns it back on. Also: hidden Hungry bubble / tip toast no longer send GA events while hidden (CSS display:none). Ling OK'd proposals 1–5 on 9 Dec ("好的都可以").
- 2026-12-09 · Old-style Reels parked (reels-queue.json "parked"), only v3 posts (Ling 9 Dec).
- 2026-12-09 20:56 · FB Reels back on (Ling: "facebook can continue post"). The IG workflow's "FB reel" node now only hands the item to a separate light workflow "📘 JbS · FB Reel cross-post (light)" (aAyiEfSGCodiApgV, webhook jbs-fbreel-k7q2); the upload runs there with HTTP Request nodes (start 20 s, upload 90 s, finish 30 s, workflow timeout 200 s), dedupe per slug in its own staticData (never retried), execution data not saved (token). Old in-place code ran >300 s and froze n8n on 7 Dec.
- 2026-12-09 21:47 · First FB Reel via the light workflow published OK (New Chitose, FB id 29449412928053350, 13:33 UTC, status ready); IG run 13:30 success. Note: the light workflow's staticData (done/log) stayed empty — probably not saved for webhook runs with saveData none; dedupe still holds because the IG workflow hands each slug over only once. Check results with Graph /1512969825226649/video_reels.
- 2026-12-10 · Ling: "你是 manager…全部负责" — Involve Asia approved; applied KKday (live), Rakuten Travel, Trip.com, Booking.com, Tiqets. Placement plan + DM rule in brain/affiliates.md · approved by Ling
- 2026-12-10 18:15: Ling asked → sent IG DM from @japanbystation to @parkhyattniseko asking permission to use official photos on park-hyatt-niseko-hanazono-ski-stay (credit 'Photo: Official Park Hyatt Niseko Hanazono'). Waiting for reply. Do NOT re-host hotel photos before written permission.
- 2026-12-10 18:30: Photo-permission IG DMs sent (Ling asked "连其他大的全部都直接问"): hiltonnisekovillage, hinodehillsnisekovillage (auto-reply: marketing → CTSNV_MKT@hilton.com), thevaleniseko (auto-reply: socials run by marketing), skyeniseko. DMs closed (no Message button): hoshinoresorts_tomamu, rusutsuresort, kirororesort → need email. Use hotel photos only after a written yes.
