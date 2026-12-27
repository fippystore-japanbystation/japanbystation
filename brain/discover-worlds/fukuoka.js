var DUR=6.6,L=9.6,D=5.6,GR=['#3f7a6b','#326355'];
function glow(p,r,c,a){var g=X.createRadialGradient(p[0],p[1],1,p[0],p[1],r);g.addColorStop(0,'rgba('+c+','+a+')');g.addColorStop(1,'rgba('+c+',0)');X.fillStyle=g;X.fillRect(p[0]-r,p[1]-r,r*2,r*2)}
function lant(x,y,z,now,c){var s=Math.sin(now/500+x*3)*1.1,p=P(x,y,z);glow(p,15,'255,150,80',.5);X.beginPath();X.ellipse(p[0]+s*.3,p[1],3.900,5,0,0,7);X.fillStyle=c||'#ff5a3c';X.fill();ln([p[0]-2+s*.3,p[1]-1.500],[p[0]+2+s*.3,p[1]-1.500],'rgba(255,240,200,.7)',.8);ln([p[0]-2+s*.3,p[1]+1.500],[p[0]+2+s*.3,p[1]+1.500],'rgba(255,240,200,.7)',.8)}
function stall(x,y,now,c,t,seat){var w=1.75,d=.85;glow(P(x+w/2,y+d+.3,.5),46,'255,196,96',.5);shade(x,y,w,d,.3);box(x+.1,y+.1,0,w-.2,.12,1.15,'#6b4a33','#8a6245','#5a3e2b');FY(x+.14,y+.225,.55,w-.28,.55,'#ffdf9a');for(var i=0;i<4;i++)FY(x+.24+i*.36,y+.23,.72,.24,.24,['#fff','#f2b632','#fff','#e2574c'][i]);
 man(x+.75,y+.42,0,0,0,1,now,{c:'#fff',d:'#dfe5ec',h:'#fff'});
 box(x+.05,y+.55,0,w-.1,.3,.58,'#d9ad74','#a8743f','#8d5f32');for(i=0;i<3;i++){var b=P(x+.35+i*.48,y+.7,.62);X.beginPath();X.ellipse(b[0],b[1],3.600,1.900,0,0,7);X.fillStyle='#fff';X.fill();X.beginPath();X.ellipse(b[0],b[1]-.4,2.500,1.100,0,0,7);X.fillStyle='#f2b05a';X.fill();for(var k=0;k<2;k++){var s=((now/1700)+k*.5+i*.3)%1;X.beginPath();X.arc(b[0]+Math.sin(s*6+i)*2.200,b[1]-3-s*13,1.400+s*2,0,7);X.fillStyle='rgba(255,255,255,'+(.4*(1-s))+')';X.fill()}}
 ln(P(x+.08,y+d,0),P(x+.08,y+d,1.3),'#5a3e2b',2);ln(P(x+w-.08,y+d,0),P(x+w-.08,y+d,1.3),'#5a3e2b',2);
 poly([P(x-.12,y+d+.2,1.24),P(x+w+.12,y+d+.2,1.24),P(x+w+.12,y,1.62),P(x-.12,y,1.62)],c[0],c[1]);poly([P(x+w+.12,y+d+.2,1.24),P(x+w+.12,y,1.62),P(x+w+.12,y,1.5),P(x+w+.12,y+d+.2,1.12)],c[1]);for(i=0;i<5;i++){var fx=x-.08+i*.37,sw=Math.sin(now/420+i+x)*.02;poly([P(fx,y+d+.2,1.24),P(fx+.34,y+d+.2,1.24),P(fx+.34+sw,y+d+.2,.98),P(fx+sw,y+d+.2,.98)],i%2?'#fff':c[2])}txt(x+w/2,y+d+.21,1.04,t,8,'#1c2541');lant(x-.02,y+d+.24,.86,now);lant(x+w+.02,y+d+.24,.86,now)}
function scene(cur,e,first,now){X.clearRect(0,0,W,H);scale(26,.8);ox=W/2-(L-D)*A/2;oy=76;var i;slab(L,D,'#4b557d','#2c3559','#222a48');
 // river in front
 flat(0,4.55,.004,L,1.05,'#27407c');for(i=0;i<16;i++){var q=(i*.61+now/9000)%1,rx=(i*1.37)%9;ln(P(rx,4.7+(i%5)*.17,.006),P(rx+.35+.2*Math.sin(now/500+i),4.7+(i%5)*.17,.006),i%3?'rgba(255,190,110,.6)':'rgba(150,190,255,.5)',1.500)}box(0,4.4,0,L,.13,.13,'#8a90ad','#666d8f','#555c7c');
 for(i=.6;i<L;i+=.6)ln(P(i,1.7,.004),P(i,4.4,.004),'rgba(255,255,255,.07)',.7);for(i=1.8;i<4.4;i+=.6)ln(P(0,i,.004),P(L,i,.004),'rgba(255,255,255,.07)',.7);
 X.save();clipTo(L,D,7);
 // near hotel: red brick with green beams. far hotel: at the other end
 tower(.35,.2,1.5,1.1,2.1,'#6e7aa6','#59648f','#47517a',now,{b:.4});
 shade(2.2,.2,2.1,1.15,.2);box(2.2,.2,0,2.1,1.15,3.5,'#c4694c','#b85a3e','#96452e','#7d3824');for(i=0;i<6;i++){FY(2.2,1.355,.95+i*.42,2.1,.09,'#3f8f72');for(var j=0;j<4;j++)FY(2.34+j*.5,1.36,1.07+i*.42,.32,.24,lit(i,j+3,now));FX(4.305,.2,.95+i*.42,1.15,.09,'#34795f')}FY(2.9,1.36,0,.7,.7,'#ffe3a3');FY(2.55,1.37,3.12,1.4,.3,'#c2185b');txt(3.25,1.38,3.2,'HOTEL',8.800,'#fff');
 tower(4.75,.2,1.3,1.1,1.75,'#6e7aa6','#59648f','#47517a',now,{b:.4});tower(6.25,.2,.95,1.1,2.7,'#7d74a8','#665d90','#524a78',now,{b:.4});
 tower(7.45,.15,1.8,1.25,3.9,'#dfe5ec','#b7c3d3','#8f9fb4',now,{b:.95});FY(7.55,1.41,3.45,1.6,.32,'#1c2541');txt(8.35,1.42,3.53,'HOTEL',9,'#fff');FY(7.95,1.41,0,.75,.68,'#ffe3a3');
 var A2=[];A2.push([.6+3.1,function(){stall(.35,2.55,now,['#2f6fae','#24578a','#5b93c8'],'RAMEN')}]);A2.push([2.6+3.1,function(){stall(2.55,2.55,now,['#c2413b','#97302b','#e2736c'],'ODEN')}]);
 A2.forEach(function(q){q[1]()});
 tree(6.1,2.3,.9,GR,now);tree(7.3,2.35,.8,GR,now);
 var eat=e<1.5&&!first;if(first&&!cur)eat=e<1.5;
 if(e<1.5){box(3.2,3.75,0,.3,.3,.34,'#d9ad74','#a8743f','#8d5f32');man(3.35,3.9,.36,0,1,-1,now,{happy:1,c:'#ffb03a'});pill(P(3.4,3.9,2.05),'so good','#1c2541',back((e-.2)/.35)*(1-cl((e-1.3)/.2)))}
 else if(cur){var m=cl((e-1.5)/1.7),x=mix(3.35,4.75,cl(m*2)),y=mix(3.9,1.7,cl((m-.35)/.65));if(m>.62)x=mix(4.75,3.3,cl((m-.62)/.38));if(m<.62)y=mix(3.9,1.75,cl((m-.15)/.47));else y=1.72;man(x,y,0,m<1,0,m>.62?-1:1,now,{c:'#ffb03a'});if(e>1.7)pill(P(x,y,2.05),m<1?'2 min':'good night','#1f8a5b',back((e-1.7)/.35));spark(P(3.3,1.6,.7),cl((e-3.2)/.8))}
 else{var m2=cl((e-1.5)/4.4),x2=mix(3.4,8.2,m2),mn=Math.max(1,Math.ceil(m2*20));man(x2,3.9,0,m2>0&&m2<1,0,1,now,{sad:m2>.2,c:'#ffb03a'});pill(P(x2,3.9,2.1),mn+' min','#c2185b',back((e-1.6)/.35))}
 X.restore()}
