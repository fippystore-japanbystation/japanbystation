import * as T from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
const W=1080,H=1920;let sd=7;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},rr=(a,b)=>a+(b-a)*R();
const ren=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});ren.setPixelRatio(1);ren.setSize(W,H);ren.shadowMap.enabled=true;ren.shadowMap.type=T.PCFSoftShadowMap;ren.toneMapping=T.ACESFilmicToneMapping;ren.toneMappingExposure=1.12;document.body.appendChild(ren.domElement);
const S=new T.Scene();S.background=new T.Color('#1b2350');
const pm=new T.PMREMGenerator(ren);S.environment=pm.fromScene(new RoomEnvironment(),.04).texture;S.environmentIntensity=.22;
const hsl=(h,s,l,a=1)=>`hsla(${h},${s}%,${l}%,${a})`;
const tex=(w,h,f,rx=1,ry=1)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry);t.anisotropy=8;return t};
// painted wood: planks along x, brush strokes, grain, knots, worn edges
const wood=(h,s,l,pl=4)=>(g,w,H2)=>{const ph=H2/pl;for(let p=0;p<pl;p++){const y0=p*ph,dl=rr(-5,5);g.fillStyle=hsl(h+rr(-3,3),s,l+dl);g.fillRect(0,y0,w,ph);
 for(let i=0;i<150;i++){const y=y0+R()*ph,x=R()*w-150,L=rr(120,620);g.strokeStyle=hsl(h+rr(-6,6),s+rr(-8,8),l+dl+rr(-11,10),rr(.12,.4));g.lineWidth=rr(1,9);g.beginPath();g.moveTo(x,y);g.bezierCurveTo(x+L*.3,y+rr(-5,5),x+L*.6,y+rr(-5,5),x+L,y+rr(-3,3));g.stroke()}
 for(let k=0;k<2;k++){const kx=R()*w,ky=y0+ph*rr(.3,.7);for(let i=5;i>0;i--){g.strokeStyle=hsl(h-4,s,l-14,.4);g.lineWidth=2;g.beginPath();g.ellipse(kx,ky,i*11,i*4.5,0,0,7);g.stroke()}}
 g.fillStyle=hsl(h-6,s,l-24,.9);g.fillRect(0,y0,w,4);g.fillStyle=hsl(h+6,s,l+20,.45);g.fillRect(0,y0+4,w,4);
 const bx=R()*w;g.fillStyle=hsl(h-6,s,l-24,.8);g.fillRect(bx,y0,4,ph)}};
const plaster=(h,s,l)=>(g,w,H2)=>{g.fillStyle=hsl(h,s,l);g.fillRect(0,0,w,H2);for(let i=0;i<900;i++){const x=R()*w,y=R()*H2;g.save();g.translate(x,y);g.rotate(rr(-.7,.7));g.fillStyle=hsl(h+rr(-7,7),s+rr(-6,6),l+rr(-11,10),.24);g.fillRect(-60,-12,rr(50,170),rr(8,36));g.restore()}};
const brick=(g,w,H2)=>{g.fillStyle='#5b3b3c';g.fillRect(0,0,w,H2);const bw=w/6,bh=H2/14;for(let r=0;r<14;r++)for(let c=-1;c<7;c++){const x=c*bw+(r%2?bw/2:0)+4,y=r*bh+4,l=rr(38,54),h=rr(8,20);g.fillStyle=hsl(h,46,l);g.beginPath();g.roundRect(x,y,bw-8,bh-8,7);g.fill();for(let i=0;i<9;i++){g.fillStyle=hsl(h,46,l+rr(-9,9),.35);g.fillRect(x+R()*(bw-50),y+R()*(bh-20),rr(16,46),rr(4,12))}g.fillStyle='rgba(255,225,190,.28)';g.fillRect(x+6,y+2,bw-20,4);g.fillStyle='rgba(40,10,20,.28)';g.fillRect(x+6,y+bh-14,bw-20,5)}};
const cloth=(h,s,l)=>(g,w,H2)=>{g.fillStyle=hsl(h,s,l);g.fillRect(0,0,w,H2);for(let i=0;i<w;i+=5){g.fillStyle=hsl(h,s,l+rr(-6,6),.4);g.fillRect(i,0,3,H2);g.fillStyle=hsl(h,s,l+rr(-6,6),.4);g.fillRect(0,i,w,3)}};
const M=(o)=>new T.MeshStandardMaterial({roughness:.75,...o});const col=(c,o={})=>M({color:c,...o});
const lineM=new T.MeshBasicMaterial({color:'#1d1428',side:T.BackSide});lineM.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <begin_vertex>','vec3 transformed=position+normalize(normal)*0.0065;')};
const add=(geo,m,x,y,z,o={})=>{const q=new T.Mesh(geo,m);q.position.set(x,y,z);if(o.r)q.rotation.set(...o.r);if(o.s)q.scale.set(...o.s);q.castShadow=o.cs!==0;q.receiveShadow=o.rs!==0;(o.p||S).add(q);if(o.l!==0){const e=new T.Mesh(geo,lineM);q.add(e)}return q};
const box=(w,h,d,r=.015)=>new RoundedBoxGeometry(w,h,d,3,Math.min(r,w/2.1,h/2.1,d/2.1)),cyl=(a,b,h,n=40)=>new T.CylinderGeometry(a,b,h,n),lathe=p=>new T.LatheGeometry(p.map(q=>new T.Vector2(...q)),48);
// --- shell
add(new T.PlaneGeometry(9,9),M({map:tex(1024,1024,wood(24,52,38,8),2,2),roughness:.32}),0,0,0,{r:[-Math.PI/2,0,0],l:0,cs:0});
const wallM=M({map:tex(1024,1024,plaster(36,52,66),1,1),roughness:.95});const bz=-2.3,wx=.32,wy=1.72,ww=1.5,wh=1.55;
const sh=new T.Shape();sh.moveTo(-4,0);sh.lineTo(4,0);sh.lineTo(4,4.4);sh.lineTo(-4,4.4);const ho=new T.Path();ho.moveTo(wx-ww/2,wy-wh/2);ho.lineTo(wx-ww/2,wy+wh/2);ho.lineTo(wx+ww/2,wy+wh/2);ho.lineTo(wx+ww/2,wy-wh/2);sh.holes.push(ho);
wallM.map.repeat.set(.3,.3);add(new T.ExtrudeGeometry(sh,{depth:.16,bevelEnabled:false}),wallM,0,0,bz-.16,{l:0});
add(new T.PlaneGeometry(8,4.4),M({map:tex(1024,1024,brick,2.6,1.5),roughness:.9}),-1.75,2.2,0,{r:[0,Math.PI/2,0],l:0});
add(new T.PlaneGeometry(8,4.4),wallM,2.3,2.2,0,{r:[0,-Math.PI/2,0],l:0});
const dw=M({map:tex(512,256,wood(20,45,30,2)),roughness:.6}),lw=M({map:tex(1024,512,wood(29,62,52,4)),roughness:.42}),cream=col('#f6ead2',{roughness:.6});
add(box(8,.17,.05),dw,0,.085,bz+.03);const wp=M({map:tex(512,512,plaster(172,30,44)),roughness:.7});for(let i=0;i<13;i++)add(box(.31,.72,.03,.012),wp,-1.6+i*.32,.52,bz+.02);add(box(8,.06,.07),dw,0,.91,bz+.03);add(box(.12,.19,.02),cream,-.62,1.12,bz+.01);add(box(.03,.06,.02),cream,-.62,1.12,bz+.025);const vine=[];for(const x of[-1.2,0,1.2])add(box(.12,.14,8),dw,x,3.62,0);
// --- window + city
const fr=(w,h,x,y)=>add(box(w,h,.1),cream,x,y,bz+.02);fr(ww+.16,.09,wx,wy+wh/2+.02);fr(ww+.34,.08,wx,wy-wh/2-.03).position.z=bz+.08;fr(.09,wh+.1,wx-ww/2,wy);fr(.09,wh+.1,wx+ww/2,wy);fr(.05,wh,wx,wy);fr(ww,.045,wx,wy+.28);
const sky=tex(1024,1024,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'#26337f');q.addColorStop(.42,'#6b56ad');q.addColorStop(.66,'#ee8a8a');q.addColorStop(.8,'#ffc27a');g.fillStyle=q;g.fillRect(0,0,w,h);for(let i=0;i<90;i++){g.fillStyle=`rgba(255,255,240,${rr(.3,.9)})`;g.beginPath();g.arc(R()*w,R()*h*.42,rr(1,2.6),0,7);g.fill()}for(let i=0;i<60;i++){g.fillStyle=`rgba(255,190,170,${rr(.05,.16)})`;g.beginPath();g.ellipse(R()*w,h*rr(.35,.68),rr(60,200),rr(6,20),0,0,7);g.fill()}});
add(new T.PlaneGeometry(9,6),new T.MeshBasicMaterial({map:sky,toneMapped:false}),.3,2.2,-9,{l:0,cs:0,rs:0});
const wins=[];const bld=(x,z,w,h,c)=>{const nx=Math.round(w/.13),ny=Math.round(h/.17);const t=tex(256,512,(g,W2,H2)=>{g.fillStyle=c;g.fillRect(0,0,W2,H2);for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const on=R()<.55;g.fillStyle=on?['#ffd98a','#ffe9b8','#ffb765','#bfe6ff'][R()*4|0]:'rgba(20,20,60,.45)';g.fillRect((i+.22)*W2/nx,(j+.2)*H2/ny,W2/nx*.56,H2/ny*.58)}});add(new T.BoxGeometry(w,h,.5),new T.MeshBasicMaterial({map:t}),x,h/2-.35,z,{l:0,cs:0,rs:0});add(new T.BoxGeometry(w*.4,.12,.3),new T.MeshBasicMaterial({color:c}),x,h-.3,z,{l:0,cs:0,rs:0})};
[[-1.9,1.9],[-1.2,2.5],[-.55,1.75],[.1,2.25],[.75,1.6],[1.35,2.7],[2,1.9],[2.6,2.3]].forEach(([x,h])=>bld(x,-7.6,.58,h,'#4a4488'));[[-1.3,1.35],[-.4,1.7],[.45,1.2],[1.15,1.8],[1.9,1.3]].forEach(([x,h])=>bld(x,-5.8,.66,h,'#2e2d63'));
const beac=add(new T.SphereGeometry(.035),new T.MeshBasicMaterial({color:'#ff4a3a'}),1.35,2.5,-7.2,{l:0,cs:0});
// curtains: folded
const cur=(x,sgn)=>{const g0=new T.PlaneGeometry(.52,2.1,60,24),p=g0.attributes.position;g0.userData.b=p.array.slice();const m=add(g0,M({map:tex(256,256,cloth(172,38,40),2,6),side:T.DoubleSide,roughness:.9}),x,1.63,bz+.17,{l:0});m.userData.sgn=sgn;return m};const curs=[cur(wx-ww/2-.2,-1),cur(wx+ww/2+.2,1)];
add(cyl(.018,.018,2.5),col('#c99a45',{metalness:.7,roughness:.3}),wx,2.7,bz+.17,{r:[0,0,Math.PI/2]});
// --- shelf on brick side (left) + books, plant
const books=(x0,y,z,n,ax)=>{let o=0;for(let i=0;i<n;i++){const w=rr(.03,.06),h=rr(.18,.28);const c=['#c8453b','#e8a53a','#2f7f86','#3c4f9a','#e9dcc0','#7a4b84','#4e8a55'][R()*7|0];const b=add(box(.17,h,w,.006),col(c),x0,y+h/2,z+o+w/2,{r:[i==n-1?.18:0,0,0]});add(box(.172,.02,w*1.02,.002),col('#ffe7b0'),x0,y+h*.78,z+o+w/2,{l:0,cs:0});o+=w+.004}};
for(const y of[1.25,1.85,2.45]){add(box(.26,.045,1.9),dw,-1.6,y,-1.1);for(const z of[-1.9,-.3])add(box(.2,.12,.03),col('#2a2430',{metalness:.5}),-1.62,y-.08,z)}
books(-1.58,1.275,-1.95,9);books(-1.58,1.875,-1.35,11);books(-1.58,2.475,-1.9,7);
const pot=(x,y,z,s,c)=>add(lathe([[0,0],[.07*s,0],[.1*s,.16*s],[.112*s,.16*s],[.112*s,.19*s],[.09*s,.19*s],[.085*s,.15*s],[0,.15*s]]),col(c),x,y,z);
const lg=(()=>{const g0=new T.PlaneGeometry(.1,.34,6,12),p=g0.attributes.position;for(let i=0;i<p.count;i++){const v=Math.min(1,Math.max(0,(p.getY(i)+.17)/.34)),w=Math.sin(Math.PI*Math.pow(v,.75))*.95+.05;p.setX(i,p.getX(i)*w);p.setZ(i,-v*v*.13+Math.abs(p.getX(i))*.35);p.setY(i,v*.34)}g0.computeVertexNormals();return g0})();
const leafT=tex(128,256,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'#8fd06a');q.addColorStop(1,'#2f7a48');g.fillStyle=q;g.fillRect(0,0,w,h);g.strokeStyle='rgba(220,255,180,.6)';g.lineWidth=5;g.beginPath();g.moveTo(w/2,0);g.lineTo(w/2,h);g.stroke();g.lineWidth=2;for(let i=0;i<12;i++){g.beginPath();g.moveTo(w/2,i*22+20);g.lineTo(0,i*22-6);g.moveTo(w/2,i*22+20);g.lineTo(w,i*22-6);g.stroke()}});const leafM=M({map:leafT,side:T.DoubleSide,roughness:.55});const leaves=[];
const plant=(x,y,z,s,n)=>{for(let i=0;i<n;i++){const q=add(lg,leafM,x,y,z,{l:0,s:[s,s*rr(.75,1.15),s]});q.rotation.order='YXZ';q.rotation.y=i*2.4;q.rotation.x=-rr(.15,1.05);q.userData={x:q.rotation.x,k:R()*6};leaves.push(q)}};
pot(-1.56,1.875,-1.62,1,'#e27b4d');plant(-1.56,2.02,-1.62,.8,14);pot(-1.55,1.275,-.75,1.05,'#f0e2c4');plant(-1.55,1.43,-.75,.75,12);pot(-1.56,2.475,-.95,.9,'#3f8f96');plant(-1.56,2.6,-.95,.85,14);
// cabinet under window, radio, frames, floor plant
add(box(1.7,.62,.42,.03),dw,.42,.36,-2.02);for(const x of[0,.84]){add(box(.76,.48,.02),M({map:lw.map,roughness:.5}),x,.37,-1.8);add(new T.SphereGeometry(.022,16,12),col('#e0b050',{metalness:.8,roughness:.25}),x+(x?-.3:.3),.4,-1.775)}
add(box(.36,.2,.13,.03),col('#d9523f'),.05,.78,-1.98);add(cyl(.06,.06,.02),col('#f5e6c8'),-.04,.78,-1.905,{r:[Math.PI/2,0,0]});add(cyl(.006,.006,.3),col('#ddd',{metalness:.8}),.2,1.0,-1.98,{r:[0,0,-.4]});
pot(1.02,.67,-1.98,.95,'#f2c14e');plant(1.02,.81,-1.98,.62,12);
const pic=(x,y,w,h,f)=>{add(box(w,h,.04),dw,x,y,bz+.02);add(new T.PlaneGeometry(w-.07,h-.07),M({map:tex(256,256,f)}),x,y,bz+.046,{l:0,cs:0})};
pic(-1.06,2.36,.42,.34,(g,w,h)=>{g.fillStyle='#8fd0e0';g.fillRect(0,0,w,h);g.fillStyle='#ffe08a';g.beginPath();g.arc(180,80,30,0,7);g.fill();g.fillStyle='#4f9a78';g.beginPath();g.moveTo(0,256);g.lineTo(90,100);g.lineTo(180,256);g.fill();g.fillStyle='#367a68';g.beginPath();g.moveTo(90,256);g.lineTo(190,140);g.lineTo(256,256);g.fill()});
pic(-1.06,1.9,.42,.4,(g,w,h)=>{g.fillStyle='#f7e6cf';g.fillRect(0,0,w,h);g.fillStyle='#e0604a';g.beginPath();g.moveTo(128,190);g.bezierCurveTo(20,110,80,40,128,96);g.bezierCurveTo(176,40,236,110,128,190);g.fill()});
// hanging plant + wall calendar
add(cyl(.004,.004,.7),col('#2a2430'),-.62,3.2,-1.75,{l:0});pot(-.62,2.72,-1.75,.95,'#f0e2c4');plant(-.62,2.86,-1.75,.95,22);
// clock
add(cyl(.17,.17,.05),dw,1.55,2.3,bz+.03,{r:[Math.PI/2,0,0]});add(cyl(.145,.145,.052),col('#fff6e0'),1.55,2.3,bz+.034,{r:[Math.PI/2,0,0],l:0});
const hand=(l,w)=>{const p=new T.Group();p.position.set(1.55,2.3,bz+.068);S.add(p);add(box(w,l,.006,.002),col('#2a2430'),0,l/2-.01,0,{p,l:0,cs:0});return p};const hh=hand(.075,.014),mh=hand(.115,.009);
// --- table
const ty=.8;add(box(1.36,.065,.95,.03),lw,0,ty-.033,.35);add(box(1.18,.09,.78),dw,0,ty-.11,.35);for(const x of[-.56,.56])for(const z of[-.03,.73])add(cyl(.036,.024,ty-.06),dw,x,(ty-.06)/2,z);
const chair=(x,z,ry)=>{const p=new T.Group();p.position.set(x,0,z);p.rotation.y=ry;S.add(p);add(box(.44,.045,.42,.02),lw,0,.46,0,{p});add(box(.4,.05,.38,.025),M({map:tex(256,256,cloth(12,62,54),2,2)}),0,.505,0,{p});for(const a of[-.18,.18])for(const b of[-.17,.17])add(cyl(.02,.015,.46),dw,a,.23,b,{p});for(const a of[-.19,.19])add(cyl(.018,.02,.55),dw,a,.74,-.19,{p,r:[-.08,0,0]});for(const y of[.72,.84,.96])add(box(.4,.06,.022,.01),lw,0,y,-.2-(y-.7)*.08,{p})};
chair(-.32,-.32,.12);chair(.36,-.34,-.1);
// mugs
const mug=(x,z,c,ry)=>{const p=new T.Group();p.position.set(x,ty,z);p.rotation.y=ry;S.add(p);const m=col(c,{roughness:.25});add(lathe([[0,0],[.045,0],[.052,.012],[.054,.1],[.05,.104],[.046,.1],[.044,.02],[0,.018]]),m,0,0,0,{p});add(new T.TorusGeometry(.03,.008,12,28),m,.062,.054,0,{p});add(cyl(.0455,.0455,.004),col('#7a3f1e',{roughness:.1}),0,.088,0,{p,l:0});add(cyl(.075,.06,.01),col('#fff3dc',{roughness:.3}),0,.004,0,{p});};
mug(-.17,.5,'#f2643f',2.6);mug(.17,.47,'#2f9aa0',.4);
// steam sprites
const stT=tex(128,128,(g,w)=>{const q=g.createRadialGradient(64,64,0,64,64,64);q.addColorStop(0,'rgba(255,240,215,.55)');q.addColorStop(1,'rgba(255,240,215,0)');g.fillStyle=q;g.fillRect(0,0,w,w)});const st=[];for(const x of[-.17,.17])for(let i=0;i<16;i++){const s=new T.Sprite(new T.SpriteMaterial({map:stT,transparent:true,depthWrite:false}));S.add(s);st.push([s,x,x<0?.5:.47,i/16])}
// two payslips, calculator, coins, piggy jar
const paper=(x,z,ry,c)=>{add(box(.21,.004,.29,.001),M({map:tex(256,360,(g,w,h)=>{g.fillStyle='#e9e2d2';g.fillRect(0,0,w,h);g.fillStyle=c;g.fillRect(0,0,w,62);g.fillStyle='#fff';g.font='900 38px "Noto Sans CJK TC"';g.textAlign='center';g.fillText('薪水單',w/2,45);for(let i=0;i<7;i++){g.fillStyle='rgba(60,60,90,.5)';g.fillRect(22,92+i*34,rr(60,110),9);g.fillStyle='rgba(60,60,90,.8)';g.fillRect(w-80,92+i*34,56,9)}g.fillStyle=c;g.fillRect(22,326,w-44,14)})}),x,ty+.003,z,{r:[0,ry,0]})};paper(-.42,.56,.35,'#e0604a');paper(.44,.55,-.3,'#2f8f96');
add(box(.12,.025,.18,.01),col('#39406e'),.02,ty+.013,.7,{r:[0,.25,0]});for(let i=0;i<4;i++)for(let j=0;j<3;j++){const a=.25,lx=-.036+j*.036,lz=-.02+i*.03;add(box(.026,.012,.021,.004),col(i==0?'#f2a23c':'#f4ead6'),.02+lx*Math.cos(a)+lz*Math.sin(a),ty+.03,.7-lx*Math.sin(a)+lz*Math.cos(a),{r:[0,a,0],cs:0,l:0})}add(box(.095,.006,.035,.003),col('#a9d8b0'),.02-.063*Math.sin(.25),ty+.027,.7-.063*Math.cos(.25),{r:[0,.25,0],l:0});
const gold=col('#f3bd3e',{metalness:.75,roughness:.28});[[.27,.68,5],[.33,.72,3],[.22,.74,1]].forEach(([x,z,n])=>{for(let i=0;i<n;i++)add(cyl(.024,.024,.007),gold,x+rr(-.002,.002),ty+.004+i*.0082,z)});
add(lathe([[0,0],[.05,0],[.06,.02],[.06,.06],[.028,.12],[.03,.17],[.026,.17],[.022,.12],[0,.11]]),col('#5aa6c9',{roughness:.2}),0,ty,.2);for(let i=0;i<9;i++){const a=i*.7,rad=.03+.03*(i%3);const x=Math.cos(a)*rad*1.6,z=.2+Math.sin(a)*rad*1.6,y=ty+.27+.05*((i*7)%4)/3;const c=new T.Vector3(x,y,z);add(cyl(.004,.004,.16,8),col('#4f9a55'),x*.6,y-.07,.2+(z-.2)*.6,{l:0});for(let k=0;k<6;k++)add(new T.SphereGeometry(.017,12,10),col(i%2?'#ff8f7a':'#ffd66b'),x+Math.cos(k*1.047)*.022,y,z+Math.sin(k*1.047)*.022,{l:0,s:[1,.6,1]});add(new T.SphereGeometry(.013,12,10),col('#fff1c0'),x,y+.006,z,{l:0})}
add(new T.CircleGeometry(1.5,64),M({map:tex(512,512,(g,w)=>{cloth(210,36,44)(g,w,w);for(const[r,c]of[[245,'#f0dcb8'],[215,'#d9705a'],[170,'#f0dcb8']]){g.strokeStyle=c;g.lineWidth=10;g.beginPath();g.arc(w/2,w/2,r,0,7);g.stroke()}}),roughness:1}),0,.012,.3,{r:[-Math.PI/2,0,0],l:0,cs:0});
// foreground plant
pot(1.18,0,1.35,2.6,'#e27b4d');plant(1.18,.42,1.35,2.5,20);
// --- pendant lamp
const lamp=new T.Group();lamp.position.set(0,3.6,.35);S.add(lamp);const sh0=M({color:'#e2573f',side:T.DoubleSide,roughness:.4});add(cyl(.008,.008,1.55),col('#2a2430'),0,-.77,0,{p:lamp,l:0});add(lathe([[.03,.2],[.05,.17],[.12,.12],[.22,.03],[.25,-.02],[.245,-.025],[.21,.03],[.11,.11],[.02,.16]]),sh0,0,-1.7,0,{p:lamp});add(new T.SphereGeometry(.065,24,18),new T.MeshBasicMaterial({color:new T.Color(2.2,1.6,.9)}),0,-1.7,0,{p:lamp,l:0,cs:0});
const sp=new T.SpotLight('#ffc98a',3.1,8,1.12,.75,1.7);sp.position.set(0,-1.74,0);sp.castShadow=true;sp.shadow.mapSize.set(2048,2048);sp.shadow.bias=-.0006;sp.shadow.normalBias=.015;sp.shadow.radius=5;sp.shadow.camera.near=.1;lamp.add(sp);const tg=new T.Object3D();tg.position.set(0,-3.6,0);lamp.add(tg);sp.target=tg;
const pl=new T.PointLight('#ffb668',2.7,7,1.6);pl.position.set(0,2.15,.7);S.add(pl);
const moonL=new T.DirectionalLight('#9a8cff',.55);moonL.position.set(1.6,3.6,-6);moonL.target.position.set(-.2,.4,.6);moonL.castShadow=true;moonL.shadow.mapSize.set(2048,2048);Object.assign(moonL.shadow.camera,{left:-3,right:3,top:3,bottom:-3});moonL.shadow.bias=-.001;S.add(moonL,moonL.target);
S.add(new T.HemisphereLight('#c3b4ff','#a8663c',.8));const fill=new T.DirectionalLight('#ffd9b0',.55);fill.position.set(1.5,2.5,5);S.add(fill);
// fairy lights along top of brick/shelf & window
const bulbs=[];const bl=(a,b,n,sag)=>{for(let i=0;i<=n;i++){const k=i/n,m=add(new T.SphereGeometry(.018,12,10),new T.MeshBasicMaterial({color:'#fff'}),a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k-Math.sin(k*Math.PI)*sag,a[2]+(b[2]-a[2])*k,{l:0,cs:0,rs:0});bulbs.push([m,i])}};bl([-1.7,3.05,bz+.1],[.3,3.05,bz+.1],14,.16);bl([.3,3.05,bz+.1],[2.25,3.05,bz+.1],14,.16);
// dust
const dg=new T.BufferGeometry(),dn=90,dp=new Float32Array(dn*3),d0=[];for(let i=0;i<dn;i++)d0.push([rr(-1.3,1.3),rr(.8,2.6),rr(-1.6,1.6),R()*6]);dg.setAttribute('position',new T.BufferAttribute(dp,3));S.add(new T.Points(dg,new T.PointsMaterial({map:stT,color:'#ffe2ad',size:.026,transparent:true,depthWrite:false,blending:T.AdditiveBlending})));
const cam=new T.PerspectiveCamera(48,W/H,.05,40);
const rt=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:4});const comp=new EffectComposer(ren,rt);comp.addPass(new RenderPass(S,cam));comp.addPass(new UnrealBloomPass(new T.Vector2(W/2,H/2),.22,.5,1.0));comp.addPass(new OutputPass());
comp.addPass(new ShaderPass({uniforms:{tDiffuse:{value:null}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform sampler2D tDiffuse;varying vec2 u;void main(){vec3 c=texture2D(tDiffuse,u).rgb;float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,1.14);c+=vec3(.018,.008,.04)*(1.-l);vec2 d=u-.5;c*=1.-dot(d,d)*.42;gl_FragColor=vec4(c,1.);}'}));
const ez=k=>k<0?0:k>1?1:k*k*(3-2*k),L=(a,b,k)=>a+(b-a)*k;
window.frame=(t,D=5)=>{const k=ez(t/D);cam.position.set(L(-.38,.62,k),L(1.24,1.75,k),L(1.7,3.55,k));cam.lookAt(L(0,-.12,k),L(.95,1.4,k),L(.1,-.6,k));
 lamp.rotation.z=Math.sin(t*1.5)*.025;lamp.rotation.x=Math.cos(t*1.2)*.015;hh.rotation.z=-(7.6+t*.05)*Math.PI/6;mh.rotation.z=-t*.5-3.4;beac.visible=Math.sin(t*4)>-.2;
 leaves.forEach(q=>q.rotation.x=q.userData.x+Math.sin(t*1.4+q.userData.k)*.035);
 curs.forEach(m=>{const p=m.geometry.attributes.position,b=m.geometry.userData.b;for(let i=0;i<p.count;i++){const x=b[i*3],y=b[i*3+1],h=(1.05-y)/2.1;p.setZ(i,Math.sin(x*62+Math.sin(t*1.1)*.35*h)*.035*(.5+.6*h));p.setX(i,x+Math.sin(t*1.1+y)*.025*h)}m.geometry.computeVertexNormals();p.needsUpdate=true});
 st.forEach(([s,x,z,o])=>{const v=(t*.32+o)%1;s.position.set(x+Math.sin(v*7+t*.8+x*9)*.022*v*1.6,ty+.1+v*.34,z);const q=.05+v*.1;s.scale.set(q,q*1.4,1);s.material.opacity=Math.sin(v*Math.PI)*.2});
 bulbs.forEach(([m,i])=>{const b=1.5+.9*Math.sin(t*2.2+i*1.7);m.material.color.setRGB(b*1.5,b*1.05,b*.5)});
 for(let i=0;i<dn;i++){const q=d0[i];dp[i*3]=q[0]+Math.sin(t*.5+q[3])*.12;dp[i*3+1]=q[1]+Math.sin(t*.35+q[3]*2)*.1;dp[i*3+2]=q[2]}dg.attributes.position.needsUpdate=true;comp.render()};
await document.fonts.ready;frame(0);window.ready=1;
