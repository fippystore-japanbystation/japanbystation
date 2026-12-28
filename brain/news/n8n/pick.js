// 誰賺誰賠 only. Picks at most ONE queue item per run.
const S = $getWorkflowStaticData('global');
S.items = S.items || {};
const now = Date.now();
S.lastRun = new Date(now).toISOString();
let q = $input.first().json;
if (typeof q.data === 'string') q = JSON.parse(q.data);
const list = Array.isArray(q.items) ? q.items : [];
S.queueSize = list.length;
const OK = 'https://raw.githubusercontent.com/fippystore-japanbystation/japanbystation/';
for (const it of list.sort((a, b) => Date.parse(a.at) - Date.parse(b.at))) {
  if (it.type === 'thumb') {  // cover of a Reel: { id, type:'thumb', of: <id of the video item>, media: <jpg>, at }
    const v = S.items[it.of], u = it.id && S.items[it.id];
    if (!it.id || !v || !v.post || !['scheduled', 'published'].includes(v.state) || !String(it.media || '').startsWith(OK)) continue;
    if (u && (u.state !== 'error' || u.tries >= 4)) continue;
    return [{ json: { id: it.id, type: 'thumb', video: v.post, media: it.media, at: it.at } }];
  }
  if (!it.id || !it.message || !['photo', 'video', 'move', 'edit'].includes(it.type)) continue;  // move = change the time of an already scheduled post, found by its first line; edit = replace the text of an already scheduled post (first line must stay the same)
  if (!['move', 'edit'].includes(it.type) && !String(it.media || '').startsWith(OK)) continue;
  const at = Date.parse(it.at);
  if (!at) continue;
  const st = S.items[it.id];
  if (st && (st.state !== 'error' || st.tries >= 8)) continue;
  const min = (at - now) / 60000;
  if (['move', 'edit'].includes(it.type) && min < 15) continue;
  if (min < -180) { S.items[it.id] = { state: 'missed', at: it.at, tries: st ? st.tries : 0 }; continue; }
  if (min > 0 && min < 15) continue;          // too close to schedule: goes out at its time
  if (min > 28 * 1440) continue;
  return [{ json: { id: it.id, type: it.type, message: it.message, find: it.find, media: it.media, at: it.at, unix: Math.floor(at / 1000), later: min >= 15 } }];
}
return [];
