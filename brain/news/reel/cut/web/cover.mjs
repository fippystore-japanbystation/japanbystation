// Reel cover: node cover.mjs jobs.json   (all words inside the middle 4:5 = y 285-1635, so the feed crop never cuts them)
import {chromium} from 'playwright-core';import http from 'http';import fs from 'fs';import path from 'path';
const J=JSON.parse(fs.readFileSync(process.argv[2]));
const M={'.html':'text/html','.js':'text/javascript','.json':'application/json','.css':'text/css','.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2'};
const srv=http.createServer((q,r)=>{const f=path.join(process.cwd(),decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end();return}r.writeHead(200,{'content-type':M[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(0);
const B=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--disable-gpu']});
for(const j of J){const p=await B.newPage();p.on('pageerror',e=>console.log(j.r,'ERR',e.message));
await p.goto(`http://localhost:${srv.address().port}/index.html?r=${j.r}`);await p.evaluate(()=>boot());
const d=await p.evaluate(async j=>{for(const n of['TT','caption','H1','strip'])if(typeof window[n]=='function')window[n]=()=>{};
await frame(j.t,Math.round(j.t*30));const c=document.createElement('canvas');c.width=1080;c.height=1920;const g=c.getContext('2d');const z=j.z??1.12;g.filter='brightness(1.12) saturate(1.12)';g.drawImage(cv,(1080-1080*z)/2+(j.ox??0),j.oy??0,1080*z,1920*z);g.filter='none';
let G=g.createLinearGradient(0,0,0,900);G.addColorStop(0,'rgba(4,6,20,.92)');G.addColorStop(.62,'rgba(4,6,20,.62)');G.addColorStop(1,'rgba(4,6,20,0)');g.fillStyle=G;g.fillRect(0,0,1080,900);G=g.createLinearGradient(0,0,0,330);G.addColorStop(0,'rgba(4,6,20,1)');G.addColorStop(.8,'rgba(4,6,20,1)');G.addColorStop(1,'rgba(4,6,20,0)');g.fillStyle=G;g.fillRect(0,0,1080,330);
G=g.createLinearGradient(0,1300,0,1920);G.addColorStop(0,'rgba(4,6,20,0)');G.addColorStop(.35,'rgba(4,6,20,.75)');G.addColorStop(1,'rgba(4,6,20,.92)');g.fillStyle=G;g.fillRect(0,1300,1080,620);
const F=s=>`900 ${s}px "Noto Sans CJK TC"`;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';
const T=(s,y,max,col,cap)=>{g.font=F(100);let z=Math.min(cap,max/g.measureText(s).width*100);g.font=F(z);g.save();g.shadowColor='rgba(0,0,0,.8)';g.shadowBlur=30;g.shadowOffsetY=8;g.strokeStyle='#05060e';g.lineWidth=z*.17;g.strokeText(s,540,y);g.restore();g.fillStyle=col;g.fillText(s,540,y);return z};
g.font=F(40);g.textAlign='left';g.fillStyle='#e0281e';g.fillRect(64,318,10,44);g.fillStyle='#fff';g.fillText('誰賺誰賠｜國際財經',90,341);g.textAlign='center';
T(j.a,488,960,'#ffffff',200);T(j.b,714,960,'#ffd92e',210);
if(j.s){g.font=F(66);let z=Math.min(66,860/g.measureText(j.s).width*66);g.font=F(z);const w=g.measureText(j.s).width+76;g.fillStyle='#d5251d';g.beginPath();g.roundRect(540-w/2,1478,w,116,18);g.fill();g.fillStyle='#fff';g.fillText(j.s,540,1538)}
return c.toDataURL('image/jpeg',.92)},j);
fs.writeFileSync(j.o,Buffer.from(d.slice(23),'base64'));console.log(j.o);await p.close()}
await B.close();srv.close();
