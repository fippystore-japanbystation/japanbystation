import {chromium} from '/home/claude/cut/web/node_modules/playwright-core/index.mjs';import path from 'path';import fs from 'fs';
const [,,html,out,ts]=process.argv;const B=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--disable-gpu','--allow-file-access-from-files']});const p=await B.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+path.resolve(html));
if(ts.includes(':')){const [a,b]=ts.split(':').map(Number);fs.mkdirSync(out,{recursive:true});for(let f=0;f<Math.round((b-a)*30);f++){const d=await p.evaluate(t=>{frame(t);return document.getElementById('c').toDataURL('image/jpeg',.92)},a+f/30);fs.writeFileSync(`${out}/${String(f).padStart(4,'0')}.jpg`,Buffer.from(d.slice(23),'base64'))}}
else{await p.evaluate(t=>frame(t),+ts);await p.screenshot({path:out,type:'jpeg',quality:90})}
await B.close();console.log('ok');
