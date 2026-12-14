// JbS AI question reply · SEND. Validates Gemini's draft, then sends like a person (30-60 s wait; DMs split into 2-3 messages),
// or queues it for Ling (S.queue) when the guide match isn't clear. S.dry = true -> drafts only (S.drafts), nothing sent.
const TOKEN = '__TOKEN__';
const G = 'https://graph.facebook.com/v21.0';
const S = $getWorkflowStaticData('global');
const http = (o) => this.helpers.httpRequest({ json: true, ...o });
const sleep = ms => (typeof setTimeout === 'function') ? new Promise(r => setTimeout(r, ms)) : Promise.resolve();
const rnd = (a, b) => a + Math.random() * (b - a);
const src = $('Collect').all(); const res = $input.all(); const out = []; const jobs = [];
const publicReplies = ['Good question! Sent you the details in DM 📩', 'Good question! Just sent you the details in DM', 'Good one to ask! Sent you the details in DM'];
for (let i = 0; i < res.length; i++) {
  const c = src[i].json; let d = null; let why = '';
  try { const t = res[i].json.candidates[0].content.parts[0].text; d = JSON.parse(t); } catch (e) { why = 'no/invalid model reply: ' + String(JSON.stringify(res[i].json)).slice(0, 160); }
  const g = d && (c.guides || []).find(x => x.url === d.guide_url);
  const msgs = (d && Array.isArray(d.messages)) ? d.messages.map(x => String(x).trim()).filter(Boolean) : [];
  const all = msgs.join('\n');
  if (!why) {
    if (!d.send) why = 'model: ' + (d.reason || 'not a covered question');
    else if (!g) why = 'guide_url not one of the matched guides';
    else if ((d.confidence || 0) < 0.8) why = 'low confidence ' + d.confidence;
    else if (msgs.length < 2 || msgs.length > 3) why = 'needs 2-3 messages';
    else if (!all.includes(g.url)) why = 'guide link missing';
    else if (/honestly|in short|quick answer|short version|official/i.test(all)) why = 'banned wording';
    else if (/https?:\/\//.test(all.split(g.url).join('').split(g.book || '@@').join(''))) why = 'unexpected link';
    else if ((all.match(/\p{Extended_Pictographic}/gu) || []).length > 1) why = 'too many emoji';
    else if (c.kind === 'dm' && c.manual) why = 'Ling is chatting in this thread by hand';
  }
  const rec = { when: new Date().toISOString(), kind: c.kind, user: c.user, text: c.text, guide: g ? g.url : null, conf: d && d.confidence, messages: msgs };
  if (why) { S.seen[c.id] = 'queued'; S.queue.push({ ...rec, why }); if (S.queue.length > 60) S.queue = S.queue.slice(-60); out.push({ json: { ...rec, status: 'queued', why } }); continue; }
  if (S.dry) { S.seen[c.id] = 'dry'; S.drafts.push(rec); if (S.drafts.length > 40) S.drafts = S.drafts.slice(-40); out.push({ json: { ...rec, status: 'draft' } }); continue; }
  jobs.push((async () => {
    try {
      if (c.kind === 'comment') {
        await sleep(rnd(30, 60) * 1000);
        await http({ method: 'POST', url: `${G}/${S.page}/messages`, qs: { access_token: S.pageToken }, body: { recipient: { comment_id: c.id }, message: { text: msgs.join('\n\n') } } });   // Instagram allows ONE private reply per comment
        try { await http({ method: 'POST', url: `${G}/${c.id}/replies`, qs: { message: publicReplies[Math.floor(Math.random() * publicReplies.length)], access_token: TOKEN } }); } catch (e) {}
      } else {
        const to = { id: c.from_id }; const act = a => http({ method: 'POST', url: `${G}/${S.page}/messages`, qs: { access_token: S.pageToken }, body: { recipient: to, sender_action: a } }).catch(() => {});
        await sleep(rnd(2, 5) * 1000); await act('mark_seen'); await sleep(rnd(30, 60) * 1000);
        for (const t of msgs) { await act('typing_on'); await sleep(rnd(3, 6) * 1000); await http({ method: 'POST', url: `${G}/${S.page}/messages`, qs: { access_token: S.pageToken }, body: { recipient: to, message: { text: t } } }); }
      }
      S.seen[c.id] = 'sent'; S.sent = (S.sent || 0) + 1; (S.log = S.log || []).push(rec); if (S.log.length > 60) S.log = S.log.slice(-60);
      out.push({ json: { ...rec, status: 'sent' } });
    } catch (e) { S.seen[c.id] = 'error'; S.queue.push({ ...rec, why: 'send error: ' + String(e.description || e.message || e).slice(0, 160) }); out.push({ json: { ...rec, status: 'error' } }); }
  })());
}
await Promise.all(jobs);
return out.length ? out : [{ json: { status: 'nothing' } }];
