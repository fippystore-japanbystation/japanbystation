# 誰賺誰賠｜國際財經 — daily posts guide (separate from Japan by Station)
Page: https://www.facebook.com/BeneathTheLedger (profile id 61597926095470). Report to Ling in simplified Chinese; posts are published in TRADITIONAL Chinese (Taiwan wording: 川普, 晶片, 飛彈, 煞車片, 網路).
Ling's daily plan: 5 text posts + 4 Reels a day from 27 Dec 2026 (Ling, 26 Dec 17:17), published without his review. The Reel and the text posts of the same day never cover the same story. Example he approved: `example-post1.txt`. Always read it first.

## Each daily run
1. `git pull` studio. Read this file, example-post1.txt, log.md (topics done, open stories).
2. Pick 5 text stories (plus a different one for the Reel) from the last 2–3 days: the biggest, most talked-about international NEWS, lively and mixed (not 6 on the same country or person). See "Topics". First use unpublished files in ready/ whose facts still hold. Follow up earlier stories when there is real news.
3. Facts: at least 2 reliable sources per story, checked in this run. Keep a source list in log.md, NOT in the post. If a fact is unclear, drop it. If a story went out of date, rewrite or skip it. Never fill a slot with a weak or unverified story; fewer posts is fine.
4. Write, make image, publish 5 text posts a day. Times: see "Posting times"; route: see "Publishing route".
5. log.md: date, time, topic, stance, sources, image photo id. Move used files from ready/ to done/. `python3 jbs.py save "News page: daily posts"`.
6. Tell Ling in 3–5 short lines: titles + times, anything skipped.

## Posting times (Ling, 26 Dec 00:38; all MYT)
- Text posts: 08:30, 12:30, 16:00, 19:30, 21:30. Reels: 10:00, 14:15, 18:00, 20:30. Total 9 a day. The Reels are made in Ling's main chat, never by the morning text task. The four Reels are different stories and different types.
- The morning run is at 07:41, so each run fills TODAY 12:30, 16:00, 19:30, 21:30 and TOMORROW 08:30. Skip slots already filled.
- 26 Dec only: the first text post (Meta) is already scheduled at 09:00 and the Reel at 10:00. Leave both; do not add another morning post that day.

## Publishing route (Ling, 26 Dec 00:44: go through his computer; he does not use vidIQ)
- NOT vidIQ: he has not connected it and does not want it. Do not suggest it again.
- FIRST CHOICE since 26 Dec 01:00 (Ling OK'd it): own n8n workflow 「誰賺誰賠 · Facebook 發文」 (id 8JGyppFmqpLv7O2L, separate from every JBS workflow; source brain/news/n8n/). It reads brain/news/queue.json from GitHub every 5 minutes while his computer is on and hands each post to Facebook with its time, so Facebook publishes it by itself. No browser, no profile switch, no file window. Item type "edit" replaces the text of a scheduled post (same first line, or give the old first line in "find"), "move" changes its time.
  - n8n ROUTE CONFIRMED for photo posts 26 Dec 01:18 (token ok for 誰賺誰賠, never expires; first post scheduled in Facebook). Video route confirmed 26 Dec 02:05. A queue item with type "move" (message = first line, at = new time) changes the time of a post that is already scheduled.
  - Use the queue for every post. Browser Schedule only if the queue fails.
  - If n8n does not answer, wait some minutes and look again (it froze 01:12-01:18 on 26 Dec, all workflows, then came back by itself).
  - Add posts to queue.json: {"items":[{"id":"2026-12-27-0830-slug","type":"photo" or "video","message":"full text","media":"https://raw.githubusercontent.com/fippystore-japanbystation/japanbystation/<branch>/<path>","at":"2026-12-27T08:30:00+08:00"}]}. Push the image/video first. Unique id, never reused; keep items at least 2 days, then remove old ones. Put them in as early as possible (the computer must be on at some point before the time; up to 3 h late it still publishes, after that it is marked missed).
  - Check wzwp-status when the browser is reachable: scheduled / published / error / unknown / missed. "unknown" = look on Facebook before queueing again under a new id. Never schedule one post by both routes.
  - The token is pasted by Ling only (n8n credential 「誰賺誰賠 Page token」). Never read, print or commit it. Do not touch JBS workflows or tokens.
- AI WORDS (Ling, 26 Dec 10:06, replaces the earlier rule): never write 「AI voice」 or any other line about AI voice, in the Reel, its caption or a comment. Do not turn on Facebook's AI label; he sets it himself.

## Sharing the browser with the Japan by Station chat
- Both chats use the same Facebook login; the profile switch applies to every tab. Japan by Station's Reels, FB posts and DMs run through n8n and are not affected; only work done by hand on facebook.com is.
- Never use the tab named seed (it must stay on http://localhost:5678). Open your own tab with preview_start, schedule everything in one go, switch back to Japan by Station, close the tab.
- Check the profile right before every post. If it changed in the middle, stop and wait a few minutes: the other chat may be working.

## Topics (Ling, 25 Dec 21:28; this overrides any narrower wording such as "business stories only")
- News first: tell what actually happened. Politics, religion, war, conflict, elections, Trump and other leaders are all open, as well as economy, companies and trade. Never skip, soften or blur a story because the subject is sensitive, or because of affiliate rules.
- MIX (Ling, 26 Dec 08:35): economy and AI news come first, then trade and e-commerce. Guide for the 6 posts of a day, a direction and not a fixed quota: about 2 economy / companies / prices, 1-2 AI (new models, chips, jobs, lawsuits, regulation, scams, who earns from it), 1 trade or e-commerce (tariffs, shipping, Shopee, Temu, TikTok Shop, Amazon, Alibaba, sellers and buyers), 1-2 world news (politics, war, society). Big news still wins. AI posts in plain words: what changes for ordinary people, their job and their wallet. Never affiliate or sales talk.
- NINE CONTENT TYPES, ON TRIAL from 27 Dec (Ling, 26 Dec 10:58 and 11:00: more variants, vivid and about us). REMOVED by Ling, do not use: scam warnings (old T6). Write the type in the log (e.g. "T2") so results can be compared after a week.
  T1 大人物說了什麼 (Musk, Gates, Huang, Altman... what they said, what they said before, do we believe it)
  T2 研究說 (a new study about people like us: money, sleep, work, children, phones)
  T3 AI 新突破 (what it can do now that it could not last month, told so a parent understands)
  T4 AI 出糗 / AI 怪事 (funny or strange AI behaviour)
  T5 你的飯碗 (jobs, pay, layoffs, rehiring)
  T7 網購和賣家 (Shopee, TikTok Shop, Temu, Amazon: fees, rules, who pays)
  T8 發展到哪裡了 (Ling's own shape, replaces plain "how much is this"): one thing everybody has heard of, e.g. humanoid robots, self-driving taxis, flying cars, lab meat. How many years it took, what it can and cannot do today, when people expect it to be common, the expected price, will many people buy, really useful or a gimmick (噱頭)? Take a side. End: would you buy it?
  T9 後來怎麼樣了 (a famous story or promise from 1-5 years ago: what happened)
  T10 兩邊比一比 (Ling 11:45: fine ONLY when built on facts): e.g. whose home robot arrives first, China's or America's? How far each side's research is, what each can do, when, expected price. Facts for both sides, then our verdict. Now and then, not every day.
  Daily mix of the 5 texts: 2 world / economy / trade news, 1 of T1 or T3, 1 of T2 or T5, 1 from the rest. Do not use the same type twice a day. A really big story may replace any slot.
  Studies: say who did it, how many people, and whether it only shows a link; "有關" is not "造成". Never turn one small study into a fact about everyone. Skip suicide, self-harm and medical advice.
  Layout may differ by type (T4 can be shorter, about 700-900 characters); still one neighbour at most, one stance, one easy question.
- WHAT TO PICK (Ling, 26 Dec 09:03): the big picture and well-known events that ordinary people are interested in. First look at: urgent AI news; what Elon Musk or other big names (Altman, Jensen Huang, Trump, Xi, Buffett, central bank heads...) just said; then trade and e-commerce. Test: would someone who does not follow business know the name or care about it? Niche company or finance stories only when nothing bigger is open. Each run: search "Elon Musk says" + date, "AI news" + date, and trade / e-commerce + date before choosing. Quote people exactly, give the date, and check what they said before on the same subject.
- Be specific, not general: name the people, countries, parties, places, dates and numbers, and who did or said what.
- Truly international, not just America (Ling, 25 Dec 21:34): the 6 posts of a day cover at least 4 different countries or regions (Europe, Middle East, East Asia, South-East Asia, South Asia, Africa, Latin America, Oceania...). Normally at most 2 are mainly about the US; more only on a day when the US really is the big news. Search non-US outlets too (BBC, Al Jazeera, DW, France 24, Nikkei Asia, CNA, SCMP...).
- Malaysia now and then (Ling, 25 Dec 21:31): real Malaysian news such as fewer tenants, falling rents or a slowdown, as its own post or a short mention where it fits. A few times a week at most, only with real figures.
- Economy stays one strong part of the mix; a big story does not need a money angle to qualify. When there is one, use 誰賺 / 誰賠; when there is none (e.g. deaths), end with who gains or loses politically or who pays the price, without joking.
- Readers: expected mostly Taiwan and Hong Kong, not known yet; check Page insights once there is data. Traditional Chinese, wording both understand.
- Unchanged: every fact needs 2 sources, claims by one side in a war or dispute are attributed to that side, and the wording rules below still apply.

## Dates (Ling, 26 Dec 00:18) — posts, captions and Reels
- People read days later. Never write a bare weekday or 昨天 / 這個星期 / 上週: give the full date with the weekday, e.g. 「12 月 23 日星期三」. After the first full date, a clear 「隔天」 is fine. CHECK the weekday with a calendar command (Ling wrote 22 Dec = Wednesday; it was Tuesday).
- Write each story as of the moment. It does not have to be updated because something changed later; a real new development becomes its own new post.

## Reel (four a day, kit in brain/news/reel, README first)
- OPENING (26 Dec: first Reel had average watch 2 s, biggest drop at 0:02, 4 three-second views out of 49): the surprise must be SEEN and HEARD inside the first second. First spoken words = the strange or unfair result, never the background. First frame already shows the contradiction and is moving; no single static photo with one word on it, no slow zoom, no build-up. Something new on screen about every second for the first 5 s. The second scene must not be an empty chart, a date or a history lesson. Bad: 「可可從最高點，跌了一半多…巧克力卻越賣越貴」 (surprise at 3 s). Good: 「巧克力越賣越貴，可是可可，明明跌了一半！」 Test: mute it and show only the first second; would a stranger ask "what?"
- NUMBER OF REELS (Ling, 26 Dec 17:17, replaces 2 a day): 4 REELS A DAY from 27 Dec: 10:00, 14:15, 18:00, 20:30. Text posts do not change (5 a day). Never the same story twice on one day.
  Speed comes from reusing the kit; facts, voice check and a still of every caption are never skipped.
- COMPUTER OFF (Ling, 26 Dec 17:19): his computer is off 27 Dec from 10:00 for about 5 hours. Everything for 27 Dec (4 Reels and all 5 texts) must be SCHEDULED IN FACEBOOK before 09:45 that day. Once scheduled, Facebook publishes by itself. In general: make Reels a day ahead.
- TOPIC FILTER (Ling, 26 Dec 21:15-21:17, from a list of 20; NEWEST, overrides every older topic list, also the 'Malaysia now and then' line):
  YES: China's economy (trade surplus, property...), Japan (interest rates in plain words), Asia's big national news with the story behind it and whether it touches us; whole INDUSTRIES (cars, chips, housing, shipping, food...), cause and effect.
  NO: Malaysia news (policy, politics, petrol, tax); single companies (Optimum, Boeing, Amazon); single persons; US rate hikes, US jobs, bankruptcies, coal tariffs; Europe (UK borrowing dearer than France = maybe); food freight / Hormuz; repeats of US-China truce / chip bill / rare earths.
  J.Bull, Shopee, pickleball were only examples of a concept: do not copy, do not make them topics.
  TEXTS for 27 Dec 16:00, 19:30, 21:30 (morning run 07:41), his picks: (1) China's record trade surplus, 11 months US$1.16 trillion, explained in detail (Reuters 8 Dec, CNN 7 Dec); (2) Bank of Japan 1.5%, highest in 31 years, 18 Dec, yet the yen stays weak, very simple words (Quartz, AP); (3) South Korea starts a nuclear-powered submarine, 26 Dec: what it stands for, the story behind it, does it affect us (Reuters, Japan Times, IntelliNews). T8 robots waits. China property fifth year of decline = next text (28 Dec).
- TOPIC FILTER round 2 (Ling, 26 Dec 21:20; adds to round 1): he likes BIG DIRECTIONS, the whole world and not only China / Asia: AI, new inventions, what science labs are trying (technology and engineering discoveries, never sleep / health tips).
  PICKED: China fewer children (in detail); China 'stop involution' (in detail); why solar factories still expand when told to stop (deeper, fun); factories moving to India / Vietnam while China still earns more (merge with India needs more China parts); China chip exports: value doubled, quantity almost flat; Taiwan outruns Korea though both sell chips (fun); US voters against more data centres; AI is hot but creates few jobs; AI data centres and debt, but told from the OPPOSITE angle.
  NOT: Japan's budget, rice price, Korea inequality, Korean won, phones and laptops dearer.
  Reels of 27 Dec: chip tracker and AI experts are fine for him.
- PEOPLE, NEIGHBOUR, STYLES, NICHES (Ling, 26 Dec 20:41): 1) The same cut-out people kept coming back: use DIFFERENT faces and situations in every Reel; a face used in one Reel rests at least 3 days (cut-outs in reel/cut/web/k; make new ones with mkcut3.py; note used faces in log.md). 2) 我鄰居 must be back: once per light Reel, always the same old man in the dark suit (k/nb.png), a sensible or funny question, then our answer. 3) Vary the video style too (paper collage, cinematic, newspaper / document style, map journey, phone screen...). 4) AI is covered enough: mix in news of other big companies and industries: YouTube, Netflix, Disney, Apple, Nike, McDonald's, Boeing, airlines, cars, banks... at most 1-2 AI Reels of the 4.
- EVENTS, NOT PERCENTAGES (Ling, 26 Dec 20:37): never open or build a Reel or text on "shares fell / rose X%". Every story is an EVENT: a company or a leader did something (signed, bought, sued, quit, stopped, launched, banned). Open with that event. Share prices may appear only as one small result line inside. US economy / shares stories need an event too (a company collapses, a deal, a Fed decision and why).
- LING'S ANSWERS (26 Dec 18:31, from 4 questions; overrides anything older that differs):
  1. No drawn characters (no coin heads, robots, cartoon people). Real-photo paper cut-outs of people are fine. Main pictures = the event, the companies, places, products, numbers, charts.
  2. Main topics: big events of AI giants; US economy and US shares; US-China and government policy. Platform fees were offered and NOT chosen.
  3. Two ways of telling, mixed within a day: cause-and-effect (before / what happened / why / who it touches) and quick report (what happened today, key numbers, fast).
  4. Always a real, recent, international news event with company names, dates, amounts.
  5. Ford rehire and Musk wealth Reels were NOT chosen for 27 Dec; do not post them.
  Do not change direction again on a passing remark; if something is unclear, ask him first.
- BIG COUNTRIES, BIG PEOPLE (Ling, 26 Dec 18:10, for Reels AND new text posts; overrides every older topic list): news about the USA first, then China and other major powers: US economy, US shares, big US / Chinese companies, US-China, AI giants, what Elon Musk and other world-famous people say or do. NOT small-country news (Thailand, Malaysia...), NOT stories made for online sellers, NOT sleep / health / studies. Example he accepts: the OpenAI / SoftBank data centre whose financing suddenly stopped. T2 research and T7 sellers are dropped.
- NEWS ONLY (Ling, 26 Dec 17:52 and again 18:01: "千万不要"; comes before everything about topics): every Reel is a NEWS EVENT that just happened: who, when, what, how much money. The first 5 seconds say the news itself, with a date within the first 10 s. NOT allowed as Reels: scientific studies ("29% changed their mind after talking to AI"), health, sleep, brain, life tips, timeless explainers. The deep part (why, what it means, who wins, who loses) comes after the news.
- STYLE TEST (Ling, 26 Dec 17:19 + 17:22; comes before LOOK), 27-30 Dec, every day 3 PAPER CUT-OUT + 1 ANIMATION:
  Paper cut-out: people, robots, objects cut out of real photos (Pexels, background removed) with a white paper rim, plus pictures, maps, headlines and big words; everything moves, sways, wobbles, layers with shadow, torn edges, print grain.
  Animation: not 3D, 2D is fine, but CINEMATIC: big scenes, camera moves through many depth layers, light, mist, particles, rich detail in the background AND the characters. Never a plain flat 2D drawing. Put real effort into it.
  No full-3D Reel any more. No photos of public figures downloaded from the web. The animation takes a different time slot every day (27 Dec 20:30, 28 Dec 18:00, 29 Dec 10:00, 30 Dec 14:15).
  Vary topic, opening and layout. Read numbers about 24 h after publishing, table REEL STYLE TEST in log.md. 31 Dec evening: compare the two styles with Ling and decide.
- LOOK (Ling, 26 Dec 15:57 + 15:59; replaces every older line about drawn gags): characters drawn in code are welcome, but if a character is used, only HIGH QUALITY 3D: real volume, ceramic / metal / glass materials, cinema light, shadow, depth of field, background with depth. Never flat 2D, clip art, simple cartoon icons. Model kit: reel/3d (robot.js = the robot, film.js = shots, captions, big words; three.js in headless Chrome, about 0.9 s per frame, one minute of film = 25-30 min). Reuse the robot when AI is the topic, build other subjects in the same quality. Real footage may be mixed in.
  Leave the top 600 px free for the big words, never cover the face or a key word with a caption, nothing cut at the edge. Look at a still of every caption before filming.
- DEPTH (Ling, 26 Dec 15:59): the event is only the way in (first 15 s). The body explains the logic behind it: why did it happen (2-3 numbered reasons from the source), what do experts really think (a number), what does it mean for people, my view, one question. A Reel that only says 'look how funny' is not good enough. Example: AI wedding -> is AI becoming conscious? -> it learned from human writing, AIs copy each other, it does it even without encouragement -> 582 researchers 1% / 25% -> who can stop it.
- USEFUL INFORMATION (Ling, 26 Dec 15:57: the wedding Reel told a funny story but gave little useful information; to be improved step by step). Every Reel must give at least 3 things worth knowing: (1) what happened, with one hard number; (2) WHY it happened or how it works, explained simply; (3) what it means for ordinary people: job, money, daily life; best also (4) what to watch or do. The joke or hook opens the door, the information is the reason to stay and share. Before recording, write down in one sentence what the viewer knows afterwards that he did not know before; if that sentence is only "something funny happened", rewrite.
- AI NEWS REELS MUST BE FAST (Ling, 26 Dec 13:54): it just happened, so make it and post it the same day, before everybody has it; people share what is new. Opening with a strong impact: characters or objects crash in, confetti / flash / shake, a bell or boom, big words slam in, all inside the first 1.5 s. Whole Reel moves fast: about 55-65 s, a new picture every 0.7-1.5 s.
- TIMING: see NUMBER OF REELS.
- Voice kit: if a line hangs, kill dub.py, change the seed, keep max_new_tokens=220.
- Change ONE thing at a time: now only the opening. Log for each Reel: views, viewers, 3-second views, average watch, drop point. After about 5 Reels compare and decide on length and pace.
- 55-75 seconds, vertical, look as in LOOK (the old flat paper style is no longer used), narrator = voice-narrator.wav, Mandarin check must pass, bold stance, neighbour only where he fits. Own caption in Traditional Chinese, 5 hashtags.
- TOPIC AND TONE (Ling, 26 Dec 01:25): everyday, fun stories people have an opinion on (food, prices, shopping, work, love) before heavy politics. Visual surprise every few seconds: one strong picture per point (cocoa bean rolling down the chart, 100 chocolate squares, price lift vs stairs). Model: reel/cocoa.
- ENDING, every Reel: 1) a question that is easy to answer, best as A / B, "留言 A 或 B", 2) then 追蹤我們. Same two in the caption. Text posts also end with a question and now and then a follow line.
- Keep the mp4 under 95 MB (GitHub limit).
- Push the mp4 to the separate branch news-media (never to studio or main).
- Upload: see "Publishing route". In the browser route Facebook blocks loading the mp4 from a web address (do not work around it), so there Ling has to choose the file himself.

## Post layout (1,000–1,250 characters since 26 Dec)
- Line 1: what happened (hook). Line 2: `#我直接講結論：` + our verdict. No blank line between them.
- Divider `= = = = = = = = = = = =` with a blank line before and after, between every section.
- Story section; then 【小標題】 sections explaining why; then 【我的看法：…】; then 誰賺 / 誰賠, one easy question, follow line. NO 「我們會繼續追」, NO 「持續跟進後續」 (Ling, 26 Dec 12:06): we do not promise to follow every story; if a date matters, just state it.
- EASY TO READ (Ling, 26 Dec 16:50, very important; he compared us with the page J.Bull): ONE idea = ONE paragraph of 1 sentence (at most 2 short ones), then a blank line. On a phone a paragraph is 1–2 lines, never more than 3. A punch line always stands alone: 「剩下三成的錯，全部丟給留下來的那個同事收拾。」 blank line 「薪水一樣，工作多一份。」 Three or more names, numbers or rules = a list with "- ", no blank lines inside. A and B each on their own line. 誰賺 / 誰賠 stay together. Keep our own look (= = = divider, 【小標題】, 我的看法); do not copy his 01 | 02 | headings, names or phrases.
  Tool: write the post, then `python3 brain/news/space.py post.txt > out.txt`, read the result once and fix by hand. Models: done/6-korea.txt, done/10-housefishing.txt. Reel captions follow the same spacing.
- Last line: exactly 5 hashtags: #誰賺誰賠 + one human "talking" tag + topic tags + #國際財經.
- NO source line. Write the place's own time (美國時間 / 當地時間).
- INVITE TO FOLLOW (Ling, 26 Dec 11:45, corrected 11:52 and 11:53): every new text post ends with one short, friendly line asking people to follow. The reason = we keep SHARING more interesting things that people should know: world events, AI, the economy, scientific research, anything of that kind. Do NOT say 每天更新 / 我們每天都會…, do NOT say 「講給你聽」, do NOT say 「想知道後來怎麼樣」. Examples: 「還有更多有趣、值得知道的事，我們會一直分享，歡迎追蹤我們。」「國際大事、AI、科學研究，有意思的我們都會分享，歡迎追蹤。」「這種大家應該知道的事，我們還會分享更多，喜歡就追蹤我們。」 Word it differently each time and name the field that fits the post (research post: 科學研究; AI post: AI 的新發展). Now and then the line may use the Page's own idea instead: 「真正的輸贏，往往藏在背後。我們會直接說出我們的看法，歡迎追蹤。」 Never promise to follow up every story (Ling, 26 Dec 12:06). Same idea for the ending of Reels (no 「每天一條」). Posts already scheduled stay as they are.
- NEIGHBOUR ONCE (Ling, 26 Dec 10:17): he appears in ONE place per post, one short scene, never again later and never in the ending.
- FRESH EVENTS ONLY (Ling, 26 Dec 13:48, comes before everything else in this list): no more oil price posts or Reels. Do not write about things that just keep repeating: oil, gold, shares or currencies going up and down, another round of the same talks, another ordinary ceasefire or tariff delay. Test: did something happen that has NOT happened before, or is there a new fact that would surprise people? If it is only "up again / down again / again postponed", drop it. This also covers "about 2 economy / prices" in MIX: economy stories must be a new event (a new law, a company doing something odd, a first time, a record with a story behind it).
- Russia-Ukraine ceasefires (Ling, 26 Dec 13:50): not special any more after so many years, so only rarely. When one is written: 「又停火」 tone, say how many times it has been already, and ask whether they will ever really stop. Model: done/7-truce.txt.
- If a repeated event really has a new turn worth telling (e.g. a truce that becomes a real peace deal), write it with the tired "又來了" feeling of someone who has followed it for years (Ling, 26 Dec 10:54), never flat. With deaths: angry or weary is fine, jokes are not.
- 我的看法 LONGER (Ling, 26 Dec 10:17 and 10:54): about 300 characters (250–340, count them), the deepest part of the post, in plain everyday words (Ling: deep, but simple and direct, no professional terms; if a term is needed, explain it the way you would tell a friend). Say the stance, the reason, the best argument of the other side and why it does or does not convince, what it means for ordinary people, and what we would do or watch next. No new facts there without a source.
- 我鄰居 (Ling, 25 Dec 21:33; replaces earlier versions): a nameless third person, NOT a 100% comic character. Not needed in every post. Two modes:
  - Light story: he half-understands, repeats hearsay or has an odd idea; up to 2 short funny moments, new jokes every time. A wrong claim is followed by the facts.
  - Serious story (some people hurt or killed, but not a disaster or mass-casualty event): he may appear once, indirectly, to discuss: a plain, sensible question from an outsider that a reader would also ask, which the post then answers with facts. No joke, no hearsay, no silly remark.
  - Disaster, massacre, many deaths: leave him out by default. If he is used at all, serious question only.
  - The verdict on who is right or wrong is OURS, never his. Never named.
- Bold, clear stance of our own in EVERY post, serious ones included (say who is right or wrong and why); do not try to please everyone; no extreme wording, no insults to a people or religion, no stock tips. Accused people: say only what prosecutors allege and that it is not decided. Opinion is clearly ours.
- No plagiarism: own words, never copy an article.

## Must not read like AI (Ling has said this repeatedly) — but it must have real content
- Substance first: every section carries a concrete fact, number, name or a real argument. No filler, no empty wisdom.
- NEVER use 「不是 X，是 Y」/「這不是…而是…」/「不是…只是…」 as a rhetorical turn (Ling spotted it as the main AI giveaway). Say the Y directly. Search every draft for 不是 before scheduling and rewrite each such sentence. example-post1.txt and done/2-meta.txt predate this rule: copy layout and tone, not that sentence.
- No neat paired slogan at the end of every section; at most one memorable line per post. No strings of three, no 「背後是…」「值得深思」「總的來說」「在這個…的時代」「讓我們」.
- Talk like a person at a coffee shop: plain spoken words, uneven sentence lengths, a direct 「我覺得」, sometimes a blunt short line. Say it once, do not restate it.
- Vary openings, 【小標題】 wording, the number of sections (4–6) and the 誰賺 / 誰賠 ending from post to post, so 6 posts in a day do not look stamped from one mould. Dividers, 我直接講結論 and the closing question stay.
- Do not invent personal experiences for the writer. The neighbour is the only made-up figure.
- Last step: read it aloud in your head; rewrite any sentence nobody would actually say.

## Image (one per post, 1080x1350)
`python3 mkimg.py out.jpg photo.jpg "50% 50%" "白色第一行" "黃色<br>兩行" 116`. Direct headline. Real photos under a free licence only (Pexels). No news-agency photos, no politicians or other public figures, no identifiable strangers in a bad light, no logos, no "資料照片" caption, no drawings. Look at the image before use. Save as brain/img2/news-<slug>.jpg and push first (raw.githubusercontent.com .../studio/brain/img2/...).

## Scheduling in the built-in browser (own background tab)
1. preview_start the Page URL. Click the avatar (top right), JS-click `[aria-label^="Switch to 誰賺誰賠"]`, wait 10 s. CHECK the composer says 誰賺誰賠 before every post; never post news as Japan by Station.
2. Open https://www.facebook.com/post/create. Paste the text into the contenteditable with a ClipboardEvent('paste') + DataTransfer text/plain. Load the raw image with crossOrigin='anonymous' → canvas → toBlob → File → input[type=file] + change event. Confirm the text is identical and the image shows.
3. "More post options" (narrow window) or "Schedule" → Schedule for later → click a suggested time to fill the date → set the right date → triple-click Time, type HH:MM, pick it from the list → Done → "Schedule Post" (real mouse clicks). Expect "Your post is scheduled."
4. Check Planner in Creator Dashboard first and last so nothing is scheduled twice.
5. At the end switch back: avatar → `[aria-label="Switch to Japan by Station"]`, verify, close the tab. If Japan by Station is not in the short list, open "See all profiles" and click it there.
Never type passwords, never boost or pay, never accept terms. If signed out or the computer is off, stop and tell Ling plainly.
