var DUR=6.6,L=9.6,D=5.4,GR=['#8fbf7a','#79ad66'];
function train(x,a){if(a<=0)return;X.save();X.globalAlpha=a;var y=1.85,d=.66,w=5.1,z=1.34,i;box(x,y,z,w,d,.92,'#3f69b8','#33579f','#28467f','#223b6b');FY(x,y+d,z+.2,w,.07,'#ffe08a');for(i=0;i<8;i++){var wx=x+.22+i*.56;if(i==3||i==7)FY(wx,y+d,z+.04,.3,.72,'#dfe9f5','#223b6b');else{FY(wx,y+d,z+.42,.42,.32,'#cfe7f3','#223b6b')}}poly([P(x+w,y,z),P(x+w,y+d,z),P(x+w+.42,y+d*.8,z+.12),P(x+w+.42,y+d*.2,z+.12)],'#28467f');poly([P(x+w,y,z+.92),P(x+w,y+d,z+.92),P(x+w+.42,y+d*.8,z+.3),P(x+w+.42,y+d*.2,z+.3)],'#5b86d6','#28467f');poly([P(x+w,y+d,z),P(x+w,y+d,z+.92),P(x+w+.42,y+d*.8,z+.3),P(x+w+.42,y+d*.8,z+.12)],'#33579f','#28467f');dot(P(x+w+.42,y+d*.35,z+.2),1.500,'#fff3b0');dot(P(x+w+.42,y+d*.7,z+.2),1.500,'#fff3b0');X.restore()}
function scene(cur,e,first,now){X.clearRect(0,0,W,H);scale(26,.79);ox=W/2-(L-D)*A/2;oy=72;var i,j;slab(L,D,'#e9e2d6','#cdbfa6','#b8a988');
 for(i=.6;i<L;i+=.6)ln(P(i,3.1,.004),P(i,D,.004),'rgba(120,100,70,.16)',.7);for(i=3.5;i<D;i+=.6)ln(P(0,i,.004),P(L,i,.004),'rgba(120,100,70,.16)',.7);
 X.save();clipTo(L,D,7);
 tower(.5,.2,1.5,1.2,2.5,'#eadfce','#d8c7ad','#bfac90',now,{b:1.5});tower(2.4,.2,1.3,1.2,3.1,'#dfe5ec','#c3cfdb','#a5b4c4',now,{b:1.5});
 tower(5.1,.15,3.6,1.35,4.55,'#fff6ea','#f3e1c8','#dcc5a4',now,{b:1.5});FY(5.9,1.51,4.13,2,.36,'#c2185b');txt(6.9,1.52,4.21,'HOTEL',11,'#fff');
 // station under the tracks, with small shops
 box(0,1.65,0,9.1,1.45,1.25,'#c9ccd3','#b4a48c','#9a8b75','#8d7e69');['#ff8a3d','#c2185b','#2f9e8f','#f2b632','#3f69b8','#e2574c'].forEach(function(c,k){var x=.35+k*1.22;FY(x,3.105,0,.98,.78,'#ffe3a3');FY(x+.08,3.11,.05,.36,.45,'#fff5d8');FY(x+.54,3.11,0,.34,.6,'#8a6245');box(x-.04,3.1,.74,1.06,.24,.07,c,c,c);for(j=0;j<3;j++)dot(P(x+.2+j*.3,3.3,.68),2,'rgba(255,214,110,'+(.75+.25*Math.sin(now/300+j+k))+')')});FY(.2,3.11,.98,3.1,.2,'#1c2541');txt(1.75,3.12,1.03,'NANKAI NAMBA',8,'#fff');
 flat(0,1.72,1.254,9.1,.1,'#6b7280');flat(0,2.3,1.254,9.1,.1,'#6b7280');for(i=0;i<22;i++)flat(i*.42,1.7,1.252,.1,.76,'rgba(90,70,50,.45)');box(0,2.55,1.25,9.1,.55,.1,'#e8e4db','#d3cdbf','#bdb6a6');flat(0,2.58,1.352,9.1,.07,'#ffd23f');
 var tx=mix(-5.6,.1,ez(e/1.5));if(first&&!cur)tx=.1;if(cur||e<6)train(tx,cl((tx+5)/2));
 // glass lift from the platform up to the hotel
 var up=cur?ez((e-3.5)/1.4):0,z0=1.35;FX(8.02,2.5,1.35,.6,2.75,'rgba(200,228,240,.35)');
 if(cur&&e>1.5){var m=cl((e-1.6)/1.7),x=mix(4.6,8.15,m),mv=m>0&&m<1,z=mix(z0,3.35,up);if(m>=1){flat(7.55,2.55,z-.02,1,.5,'#8fb2c8')}upr(x-1.0,2.62,mix(z0,z,m>=1?1:0),TE);upr(x-.52,2.62,mix(z0,z,m>=1?1:0),OR);man(x+.1,2.82,z,mv,0,1,now);pill(P(x-.1,2.82,z+1.9),e<3.5?'airport train':e<5?'lift':'check-in','#1f8a5b',back((e-1.7)/.35));spark(P(8.1,2.8,z+.7),cl((e-4.9)/.8))}
 box(7.5,2.48,1.35,.02,.62,2.75,'rgba(255,255,255,.4)','rgba(200,228,240,.3)','rgba(200,228,240,.3)');box(7.5,3.08,1.35,1.12,.02,2.75,'rgba(255,255,255,.5)','rgba(200,228,240,.28)','rgba(200,228,240,.3)','rgba(127,163,186,.8)');FX(8.62,2.48,1.35,.62,2.75,'rgba(200,228,240,.3)','rgba(127,163,186,.8)');box(7.46,2.46,4.1,1.2,.66,.08,'#1c2541','#1c2541','#141b30');
 // street: the walk between the two Nambas
 var P2=[[1,3.75,'#5b6ea8','#43548a','#1f1b1a',1],[4,3.85,'#c25f7d','#a34863','#6b4a33',-1],[6.6,5,'#4d8f86','#38736b','#33261f',-1],[2.6,5.05,'#8f6bb3','#734f98','#1f1b1a',1]];
 var it=P2.map(function(q,k){var x=q[5]>0?(q[0]+now/2600*(1+k*.12))%8.8:9.2-((9.2-q[0]+now/2400)%9.2);return[x+q[1],function(){X.save();X.globalAlpha=Math.min(cl(x/.5),cl((9.4-x)/.5));man(x,q[1],0,1,0,q[5],now+k*90,{c:q[2],d:q[3],h:q[4]});X.restore()}]});
 if(!cur){var m2=cl((e-.4)/5),x2=mix(1.1,8.3,m2),mn=Math.max(1,Math.ceil(m2*7));it.push([x2+4.45,function(){upr(x2-1.1,4.32,0,TE);upr(x2-.6,4.32,0,OR);man(x2,4.45,0,m2>0&&m2<1,0,1,now,{sad:m2>.45});if(e>.6)pill(P(x2-.1,4.45,2.15),mn+' min','#c2185b',back((e-.6)/.35))}])}
 it.sort(function(a,b){return a[0]-b[0]}).forEach(function(q){q[1]()});tree(9.2,3.6,.95,GR,now);X.restore()}
