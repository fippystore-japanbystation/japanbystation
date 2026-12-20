// Paste into the built-in browser's javascript tool on a https://www.pinterest.com/japanbystation/ tab.
// Set window.__pinq = [ {id, board_id, image_url, link, title, description, alt_text}, ... ] first (from pin/queue.json, posted:false).
// 20 Dec: CAROUSEL pins too — an item with "type":"carousel" and "slides":[image urls] (2–5) is posted as ONE carousel Pin: each slide is uploaded with
//   ApiResource/update {url:'/v3/scheduledpins/image/upload/', data:{image_url}} -> image_signature, then PinResource/create with carousel_data_json
//   {carousel_slots:[{title,description,link,image_signature}], index:0} (same way pinterest.com/pin-creation-tool does it; tested 20 Dec, pin 724516658861417792).
// 9 Dec: Pinterest now answers 403 to /resource/ calls without the x-pinterest-pws-handler + x-pinterest-source-url headers (the 9 Dec morning block); they are set below.
// Ling 24 Nov: no fixed times. Waits a random 0-5 min before the first Pin, then 40-120 s (random) between Pins. Runs in the background; poll window.__pinres / window.__pindone.
window.__pinH = () => ({ 'x-csrftoken': document.cookie.match(/csrftoken=([^;]+)/)?.[1], 'x-requested-with': 'XMLHttpRequest', 'content-type': 'application/x-www-form-urlencoded', 'x-pinterest-pws-handler': 'www/[username].js', 'x-pinterest-source-url': '/japanbystation/', 'x-pinterest-appstate': 'active' });
window.__pinsig = async function (u) {
  const body = new URLSearchParams({ source_url: '/japanbystation/', data: JSON.stringify({ options: { url: '/v3/scheduledpins/image/upload/', data: { image_url: u } }, context: {} }) });
  const j = await fetch('/resource/ApiResource/update/', { method: 'POST', credentials: 'include', headers: window.__pinH(), body }).then(r => r.json());
  return j.resource_response?.data?.image_signature;
};
window.__pinpost = async function (p) {
  let { id, type, slides, posted, pin_id, board, priority, note, ...opts } = p;
  if (type === 'carousel') {
    const sigs = []; for (const u of slides) { const s = await window.__pinsig(u); if (!s) return [id, 0, null, 'slide upload failed: ' + u]; sigs.push(s); }
    opts = { board_id: opts.board_id, title: opts.title, description: opts.description, link: opts.link, alt_text: opts.alt_text, image_signature: sigs[0],
      carousel_data_json: { carousel_slots: sigs.map(s => ({ title: opts.title, description: opts.description, link: opts.link, image_signature: s })), index: 0 } };
  }
  const body = new URLSearchParams({ source_url: '/japanbystation/', data: JSON.stringify({ options: opts, context: {} }) });
  const r = await fetch('/resource/PinResource/create/', { method: 'POST', credentials: 'include', body, headers: window.__pinH() });
  const t = await r.text(); try { const j = JSON.parse(t); return [id, r.status, j.resource_response?.data?.id, j.resource_response?.error?.message]; } catch (e) { return [id, r.status, t.slice(0, 100)]; }
};
window.__pinres = []; window.__pindone = false;
(async () => { await new Promise(r => setTimeout(r, Math.floor(Math.random() * (window.__pinnowait ? 1 : 300000)))); for (const p of window.__pinq) { window.__pinres.push(await window.__pinpost(p)); await new Promise(r => setTimeout(r, 40000 + Math.floor(Math.random() * 80000))); } window.__pindone = true; })();
'started ' + window.__pinq.length;
