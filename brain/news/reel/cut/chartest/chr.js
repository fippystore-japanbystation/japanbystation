// chr(g,x,y,s,o): illustrated character, feet at (x,y). o:{sex,hair,skin,top,bot,mood,arm,t,age}
const shade=(c,k)=>{const n=parseInt(c.slice(1),16),r=n>>16,gg=n>>8&255,b=n&255,f=v=>Math.max(0,Math.min(255,Math.round(k<0?v*(1+k):v+(255-v)*k)));return'#'+[f(r),f(gg),f(b)].map(v=>v.toString(16).padStart(2,'0')).join('')};
function chr(g,x,y,s,o={}){
 const F=o.sex!='m',t=o.t||0,skin=o.skin||'#ffd9bf',hair=o.hair||(F?'#3b2a2a':'#2a2a35'),top=o.top||(F?'#ff8a7a':'#4a78d8'),bot=o.bot||(F?'#3a4a7a':'#39405a'),mood=o.mood||'smile',arm=o.arm||'down';
 const sw=F?66:80,ww=F?48:62,br=Math.sin(t*2.2)*3,bl=(Math.sin(t*1.7+x)>.96)?1:0,hb=Math.sin(t*1.4+x*.01)*.03;
 g.save();g.translate(x,y);g.scale(s,s);g.lineJoin='round';g.lineCap='round';
 // ground shadow
 g.fillStyle='rgba(20,30,60,.16)';g.beginPath();g.ellipse(0,6,120,20,0,0,7);g.fill();
const HR=86;
 // hair back (behind body)
 g.save();g.translate(0,-546+br);g.rotate(hb+(o.tilt||0));g.fillStyle=hair;g.beginPath();
 if(F){if(o.hs=='bob'){g.ellipse(0,-4,HR+14,HR+10,0,0,7);g.fill();g.beginPath();g.roundRect(-HR-14,-10,(HR+14)*2,92,[0,0,44,44])}else{g.ellipse(0,-6,HR+14,HR+10,0,0,7);g.fill();g.beginPath();g.moveTo(-HR-14,-10);g.quadraticCurveTo(-HR-30,110,-HR+6,168);g.quadraticCurveTo(0,190,HR-6,168);g.quadraticCurveTo(HR+30,110,HR+14,-10)}}
 else g.ellipse(0,-10,HR+6,HR+2,0,0,7);
 g.fill();g.restore();
 // legs
 const leg=(dx)=>{g.fillStyle=F&&o.skirt!==0?skin:bot;g.beginPath();g.moveTo(dx-24,-250);g.lineTo(dx+24,-250);g.lineTo(dx+14,-20);g.lineTo(dx-14,-20);g.fill();g.fillStyle=o.shoe||'#2b2f45';g.beginPath();g.roundRect(dx-22,-30,50,32,[14,18,6,6]);g.fill()};
 leg(-26);leg(26);
 if(F&&o.skirt!==0){g.fillStyle=bot;g.beginPath();g.moveTo(-ww-4,-262);g.lineTo(ww+4,-262);g.quadraticCurveTo(ww+34,-190,ww+38,-128);g.quadraticCurveTo(0,-112,-ww-38,-128);g.quadraticCurveTo(-ww-34,-190,-ww-4,-262);g.fill();g.fillStyle=shade(bot,-.1);g.beginPath();g.moveTo(24,-262);g.lineTo(ww+4,-262);g.quadraticCurveTo(ww+34,-190,ww+38,-128);g.quadraticCurveTo(40,-118,22,-120);g.fill()}
 else{g.fillStyle=bot;g.beginPath();g.roundRect(-ww-2,-268,(ww+2)*2,46,10);g.fill()}
 // back arm (right side of picture)
 const armf=(side,mode)=>{const sx=side*(sw-6),sy=-424+br;let ex,ey,hx,hy;
  if(mode=='wave'){ex=sx+side*58;ey=sy+18;hx=ex+side*20;hy=ey-92+Math.sin(t*6)*10}
  else if(mode=='hip'){ex=sx+side*62;ey=sy+84;hx=side*(ww+6);hy=-270}
  else if(mode=='chin'){ex=sx+side*34;ey=sy+96;hx=side*40;hy=-446}
  else if(mode=='open'){ex=sx+side*56;ey=sy+70;hx=ex+side*50;hy=ey-6}
  else{ex=sx+side*16;ey=sy+92;hx=sx+side*20;hy=sy+178}
  g.strokeStyle=top;g.lineWidth=40;g.beginPath();g.moveTo(sx,sy);g.lineTo(ex,ey);g.stroke();
  g.strokeStyle=o.sleeve===0?skin:top;g.lineWidth=34;g.beginPath();g.moveTo(ex,ey);g.lineTo(hx,hy);g.stroke();
  g.fillStyle=skin;g.beginPath();g.arc(hx,hy,21,0,7);g.fill()};
 const am=Array.isArray(arm)?arm:[arm,arm];
 // torso
 g.fillStyle=top;g.beginPath();g.moveTo(-sw,-430+br);g.quadraticCurveTo(-sw-14,-440+br,-sw+6,-452+br);g.lineTo(sw-6,-452+br);g.quadraticCurveTo(sw+14,-440+br,sw,-430+br);g.lineTo(ww,-255);g.quadraticCurveTo(0,-244,-ww,-255);g.closePath();g.fill();
 g.save();g.clip();const tg=g.createLinearGradient(-sw,0,sw,0);tg.addColorStop(0,'rgba(255,255,255,.16)');tg.addColorStop(.5,'rgba(255,255,255,0)');tg.addColorStop(1,'rgba(0,0,30,.16)');g.fillStyle=tg;g.fillRect(-140,-470,280,240);g.restore();
 armf(-1,am[0]);armf(1,am[1]);
 // neck + collar
 g.fillStyle=shade(skin,-.1);g.beginPath();g.roundRect(-19,-478+br,38,40,8);g.fill();
 g.fillStyle=o.collar||'#ffffff';g.beginPath();g.moveTo(-34,-452+br);g.lineTo(0,-418+br);g.lineTo(34,-452+br);g.lineTo(22,-460+br);g.lineTo(0,-438+br);g.lineTo(-22,-460+br);g.fill();
 // head group
 g.translate(0,-546+br);g.rotate(hb+(o.tilt||0));
 // ears
 g.fillStyle=skin;g.beginPath();g.ellipse(-HR+2,10,13,19,0,0,7);g.ellipse(HR-2,10,13,19,0,0,7);g.fill();
 // face
 g.fillStyle=skin;g.beginPath();g.moveTo(-HR,-14);g.bezierCurveTo(-HR,-104,HR,-104,HR,-14);g.bezierCurveTo(HR,58,44,96,0,98);g.bezierCurveTo(-44,96,-HR,58,-HR,-14);g.fill();
 g.save();g.clip();
 // blush
 g.fillStyle='rgba(255,120,120,.28)';g.beginPath();g.ellipse(-50,34,20,11,0,0,7);g.ellipse(50,34,20,11,0,0,7);g.fill();g.restore();
 // hair front
 g.fillStyle=hair;g.beginPath();
 if(F){g.moveTo(-HR-10,6);g.bezierCurveTo(-HR-22,-120,HR+22,-120,HR+10,6);g.bezierCurveTo(HR+2,-28,62,-52,30,-58);g.bezierCurveTo(-4,-34,-46,-28,-HR+8,-30);g.bezierCurveTo(-HR+2,-18,-HR-4,-8,-HR-10,6)}
 else{g.moveTo(-HR-6,-6);g.bezierCurveTo(-HR-16,-124,HR+16,-124,HR+6,-6);g.bezierCurveTo(HR,-34,70,-52,46,-52);g.lineTo(30,-36);g.lineTo(14,-54);g.lineTo(-6,-36);g.lineTo(-26,-56);g.bezierCurveTo(-60,-52,-HR+4,-36,-HR-6,-6)}
 g.fill();
 if(F&&o.hs!='bob'){g.beginPath();g.moveTo(-HR-12,-10);g.quadraticCurveTo(-HR-16,70,-HR+10,120);g.quadraticCurveTo(-HR+2,60,-HR+6,-6);g.fill();g.beginPath();g.moveTo(HR+12,-10);g.quadraticCurveTo(HR+16,70,HR-10,120);g.quadraticCurveTo(HR-2,60,HR-6,-6);g.fill()}
 g.strokeStyle=shade(hair,.32);g.lineWidth=7;g.beginPath();g.arc(-8,-22,HR-8,3.75,4.75);g.stroke();
 if(o.age){g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=5;for(let i=0;i<4;i++){g.beginPath();g.arc(-30+i*22,-16,HR-4,4.0+i*.12,4.5+i*.12);g.stroke()}}
 // eyes
 const ey=8,ex=38,lk=(o.look||0)*5;
 const eye=(sx)=>{const cx=sx*ex;
  if(bl||mood=='happy'){g.strokeStyle='#2a2030';g.lineWidth=6;g.beginPath();g.arc(cx,ey+6,15,mood=='happy'?3.5:.3,mood=='happy'?5.9:2.85,false);g.stroke();return}
  if(mood=='tired'){g.strokeStyle='#2a2030';g.lineWidth=6;g.beginPath();g.moveTo(cx-16,ey);g.lineTo(cx+16,ey);g.stroke();g.fillStyle='#3a2a2a';g.beginPath();g.arc(cx+lk,ey+2,11,0,3.14);g.fill();g.strokeStyle='rgba(120,90,110,.45)';g.lineWidth=4;g.beginPath();g.arc(cx,ey+18,13,.5,2.6);g.stroke();return}
  g.fillStyle='#fff';g.beginPath();g.ellipse(cx,ey,17,21,0,0,7);g.fill();
  g.fillStyle=o.eye||'#5a3a2a';g.beginPath();g.ellipse(cx+lk,ey+2,13,17,0,0,7);g.fill();
  g.fillStyle='#1c1418';g.beginPath();g.ellipse(cx+lk,ey+3,7,10,0,0,7);g.fill();
  g.fillStyle='#fff';g.beginPath();g.arc(cx+lk-5,ey-6,5,0,7);g.arc(cx+lk+5,ey+8,2.5,0,7);g.fill();
  g.strokeStyle='#2a2030';g.lineWidth=F?7:6;g.beginPath();g.arc(cx,ey+4,20,3.55,5.9);g.stroke();
  if(F){g.lineWidth=4;g.beginPath();g.moveTo(cx+sx*18,ey-6);g.lineTo(cx+sx*26,ey-12);g.stroke()}};
 eye(-1);eye(1);
 // brows
 g.strokeStyle=shade(hair,-.1);g.lineWidth=F?5:8;const bw=mood=='worry'||mood=='tired'?-.22:mood=='think'?.12:0;
 [-1,1].forEach(sx=>{g.beginPath();g.moveTo(sx*(ex-18),ey-30-sx*sx*bw*-40);g.quadraticCurveTo(sx*ex,ey-40,sx*(ex+18),ey-30+bw*40);g.stroke()});
 // nose
 g.strokeStyle=shade(skin,-.22);g.lineWidth=4;g.beginPath();g.moveTo(-2,34);g.lineTo(3,40);g.stroke();
 // mouth
 g.strokeStyle='#8a3a3a';g.lineWidth=5;g.fillStyle='#b8443c';g.beginPath();
 if(mood=='talk'){const op=6+Math.abs(Math.sin(t*9))*9;g.ellipse(0,62,13,op,0,0,7);g.fill()}
 else if(mood=='happy'){g.moveTo(-20,56);g.quadraticCurveTo(0,84,20,56);g.closePath();g.fill()}
 else if(mood=='tired'||mood=='worry'){g.moveTo(-13,66);g.quadraticCurveTo(0,58,13,66);g.stroke()}
 else if(mood=='think'){g.moveTo(-8,64);g.lineTo(12,62);g.stroke()}
 else{g.moveTo(-17,58);g.quadraticCurveTo(0,74,17,58);g.stroke()}
 g.restore();}
