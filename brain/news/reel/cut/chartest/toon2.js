// toon2: smooth outlined cartoon character (own design). Curved tapered limbs, hands with fingers, body lean. Feet at (x,y).
const OL='#1b1b26';
const lerp=(a,b,k)=>a+(b-a)*k,ease=k=>k<=0?0:k>=1?1:k*k*(3-2*k),lp=(A,B,k)=>[lerp(A[0],B[0],k),lerp(A[1],B[1],k)];
const dk=(c,f=.6)=>{const n=parseInt(c.slice(1),16);return'#'+[n>>16,n>>8&255,n&255].map(v=>Math.round(v*f).toString(16).padStart(2,'0')).join('')};
function T2(g){
 const ol=(f,fill,lw=7)=>{g.beginPath();f();g.fillStyle=fill;g.fill();g.strokeStyle=OL;g.lineWidth=lw;g.stroke()};
 // curved tapered limb through S -> (E) -> H ; returns end angle
 const limb=(S,E,H,w0,w1,fill,t0=0,t1=1,lw=7)=>{const C=[2*E[0]-(S[0]+H[0])/2,2*E[1]-(S[1]+H[1])/2],N=20,Lp=[],Rp=[];let ang=0;
  for(let i=0;i<=N;i++){const t=t0+(t1-t0)*i/N,u=1-t,px=u*u*S[0]+2*u*t*C[0]+t*t*H[0],py=u*u*S[1]+2*u*t*C[1]+t*t*H[1];let dx=2*u*(C[0]-S[0])+2*t*(H[0]-C[0]),dy=2*u*(C[1]-S[1])+2*t*(H[1]-C[1]);const l=Math.hypot(dx,dy)||1;dx/=l;dy/=l;ang=Math.atan2(dy,dx);const w=lerp(w0,w1,t)/2;Lp.push([px-dy*w,py+dx*w]);Rp.push([px+dy*w,py-dx*w])}
  g.beginPath();g.moveTo(Lp[0][0],Lp[0][1]);Lp.forEach(p=>g.lineTo(p[0],p[1]));for(let i=N;i>=0;i--)g.lineTo(Rp[i][0],Rp[i][1]);g.fillStyle=fill;g.fill();
  g.strokeStyle=OL;g.lineWidth=lw;g.beginPath();g.moveTo(Lp[0][0],Lp[0][1]);Lp.forEach(p=>g.lineTo(p[0],p[1]));g.stroke();g.beginPath();g.moveTo(Rp[0][0],Rp[0][1]);Rp.forEach(p=>g.lineTo(p[0],p[1]));g.stroke();
  if(t1<1){g.beginPath();g.moveTo(Lp[N][0],Lp[N][1]);g.lineTo(Rp[N][0],Rp[N][1]);g.stroke()}
  return ang};
 const hand=(H,ang,skin,kind='relax',flip=1)=>{g.save();g.translate(H[0],H[1]);g.rotate(ang);g.scale(1,flip);
  const fin=(x,y,a,l,w=11)=>{g.save();g.translate(x,y);g.rotate(a);ol(()=>g.roundRect(0,-w/2,l,w,w/2),skin,5);g.restore()};
  if(kind=='open'){fin(22,-11,-.32,26);fin(26,-4,-.1,30);fin(26,4,.1,29);fin(22,11,.32,23);fin(4,-10,-1.15,22,12);ol(()=>g.ellipse(12,0,19,17,0,0,7),skin,6)}
  else if(kind=='point'){fin(20,-9,-.05,36,12);ol(()=>g.roundRect(-6,-16,36,33,14),skin,6);g.strokeStyle=OL;g.lineWidth=4;[-2,6,13].forEach(y=>{g.beginPath();g.moveTo(22,y);g.lineTo(29,y);g.stroke()});fin(4,-8,.5,20,12)}
  else if(kind=='grip'){ol(()=>g.roundRect(-6,-17,36,34,14),skin,6);g.strokeStyle=OL;g.lineWidth=4;[-6,2,9].forEach(y=>{g.beginPath();g.moveTo(20,y);g.lineTo(29,y);g.stroke()});fin(2,-12,-.2,22,12)}
  else{ol(()=>{g.moveTo(-6,-15);g.quadraticCurveTo(26,-19,36,-8);g.quadraticCurveTo(42,4,32,13);g.quadraticCurveTo(14,19,-6,15);g.closePath()},skin,6);g.strokeStyle=OL;g.lineWidth=4;g.beginPath();g.moveTo(24,-2);g.lineTo(35,-1);g.moveTo(22,6);g.lineTo(32,8);g.stroke();fin(2,-11,-.5,20,12)}
  g.restore()};
 const head=(o,t,x)=>{const F=o.sex!='m',d=o.dir||1,skin=o.skin,hair=o.hair,mood=o.mood||'smile',sm=o.smile??(mood=='smile'||mood=='care'?1:mood=='happy'?1.4:mood=='tired'||mood=='worry'?-1:0);
  ol(()=>g.ellipse(-d*66,10,12,17,0,0,7),skin,6);
  ol(()=>{g.moveTo(-70,-8);g.bezierCurveTo(-70,-92,70,-92,70,-8);g.bezierCurveTo(70,52,38,80,0,82);g.bezierCurveTo(-38,80,-70,52,-70,-8)},skin);
  g.save();g.scale(d,1);
  if(F)ol(()=>{g.moveTo(-76,6);g.bezierCurveTo(-92,-110,92,-110,76,6);g.bezierCurveTo(72,-30,56,-58,20,-62);g.bezierCurveTo(-10,-46,-50,-40,-70,-40);g.bezierCurveTo(-74,-26,-76,-8,-76,6)},hair);
  else ol(()=>{g.moveTo(-74,-4);g.bezierCurveTo(-88,-112,88,-112,74,-4);g.bezierCurveTo(70,-30,60,-46,40,-50);g.quadraticCurveTo(6,-28,-34,-52);g.bezierCurveTo(-60,-46,-70,-30,-74,-4)},hair);
  g.restore();
  g.strokeStyle='rgba(255,255,255,.22)';g.lineWidth=6;g.beginPath();g.arc(0,-10,70,4.2,4.9);g.stroke();
  const fx=d*10,ey=8,lid=o.lid??(mood=='tired'?.55:0);
  g.fillStyle='rgba(255,110,110,.25)';g.beginPath();g.ellipse(fx-34,34,15,9,0,0,7);g.ellipse(fx+34,34,15,9,0,0,7);g.fill();
  const blink=Math.sin(t*1.9+x)>.965;
  [-1,1].forEach(k=>{const cx=fx+k*25;
   if(blink||mood=='happy'){g.strokeStyle=OL;g.lineWidth=6;g.beginPath();g.arc(cx,ey+6,11,3.5,5.9);g.stroke()}
   else{g.fillStyle=OL;g.beginPath();g.ellipse(cx,ey,8.5,12.5,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(cx-3,ey-4,3.2,0,7);g.fill();
    if(lid>0){g.fillStyle=skin;g.fillRect(cx-13,ey-15,26,3+lid*20);g.strokeStyle=OL;g.lineWidth=5;g.beginPath();g.moveTo(cx-12,ey-12+lid*20);g.lineTo(cx+12,ey-12+lid*20);g.stroke();g.strokeStyle='rgba(150,100,110,'+(.5*lid/.55)+')';g.lineWidth=4;g.beginPath();g.arc(cx,ey+8,11,.5,2.6);g.stroke()}
    else if(F){g.strokeStyle=OL;g.lineWidth=4;g.beginPath();g.moveTo(cx+k*8,ey-9);g.lineTo(cx+k*15,ey-14);g.stroke()}}
   const br=o.brow??(mood=='tired'||mood=='worry'?-1:mood=='care'?-.5:0);g.strokeStyle=F?dk(hair):OL;g.lineWidth=F?5:7;g.beginPath();g.moveTo(cx-k*12,ey-27+br*8);g.lineTo(cx+k*12,ey-27-br*6);g.stroke()});
  g.strokeStyle='#c98a6a';g.lineWidth=5;g.beginPath();g.moveTo(fx+d*2,22);g.quadraticCurveTo(fx+d*10,28,fx+d*2,32);g.stroke();
  g.strokeStyle=OL;g.lineWidth=5;g.fillStyle='#c2413a';g.beginPath();
  if(mood=='talk'){g.ellipse(fx,54,12,6+Math.abs(Math.sin(t*9))*8,0,0,7);g.fill();g.stroke()}
  else if(sm>1.2){g.moveTo(fx-17,48);g.quadraticCurveTo(fx,74,fx+17,48);g.closePath();g.fill();g.stroke()}
  else{g.moveTo(fx-13,54-sm*3);g.quadraticCurveTo(fx,54+sm*11,fx+13,54-sm*3);g.stroke()}
  if(o.glasses){g.strokeStyle=OL;g.lineWidth=5;[-1,1].forEach(k=>{g.beginPath();g.roundRect(fx+k*25-17,ey-15,34,30,9);g.stroke()});g.beginPath();g.moveTo(fx-8,ey);g.lineTo(fx+8,ey);g.stroke()}};
 return function toon(x,y,s,o={}){
  o={skin:'#ffd2b0',dir:1,...o};const F=o.sex!='m',d=o.dir,t=o.t||0;o.hair=o.hair||(F?'#5a3524':'#23232e');const top=o.top||'#f2b030',bot=o.bot||'#2f3b63',skin=o.skin;
  const bob=Math.sin(t*2.2)*2.5,sw=F?46:56,ww=F?38:48;
  g.save();g.translate(x,y);g.scale(s,s);g.lineJoin='round';g.lineCap='round';
  g.fillStyle='rgba(30,30,60,.16)';g.beginPath();g.ellipse(0,8,112,18,0,0,7);g.fill();
  // legs (hip -> knee -> ankle), smooth
  const LL=o.ll||[[-22,-236],[-26,-124],[-30,-22]],RL=o.rl||[[22,-236],[26,-124],[30,-22]];
  [LL,RL].forEach(p=>{const a=p[2];ol(()=>{g.moveTo(a[0]-d*20,a[1]+24);g.quadraticCurveTo(a[0]-d*24,a[1]-4,a[0],a[1]-2);g.quadraticCurveTo(a[0]+d*44,a[1]+2,a[0]+d*52,a[1]+18);g.quadraticCurveTo(a[0]+d*52,a[1]+26,a[0]+d*40,a[1]+26);g.closePath()},o.shoe||'#2a2a36',6);
   if(F&&o.skirt)limb(p[0],p[1],p[2],30,20,skin);else limb(p[0],p[1],p[2],46,30,bot)});
  // upper body group, leaning around the hip
  g.translate(0,-236);g.rotate(o.lean||0);g.translate(0,236);
  if(F&&o.skirt)ol(()=>{g.moveTo(-ww,-272);g.lineTo(ww,-272);g.bezierCurveTo(ww+22,-230,ww+34,-180,ww+36,-136);g.quadraticCurveTo(0,-120,-ww-36,-136);g.bezierCurveTo(-ww-34,-180,-ww-22,-230,-ww,-272)},bot);
  else ol(()=>g.roundRect(-ww+1,-262,(ww-1)*2,58,[8,8,22,22]),bot);
  const sh=sd=>[sd*(sw-6),-380+bob];
  const arm=(sd,a,kind,hold)=>{const S=sh(sd),E=[S[0]+a[0][0],S[1]+a[0][1]],H=[S[0]+a[1][0],S[1]+a[1][1]];let ang;
   if(o.short){ang=limb(S,E,H,26,19,skin);limb(S,E,H,32,29,top,0,.42)}else ang=limb(S,E,H,31,23,top);
   if(hold)hold(H,ang);hand(H,ang,skin,kind,sd*d>0?1:-1)};
  const la=o.la||[[-20,76],[-22,150]],ra=o.ra||[[20,76],[22,150]];
  if(F){g.save();g.translate(d*4,-478+bob);g.rotate((o.tilt||0)+Math.sin(t*1.5+x)*.015);ol(()=>{g.moveTo(-74,-10);g.bezierCurveTo(-96,60,-84,104,-56,114);g.quadraticCurveTo(0,124,56,114);g.bezierCurveTo(84,104,96,60,74,-10);g.closePath()},o.hair);g.restore()}
  if(o.back==-1)arm(-1,la,o.lk,o.lh);if(o.back==1)arm(1,ra,o.rk,o.rh);
  // torso
  ol(()=>{g.moveTo(-ww,-248);g.bezierCurveTo(-ww-8,-300,-sw-8,-340,-sw,-378+bob);g.quadraticCurveTo(-sw+4,-400+bob,-22,-402+bob);g.lineTo(22,-402+bob);g.quadraticCurveTo(sw-4,-400+bob,sw,-378+bob);g.bezierCurveTo(sw+8,-340,ww+8,-300,ww,-248);g.quadraticCurveTo(0,-238,-ww,-248)},top);
  ol(()=>g.roundRect(-15,-428+bob,30,34,6),skin,6);
  if(o.collar!==0)ol(()=>{g.moveTo(-27,-404+bob);g.lineTo(0,-366+bob);g.lineTo(27,-404+bob);g.lineTo(13,-410+bob);g.lineTo(0,-390+bob);g.lineTo(-13,-410+bob);g.closePath()},o.collarc||'#ffffff',5);
  // head (back hair first)
  const hy=-478+bob;g.save();g.translate(d*4,hy);g.rotate((o.tilt||0)+Math.sin(t*1.5+x)*.015);
  head(o,t,x);g.restore();
  if(o.back!=-1)arm(-1,la,o.lk,o.lh);if(o.back!=1)arm(1,ra,o.rk,o.rh);
  g.restore()}}
