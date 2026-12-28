// Stops unless the token belongs to 誰賺誰賠, and never posts the same text twice.
const S = $getWorkflowStaticData('global');
const it = $('Pick').first().json;
const r = $input.first().json;
const p = r.body || r;
if (!p || !p.id || p.error) {
  S.token = { ok: false, at: new Date().toISOString(), error: (p && p.error && p.error.message) || 'no answer from Facebook' };
  return [];
}
if (!String(p.name || '').includes('誰賺誰賠')) {
  S.token = { ok: false, at: new Date().toISOString(), error: 'WRONG PAGE: ' + p.name };
  return [];
}
S.token = { ok: true, at: new Date().toISOString(), page: p.name };
if (it.type === 'thumb') return [{ json: { id: it.id, at: it.at, thumb: true, media: it.media, url: 'https://graph.facebook.com/v25.0/' + it.video + '/thumbnails' } }];
const line = t => String(t || '').split('\n')[0].trim();
const seen = [...((p.scheduled_posts || {}).data || []), ...((p.posts || {}).data || [])];
const twin = seen.find(x => line(x.message) === line(it.message));
if (it.type === 'move' || it.type === 'edit') {
  const s = ((p.scheduled_posts || {}).data || []).find(x => line(x.message) === line(it.find || it.message));  // find = old first line, when an edit changes it
  if (!s) { S.items[it.id] = { state: 'error', error: 'no scheduled post with this first line', at: it.at, tries: 3 }; return []; }
  return [{ json: { id: it.id, at: it.at, later: true, url: 'https://graph.facebook.com/v25.0/' + s.id, edit: it.type === 'edit', body: it.type === 'edit' ? 'message=' + encodeURIComponent(it.message) : 'scheduled_publish_time=' + it.unix } }];
}
if (twin) { S.items[it.id] = { state: 'already on Facebook', post: twin.id, at: it.at, tries: 0 }; return []; }
const f = it.type === 'photo' ? { url: it.media, caption: it.message } : { file_url: it.media, description: it.message };
if (it.later) { f.published = 'false'; f.unpublished_content_type = 'SCHEDULED'; f.scheduled_publish_time = it.unix; }
const body = Object.entries(f).map(([k, v]) => encodeURIComponent(k) + '=' + encodeURIComponent(v)).join('&');
return [{ json: { id: it.id, at: it.at, later: it.later, url: 'https://graph.facebook.com/v25.0/' + p.id + '/' + (it.type === 'photo' ? 'photos' : 'videos'), body } }];
