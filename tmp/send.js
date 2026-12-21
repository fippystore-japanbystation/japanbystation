const sleep=ms=>new Promise(r=>setTimeout(r,ms));
window.__go=async(handle,msgs)=>{
 const b=[...document.querySelectorAll('svg[aria-label="New message"]')][0];if(!b)return 'no new-msg btn';b.closest('div[role=button]').click();await sleep(2500);
 const d=document.querySelector('div[role=dialog]');if(!d)return 'no dialog';
 const sel=d.innerText.split('To:')[1]||'';if(sel.split('\n').filter(s=>s.trim()).length>4)return 'dialog not clean';
 const q=d.querySelector('input[name=queryBox]');q.focus();Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(q,handle);q.dispatchEvent(new Event('input',{bubbles:true}));await sleep(3500);
 let row=null;for(const c of d.querySelectorAll('input[name=IGDRecipientContactSearchResultCheckbox]')){let p=c;for(let i=0;i<8&&p;i++){p=p.parentElement;if(p&&p.innerText&&p.innerText.split('\n').map(s=>s.trim()).includes(handle)){row=p;break}}if(row)break}
 if(!row)return 'no row';row.click();await sleep(1200);
 const checked=[...d.querySelectorAll('input[name=IGDRecipientContactSearchResultCheckbox]')].filter(c=>c.checked).length;
 const chips=(d.innerText.split('To:')[1]||'').split('Chat')[0];
 const chat=[...d.querySelectorAll('div[role=button]')].find(x=>x.innerText.trim()==='Chat');if(!chat)return 'no chat btn';chat.click();await sleep(5000);
 const main=document.querySelector('main');if(!location.pathname.startsWith('/direct/t/')||!main.innerText.includes(handle))return 'thread check failed '+location.pathname+' checked='+checked;
 const path=location.pathname;
 for(const m of msgs){if(location.pathname!==path)return 'moved';const box=document.querySelector('div[contenteditable="true"][role="textbox"]');box.focus();document.execCommand('insertText',false,m);await sleep(700);box.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',code:'Enter',keyCode:13,which:13,bubbles:true}));await sleep(9000)}
 await sleep(2000);const t=document.querySelector('main').innerText;return path+' sent:'+msgs.map(m=>t.includes(m.slice(-40))).join(',')};
