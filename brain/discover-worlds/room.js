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
var DUR=6.2;
function scene(cur,e,first,now){var t,o,sh=0;if(cur){t=ez(e/1.1);o=back((e-1.1)/.6);if(o<0)o=0;o=Math.min(o,1)}else{t=first?0:1-ez((e-.25)/1.1);o=first?0:1-ez(e/.4);var k=e-(first?.6:1.6);if(k>0&&k<1.5){o=.17*Math.abs(Math.sin(k*4.2));sh=k%.75>.33&&k%.75<.5?Math.sin(k*60)*.025:0}}draw(t,o,sh,first?e+.9:e,cur,now)}
