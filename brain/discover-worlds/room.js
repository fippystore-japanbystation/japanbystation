(function(){
var C=document.getElementById('rc'),X=C.getContext('2d'),cap=document.getElementById('cap'),bt=[].slice.call(document.querySelectorAll('[data-r]')),
T=['11 m²: one opens, the other stays shut','28 m²: both can stay open'],W=350,H=286,S=33.5,A=.866*S,B=.5*S,ox=0,oy=0;
function size(){var r=Math.min(3,window.devicePixelRatio||1);C.width=W*r*C.clientWidth/W;C.height=H*r*C.clientWidth/W;X.setTransform(C.width/W,0,0,C.width/W,0,0)}
var mix=function(a,b,t){return a+(b-a)*t},cl=function(t){return t<0?0:t>1?1:t},ez=function(t){t=cl(t);return t*t*(3-2*t)},back=function(t){t=cl(t);var c=1.4;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)};
function P(x,y,z){return[ox+(x-y)*A,oy+(x+y)*B-(z||0)*S]}
function poly(p,f,s,w){X.beginPath();p.forEach(function(q,i){i?X.lineTo(q[0],q[1]):X.moveTo(q[0],q[1])});X.closePath();if(f){X.fillStyle=f;X.fill()}if(s){X.strokeStyle=s;X.lineWidth=w||.8;X.lineJoin='round';X.stroke()}}
function flat(x,y,z,w,d,f,s){poly([P(x,y,z),P(x+w,y,z),P(x+w,y+d,z),P(x,y+d,z)],f,s)}
// a box: top, front-left face (y+d), front-right face (x+w)
function box(x,y,z,w,d,h,t,l,r,s){poly([P(x,y+d,z),P(x+w,y+d,z),P(x+w,y+d,z+h),P(x,y+d,z+h)],l,s);poly([P(x+w,y,z),P(x+w,y+d,z),P(x+w,y+d,z+h),P(x+w,y,z+h)],r,s);poly([P(x,y,z+h),P(x+w,y,z+h),P(x+w,y+d,z+h),P(x,y+d,z+h)],t,s)}
function shade(x,y,w,d,a){flat(x-.05,y-.02,.004,w+.14,d+.14,'rgba(60,40,20,'+(a||.13)+')')}
function ln(a,b,c,w){X.beginPath();X.moveTo(a[0],a[1]);X.lineTo(b[0],b[1]);X.strokeStyle=c;X.lineWidth=w;X.lineCap='round';X.stroke()}
function dot(p,r,c){X.beginPath();X.arc(p[0],p[1],r,0,7);X.fillStyle=c;X.fill()}
function wallY(x,z,w,h,f,s){poly([P(x,0,z),P(x+w,0,z),P(x+w,0,z+h),P(x,0,z+h)],f,s)}   // on the back-right wall
function wallX(y,z,w,h,f,s){poly([P(0,y,z),P(0,y+w,z),P(0,y+w,z+h),P(0,y,z+h)],f,s)}   // on the back-left wall
var BL=[[0,.5],[.09,.85],[.17,.6],[.27,1],[.35,.7],[.46,.9],[.54,.55],[.63,1.05],[.72,.75],[.82,.92],[.91,.6]];
function win(x,w,now){var z=.95,h=.98,g=X.createLinearGradient(0,P(x,0,z+h)[1],0,P(x+w,0,z)[1]);g.addColorStop(0,'#6f8fd6');g.addColorStop(.55,'#f7a9b4');g.addColorStop(1,'#ffd9a0');wallY(x-.06,z-.06,w+.12,h+.12,'#c79a68');wallY(x,z,w,h,g);
 X.save();X.beginPath();[P(x,0,z),P(x+w,0,z),P(x+w,0,z+h),P(x,0,z+h)].forEach(function(q,i){i?X.lineTo(q[0],q[1]):X.moveTo(q[0],q[1])});X.clip();dot(P(x+w*.3,0,z+h*.62),5,'rgba(255,244,214,.95)');
 BL.forEach(function(b,i){var bx=x+b[0]*w,bh=b[1]*h*.62;wallY(bx,z,w*.082,bh,i%2?'#3d4b7c':'#54639a');for(var k=0;k<3;k++)for(var m=0;m<2;m++){var on=(Math.sin(now/900+i*7.3+k*3.1+m*5)+1)/2;wallY(bx+w*.082*(.18+m*.4),z+bh*(.3+k*.22),w*.018,h*.05,'rgba(255,226,140,'+(.25+.75*on).toFixed(2)+')')}});X.restore();
 ln(P(x+w/2,0,z),P(x+w/2,0,z+h),'#c79a68',1.6);wallY(x-.16,z-.14,.24,h+.26,'#f0d9dd','#dcb9c0');wallY(x+w-.08,z-.14,.24,h+.26,'#f0d9dd','#dcb9c0');ln(P(x-.24,0,z+h+.13),P(x+w+.24,0,z+h+.13),'#9b7347',1.8)}
function lamp(x,y,z,now){var g=X.createRadialGradient(P(x,y,z+.34)[0],P(x,y,z+.34)[1],1,P(x,y,z+.34)[0],P(x,y,z+.34)[1],26);g.addColorStop(0,'rgba(255,214,120,'+(.55+.05*Math.sin(now/700))+')');g.addColorStop(1,'rgba(255,214,120,0)');X.fillStyle=g;X.fillRect(P(x,y,z)[0]-30,P(x,y,z)[1]-42,60,60);ln(P(x,y,z),P(x,y,z+.25),'#7a5a36',1.3);var a=P(x,y,z+.25),b=P(x,y,z+.47);poly([[a[0]-5,a[1]],[a[0]+5,a[1]],[b[0]+3,b[1]],[b[0]-3,b[1]]],'#ffe9b0','#e3bf6e')}
function bed(x,y,w,d,o){X.globalAlpha=o;shade(x,y,w,d);box(x,y,0,w,d,.2,'#b98b5b','#a87a4b','#95683c');box(x+.02,y+.02,.2,w-.04,d-.04,.24,'#fff','#f1ece6','#e2dcd5','#e0d8cf');
 box(x+.02,y+.01,.24,w*.62,d-.02,.23,'#2f7fb0','#286e99','#205c82');flat(x+w*.5,y+.02,.472,w*.13,d-.04,'#fff');flat(x+.12,y+.02,.472,.16,d-.04,'#ffe08a');ln(P(x+.45,y+.12,.474),P(x+.72,y+d-.2,.474),'rgba(255,255,255,.28)',1);ln(P(x+.8,y+.2,.474),P(x+.95,y+d-.15,.474),'rgba(255,255,255,.22)',1);
 var n=d>1.3?2:1;for(var i=0;i<n;i++){var pd=(d-.16-(n-1)*.08)/n;box(x+w-.46,y+.08+i*(pd+.08),.44,.38,pd,.11,'#fff','#ece7e1','#ddd6ce','#ddd4ca')}X.globalAlpha=1}
function desk(x,y,w,d,now){shade(x,y,w,d,.1);[[.05,.05],[w-.1,.05],[.05,d-.1],[w-.1,d-.1]].forEach(function(q){box(x+q[0],y+q[1],0,.05,.05,.66,'#8d6236','#8d6236','#7a5430')});box(x,y,.66,w,d,.06,'#d9ad74','#c4965c','#b08450');lamp(x+w-.22,y+.2,.72,now);
 box(x+.35,y+.1,.72,.36,.24,.015,'#dfe5ee','#b9c2d0','#a9b3c3');poly([P(x+.35,y+.1,.735),P(x+.71,y+.1,.735),P(x+.71,y+.04,.96),P(x+.35,y+.04,.96)],'#33405f','#222c48');poly([P(x+.38,y+.098,.76),P(x+.68,y+.098,.76),P(x+.68,y+.045,.94),P(x+.38,y+.045,.94)],'#8fd3ea');box(x+w-.5,y+.24,.72,.09,.09,.1,'#6b3f22','#fff','#e6e6e6')}
function bath(w,d,now){flat(0,0,.006,w,d,'#dcecf3');for(var i=1;i<w/.3;i++)ln(P(i*.3,0,.007),P(i*.3,d,.007),'#c3dbe6',.6);for(i=1;i<d/.3;i++)ln(P(0,i*.3,.007),P(w,i*.3,.007),'#c3dbe6',.6);
 var tw=w-.14;box(.06,.06,0,tw,.62,.42,'#fff','#eef3f6','#dfe8ed','#d2dee5');flat(.13,.13,.421,tw-.14,.48,'#8fd0e6');var q=(now/1800)%1;for(i=0;i<3;i++)ln(P(.25+i*tw*.27+q*.12,.24+i*.09,.423),P(.42+i*tw*.27+q*.12,.24+i*.09,.423),'rgba(255,255,255,.85)',1);
 for(i=0;i<2;i++){var s=((now/2600)+i*.5)%1,p=P(tw*.45+i*.25,.32,.5+s*.55);X.beginPath();X.arc(p[0]+Math.sin(s*7+i)*2,p[1],2+s*3,0,7);X.fillStyle='rgba(255,255,255,'+(.55*(1-s))+')';X.fill()}
 box(.08,d-.52,0,.2,.36,.62,'#fff','#eef3f6','#dfe8ed','#d2dee5');box(.28,d-.5,0,.36,.32,.36,'#fff','#eef3f6','#dfe8ed','#d2dee5');
 // cutaway partition
 box(0,d,0,w,.05,.8,'#fff','rgba(236,240,244,.93)','#d5dee5','#cfd9e0');box(w,0,0,.05,d+.05,.8,'#fff','#e4eaef','rgba(246,248,250,.55)','#cfd9e0')}
// suitcase lying flat: x,y = hinge line start; opens towards -y; L long side, w half width
function bag(x,y,o,c,now,sh){var L=.78,w=.5,h=.2,k=Math.PI*o,cy=Math.cos(k),sy=Math.sin(k);x+=(sh||0);var t=c[0],l=c[1],r=c[2];shade(x,y-(o>.5?w*cl(o*2-1):0),L,w+(o>.5?w*cl(o*2-1):0),.16);
 function lid(){var ye=y+w*cy,ze=h+w*sy,th=.1,ny=-sy*th,nz=cy*th;if(o>.985){box(x,y-w,0,L,w,h,'#fdf3e3',l,r,l);flat(x+.05,y-w+.05,h+.002,L-.1,w-.1,'#f3e2c8');ln(P(x+.08,y-w+.08,h+.004),P(x+L-.08,y-.08,h+.004),l,1);ln(P(x+L-.08,y-w+.08,h+.004),P(x+.08,y-.08,h+.004),l,1);box(x+.12,y-w+.12,h,.24,.26,.05,'#ffd166','#e8b84c','#d3a23a');box(x+.42,y-w+.13,h,.22,.24,.04,'#8fc7e8','#75aed0','#6399ba');return}
  poly([P(x,y,h),P(x+L,y,h),P(x+L,ye,ze),P(x,ye,ze)],o>.5?'#f3e2c8':t,l);var a=[P(x+L,y,h),P(x+L,ye,ze),P(x+L,ye+ny,ze+nz),P(x+L,y+ny,h+nz)];poly(a,r,l);if(o<.5){poly([P(x,y+ny,h+nz),P(x+L,y+ny,h+nz),P(x+L,ye+ny,ze+nz),P(x,ye+ny,ze+nz)],t,l);for(var i=1;i<5;i++)ln(P(x+L*i/5,y+ny+w*cy*.1,h+nz+w*sy*.1),P(x+L*i/5,ye+ny-w*cy*.1,ze+nz-w*sy*.1),l,1.1)}}
 if(o>.5)lid();
 [[.08,w],[L-.14,w]].forEach(function(q){box(x+q[0],y+q[1],.0,.07,.04,.07,'#333','#333','#222')});
 box(x,y,.03,L,w,h-.03,'#fdf3e3',l,r,l);if(o>.04){flat(x+.04,y+.04,h+.001,L-.08,w-.08,'#e8d3b4');box(x+.07,y+.07,h-.02,.27,.36,.07,'#ff8fa8','#e8748f','#d3607b');ln(P(x+.205,y+.07,h+.052),P(x+.205,y+.43,h+.052),'#e8748f',.8);box(x+.38,y+.07,h-.02,.32,.17,.06,'#7fb7e6','#659ccb','#5389b6');box(x+.38,y+.28,h-.02,.15,.15,.05,'#fff','#e6e6e6','#d8d8d8');box(x+.56,y+.28,h-.02,.13,.15,.05,'#4a5a86','#3d4b73','#313d60')}
 var m=P(x+L,y+w/2,.12);ln([m[0]-2,m[1]+2],[m[0]+3,m[1]-1],'#2b2b2b',1.8);
 if(o<=.5)lid()}
function man(x,y,z,walk,sit,face,now){var p=P(x,y,z),b=walk?Math.abs(Math.sin(now/130))*1.6:Math.sin(now/600)*.5,k=walk?Math.sin(now/130)*3.2:0;X.save();X.translate(p[0],p[1]);if(!sit){X.fillStyle='rgba(60,40,20,.18)';X.beginPath();X.ellipse(0,1,8,3.6,0,0,7);X.fill()}X.scale(face,1);
 X.lineCap='round';X.lineWidth=4.4;X.strokeStyle='#33405f';if(sit){[[-2.5,0],[2.5,1.5]].forEach(function(q){X.beginPath();X.moveTo(q[0],-3);X.lineTo(q[0]-7,q[1]);X.lineTo(q[0]-7,q[1]+10+Math.sin(now/420+q[0])*1.2);X.stroke()})}else{X.beginPath();X.moveTo(-2.4,-13-b);X.lineTo(-2.4-k,-1.5);X.moveTo(2.4,-13-b);X.lineTo(2.4+k,-1.5);X.stroke();X.fillStyle='#fff';[[-2.4-k],[2.4+k]].forEach(function(q){X.beginPath();X.ellipse(q[0]+1,-.6,3.4,1.9,0,0,7);X.fill()})}
 var y0=sit?-3:-13;X.translate(0,y0-b);X.fillStyle='#ffb03a';X.beginPath();X.moveTo(-6,1);X.quadraticCurveTo(-7.500,-15,0,-16);X.quadraticCurveTo(7.500,-15,6,1);X.closePath();X.fill();X.strokeStyle='#e8951c';X.lineWidth=3.4;X.beginPath();X.moveTo(-5.500,-10);X.lineTo(-7.500-k*.5,-2);X.moveTo(5.500,-10);X.lineTo(7.500-k*.5,-2);X.stroke();
 X.fillStyle='#f6cfae';X.beginPath();X.arc(0,-22,7.2,0,7);X.fill();X.fillStyle='#4a2f22';X.beginPath();X.arc(0,-23.300,7.500,Math.PI*.93,Math.PI*2.07);X.quadraticCurveTo(3,-25.500,-1,-24);X.quadraticCurveTo(-5,-23,-7.400,-21);X.fill();X.fillStyle='#3a2a2a';var bl=(now%3400)<130;[[0.2],[4.2]].forEach(function(q){X.beginPath();X.ellipse(q[0],-20.600,.95,bl?.2:1.25,0,0,7);X.fill()});X.fillStyle='rgba(240,120,120,.45)';X.beginPath();X.arc(-1.600,-18.400,1.500,0,7);X.arc(5.300,-18.400,1.300,0,7);X.fill();X.strokeStyle='#a4574a';X.lineWidth=.9;X.beginPath();if(sit)X.arc(2.200,-16.200,1.500,Math.PI*1.15,Math.PI*1.85);else X.arc(2.200,-18.300,1.700,.2,Math.PI-.2);X.stroke();X.restore()}
function bubble(p,s,o){if(o<=0)return;X.save();X.translate(p[0],p[1]);X.scale(o,o);X.fillStyle='#fff';X.strokeStyle='#1c2541';X.lineWidth=1.2;X.beginPath();X.ellipse(0,-14,12,10.500,0,0,7);X.fill();X.stroke();X.beginPath();X.moveTo(-4,-5.500);X.lineTo(-6,1);X.lineTo(2,-4.300);X.fill();X.stroke();X.fillStyle='#c2185b';X.font='700 14px "Bricolage Grotesque",Inter,sans-serif';X.textAlign='center';X.fillText(s,0,-9.300);X.restore()}
var OR=['#f58a3c','#d76f24','#bf5e18'],TE=['#35b3a2','#23907f','#1b7a6c'];
// t: 0 small room, 1 big room. o: how far the second suitcase is open. e: seconds in this scene
function draw(t,o,sh,e,n,now){X.clearRect(0,0,W,H);var L=mix(4.4,7,t),D=mix(2.5,4,t),Z=2.15,i;ox=W/2-(L-D)*A/2;oy=mix(100,80,t);
 var bw=mix(1.35,1.9,t),bd=mix(1.42,2.1,t);
 X.save();X.shadowColor='rgba(60,45,25,.38)';X.shadowBlur=C.width/W*11;X.shadowOffsetY=C.width/W*7;poly([P(.15,.15,-.16),P(L,.1,-.16),P(L,D,-.16),P(.1,D,-.16)],'#b98f5b');X.restore();
 box(0,0,-.16,L,D,.16,'#eed3a6','#cfa873','#b98f5b');
 for(i=0;i<D/.25;i++){if(i%2)flat(0,i*.25,.002,L,Math.min(.25,D-i*.25),'rgba(255,255,255,.16)');ln(P(0,i*.25,.003),P(L,i*.25,.003),'rgba(150,105,55,.28)',.6);for(var j=0;j<L;j+=1.4){var jx=j+(i%3)*.45;if(jx>0&&jx<L)ln(P(jx,i*.25,.003),P(jx,Math.min(D,(i+1)*.25),.003),'rgba(150,105,55,.28)',.6)}}
 // walls
 poly([P(0,0,0),P(L,0,0),P(L,0,Z),P(0,0,Z)],'#fbf3e6');poly([P(0,0,0),P(0,D,0),P(0,D,Z),P(0,0,Z)],'#f1e5d2');wallY(0,0,L,.09,'#d9b98a');wallX(0,0,D,.09,'#c9a675');poly([P(0,0,Z),P(L,0,Z),P(L,-.09,Z),P(-.09,-.09,Z),P(-.09,D,Z),P(0,D,Z)],'#fff','#e2d3bb');
 var wx=mix(2.5,3.0,t),ww=mix(1.6,3.3,t);win(wx,ww,now);
 X.save();X.globalAlpha=.5;poly([P(wx+.1,.02,.004),P(wx+ww-.1,.02,.004),P(wx+ww-.5,1.5+t,.004),P(wx-.3,1.5+t,.004)],'rgba(255,226,160,.45)');X.restore();
 // door + picture on the left wall
 var dy=mix(1.62,2.75,t);wallX(dy-.05,0,.82,1.72,'#9b7347');wallX(dy,0,.72,1.66,'#c08d57','#a87643');wallX(dy+.1,.85,.52,.62,'rgba(255,255,255,.16)');dot(P(0,dy+.62,.8),1.500,'#f6d58a');
 if(t>.5){X.globalAlpha=(t-.5)*2;wallX(2.22,1.12,.42,.5,'#fff','#c9a675');wallX(2.26,1.16,.34,.42,'#cfe6f3');X.globalAlpha=1}
 flat(.12,dy+.02,.005,.55,.66,'#b9c9a8','#9fb28c');
 bath(bw,bd,now);
 var it=[],add=function(d,f){it.push([d,f])};
 var bx=mix(2.42,4.93,t),bl=mix(1.96,2.05,t),b1=mix(1.36,1.2,t);add(bx+bl/2+b1/2,function(){bed(bx,.03,bl,b1,1)});
 if(t>.35)add(bx+bl/2+2.1,function(){bed(bx,mix(2.2,1.62,t),bl,1.2,cl((t-.35)*1.8))});
 var dx=mix(3.0,2.2,t),dY=mix(2.06,.03,t);add(dx+1+dY+.2,function(){desk(dx,dY,mix(1.36,1.9,t),mix(.42,.5,t),now)});
 var ax=mix(1.52,2.5,t),ay=mix(1.1,2.9,t);add(ax+.4+ay,function(){bag(ax,ay,1,OR,now,0)});
 var cx=mix(.72,3.72,t),cy=mix(1.95,2.9,t);add(cx+.4+cy+(o>.5?0:.25),function(){bag(cx,cy,o,TE,now,sh)});
 // the traveller: waits on the bed in the small room, walks past both suitcases in the big one
 if(!n||t<.5){add(9.900,function(){man(bx+.98,b1+.02,.46,0,1,-1,now)})}
 else{var w=cl((e-1.9)/2.4),mx=mix(2.3,4.5,ez(w)),my=1.500;add(mx+my,function(){man(mx,my,0,w>0&&w<1,0,1,now)})}
 it.sort(function(a,b){return a[0]-b[0]}).forEach(function(q){q[1]()});
 if(!n){var q=P(cx+.4,cy+.1,.75);bubble([q[0],q[1]-6],'?',back((e-2.1)/.35)*(e<6?1:0))}
 else if(e>1.7){for(i=0;i<6;i++){var s=cl((e-1.7)/.7),an=i/6*6.28+.3,p0=P(cx+.4,cy,.3);if(s<1)ln([p0[0]+Math.cos(an)*(12+s*14),p0[1]+Math.sin(an)*(8+s*10)],[p0[0]+Math.cos(an)*(16+s*17),p0[1]+Math.sin(an)*(11+s*12)],'rgba(194,24,91,'+(1-s)+')',2)}}}
var cur=0,st=performance.now(),auto=true,seen=true,first=true,still=matchMedia('(prefers-reduced-motion:reduce)').matches;
function set(n,u){cur=n;st=performance.now();first=false;if(u)auto=false;bt.forEach(function(b,i){b.setAttribute('aria-pressed',i==n)});cap.textContent=T[n];if(still)draw(n,n,0,9,n,0)}
function f(now){var e=(now-st)/1000;if(auto&&e>6.2){set(1-cur);e=0}
 var t,o,sh=0;if(cur){t=ez(e/1.1);o=back((e-1.1)/.6);if(o<0)o=0;o=Math.min(o,1)}else{t=first?0:1-ez((e-.25)/1.1);o=first?0:1-ez(e/.4);var k=e-(first?.6:1.6);if(k>0&&k<1.5){o=.17*Math.abs(Math.sin(k*4.2));sh=k%.75>.33&&k%.75<.5?Math.sin(k*60)*.025:0}}
 draw(t,o,sh,first?e+.9:e,cur,now);if(seen)requestAnimationFrame(f);}
size();window.addEventListener('resize',function(){size();if(still)draw(cur,cur,0,9,cur,0)});bt.forEach(function(b,i){b.onclick=function(){set(i,1)}});
if(still)draw(0,0,0,3,0,0);else{requestAnimationFrame(f);if('IntersectionObserver' in window)new IntersectionObserver(function(L){var v=L[0].isIntersecting;if(v&&!seen){seen=true;requestAnimationFrame(f)}else seen=v}).observe(C)}
window.__room=function(n,e){auto=false;cur=n;first=false;st=performance.now()-e*1000};
})();
