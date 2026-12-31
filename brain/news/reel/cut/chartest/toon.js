// toon(g,x,y,s,o): outlined cartoon character (own design), feet at (x,y).
const OL='#1b1b26';
function toon(g,x,y,s,o={}){
 const F=o.sex!='m',d=o.dir||1,t=o.t||0,skin=o.skin||'#ffd2b0',hair=o.hair||(F?'#5a3524':'#23232e'),top=o.top||'#f2b030',bot=o.bot||'#2f3b63',mood=o.mood||'smile';
 const bob=Math.sin(t*2.2)*3;
 g.save();g.translate(x,y);g.scale(s,s);g.lineJoin='round';g.lineCap='round';
 const ol=(f,fill,lw=7)=>{g.beginPath();f();g.fillStyle=fill;g.fill();g.strokeStyle=OL;g.lineWidth=lw;g.stroke()};
 const limb=(p,w,col)=>{[[OL,w+13],[col,w]].forEach(([c,l])=>{g.strokeStyle=c;g.lineWidth=l;g.beginPath();g.moveTo(p[0][0],p[0][1]);for(let i=1;i<p.length;i++)g.lineTo(p[i][0],p[i][1]);g.stroke()})};
 // shadow
 g.fillStyle='rgba(30,30,60,.16)';g.beginPath();g.ellipse(0,8,110,18,0,0,7);g.fill();
 // back hair (women)
 const hy=-474+bob;
 if(F)ol(()=>{g.moveTo(-74,hy-10);g.bezierCurveTo(-96,hy+70,-84,hy+120,-58,hy+132);g.lineTo(58,hy+132);g.bezierCurveTo(84,hy+120,96,hy+70,74,hy-10);g.closePath()},hair);
 // legs
 const ll=o.ll||[[-24,-236],[-26,-120],[-28,-12]],rl=o.rl||[[24,-236],[26,-120],[28,-12]];
 const legc=F&&o.dress?skin:bot;
 [ll,rl].forEach(p=>{limb(p,F&&o.dress?26:34,legc);const f=p[p.length-1];ol(()=>g.ellipse(f[0]+d*12,f[1]+6,36,17,0,0,7),o.shoe||'#2a2a36',6)});
 // torso
 const sw=F?50:58,ww=F?42:50;
 if(F&&o.dress)ol(()=>{g.moveTo(-sw,-392+bob);g.lineTo(sw,-392+bob);g.lineTo(ww,-262);g.quadraticCurveTo(84,-190,90,-128);g.quadraticCurveTo(0,-112,-90,-128);g.quadraticCurveTo(-84,-190,-ww,-262);g.closePath()},top);
 else{ol(()=>{g.roundRect(-ww-4,-262,(ww+4)*2,56,[6,6,14,14])},bot);ol(()=>{g.moveTo(-sw,-392+bob);g.quadraticCurveTo(0,-404+bob,sw,-392+bob);g.lineTo(ww+2,-232);g.quadraticCurveTo(0,-222,-ww-2,-232);g.closePath()},top)}
 // collar
 if(o.collar!==0)ol(()=>{g.moveTo(-26,-398+bob);g.lineTo(0,-362+bob);g.lineTo(26,-398+bob);g.lineTo(12,-404+bob);g.lineTo(0,-384+bob);g.lineTo(-12,-404+bob);g.closePath()},o.collarc||'#ffffff',5);
 // neck
 ol(()=>g.roundRect(-15,-424+bob,30,30,6),skin,6);
 // arms: arrays of [elbow, hand] offsets from shoulder
 const arm=(side,a,hold)=>{const sx=side*(sw-4),sy=-378+bob,e=[sx+a[0][0],sy+a[0][1]],h=[sx+a[1][0],sy+a[1][1]];if(o.short){limb([[sx,sy],e,h],24,skin);limb([[sx,sy],[sx+a[0][0]*.62,sy+a[0][1]*.62]],30,top)}else limb([[sx,sy],e,h],28,top);ol(()=>g.arc(h[0],h[1],19,0,7),skin,6);if(hold)hold(h[0],h[1])};
 const la=o.la||[[-14,78],[-10,150]],ra=o.ra||[[14,78],[10,150]];
 if(!o.armsFront){arm(-1,la,o.lh);arm(1,ra,o.rh)}
 // head
 g.save();g.translate(d*4,hy);g.rotate((o.tilt||0)+Math.sin(t*1.5+x)*.02);
 ol(()=>{g.ellipse(-d*66,10,12,17,0,0,7)},skin,6);
 ol(()=>{g.moveTo(-70,-8);g.bezierCurveTo(-70,-92,70,-92,70,-8);g.bezierCurveTo(70,52,38,80,0,82);g.bezierCurveTo(-38,80,-70,52,-70,-8)},skin);
 // hair top (drawn mirrored by facing direction)
 g.save();g.scale(d,1);
 if(F)ol(()=>{g.moveTo(-76,6);g.bezierCurveTo(-92,-110,92,-110,76,6);g.bezierCurveTo(72,-30,56,-58,20,-62);g.bezierCurveTo(-10,-46,-50,-40,-70,-40);g.bezierCurveTo(-74,-26,-76,-8,-76,6)},hair);
 else ol(()=>{g.moveTo(-74,-4);g.bezierCurveTo(-88,-112,88,-112,74,-4);g.bezierCurveTo(70,-30,60,-46,40,-50);g.quadraticCurveTo(6,-28,-34,-52);g.bezierCurveTo(-60,-46,-70,-30,-74,-4)},hair);
 g.restore();
 g.strokeStyle='rgba(255,255,255,.22)';g.lineWidth=6;g.beginPath();g.arc(0,-10,70,4.2,4.9);g.stroke();
 if(o.grey){g.strokeStyle='rgba(255,255,255,.6)';g.lineWidth=5;for(let i=0;i<3;i++){g.beginPath();g.arc(-20+i*20,-14,66,4.1+i*.1,4.5+i*.1);g.stroke()}}
 // face
 const fx=d*10,ey=8;
 g.fillStyle='rgba(255,110,110,.25)';g.beginPath();g.ellipse(fx-34,34,15,9,0,0,7);g.ellipse(fx+34,34,15,9,0,0,7);g.fill();
 const blink=Math.sin(t*1.7+x)>.96;
 [-1,1].forEach(k=>{const cx=fx+k*25;
  if(blink||mood=='happy'){g.strokeStyle=OL;g.lineWidth=6;g.beginPath();g.arc(cx,ey+6,11,3.5,5.9);g.stroke()}
  else{g.fillStyle=OL;g.beginPath();g.ellipse(cx,ey,8.5,mood=='tired'?8:12.5,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(cx-3,ey-4,3.2,0,7);g.fill();
   if(mood=='tired'){g.fillStyle=skin;g.fillRect(cx-12,ey-14,24,10);g.strokeStyle=OL;g.lineWidth=5;g.beginPath();g.moveTo(cx-12,ey-4);g.lineTo(cx+12,ey-4);g.stroke()}
   if(F&&mood!='tired'){g.strokeStyle=OL;g.lineWidth=4;g.beginPath();g.moveTo(cx+k*8,ey-9);g.lineTo(cx+k*15,ey-14);g.stroke()}if(mood=='tired'){g.strokeStyle='rgba(150,100,110,.5)';g.lineWidth=4;g.beginPath();g.arc(cx,ey+8,11,.5,2.6);g.stroke()}}
  const br=mood=='tired'||mood=='worry'?-1:mood=='care'?-.5:0;g.strokeStyle=F?shade2(hair):OL;g.lineWidth=F?5:7;g.beginPath();g.moveTo(cx-k*12,ey-27+br*8);g.lineTo(cx+k*12,ey-27-br*6+(br?0:-2));g.stroke()});
 g.strokeStyle='#c98a6a';g.lineWidth=5;g.beginPath();g.moveTo(fx+d*2,22);g.quadraticCurveTo(fx+d*10,28,fx+d*2,32);g.stroke();
 g.strokeStyle=OL;g.lineWidth=5;g.fillStyle='#c2413a';g.beginPath();
 if(mood=='talk'){g.ellipse(fx,54,12,7+Math.abs(Math.sin(t*9))*7,0,0,7);g.fill();g.stroke()}
 else if(mood=='happy'){g.moveTo(fx-17,48);g.quadraticCurveTo(fx,74,fx+17,48);g.closePath();g.fill();g.stroke()}
 else if(mood=='tired'||mood=='worry'){g.moveTo(fx-11,58);g.quadraticCurveTo(fx,51,fx+11,58);g.stroke()}
 else{g.moveTo(fx-14,50);g.quadraticCurveTo(fx,64,fx+14,50);g.stroke()}
 if(o.glasses){g.strokeStyle=OL;g.lineWidth=5;[-1,1].forEach(k=>{g.beginPath();g.roundRect(fx+k*25-17,ey-15,34,30,9);g.stroke()});g.beginPath();g.moveTo(fx-8,ey);g.lineTo(fx+8,ey);g.stroke()}
 g.restore();
 if(o.armsFront){arm(-1,la,o.lh);arm(1,ra,o.rh)}
 g.restore();}
const shade2=c=>{const n=parseInt(c.slice(1),16);return'#'+[n>>16,n>>8&255,n&255].map(v=>Math.round(v*.6).toString(16).padStart(2,'0')).join('')};
