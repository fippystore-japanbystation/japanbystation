import * as T from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
const M=(c,o={})=>new T.MeshPhysicalMaterial({color:c,roughness:.28,metalness:0,clearcoat:1,clearcoatRoughness:.12,...o});
// superellipsoid shell: soft, sculpted shape
let Q=1;export function shell(rx,ry,rz,e1=.62,e2=.62,mod){const g=new T.SphereGeometry(1,Math.round(80*Q),Math.round(60*Q)),p=g.attributes.position,sp=(v,e)=>Math.sign(v)*Math.abs(v)**e;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),ph=Math.asin(T.MathUtils.clamp(y,-1,1)),th=Math.atan2(z,x);let X=rx*sp(Math.cos(ph),e1)*sp(Math.cos(th),e2),Y=ry*sp(Math.sin(ph),e1),Z=rz*sp(Math.cos(ph),e1)*sp(Math.sin(th),e2);if(mod)[X,Y,Z]=mod(X,Y,Z);p.setXYZ(i,X,Y,Z)}g.computeVertexNormals();return g}
const lathe=(pts,n=64)=>new T.LatheGeometry(pts.map(p=>new T.Vector2(...p)),n);
function eyeTex(){const c=document.createElement('canvas');c.width=1024;c.height=512;const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return[c,t]}
export function drawFace(R,o){const {c,t}=R.face,g=c.getContext('2d');g.fillStyle='#000';g.fillRect(0,0,1024,512);const col='#ffffff';
 for(const s of[-1,1]){const x=512+s*205+(o.lx||0)*60,y=235+(o.ly||0)*50,op=Math.max(.04,o.open??1);g.save();g.translate(x,y);g.shadowColor=col;g.shadowBlur=46;
  if(o.mode=='happy'){g.strokeStyle=col;g.lineWidth=34;g.lineCap='round';g.beginPath();g.arc(0,34,74,3.5,5.92);g.stroke()}
  else if(o.mode=='ring'){g.strokeStyle=col;g.lineWidth=24;g.beginPath();g.ellipse(0,0,84,84*op,0,0,7);g.stroke();g.fillStyle='#fff';g.beginPath();g.arc((o.lx||0)*24,(o.ly||0)*24,26*op,0,7);g.fill()}
  else{const gr=g.createRadialGradient(0,-8,6,0,0,96);gr.addColorStop(0,'#fff');gr.addColorStop(.35,col);gr.addColorStop(1,col);g.fillStyle=gr;g.scale(1,op);g.beginPath();g.roundRect(-56,-88,112,176,56);g.fill()}
  g.restore()}
 g.globalCompositeOperation='multiply';g.fillStyle='rgba(0,0,0,.16)';for(let y=0;y<512;y+=6)g.fillRect(0,y,1024,2);g.globalCompositeOperation='source-over';t.needsUpdate=true}
export function makeRobot(o={}){Q=o.q??1;const R={},root=new T.Group(),white=M(o.color??0xeef1f5),dark=M(0x14171d,{roughness:.35,metalness:.55}),metal=new T.MeshPhysicalMaterial({color:0xb9c0ca,metalness:1,roughness:.24}),acc=M(o.accent??0xff6a3d,{roughness:.3}),glow=new T.MeshBasicMaterial({color:new T.Color(o.glow??0x6fe9ff).multiplyScalar(2.2)});R.mats={white,dark,metal,acc,glow};
 const add=(p,g,m,x=0,y=0,z=0)=>{const q=new T.Mesh(g,m);q.position.set(x,y,z);q.castShadow=q.receiveShadow=true;p.add(q);return q};
 // body: egg torso with seam lines and chest core
 const body=new T.Group();root.add(body);R.body=body;
 add(body,shell(.62,.78,.5,.8,.86,(x,y,z)=>{const k=1-.22*Math.max(0,-y/.78)**1.5+.05*Math.max(0,y/.78);return[x*k,y,z*k]}),white,0,0,0);
 const cr=add(body,new T.TorusGeometry(.15,.028,20,64),metal,0,.2,.5);R.core=add(body,new T.CircleGeometry(.118,48),glow,0,.2,.512);R.core.castShadow=false;add(body,new T.TorusGeometry(.085,.008,12,48),dark,0,.2,.516);
 add(body,shell(.36,.13,.32,.7,.9),dark,0,-.8,0);
 // neck
 for(let i=0;i<4;i++){const r=add(body,new T.TorusGeometry(.17-i*.008,.034,16,48),i%2?dark:metal,0,.79+i*.045,0);r.rotation.x=Math.PI/2}
 // head
 const head=new T.Group();head.position.y=1.02;root.add(head);R.head=head;const hc=new T.Group();hc.position.y=.5;head.add(hc);
 add(hc,shell(.78,.6,.62,.6,.66,(x,y,z)=>[x*(1-.07*(y/.6)),y,z]),white);
 // visor: glossy black glass, slightly in front
 const vis=shell(.655,.42,.6,.58,.6);const glass=new T.MeshPhysicalMaterial({color:0x030408,roughness:.06,metalness:.1,clearcoat:1,clearcoatRoughness:.03,envMapIntensity:1.25});add(hc,vis,glass,0,-.01,.072);
 const rim=add(hc,shell(.69,.455,.55,.58,.6),dark,0,-.01,.082);rim.scale.z=.985;
 const [c,t]=o.face?[o.face.c,o.face.t]:eyeTex();R.face={c,t};const fg=new T.PlaneGeometry(1.12,.56,40,20),fp=fg.attributes.position;for(let i=0;i<fp.count;i++){const x=fp.getX(i),y=fp.getY(i);const a=Math.min(.999,Math.abs(x)/.66)**(2/.6),b=Math.min(.999,Math.abs(y)/.43)**(2/.58);fp.setZ(i,.6*(Math.max(0,1-a)**(.6/2))*(Math.max(0,1-b)**(.58/2))+.004)}fg.computeVertexNormals();
 R.ledM=new T.MeshBasicMaterial({color:o.glow??0x6fe9ff,map:t,blending:T.AdditiveBlending,transparent:true,depthWrite:false,toneMapped:false});R.led=add(hc,fg,R.ledM,0,-.01,.078);R.led.castShadow=R.led.receiveShadow=false;
 // ears
 for(const s of[-1,1]){const e=new T.Group();e.position.set(s*.765,-.02,0);e.rotation.z=-s*Math.PI/2;hc.add(e);add(e,lathe([[0,.13],[.12,.13],[.16,.1],[.2,.05],[.225,0],[.2,-.05]]),acc);add(e,new T.TorusGeometry(.15,.016,14,56),metal,0,.112,0).rotation.x=Math.PI/2;add(e,new T.CylinderGeometry(.055,.055,.03,40),dark,0,.135,0)}
 // antenna
 add(hc,lathe([[0,.05],[.05,.045],[.085,.01],[.1,-.05]]),dark,0,.6,0);add(hc,new T.CylinderGeometry(.013,.018,.26,20),metal,0,.75,0);R.tip=add(hc,new T.SphereGeometry(.052,32,24),glow,0,.9,0);
 // arms
 R.arm={};for(const s of[-1,1]){const a=new T.Group();a.position.set(s*.66,.42,0);root.add(a);add(a,new T.SphereGeometry(.15,40,32),dark);add(a,shell(.135,.25,.135,.8,1),white,s*.06,-.27,0);const f=new T.Group();f.position.set(s*.06,-.52,0);a.add(f);add(f,new T.SphereGeometry(.088,32,24),metal);add(f,shell(.125,.23,.125,.75,1),white,0,-.24,0);add(f,new T.TorusGeometry(.105,.018,14,48),acc,0,-.4,0).rotation.x=Math.PI/2;const h=new T.Group();h.position.y=-.5;f.add(h);add(h,shell(.1,.095,.075,.8,.8),dark);for(let i=0;i<3;i++){const k=add(h,new T.CapsuleGeometry(.03,.085,8,16),dark,(i-1)*.062,-.12,.012);k.rotation.x=.25}const th=add(h,new T.CapsuleGeometry(.03,.06,8,16),dark,-s*.105,-.05,.03);th.rotation.z=-s*.7;R.arm[s]={sh:a,el:f,hand:h};a.rotation.z=s*.16;f.rotation.x=-.25}
 // legs
 for(const s of[-1,1]){const l=new T.Group();l.position.set(s*.22,-.86,0);root.add(l);add(l,shell(.13,.2,.13,.8,1),white,0,-.16,0);add(l,new T.SphereGeometry(.09,30,24),metal,0,-.36,0);add(l,shell(.14,.2,.15,.75,1),white,0,-.53,.01);add(l,shell(.17,.085,.26,.6,.8),dark,0,-.74,.07)}
 R.root=root;R.set=s=>drawFace(R,s);if(!o.face)R.set({});R.tint=(h,k=1)=>{R.ledM.color.set(h).multiplyScalar(k);glow.color.set(h).multiplyScalar(2.2*k)};R.head0=head.position.y;return R}
