// CINEMATIC Reel cover: node cover2.mjs jobs.json   (all words inside the middle 4:5 = y 285-1635, so the feed crop never cuts them)
import {chromium} from 'playwright-core';import http from 'http';import fs from 'fs';import path from 'path';
const J=JSON.parse(fs.readFileSync(process.argv[2]));
const M={'.html':'text/html','.js':'text/javascript','.json':'application/json','.css':'text/css','.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2'};
const srv=http.createServer((q,r)=>{const f=path.join(process.cwd(),decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end();return}r.writeHead(200,{'content-type':M[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(0);
const B=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--disable-gpu']});
for(const j of J){const p=await B.newPage();p.on('pageerror',e=>console.log(j.r,'ERR',e.message));
await p.goto(`http://localhost:${srv.address().port}/index.html?r=${j.r}`);await p.evaluate(()=>boot());
const d=await p.evaluate(async j=>{for(const n of['TT','caption','H1','strip'])if(typeof window[n]=='function')window[n]=()=>{};
window.NOBUG=1;await frame(j.t,Math.round(j.t*30));const c=document.createElement('canvas');c.width=1080;c.height=1920;const g=c.getContext('2d');const z=j.z??1.12;g.filter='brightness(1.12) saturate(1.12)';g.drawImage(cv,(1080-1080*z)/2+(j.ox??0),j.oy??0,1080*z,1920*z);g.filter='none';

const F=s=>`900 ${s}px "Noto Serif CJK TC"`,FS=s=>`900 ${s}px "Noto Sans CJK TC"`;await document.fonts.load(F(80),j.a+j.b);
const lin=(x0,y0,x1,y1,...q)=>{const G=g.createLinearGradient(x0,y0,x1,y1);q.forEach(([p,c])=>G.addColorStop(p,c));return G},rad=(x,y,r0,r1,...q)=>{const G=g.createRadialGradient(x,y,r0,x,y,r1);q.forEach(([p,c])=>G.addColorStop(p,c));return G};
const hx=j.hx??540,hy=j.hy??1090,hue=j.hue??'255,150,60',li=j.li??1;
// bloom: the bright parts of the picture glow
const q=document.createElement('canvas');q.width=270;q.height=480;const h=q.getContext('2d');h.filter='brightness(.8) contrast(2.2) blur(9px)';h.drawImage(c,0,0,270,480);g.globalCompositeOperation='screen';g.globalAlpha=.42*Math.max(.5,li);g.drawImage(q,0,0,1080,1920);g.globalAlpha=1;
// key light and rays from behind the subject
g.fillStyle=rad(hx,hy-260,20,820,[0,`rgba(${hue},${.42*li})`],[.45,`rgba(${hue},${.12*li})`],[1,`rgba(${hue},0)`]);g.fillRect(0,0,1080,1920);
g.save();g.translate(hx,hy-200);g.filter='blur(14px)';for(let i=0;i<13;i++){const a=-Math.PI*(.06+.88*(i+.35*Math.sin(i*7.3))/12),w=.022+.02*Math.abs(Math.sin(i*3.1));g.fillStyle=rad(0,0,120,1250,[0,`rgba(${hue},${.26*(.4+.6*li)})`],[1,`rgba(${hue},0)`]);g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(a-w)*1300,Math.sin(a-w)*1300);g.lineTo(Math.cos(a+w)*1300,Math.sin(a+w)*1300);g.fill()}g.restore();
// dust / sparks
let sd=7;const R=()=>(sd=(sd*16807)%2147483647)/2147483647;for(let i=0;i<90;i++){const x=R()*1080,y=300+R()*1300,r=1+R()*R()*7;g.fillStyle=`rgba(${hue},${.15+R()*.6})`;g.beginPath();g.arc(x,y,r,0,7);g.fill()}
g.globalCompositeOperation='source-over';
// grade: dark top and bottom, vignette
g.fillStyle=lin(0,0,0,930,[0,'rgba(2,4,14,1)'],[.3,'rgba(2,4,14,.95)'],[.68,'rgba(2,4,14,.6)'],[1,'rgba(2,4,14,0)']);g.fillRect(0,0,1080,930);
g.fillStyle='rgb(2,4,14)';g.fillRect(0,0,1080,262);g.fillStyle=lin(0,262,0,330,[0,'rgba(2,4,14,1)'],[1,'rgba(2,4,14,0)']);g.fillRect(0,262,1080,68);
g.fillStyle=lin(0,1270,0,1920,[0,'rgba(2,4,14,0)'],[.36,'rgba(2,4,14,.82)'],[1,'rgba(2,4,14,1)']);g.fillRect(0,1270,1080,650);
g.fillStyle=rad(540,1000,480,1080,[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,8,.72)']);g.fillRect(0,0,1080,1920);
g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';
const T=(s,y,max,cols,glow,cap)=>{g.font=F(100);const z=Math.min(cap,max/g.measureText(s).width*100);g.font=F(z);g.save();g.shadowColor=glow;g.shadowBlur=70;g.strokeStyle='#03040c';g.lineWidth=z*.15;g.strokeText(s,540,y);g.shadowBlur=26;g.shadowColor='rgba(0,0,0,.95)';g.shadowOffsetY=12;g.strokeText(s,540,y);g.restore();
g.fillStyle='#5a2c08';if(cols[3])g.fillStyle=cols[3];g.fillText(s,540,y+z*.03);g.fillStyle=lin(0,y-z*.48,0,y+z*.48,[0,cols[0]],[.47,cols[1]],[.53,cols[2]],[1,cols[0]]);g.fillText(s,540,y);g.lineWidth=2;g.strokeStyle='rgba(255,255,255,.55)';g.strokeText(s,540,y-1);return z};
g.font=FS(40);g.textAlign='left';g.fillStyle='#e0281e';g.fillRect(64,318,10,44);g.fillStyle='#fff';g.fillText('誰賺誰賠｜國際財經',90,341);g.textAlign='center';
T(j.a,498,980,['#ffffff','#dfe9ff','#b4c6ea','#3a4668'],'rgba(120,170,255,.75)',206);T(j.b,730,980,['#fff3a8','#ffd437','#ffad14','#7a3a05'],'rgba(255,140,30,.95)',222);
if(j.s){g.font=FS(68);const z=Math.min(68,900/g.measureText(j.s).width*68);g.font=FS(z);const w=g.measureText(j.s).width;g.save();g.shadowColor='#000';g.shadowBlur=24;g.lineWidth=13;g.strokeStyle='#03040c';g.strokeText(j.s,540,1540);g.restore();g.fillStyle='#fff';g.fillText(j.s,540,1540);g.fillStyle=lin(540-w/2-20,0,540+w/2+20,0,[0,'rgba(255,60,40,0)'],[.5,'#ff3b28'],[1,'rgba(255,60,40,0)']);g.fillRect(540-w/2-20,1466,w+40,6);g.fillRect(540-w/2-20,1596,w+40,6)}
return c.toDataURL('image/jpeg',.92)},j);
fs.writeFileSync(j.o,Buffer.from(d.slice(23),'base64'));console.log(j.o);await p.close()}
await B.close();srv.close();
