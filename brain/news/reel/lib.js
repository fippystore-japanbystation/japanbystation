const W=1080,H=1920,cv=document.getElementById('c'),X=cv.getContext('2d');let g=X;
const SANS='"Noto Sans CJK TC"',SERIF='"Noto Serif CJK TC"',HAND='"LXGW WenKai TC"';
const IMG={},FR=new Map();let miss=[];
const load=(n,u)=>new Promise((r,j)=>{const i=new Image();i.onload=()=>{IMG[n]=i;r()};i.onerror=()=>j(u);i.src=u});
function clip(n,lt,N){let k=Math.max(1,Math.min(N,Math.floor(lt*30)+1)),u=`c/${n}/${String(k).padStart(3,'0')}.jpg`;
  if(FR.has(u))return FR.get(u);miss.push(new Promise((r,j)=>{const i=new Image();i.onload=()=>{FR.set(u,i);if(FR.size>24)FR.delete(FR.keys().next().value);r()};i.onerror=()=>j(u);i.src=u}));return null}
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),P=(t,a,d)=>cl((t-a)/d),mix=(a,b,p)=>a+(b-a)*p;
const eo=p=>1-(1-p)**3,ei=p=>p*p*p,eio=p=>p<.5?4*p*p*p:1-(-2*p+2)**3/2,back=p=>{const c=1.9;return 1+(c+1)*(p-1)**3+c*(p-1)**2};
function R(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const CA={};function cache(k,w,h,f){if(!CA[k]){const c=document.createElement('canvas');c.width=w;c.height=h;const o=g;g=c.getContext('2d');f(g);g=o;CA[k]=c}return CA[k]}
function at(x,y,rot,s,f,a=1){g.save();g.translate(x,y);g.rotate(rot*Math.PI/180);g.scale(s,s);g.globalAlpha*=a;f();g.restore()}
function cover(im,x,y,w,h,z=1,px=.5,py=.5){if(!im)return;const s=Math.max(w/im.width,h/im.height)*z,sw=w/s,sh=h/s;g.drawImage(im,(im.width-sw)*px,(im.height-sh)*py,sw,sh,x,y,w,h)}
// torn edge polygon, sides string marks torn sides
function edge(x0,y0,x1,y1,amp,r){const L=Math.hypot(x1-x0,y1-y0),n=Math.max(3,Math.round(L/9)),o=[];let v=0;for(let i=0;i<=n;i++){v=v*.82+(r()-.5)*amp*1.1;const p=i/n,j=v+(r()-.5)*amp*.5,nx=-(y1-y0)/L,ny=(x1-x0)/L;o.push([x0+(x1-x0)*p+nx*j,y0+(y1-y0)*p+ny*j])}return o}
function torn(x,y,w,h,amp,seed,sides='trbl'){const r=R(seed),a=c=>sides.includes(c)?amp:.6;return[...edge(x,y,x+w,y,a('t'),r),...edge(x+w,y,x+w,y+h,a('r'),r),...edge(x+w,y+h,x,y+h,a('b'),r),...edge(x,y+h,x,y,a('l'),r)]}
function poly(p){g.beginPath();p.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath()}
// paper piece with fibre-white torn rim + shadow
function piece(k,w,h,tex,o={}){const m=60,am=o.amp??9,sd=o.seed??1,sides=o.sides??'trbl';return cache('pc'+k,w+2*m,h+2*m,c=>{
  c.save();c.shadowColor='rgba(0,0,0,.55)';c.shadowBlur=34;c.shadowOffsetY=16;c.fillStyle='#f4eee2';poly(torn(m,m,w,h,am,sd,sides));c.fill();c.restore();
  const ins=o.rim??7;c.save();poly(torn(m+ins,m+ins,w-2*ins,h-2*ins,am*.8,sd+5,sides));c.clip();if(tex)c.drawImage(IMG[tex],o.tx??100,o.ty??100,w,h,m,m,w,h);if(o.draw){c.translate(m,m);o.draw(c)}c.restore()})}
function put(c,cx,cy,rot=0,s=1,a=1){at(cx,cy,rot,s,()=>g.drawImage(c,-c.width/2,-c.height/2),a)}
// footage card: rim + clipped frame, light halftone
function photo(k,im,cx,cy,w,h,rot,o={}){const b=piece('ph'+k,w,h,null,{seed:o.seed??3,amp:o.amp??8,draw:c=>{c.fillStyle='#222';c.fillRect(0,0,w,h)}});
  at(cx,cy,rot,o.s??1,()=>{g.drawImage(b,-b.width/2,-b.height/2);g.save();poly(torn(-w/2+9,-h/2+9,w-18,h-18,6,(o.seed??3)+5));g.clip();cover(im,-w/2,-h/2,w,h,o.z??1.05,o.px??.5,o.py??.5);
  g.globalAlpha=.16;g.globalCompositeOperation='multiply';g.fillStyle=dots();g.fillRect(-w/2,-h/2,w,h);g.globalCompositeOperation='source-over';g.globalAlpha=1;
  if(o.shade){const q=g.createLinearGradient(0,h*.05,0,h/2);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,`rgba(0,0,0,${o.shade})`);g.fillStyle=q;g.fillRect(-w/2,-h/2,w,h)}if(o.over)o.over();g.restore();
  if(o.tape!==0){tape(-w/2+70,-h/2+4,-38);tape(w/2-70,-h/2+6,36)}},o.a??1)}
let _d;function dots(){if(_d)return _d;const c=document.createElement('canvas');c.width=c.height=8;const q=c.getContext('2d');q.fillStyle='#fff';q.fillRect(0,0,8,8);q.fillStyle='#000';for(const[x,y]of[[2,2],[6,6]]){q.beginPath();q.arc(x,y,1.7,0,7);q.fill()}return _d=g.createPattern(c,'repeat')}
function tape(x,y,r){const c=cache('tape',190,64,c=>{c.save();poly(torn(6,8,178,46,5,77,'rl'));c.clip();c.globalAlpha=.82;c.drawImage(IMG.paper,300,900,190,64,0,0,190,64);c.fillStyle='rgba(214,190,120,.55)';c.fillRect(0,0,190,64);c.fillStyle='rgba(255,255,255,.25)';c.fillRect(0,10,190,6);c.restore()});at(x,y,r,1,()=>g.drawImage(c,-95,-32))}
function txt(s,x,y,sz,o={}){g.font=`${o.w??900} ${sz}px ${o.f??SANS}`;g.textAlign=o.al??'center';g.textBaseline='middle';if(o.ls)g.letterSpacing=o.ls+'px';if(o.sh){g.save();g.shadowColor=o.shc??'rgba(0,0,0,.6)';g.shadowBlur=o.sh;g.shadowOffsetY=o.sh/4}
  if(o.st){g.lineJoin='round';g.lineWidth=o.st;g.strokeStyle=o.sc??'#0d0c0e';g.strokeText(s,x,y)}g.fillStyle=o.c??'#fff';g.fillText(s,x,y);if(o.sh)g.restore();g.letterSpacing='0px'}
const tw=(s,sz,f=SANS,w=900)=>{g.font=`${w} ${sz}px ${f}`;return g.measureText(s).width};
// printed text with worn ink
function ink(k,s,sz,o={}){const w=Math.ceil(tw(s,sz,o.f??SANS,o.w??900)+(o.ls??0)*s.length)+40,h=Math.ceil(sz*1.45);return cache('ink'+k+s+sz,w,h,c=>{txt(s,w/2,h/2,sz,o);c.globalCompositeOperation='destination-in';c.globalAlpha=1;c.drawImage(IMG.wear,0,0,900,500,-10,-10,Math.max(w+20,900),Math.max(h+20,500))})}
function stamp(k,s,sz,col,o={}){const w=Math.ceil(tw(s,sz,SERIF))+sz*.8,h=sz*1.55;return cache('st'+k,w+30,h+30,c=>{c.strokeStyle=col;c.lineWidth=sz*.085;c.fillStyle=o.bg??'rgba(255,250,238,.9)';c.beginPath();c.roundRect(15,15,w,h,14);c.fill();c.stroke();c.lineWidth=sz*.025;c.strokeRect(15+sz*.12,15+sz*.12,w-sz*.24,h-sz*.24);txt(s,15+w/2,15+h/2-sz*.02,sz,{f:SERIF,c:col});c.globalCompositeOperation='destination-in';c.drawImage(IMG.wear,0,0,900,500,0,0,Math.max(w+30,900),Math.max(h+30,500))})}
function slam(c,t,a,x,y,r=0,s=1){if(t<a)return;const p=P(t,a,.16);put(c,x,y,r+(1-p)*9,s*mix(2.3,1,eo(p)),cl(p*2.2))}
function mark(pts,p,col,lw){if(p<=0)return;let L=0;const d=[0];for(let i=1;i<pts.length;i++){L+=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);d.push(L)}const e=L*p;g.lineCap=g.lineJoin='round';g.strokeStyle=col;g.lineWidth=lw;g.beginPath();g.moveTo(...pts[0]);let q=pts[0];for(let i=1;i<pts.length;i++){if(d[i]<=e){g.lineTo(...pts[i]);q=pts[i]}else{const f=(e-d[i-1])/(d[i]-d[i-1]);q=[mix(pts[i-1][0],pts[i][0],f),mix(pts[i-1][1],pts[i][1],f)];g.lineTo(...q);break}}g.stroke();return q}
function circ(cx,cy,rx,ry,p,col,lw){const o=[];for(let i=0;i<=60;i++){const a=-1.9+i/60*6.75,k=1+.035*Math.sin(i*.7)+i*.0012;o.push([cx+Math.cos(a)*rx*k,cy+Math.sin(a)*ry*k])}mark(o,p,col,lw)}
function hl(x,y,w,h,p,col='rgba(255,205,30,.85)'){if(p<=0)return;g.save();g.globalCompositeOperation='multiply';g.fillStyle=col;poly(torn(x,y,w*p,h,5,9));g.fill();g.restore()}
