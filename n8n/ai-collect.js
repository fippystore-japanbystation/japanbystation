// JbS AI question reply · COLLECT (every 3 min). Ling 13 Dec 23:30: "my goal is fully automation" / "我要n8n reply".
// Finds real travel QUESTIONS (comments on our posts + DMs) that the keyword workflow (qFv4OoQMfBe0PVat) does NOT handle
// (no keyword, no "DM"), picks the best-matching guides from keywords.json, and builds a Gemini request per question.
const TOKEN = '__TOKEN__';
const G = 'https://graph.facebook.com/v21.0';
const S = $getWorkflowStaticData('global');
S.seen = S.seen || {}; S.queue = S.queue || []; S.drafts = S.drafts || []; S.cc = S.cc || {};
if (S.dry === undefined) S.dry = true;                 // phase 0: drafts only. Set S.dry=false to send.
const http = (o) => this.helpers.httpRequest({ json: true, ...o });
const now = Date.now(); const MAX = 4;
if (!S.ig || !S.pageToken || now - (S.found || 0) > 864e5) {
  const pages = await http({ url: `${G}/me/accounts`, qs: { fields: 'id,access_token,instagram_business_account{id,username}', access_token: TOKEN } });
  const p = (pages.data || []).find(x => x.instagram_business_account) || {};
  S.ig = p.instagram_business_account && p.instagram_business_account.id; S.igUser = p.instagram_business_account && p.instagram_business_account.username;
  S.page = p.id; S.pageToken = p.access_token; S.found = now;
}
const kw = await http({ url: 'https://japanbystation.com/keywords.json', qs: { t: Math.floor(now / 60000) } });
const words = Object.keys(kw);
const hasKeyword = t => words.some(w => new RegExp(`(^|[^A-Z0-9])${w}([^A-Z0-9]|$)`).test(t.toUpperCase())) || /(^|[^A-Z0-9])D\.?\s?M([^A-Z0-9]|$)/.test(t.toUpperCase()) || /📩|✉️/.test(t);
const toks = t => (t.toLowerCase().match(/[a-z0-9]+/g) || []);
const STOP = new Set('the a an and or to of in on for is are was it its this that with from at by be can do does how what where when which who why you your we our i my me any there here have has just like will would should could get go going im is it a about into than then them they their some more most very also not no yes ok please thanks thank'.split(' '));
const isQuestion = t => toks(t).length > 4 && (/\?/.test(t) || /^(how|what|where|when|which|is|are|can|could|do|does|should|any|anyone|why|would|will|did|has|have)\b/i.test(t.trim()) || /\b(how (do|to|much|long|far)|is it|are there|can i|can we|should i|any tips|recommend)\b/i.test(t));
// unique guides
const guides = []; const seenU = new Set();
for (const [K, g] of Object.entries(kw)) { if (!g.url || seenU.has(g.url)) continue; seenU.add(g.url);
  const tl = (g.teaser && g.teaser.lines && g.teaser.lines[0]) || ''; guides.push({ K, url: g.url, title: g.title, teaser: tl.replace(/^[^:]*:\s*/, ''), book: g.book || null, bag: new Set(toks(g.title + ' ' + tl + ' ' + g.url.split('/').pop().replace(/-/g, ' ')).filter(x => !STOP.has(x) && x.length > 2)) }); }
const rank = (text, ownUrl) => { const q = toks(text).filter(x => !STOP.has(x) && x.length > 2);
  return guides.map(g => ({ g, s: q.reduce((a, x) => a + (g.bag.has(x) ? 1 : 0), 0) + (ownUrl && g.url === ownUrl ? 1.5 : 0) })).filter(r => r.s >= 1).sort((a, b) => b.s - a.s).slice(0, 3).map(r => r.g); };
const pageText = async (url) => { try { const h = await this.helpers.httpRequest({ url, json: false }); return String(h).replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>|<!--[\s\S]*?-->/g, ' ').replace(/<[^>]+>/g, ' ').replace(/&amp;/g, '&').replace(/&#39;|&rsquo;/g, "'").replace(/\s+/g, ' ').slice(0, 6000); } catch (e) { return ''; } };
let rq = { items: [], archive: [] }; try { rq = await http({ url: 'https://japanbystation.com/reels-queue.json', qs: { t: Math.floor(now / 60000) } }); } catch (e) {}
const first = s => (s || '').split('\n')[0].trim(); const kwByFirst = {}; for (const x of [...(rq.items || []), ...(rq.archive || [])]) if (x.keyword && kw[x.keyword]) kwByFirst[first(x.caption)] = x.keyword;
const cands = [];
// 1) comments on the newest 25 posts (questions are recent; private replies only within 7 days)
const media = await http({ url: `${G}/${S.ig}/media`, qs: { fields: 'id,caption,comments_count', limit: 25, access_token: TOKEN } });
for (const m of media.data || []) {
  if (cands.length >= MAX) break;
  if (S.cc[m.id] === m.comments_count) continue;
  const cs = await http({ url: `${G}/${m.id}/comments`, qs: { fields: 'id,text,username,timestamp', limit: 100, access_token: TOKEN } });
  const ownK = words.find(w => new RegExp(`COMMENT ${w}`).test((m.caption || '').toUpperCase())) || kwByFirst[first(m.caption)];
  let left = false;
  for (const c of cs.data || []) {
    if (S.seen[c.id]) continue;
    if (c.username === S.igUser || now - Date.parse(c.timestamp) > 7 * 864e5) { S.seen[c.id] = 'skip'; continue; }
    const t = c.text || ''; if (hasKeyword(t) || !isQuestion(t)) { S.seen[c.id] = 'no'; continue; }
    if (cands.length >= MAX) { left = true; continue; }
    S.seen[c.id] = 'pending';
    cands.push({ kind: 'comment', id: c.id, user: c.username, text: t, post: first(m.caption), ownUrl: ownK && kw[ownK] ? kw[ownK].url : null });
  }
  if (!left) S.cc[m.id] = m.comments_count;
}
// 2) DMs that ask something (no keyword). Phase 1 guard: skip threads where we (Ling) wrote by hand in the last 48 h.
const AUTO = /^(Hi|Hey) .{0,40}(thanks for (the|checking|messaging)|thanks so much)|feel free to ask us|ask us here|It's on (Klook|Expedia) here|^Good question/i;
try {
  const conv = await http({ url: `${G}/${S.page}/conversations`, qs: { platform: 'instagram', fields: 'updated_time,messages.limit(8){id,message,from,created_time}', limit: 20, access_token: S.pageToken } });
  for (const cv of conv.data || []) {
    if (cands.length >= MAX) break;
    if (now - Date.parse(cv.updated_time) > 23 * 36e5) continue;
    const msgs = (cv.messages || {}).data || []; const m = msgs[0]; if (!m || S.seen[m.id]) continue;
    if (!m.from || m.from.id === S.ig || m.from.username === S.igUser) { S.seen[m.id] = 'own'; continue; }
    const t = m.message || ''; if (hasKeyword(t) || !isQuestion(t)) { S.seen[m.id] = 'no'; continue; }
    const manual = msgs.some(x => x.from && (x.from.id === S.ig || x.from.username === S.igUser) && now - Date.parse(x.created_time) < 48 * 36e5 && !AUTO.test(x.message || ''));
    S.seen[m.id] = 'pending';
    cands.push({ kind: 'dm', id: m.id, user: m.from.username, from_id: m.from.id, text: t, manual, ownUrl: null,
      history: msgs.slice(1, 5).reverse().map(x => ((x.from && (x.from.id === S.ig || x.from.username === S.igUser)) ? 'US: ' : 'THEM: ') + (x.message || '').slice(0, 300)).join('\n') });
  }
} catch (e) {}
const ks = Object.keys(S.seen); if (ks.length > 6000) for (const k of ks.slice(0, ks.length - 4000)) delete S.seen[k];
const SYS = `You write Instagram DM replies for Japan by Station (japanbystation.com), an English Japan travel guide site run by a small team.
Use ONLY facts that appear in the GUIDE TEXT you are given. Never invent prices, times, dates or places.
Decide first: is this a real travel question that one of the given guides clearly covers? If not (spam, compliment, joke, complaint, off-topic, or the guides don't cover it), return send=false.
Return JSON only: {"send": true|false, "confidence": 0.0-1.0, "guide_url": "<one of the given urls>", "reason": "<short>", "messages": ["...", "..."]}
messages = 2 or 3 short DM messages, in this order:
1) A friendly greeting that thanks them for the comment or message (use @username), then "Here's our guide:" style lead-in, the guide title, and the guide url on its own line.
2) One or two short casual sentences: a light hint of what in the guide relates to their question (e.g. "it has the bus times and the catch with each"). Do NOT give the full answer or a summary with the price, time and how-to: the point is that they open the guide. Never start with "In short", "Quick answer" or "The short version".
3) Only if a BOOK LINE is given for the guide you chose: copy that BOOK LINE text and put the book url on the next line. Then, always, end this last message with: "If you need any help with your trip, feel free to ask us anything here!" (If there is no BOOK LINE, message 3 is just that sentence, or add it to message 2.)
Style: sounds like a friendly human, casual (words like "yeah" or "ohh" are fine), short lines, at most one emoji in total, never the word "honestly", no hype, no fake urgency, no clickbait, never call Klook "official".`;
return cands.map(c => ({ json: c })).length ? await Promise.all(cands.map(async c => {
  const top = rank(c.text + ' ' + (c.post || ''), c.ownUrl);
  if (c.ownUrl && !top.find(g => g.url === c.ownUrl)) { const o = guides.find(g => g.url === c.ownUrl); if (o) top.unshift(o); }
  const use = top.slice(0, 3); const texts = await Promise.all(use.slice(0, 2).map(g => pageText(g.url)));
  const ctx = use.map((g, i) => `GUIDE ${i + 1}: ${g.title}\nURL: ${g.url}\n${g.book ? `BOOK LINE: ${g.book.text}\nBOOK URL: ${g.book.url}\n` : 'BOOK LINE: (none)\n'}${texts[i] ? 'GUIDE TEXT: ' + texts[i] : 'GUIDE TEXT: (only the title is known)'}`).join('\n\n');
  const user = `${c.kind === 'comment' ? `Comment on our post "${c.post}"` : 'Direct message'} from @${c.user}:\n"${c.text}"\n${c.history ? '\nEarlier in this DM thread:\n' + c.history + '\n' : ''}\n${ctx || '(no matching guide found)'}`;
  return { json: { ...c, guides: use.map(g => ({ url: g.url, title: g.title, book: g.book ? g.book.url : null })),
    body: { systemInstruction: { parts: [{ text: SYS }] }, contents: [{ role: 'user', parts: [{ text: user }] }], generationConfig: { temperature: 0.4, responseMimeType: 'application/json' } } } };
})) : [];
