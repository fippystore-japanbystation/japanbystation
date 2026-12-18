# REEL FORMATS LEDGER (Ling 16 Dec 19:34: "需要你 proper 记录下哪一些 result…我不接受漏掉这回事")
Every Reel format we have ever tried is listed here with its STATUS and RESULTS. A format is never dropped silently:
only Ling, or a self-review backed by numbers, can change ACTIVE → PAUSED/DROPPED, and the line must say who, when and why.
- The Reels producer sets "format": "<id>" (one id from the table) in every new reel/specs/*.json.
- The self-review (13:13 / 21:17) fills the RESULTS table below every run and CHECKS COVERAGE: every ACTIVE format with a daily target
  must have ≥1 Reel made or waiting in the last 48 h. A missing one is a FAILURE: say it first in the message to Ling and put it
  first in "MAKE NEXT".
- The nightly review (02:41, a separate session) audits the same coverage independently and reports any gap in its scorecard.

## Daily mix (of 13; Ling 16 Dec 19:34; changed 18 Dec 00:13)
FROM 18 DEC 12:31 (Ling: "我们还是 focus 冬天好了。现在一看到其他季节 view 超少，那我的目的是 affiliate，我必须要跟着当下最多人找的东西。内容。"): ALL 13 a day are WINTER, in the rotation below (daytrip 3 · contrast 1 · gohere 1 · list 2 · transport 1 · food 1, plus the rest winter day trips/activities and staycontrast). Spring and summer are PAUSED for Reels and new site content: their unposted Reels sit in reels-queue.json "parked" (parked_reason says so). Resume only when the data shows people searching (GSC/Trends rise for cherry blossom etc.), and propose that to Ling with the numbers first; the old 1 Jan / 15 Jan ramp is cancelled.
SUPERSEDED (Ling 18 Dec 00:13: "spring and summer weak so we still focus winter now but not losing spring and summer… focus on keyword like spring or month… not sure it works"): 1 spring + 1 summer a day (moderate cut from 2+2, never 0), the other 11 winter with the rotation below (+1 daytrip, +1 list). Spring/summer Reels now run the MONTH-KEYWORD TEST (format row "monthkw"): the spoken hook and cover name the month or season people search, e.g. "Japan in April? Three cherry blossom spots near Tokyo." / "Hokkaido in July? Three lavender farms worth the trip."; set "test":"monthkw" in the spec. Compare with the earlier spring/summer Reels (no month word) at the same age.
OLD (16–17 Dec): 2 spring + 2 summer (mainly activities; no plain "where to stay in spring" list yet — but a focused STAY CONTRAST is OK, see below) · 9 winter, rotating formats: day trip/activity 3 · contrast 1 · go-here-go-there 1 · list/first-timer 2 · airport/transport 1 · food/practical 1. Never two of the same format back to back.

## Formats
| id | what | status | target/day | decided |
|---|---|---|---|---|
| list | "N things to know / I wish I knew" v3 template (Otaru, Sapporo, Furano) | ACTIVE | 2 | Ling 8 Dec |
| daytrip | one Klook day trip/activity, titled like the tour, how the day works | ACTIVE | 3 (+spring/summer ones) | Ling 15 Dec 22:53 |
| contrast | "Don't X, do Y" / "Everyone goes to X, go here instead" (split or cut), v3 voice | ACTIVE (test, back 16 Dec) | 1 | Ling 16 Dec 19:32 |
| gohere | "From <base>: one free day, go here / go there" (3 options) | ACTIVE | 1 | self-review 16 Dec + Ling 16 Dec 19:34 |
| transport | airport / trains / passes / getting around in snow | ACTIVE | 1 | Ling 15 Dec 22:52 |
| food | food / practical answers (what to wear, etc.) | ACTIVE | 1 | Ling 16 Dec 00:45 |
| spring | spring activities (sakura spots, sakura day trips…) | PAUSED 18 Dec (Ling 12:31: focus winter, views too low) | 0 (paused 18 Dec) | Ling 16 Dec 19:32; 1/day from 18 Dec (Ling 00:13, weak so far) |
| summer | summer activities (lavender, festivals, fireworks, Fuji climb…) | PAUSED 18 Dec (Ling 12:31: focus winter, views too low) | 0 (paused 18 Dec) | Ling 16 Dec 19:32; 1/day from 18 Dec (Ling 00:13, weak so far) |
| monthkw | month/season keyword in hook + cover ("Japan in April?") on every spring/summer Reel; test flag "test":"monthkw" | PAUSED 18 Dec (no spring/summer Reels now) | the 2 seasonal ones | Ling 18 Dec 00:13 |
| staycontrast | "Most people stay in X. We'd pick Y, because <one concrete reason>. X works too if …" — never call X bad; CTA "DM for our full comparison"; needs an in-depth X-vs-Y web page with booking lines for both One clear point per video, not a list of areas. Any season; Trip.com/Expedia line in the DM if the guide has one | ACTIVE (allowed, no fixed target; can fill the contrast slot) | 0–1 | Ling 16 Dec 19:47 |
| zoom | footage-only zoom-in + soft ding at each point start (titles/subtitles still) | STANDARD on every Reel | all | Ling 16 Dec 20:56 |
| len30 | 30-s version of any of the above (test flag "test":"len30") | TEST | 3 total | self-review 16 Dec |
| planner | planner screen Reels | DROPPED | 0 | Ling 15 Dec 22:43 (nobody clicked affiliate) |
| pick123 | "pick 1/2/3" engagement Reels | DROPPED | 0 | Ling 15 Dec 21:17 (all looked worse) |
| external | remakes of external videos | DROPPED | 0 | Ling 15 Dec 08:42 |
| oldstyle | pre-v3 pill/text Reels | DROPPED | 0 | Ling 8 Dec (v3 ≈5× views) |
| routes | route-card carousels | PAUSED | 0 | 3 reach (carousels only reach followers), 1 Dec |

## RESULTS (self-review fills this; median at ≥12 h old; views · avg watch % · comments/1k · DMs · saves · shares · n)
| format | latest numbers | updated |
|---|---|---|
| list | decisions/which ticket 2,426 views · 14.8 s · 4.1/1k · 62 DMs (n 10); Suica in Hokkaido 3,490 at 20 h, 8 DMs; Snow Festival 396 at 1.4 h (too young) | 17 Dec 21:25 |
| daytrip | Hokkaido 2,598 · 12.2 s · 2.3/1k · 55 DMs (n 15); outside Hokkaido 1,171 · 9.2 s · 0.5/1k · 3 DMs (n 10) | 17 Dec 21:25 |
| transport | 1,575 · 11.4 s · 2.7/1k · 49 DMs, New Chitose 3 things 33 of them (n 13); newest New Chitose flying home 3,339 at 7 h, 24 %, 6 DMs | 17 Dec 21:25 |
| contrast | old split (Nov–Dec): Kuromon 1,440 reach · 39 saves · 14 shares; Kiyomizu 255; Shibuya Sky FB 2,025 views (n 3); v3: first-Hokkaido-winter 868 at 10.5 h, 26 % watched, 0 comments; quiet-sakura swaps waiting | 17 Dec 21:25 |
| gohere | v3: Osaka 218 at 17 h (15 %), Tokyo 206 at 12 h (14 %): stuck; Sapporo half day 948 at 5 h (18 %): Hokkaido bases only | 17 Dec 21:25 |
| food | food 2,271 · 12.7 s · 1.2/1k · 6 DMs (n 4); practical 2,849 · 16 s · 1.5/1k · 7 DMs (n 3); groups re-sorted by hand | 17 Dec 21:25 |
| spring | dates 343 at 18.5 h (11 %, 1 DM), Kawazu 261 at 8.8 h (11 %): weak so far; 3 waiting | 17 Dec 21:25 |
| summer | lavender 429 at 13.7 h (10 %), Fuji climb 182 at 3.3 h (too young): weak so far; 2 waiting | 17 Dec 21:25 |
| len30 | 2 of 3 posted: Rail Pass (43 s) 571 at 24 h, 20 % watched; Osaka free day (37 s) 218 at 17 h, 15 %; third (plane or train) waiting | 17 Dec 21:25 |

## Opening speed log
- 16 Dec 20:40: winners reach point 1 at ~3 s (hook 9 words); 16 Dec Reels ~4 s (10–12 words, empty pills) with lower watch time. Rule: hook ≤ 9 words (grader Q10/Q16). 12 of 14 waiting Reels re-cut.
