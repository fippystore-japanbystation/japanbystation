// middle + end frame of every shot
import {chromium} from '/home/claude/cut/web/node_modules/playwright-core/index.mjs';import http from 'http';import fs from 'fs';import path from 'path';
const srv=http.createServer((q,r)=>{fs.readFile(path.join('/home/claude/cut/bg3d',q.url.split('?')[0]),(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':q.url.endsWith('.js')?'text/javascript':q.url.endsWith('json')?'application/json':'text/html'});r.end(d)})}).listen(0);
const B=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await B.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.log('ERR',e.stack);process.exit(1)});
await p.goto(`http://localhost:${srv.address().port}/index.html`);await p.waitForFunction('window.ready',null,{timeout:180000});
const st=await p.evaluate(()=>[...SH.map(s=>s[0]),END]);fs.rmSync('st',{recursive:true,force:true});fs.mkdirSync('st');const fr=(process.argv[2]||'.8').split(',').map(Number),only=process.argv[3]?.split(',').map(Number);
for(let i=0;i<st.length-1;i++){if(only&&!only.includes(i))continue;for(const f of fr){const t=st[i]+(st[i+1]-st[i])*f;const d=await p.evaluate(t=>{frame(t);return document.querySelector('body>canvas').toDataURL('image/jpeg',.9)},t);fs.writeFileSync(`st/${String(i).padStart(2,'0')}_${f}.jpg`,Buffer.from(d.slice(23),'base64'))}}
await B.close();process.exit(0);
