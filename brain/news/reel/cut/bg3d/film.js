import * as L from './lib.js';import * as SE from './sets.js';import{makeChar,blend}from'./char.js';
const{T,ren,W,H,RW,RH,ez,mix}=L;
const TM=await(await fetch('timing.json')).json();const c=(i,k)=>TM.seg[i].cap[k],s0=i=>TM.seg[i].s,END=TM.end;
const A=SE.home(),B=SE.office(),K=SE.kitchen(),D=SE.old();const she=makeChar();
const cam=new T.PerspectiveCamera(46,W/H,.05,40);
const rt=new T.WebGLRenderTarget(RW,RH,{type:T.HalfFloatType,samples:4});const comp=new L.EffectComposer(ren,rt);const rp=new L.RenderPass(A.S,cam);comp.addPass(rp);const bloom=new L.UnrealBloomPass(new T.Vector2(RW/2,RH/2),.22,.5,1);comp.addPass(bloom);comp.addPass(new L.OutputPass());
comp.addPass(new L.ShaderPass({uniforms:{tDiffuse:{value:null}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform sampler2D tDiffuse;varying vec2 u;void main(){vec3 c=texture2D(tDiffuse,u).rgb;float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,1.14);c+=vec3(.018,.008,.04)*(1.-l);vec2 d=u-.5;c*=1.-dot(d,d)*.36;gl_FragColor=vec4(c,1.);}'}));
// ---- poses (root space; +z towards the viewer)
const P={
 rest:{x:0,z:-.3,hl:[-.17,.62,.06],hr:[.17,.62,.06],head:[0,.02,0],grip:[.35,.35],tw:[0,0],lean:.02,f:{smile:.6}},
 desk:{sit:1,x:.0,z:-.3,hl:[-.1,.86,.42],hr:[.12,.86,.42],head:[0,.2,0],grip:[.45,.45],lean:.12,f:{smile:.5,lid:.22,ly:.7}},
 look:{sit:1,x:.0,z:-.3,hl:[-.13,.86,.38],hr:[.13,.86,.38],head:[.05,-.02,-.05],grip:[.35,.35],lean:.05,f:{smile:1.3,brow:.5}},
 proud:{sit:1,x:.0,z:-.3,hl:[-.17,.85,.34],hr:[.2,1.13,.26],head:[-.06,-.05,.07],grip:[.3,.05],tw:[0,.4],lean:.02,f:{smile:1.6,brow:.7}},
 wave:{sit:1,x:.0,z:-.3,hl:[-.13,.86,.36],hr:[.29,1.27,.12],head:[-.04,-.05,.08],grip:[.35,0],tw:[0,.2],lean:.02,f:{smile:1.6,brow:.6}},
 think:{sit:1,x:.0,z:-.3,hl:[-.1,.86,.32],hr:[.085,.985,.19],head:[.16,.06,.12],grip:[.3,.75],lean:.06,f:{smile:-.1,brow:-.5,lx:.6}},
 stir:{x:.06,z:-.28,hl:[-.13,.9,.42],hr:[.09,1.06,.44],head:[0,.24,0],grip:[.7,1],lean:.1,f:{smile:.2,lid:.3,ly:.8,brow:-.3}},
 tired:{x:.06,z:-.28,hl:[-.17,.86,.4],hr:[.2,.86,.4],head:[.04,.12,.1],grip:[.3,.3],lean:.14,f:{smile:-.5,lid:.52,brow:-1}},
 sigh:{x:.06,z:-.28,hl:[-.17,.86,.4],hr:[.13,1.2,.17],head:[.08,.1,-.1],grip:[.3,.35],lean:.12,f:{smile:-.4,lid:.66,brow:-1}},
 warm:{x:.06,z:-.28,hl:[-.15,.88,.4],hr:[.17,.88,.4],head:[-.12,.04,-.08],grip:[.3,.3],lean:.06,f:{smile:1,brow:.1,lx:-.5}},
 hug:{sit:1,x:0,z:-.3,hl:[-.07,.9,.29],hr:[.07,.9,.29],head:[0,.1,.06],grip:[.7,.7],tw:[-1.2,1.2],lean:.08,f:{smile:.9,brow:.2}},
 drain:{sit:1,x:0,z:-.3,hl:[-.13,.85,.34],hr:[.16,1.02,.2],head:[.1,.2,-.24],grip:[.3,.6],lean:.12,f:{smile:-.45,lid:.6,brow:-1,ly:.5}},
 lift:{sit:1,x:0,z:-.3,hl:[-.13,.85,.34],hr:[.16,.87,.36],head:[-.12,-.04,-.04],grip:[.3,.3],lean:.04,f:{smile:.6,brow:.7,lx:-.5}},
};
const at=(p,o)=>({...p,...o});
// timeline of poses: [[t,pose],...], .55 s blends
const seq=(t,q,d=.6)=>{let r=q[0][1];for(let i=1;i<q.length;i++)if(t>=q[i][0])r=blend(r,q[i][1],ez((t-q[i][0])/d));return r};
const put=(S,p,t)=>{if(she.parent!==S)S.add(she);she.visible=true;she.userData.pose(p,t)};const none=()=>{she.visible=false};
const V=(o,v)=>{o.visible=!!v};
const offR=(b,h,s,l,f)=>{V(B.bg,b);V(B.hs,h);V(B.cs,s);V(B.lap,l);V(B.chairb,1);[B.m].forEach(q=>V(q,!b&&!h&&!s));B.st.on=(!b&&!h&&!s)?1:0;B.m.position.set(.34,.8,.42);B.st.x=.34;B.st.z=.42};
const kit=(o)=>{V(K.board,o.board);V(K.pot,o.pot);V(K.spoon,o.pot);K.st.on=o.pot?1:0;V(K.dirty,o.dirty);V(K.clean,o.clean);V(K.book,o.book)};
const SPOON=t=>{const a=t*3.1;return[.075+Math.cos(a)*.045,1.065,.36+Math.sin(a)*.035]};
const stirP=(p,t)=>{const h=SPOON(t);K.spoon.position.set(.06+Math.cos(t*3.1)*.06,.86,.32+Math.sin(t*3.1)*.045);const tip=K.spoon.position,top=new T.Vector3(h[0]+.01,h[1]+.03,h[2]-.02).sub(tip).normalize();K.spoon.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),top);return at(p,{hr:[h[0]-p.x,h[1],h[2]-p.z+.02]})};
const homeR=(o={})=>{const fx=o.fx??0;A.fl[0].position.x=A.fl[1].position.x=fx;const fz=o.fx?.1:.17;A.fl[0].position.z=A.fl[1].position.z=fz;A.lamp.k=o.lamp??1;A.pl.intensity=2.7*(o.lamp??1);A.clock.v=o.clock??null;V(A.p1,o.p1??1);V(A.p2,o.p2??1);V(A.c1,o.c1??1);V(A.k1,1);V(A.k2,1);const m1=o.m1||[-.17,.5],m2=o.m2||[.17,.47];A.m1.position.set(m1[0],m1[2]??.8,m1[1]);A.s1.x=m1[0];A.s1.z=m1[1];A.s1.y=(m1[2]??.8)+.1;A.m2.position.set(m2[0],m2[2]??.8,m2[1]);A.s2.x=m2[0];A.s2.z=m2[1];A.s2.y=(m2[2]??.8)+.1;A.p1.position.set(-.42,.803,.56)};
// shots: [start, scene, camFrom[x,y,z,tx,ty,tz,fov], camTo, fn(t,k,u)]
const SH=[
 [0,D,[-.12,1.12,1.32,0,.86,.5,44],[.38,1.5,2.75,-.02,1.28,-.4,48],(t)=>{none();D.lamp.k=1}],
 [c(0,2)-.1,B,[.32,1.24,1.2,.0,1.2,-.2,42],[-.14,1.27,1.02,0,1.2,-.2,42],(t,k,u)=>{offR(0,0,0,1);put(B.S,seq(t,[[0,P.desk],[c(0,2)+.45,P.look],[c(0,3)+.3,P.proud]]),t)}],
 [s0(1)-.1,B,[-.22,1.3,1.95,0,1.06,.2,46],[.16,1.3,1.75,0,1.06,.2,46],(t,k,u)=>{offR(1,0,0,0);put(B.S,at(P.look,{hl:[-.36,.88,.3],hr:[.36,.88,.3]}),t);B.badges.forEach(([p,m],i)=>{const a=ez((t-c(1,1)-i*.11)/.3),on=i<8;m.color.set('#c4ccd8').lerp(new T.Color(on?'#f29a1f':'#c4ccd8'),a);p.position.y=(i<5?1.0:.8)+(on?Math.sin(Math.min(1,Math.max(0,(t-c(1,1)-i*.11)/.4))*Math.PI)*.05:0)})}],
 [c(1,2)-.1,B,[.14,1.3,2.0,0,1.1,.2,46],[-.12,1.34,1.8,0,1.1,.2,46],(t)=>{offR(0,1,0,0);put(B.S,at(P.look,{hl:[-.38,.88,.3],hr:[.38,.88,.3],head:[-.1,.02,-.05]}),t);B.hA.forEach((p,i)=>{const st=i<3?c(1,3)-.2+i*.28:c(1,2)+.35,a=ez((t-st)/.3),b=i==2?.8:1;p.scale.set(b*Math.max(.001,a),b*Math.max(.001,a*(1+.25*Math.sin(a*Math.PI))),b*Math.max(.001,a))})}],
 [s0(2)-.1,D,[.55,1.75,2.7,-.1,1.35,-.8,48],[.22,1.18,1.5,.02,.88,.5,44],(t)=>{none();D.lamp.k=1}],
 [c(2,3)-.1,A,[-.5,1.42,1.65,0,.86,.5,44],[.3,1.36,1.55,0,.9,.4,44],(t)=>{none();homeR()}],
 [s0(3)-.1,D,[.1,1.95,3.0,0,1.5,-.4,48],[-.12,1.72,2.5,0,1.4,-.4,48],(t)=>{none();const q=ez((t-c(3,0)-1.1)/.5);D.lamp.k=1-q*.97;D.sun.intensity=2.6*(1-q*.85);D.amb[0].intensity=1.25*(1-q*.5);D.amb[1].intensity=.95*(1-q*.5)}],
 [c(3,1)-.1,A,[.25,1.62,2.6,0,1.25,-.3,46],[-.1,1.5,2.15,0,1.2,-.3,46],(t)=>{const q=ez((t-c(3,1)-.3)/.5),r=ez((t-c(3,2)-.15)/.7);homeR({fx:.52,lamp:1-.55*q+.55*r});A.p1.visible=true;A.p1.position.y=.803;put(A.S,seq(t,[[0,at(P.lift,{f:{smile:.2}})],[c(3,1)+.3,at(P.lift,{f:{smile:-.1,brow:.5}})],[c(3,2)+.1,at(P.proud,{hr:[.17,.87,.36]})]]),t)}],
 [s0(4)-.1,B,[-.3,1.24,1.28,0,1.18,-.2,42],[.08,1.2,1.12,0,1.19,-.2,42],(t)=>{offR(0,0,0,1);put(B.S,seq(t,[[0,P.desk],[s0(4)+.6,P.think]]),t)}],
 [c(4,1)-.1,B,[.24,1.24,1.75,0,1.06,.2,44],[-.06,1.2,1.5,0,1.06,.2,44],(t)=>{offR(0,0,1,0);const g=(o,n,st)=>o.children.forEach((m,i)=>{const a=ez((t-st-i*.035)/.16);m.visible=a>0;m.position.y=.004+i*.0082+(1-a)*.12});g(B.kA,25,c(4,1)+.1);g(B.kB,21,c(4,1)+.1);put(B.S,seq(t,[[0,at(P.look,{hl:[-.38,.88,.3],hr:[.38,.88,.3],f:{smile:.3},head:[0,.12,0]})],[c(4,2)+.2,at(P.think,{hl:[-.38,.88,.3],hr:[.38,.88,.3],head:[-.14,.12,-.1]})]]),t)}],
 [s0(5)-.1,K,[.5,1.62,2.6,.05,1.3,-.5,46],[.1,1.36,1.6,.05,1.12,-.1,46],(t)=>{kit({board:1,pot:1,dirty:1});put(K.S,stirP(P.stir,t),t)}],
 [s0(6)-.1,K,[-.25,1.32,1.05,.05,1.22,-.2,40],[.14,1.3,.92,.06,1.22,-.2,40],(t)=>{kit({board:1,pot:0,dirty:1});put(K.S,seq(t,[[0,P.tired],[c(6,2),P.sigh],[c(6,3)+.4,at(P.tired,{f:{smile:.1,lid:.5,brow:-.8},head:[-.05,.06,.06]})]],.8),t)}],
 [s0(7)-.1,K,[-.35,1.5,1.05,-1.65,1.42,-.95,46],[-.6,1.48,.75,-1.66,1.42,-.9,46],(t)=>{none();kit({book:1,pot:1,dirty:0});K.spoon.visible=true;stirP(P.stir,t)}],
 [c(7,1)-.1,K,[-.62,1.5,1.25,-.26,.86,.3,44],[-.2,1.42,1.25,-.2,.88,.3,44],(t)=>{none();kit({book:1,pot:1});stirP(P.stir,t*.6)}],
 [c(7,2)-.1,A,[-.1,1.12,1.25,-.22,.84,.55,42],[-.42,1.22,1.18,-.32,.84,.52,42],(t)=>{none();homeR()}],
 [c(7,3)-.1,K,[.5,1.62,1.45,-.06,.86,.32,44],[-.02,1.44,1.12,-.1,.88,.36,44],(t)=>{none();kit({book:1,pot:1});stirP(P.stir,.9)}],
 [s0(8)-.1,A,[.3,1.72,2.7,.2,1.62,-1,46],[.66,1.95,.6,.95,2.05,-2.2,44],(t,k)=>{none();homeR({clock:7+ez((t-s0(8))/4.6)*9})}],
 [s0(9)-.1,A,[.26,1.52,2.1,0,1.2,-.3,46],[-.06,1.34,1.38,0,1.13,-.25,44],(t)=>{homeR({fx:.5,m2:[.02,.17,.84]});A.m2.position.set(.0,.84,-.02);A.s2.x=0;A.s2.z=-.02;A.s2.y=.95;put(A.S,seq(t,[[0,P.hug],[c(9,1),at(P.hug,{f:{smile:1.4,brow:.5},head:[.04,-.02,-.05]})],[c(9,2),at(P.hug,{head:[-.2,.08,.05],f:{smile:.8,lx:-.5,brow:.2}})]]),t)}],
 [c(9,4)-.1,A,[.1,1.18,1.22,0,.86,.48,42],[-.12,1.14,1.02,0,.86,.48,42],(t)=>{none();const q=ez((t-c(9,4))/1);homeR({m1:[mix(-.24,-.068,q),.5],m2:[mix(.24,.068,q),.5]})}],
 [s0(10)-.1,K,[-.7,1.5,.6,-1.66,1.42,-.9,46],[-.3,1.5,1.0,-1.66,1.42,-.95,46],(t)=>{none();kit({clean:1});K.a1.rotation.z=Math.sin(t*1.3)*.03;K.a2.rotation.z=Math.sin(t*1.3+.8)*.03}],
 [c(10,1)-.1,K,[-.2,1.36,1.5,.2,1.05,.1,44],[.2,1.33,1.3,.16,1.08,.0,44],(t)=>{kit({clean:1,board:1});put(K.S,at(P.warm,{hl:[-.2,.87,.4],hr:[.3,.98,.42],head:[.16,.08,.08],f:{smile:1.2,brow:.3,lx:.3}}),t)}],
 [s0(11)-.1,A,[.05,1.3,1.3,0,1.12,-.2,42],[-.12,1.26,1.12,0,1.12,-.2,42],(t)=>{homeR({fx:.46,lamp:.72,m2:[1.5,-1.9,.67],m1:[1.7,-1.9,.67]});A.s1.on=A.s2.on=0;put(A.S,seq(t,[[0,P.drain],[c(11,1)+.2,at(P.drain,{head:[-.16,.16,.14],f:{smile:-.4,lid:.55,brow:-1,lx:-.5}})]],.9),t)}],
 [c(11,2)-.1,A,[.2,1.34,1.5,0,1.1,-.1,44],[-.02,1.28,1.12,0,1.11,-.15,42],(t)=>{const q=ez((t-c(11,2)-.3)/1.1),r=ez((t-c(11,3)-1.1)/.7),h=[mix(-.62,-.1,q),mix(.62,.3,q)];const mx=mix(h[0],.0,r),mz=mix(h[1],-.02,r),my=mix(.8,.86,r);homeR({fx:.46,lamp:mix(.72,1.05,ez((t-c(11,3))/.8)),m1:[1.7,-1.9,.67],m2:[mx,mz,my]});A.s2.on=1;put(A.S,seq(t,[[0,P.drain],[c(11,2)+.9,P.lift],[c(11,3)+1.0,at(P.hug,{f:{smile:1.4,brow:.4}})],[c(11,4)+.7,at(P.hug,{f:{smile:1.2,happy:1},head:[.05,.08,.1]})]],.7),t)}],
 [s0(12)-.12,B,[.12,1.26,1.32,0,1.17,-.2,43],[-.05,1.26,1.12,0,1.18,-.2,43],(t)=>{offR(0,0,0,0);V(B.m,1);B.st.on=1;put(B.S,seq(t,[[0,at(P.look,{f:{smile:.8,talk:0,brow:.4}})],[c(12,0)+.25,at(P.wave,{f:{smile:1.5,brow:.6}})],[c(12,1)+.3,at(P.look,{f:{smile:1.4,brow:.5}})]]),t);if(t<c(12,1)){const p=seq(t,[[0,P.look],[c(12,0)+.25,P.wave]]);p.hr=[p.hr[0]+Math.sin(t*9)*.035*ez((t-c(12,0)-.6)/.3),p.hr[1],p.hr[2]];put(B.S,p,t)}}],
];
// ---- big titles: [start,end,[lines...],colors]
const Y='#ffd93a',WH='#fff',OR='#ff8a5c',MI='#8ff0d0';
const TT=[[.05,c(0,2)-.1,['父母那一代','和我們這一代'],[WH,Y]],[c(0,2),s0(1)-.1,['現在的女人','自己會賺錢'],[WH,Y]],[s0(1),c(1,1)-.05,['49 歲以下','已婚女性'],[WH,WH]],[c(1,1),c(1,2)-.1,['10 個','有將近 8 個在上班'],[Y,WH]],[c(1,2),s0(2)-.1,['夫妻都上班','2.8 倍'],[WH,Y]],
[s0(2),c(2,3)-.1,['以前','一份薪水'],[WH,Y]],[c(2,3),s0(3)-.1,['現在','凡事要商量'],[WH,Y]],[c(3,0),c(3,1)-.1,['一個人失業','全家就慌'],[WH,OR]],[c(3,1),s0(4)-.1,['現在','還撐得住'],[WH,MI]],
[s0(4),c(4,1)-.1,['有一件事','還沒跟上'],[WH,Y]],[c(4,1),s0(5)-.1,['同樣一小時','少領一成六'],[WH,Y]],[s0(5),s0(6)-.1,['下班以後','多半還是她'],[WH,Y]],[c(6,1),c(6,3)-.05,['錢我也賺了','家事一樣沒少'],[WH,Y]],[c(6,3),s0(7)-.1,['不是抱怨','是真的累'],[WH,Y]],
[s0(7),c(7,1)-.1,['先生','也有他的難'],[WH,Y]],[c(7,1),c(7,2)-.1,['從小','沒有人教他'],[WH,Y]],[c(7,2),c(7,3)-.1,['「男人要把','錢賺回來」'],[WH,WH]],[c(7,3),s0(8)-.1,['他也','還在學'],[WH,Y]],[s0(8),c(8,1)-.05,['不是','誰對誰錯'],[WH,Y]],[c(8,1),s0(9)-.1,['日子','變得太快'],[WH,Y]],
[s0(9),c(9,4)-.1,['我的看法'],[Y]],[c(9,4),s0(10)-.1,['兩個人','互相配合'],[WH,Y]],[s0(10),c(10,1)-.1,['她忙','他多做一點'],[WH,MI]],[c(10,1),s0(11)-.1,['他累','她多擔一點'],[WH,Y]],[s0(11),c(11,2)-.1,['兩個人都累','卻覺得對方不懂'],[WH,Y]],[c(11,3),c(11,4)-.05,['「你今天','累不累？」'],[WH,Y]],[c(11,4),s0(12)-.1,['比誰洗碗','更重要'],[WH,Y]],[s0(12),END+1,['你呢？','你有什麼看法？'],[WH,Y]]];
const cv=document.createElement('canvas');cv.width=W;cv.height=H;document.body.appendChild(cv);const g=cv.getContext('2d');g.imageSmoothingQuality='high';
const F='"Noto Sans CJK TC",sans-serif';const word=(s,x,y,z,f,k,mw=960)=>{g.font=`900 ${z}px ${F}`;const w=g.measureText(s).width;if(w>mw){z*=mw/w;g.font=`900 ${z}px ${F}`}g.save();g.translate(x,y);g.scale(k,k);g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.shadowColor='rgba(20,8,30,.55)';g.shadowBlur=26;g.shadowOffsetY=8;g.lineWidth=z*.24;g.strokeStyle='#201426';g.strokeText(s,0,0);g.shadowColor='transparent';g.fillStyle=f;g.fillText(s,0,0);g.restore()};
const back=k=>k<=0?0:k>=1?1:1+2.2*Math.pow(k-1,3)+1.2*Math.pow(k-1,2);
const mxv=(a,b,k)=>a.map((v,i)=>mix(v,b[i],k));
window.SH=SH;window.END=END;
window.frame=(t)=>{let i=0;while(i+1<SH.length&&t>=SH[i+1][0])i++;const[a,X,c0,c1,fn]=SH[i],b=i+1<SH.length?SH[i+1][0]:END+.1,k=(t-a)/(b-a);const u=Math.min(1,k);const e=.55*u+.45*ez(u);A.s1.on=A.s2.on=1;D.sun.intensity=2.6;D.amb[0].intensity=1.25;D.amb[1].intensity=.95;fn(t,u,t-a);const q=mxv(c0,c1,e);cam.fov=q[6];cam.position.set(q[0]+Math.sin(t*.9)*.006,q[1]+Math.cos(t*.7)*.005,q[2]);cam.lookAt(q[3],q[4],q[5]);cam.updateProjectionMatrix();X.S.userData.upd.forEach(f=>f(t));rp.scene=X.S;bloom.strength=X===B?.05:X===K?.12:X===D?.14:.2;bloom.threshold=X===B?1.4:1.05;ren.toneMappingExposure=X===A?1.16:X===B?.92:X===K?1.0:.98;comp.render();
 g.globalAlpha=1;g.drawImage(ren.domElement,0,0,W,H);const fl=t-a;if(i&&fl<.1){g.globalAlpha=.35*(1-fl/.1);g.fillStyle='#fff6e0';g.fillRect(0,0,W,H);g.globalAlpha=1}
 const sh=g.createLinearGradient(0,150,0,720);sh.addColorStop(0,'rgba(25,10,40,0)');sh.addColorStop(.4,'rgba(25,10,40,.3)');sh.addColorStop(1,'rgba(25,10,40,0)');g.fillStyle=sh;g.fillRect(0,150,W,570);
 for(const[s,en,ls,co]of TT)if(t>=s&&t<en){ls.forEach((l,j)=>{const p=t<.15&&s<.1?1:back((t-s-j*.13)/.32);if(p>0){g.globalAlpha=Math.min(1,p*1.6)*Math.min(1,(en-t)/.12);word(l,540,(ls.length>1?345:400)+j*150,co[j]==WH?112:138,co[j],p)}});g.globalAlpha=1}
 // spoken captions
 for(const s of TM.seg)s.cap.forEach((q,j)=>{const en=j+1<s.cap.length?s.cap[j+1]:s.e+.12;if(t>=q&&t<en){const p=.86+.14*Math.min(1,(t-q)/.12);word(s.txt[j],540,1500,66,'#fff',p,940)}})};
await document.fonts.ready;window.ready=1;
