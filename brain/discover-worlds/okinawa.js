var DUR=6.6,L=9.6,D=5.6,AB={b:'#fdfdfd',l:'#f3f6f8',r:'#dbe4ea',s:'#1d8fb8',e:'#157292',t:'AIRPORT',y:2};
function palm(x,y,s,now){shade(x-.12,y-.12,.24,.24,.12);var a=P(x,y,0),b=P(x,y,1.35*s),w=Math.sin(now/900+x)*1.6;X.beginPath();X.moveTo(a[0],a[1]);X.quadraticCurveTo(a[0]+5,(a[1]+b[1])/2,b[0]+w,b[1]);X.strokeStyle='#a87a4b';X.lineWidth=3.200*s;X.lineCap='round';X.stroke();for(var i=0;i<7;i++){var an=-2.900+i*.44+w*.02,r=15*s,cx=b[0]+w,cy=b[1];X.beginPath();X.moveTo(cx,cy);X.quadraticCurveTo(cx+Math.cos(an)*r*.7,cy+Math.sin(an)*r*.75-5*s,cx+Math.cos(an)*r,cy+Math.sin(an)*r*.35+4*s);X.quadraticCurveTo(cx+Math.cos(an)*r*.5,cy+Math.sin(an)*r*.4,cx,cy);X.fillStyle=i%2?'#3fa56b':'#2f8a58';X.fill()}dot([b[0]+w-1.500,b[1]+2],1.800,'#8a5f3a');dot([b[0]+w+2,b[1]+2.400],1.800,'#7a5230')}
function scene(cur,e,first,now){X.clearRect(0,0,W,H);scale(26,.8);ox=W/2-(L-D)*A/2;oy=58;var i,j;slab(L,D,'#a8d58c','#d9c193','#c4aa78');
 flat(0,1.9,.004,L,1.45,'#9aa3b0');flat(0,1.86,.006,L,.05,'#fff');flat(0,3.32,.006,L,.05,'#fff');for(i=0;i<12;i++)flat(i*.82+.1,2.6,.006,.42,.06,'rgba(255,255,255,.9)');flat(0,3.37,.005,L,.75,'#efe4cd');
 // sand and sea in front
 poly([P(0,4.12,.004),P(L,4.12,.004),P(L,5.6,.004),P(0,5.6,.004)],'#fbe8bd');var wv=Math.sin(now/1100)*.09;X.beginPath();for(i=0;i<=24;i++){var p=P(i*.4,4.75+wv+Math.sin(i*.9+now/1500)*.05,.006);i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1])}[P(L,5.6,.006),P(0,5.6,.006)].forEach(function(q){X.lineTo(q[0],q[1])});X.closePath();X.fillStyle='#4fcfd8';X.fill();X.strokeStyle='#fff';X.lineWidth=2.200;X.beginPath();for(i=0;i<=24;i++){p=P(i*.4,4.75+wv+Math.sin(i*.9+now/1500)*.05,.006);i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1])}X.stroke();for(i=0;i<9;i++)ln(P(i*1.05+.3,5.1+(i%3)*.15,.008),P(i*1.05+.65+.1*Math.sin(now/600+i),5.1+(i%3)*.15,.008),'rgba(255,255,255,.75)',1.300);
 X.save();clipTo(L,D,6);
 // resort: white, balconies
 shade(6,.15,3.2,1.2,.14);box(6,.15,0,3.2,1.2,2.9,'#fff','#fbf6ee','#e2dccf','#cfc7b6');for(j=0;j<4;j++)for(i=0;i<6;i++){FY(6.1+i*.52,1.355,.92+j*.48,.42,.32,lit(i,j,0)=='#8fb2cc'?'#8fd3e0':'#bfe8ee');FY(6.1+i*.52,1.36,.9+j*.48,.42,.11,'#e2574c')}for(j=0;j<4;j++)for(i=0;i<2;i++)FX(9.205,.3+i*.5,.92+j*.48,.36,.32,'#8fd3e0');box(5.95,.1,2.9,3.3,1.3,.12,'#e2574c','#c9473d','#a93a31');FY(7.05,1.36,0,1.1,.66,'#ffe3a3');box(6.85,1.35,.68,1.5,.42,.06,'#c2185b','#a3134b','#8c0f40');txt(7.6,1.37,.78,'HOTEL',9,'#c2185b');
 // small houses and palms on the left
 [[.4,'#f2d9b8'],[2,'#d6e6ee'],[3.6,'#f6e3a8']].forEach(function(q,k){shade(q[0],.35,1.1,.85,.12);box(q[0],.35,0,1.1,.85,.75,'#fff',q[1],'#c9b89a','#b9a888');poly([P(q[0]-.1,1.3,.75),P(q[0]+1.2,1.3,.75),P(q[0]+1.2,.78,1.15),P(q[0]-.1,.78,1.15)],'#d9694a','#b9523a');poly([P(q[0]+1.2,.25,.75),P(q[0]+1.2,1.3,.75),P(q[0]+1.2,.78,1.15)],'#b9523a');FY(q[0]+.2,1.21,.0,.28,.5,'#8a6245');FY(q[0]+.62,1.21,.25,.3,.26,'#bfe8ee')});
 palm(1.75,1.2,1,now);palm(3.35,1.25,1.1,now);palm(5.35,1,1.25,now);palm(9.35,1.6,1,now);
 if(cur){var bx=e<1.9?mix(-4,4.1,ez(e/1.9)):e<4.4?4.1:mix(4.1,11,Math.pow(cl((e-4.4)/1.3),2));
  if(e>2.2){var m=cl((e-2.3)/1.3),x=7.55,y=mix(2,1.62,m);}
  bus(bx,Math.min(cl((bx+3.6)/1.4),cl((8.2-bx)/1.4)),now,AB);
  if(e>2.2){upr(8.05,1.5,0,TE);upr(8.5,1.5,0,OR);man(7.85,1.62,0,m<1,0,-1,now,{c:'#ffb03a'});pill(P(8,1.62,2.05),'at the door','#1f8a5b',back((e-2.4)/.35));spark(P(7.7,1.4,.7),cl((e-2.7)/.8))}}
 else{var b2=e<1.1?mix(-2.6,-.4,ez(e/1.1)):mix(-.4,10.5,Math.pow(cl((e-1.4)/2.4),1.600));bus(b2,Math.min(cl((b2+2.9)/.8),cl((7.4-b2)/1.4)),now,AB)}
 // stop sign on the sea side
 shade(1.05,3.5,.2,.2,.12);ln(P(1.15,3.6,0),P(1.15,3.6,1.35),'#6b7280',2.400);var bp=P(1.15,3.6,1.5);dot(bp,7.500,'#1d8fb8');dot(bp,5.600,'#fff');X.fillStyle='#157292';X.font='700 5.500px Inter,sans-serif';X.textAlign='center';X.fillText('BUS',bp[0],bp[1]+2);
 if(!cur&&e>1.1){var m2=cl((e-1.5)/4.6),x2=mix(1.9,7.3,m2);upr(x2-1.1,3.6,0,TE);upr(x2-.6,3.6,0,OR);man(x2,3.75,0,m2>0&&m2<1,0,1,now,{sad:1});for(i=0;i<2;i++){var s=((now/900)+i*.5)%1,h=P(x2,3.75,1.15);dot([h[0]-7-s*4,h[1]-2+s*7],1.500*(1-s*.5),'rgba(80,170,225,'+(1-s)+')')}pill(P(x2,3.75,2.1),m2<.5?'so hot':'still walking','#c2185b',back((e-1.6)/.35))}
 palm(8.9,4.25,.9,now);
 // parasol on the beach
 var u=P(3.6,4.55,0);ln(u,[u[0],u[1]-22],'#fff',1.800);X.beginPath();X.moveTo(u[0]-14,u[1]-19);X.quadraticCurveTo(u[0],u[1]-36,u[0]+14,u[1]-19);X.closePath();X.fillStyle='#f2632e';X.fill();X.beginPath();X.moveTo(u[0]-5,u[1]-19);X.quadraticCurveTo(u[0],u[1]-36,u[0]+5,u[1]-19);X.closePath();X.fillStyle='#fff';X.fill();
 X.restore();var sp=[W-34,28];glow2(sp,now)}
function glow2(p,now){for(var i=0;i<10;i++){var a=i/10*6.28+now/5000;ln([p[0]+Math.cos(a)*18,p[1]+Math.sin(a)*18],[p[0]+Math.cos(a)*23,p[1]+Math.sin(a)*23],'#ffc53d',2.200)}dot(p,13,'#ffc53d');dot(p,10,'#ffd76a')}
