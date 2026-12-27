var DUR=6.6,L=9.6,D=5.4,SN=['#fff','#e6eff6'];
function heap(x,y,w,h){for(var i=0;i<w/.45;i++){var p=P(x+i*.45,y,0);X.beginPath();X.ellipse(p[0],p[1],10,5+h*3+Math.sin(i*2.3+x)*1.6,.5,0,7);X.fillStyle=i%2?'#fff':'#f1f6fa';X.fill()}}
function fir(x,y,s){shade(x-.2,y-.2,.4,.4,.1);ln(P(x,y,0),P(x,y,.3*s),'#7a5436',2.4);for(var i=0;i<3;i++){var p=P(x,y,(.25+i*.36)*s),w=(12-i*3)*s,h=17*s;poly([[p[0]-w,p[1]],[p[0]+w,p[1]],[p[0],p[1]-h]],i%2?'#3f7f6b':'#357060');poly([[p[0]-w*.5,p[1]-h*.5],[p[0]+w*.42,p[1]-h*.58],[p[0],p[1]-h-1]],'#fff')}}
function snowman(x,y,now){var p=P(x,y,0),a=Math.sin(now/260)*.45;shade(x-.18,y-.18,.36,.36,.1);ln([p[0]+6,p[1]-13],[p[0]+13,p[1]-19-a*6],'#7a5436',1.6);ln([p[0]-6,p[1]-13],[p[0]-12,p[1]-9],'#7a5436',1.6);dot([p[0],p[1]-6],8,'#eef4f8');dot([p[0],p[1]-6.500],7.400,'#fff');dot([p[0],p[1]-17],5.600,'#fff');X.fillStyle='#c2185b';X.fillRect(p[0]-5,p[1]-13.500,10,2.600);dot([p[0]-1.800,p[1]-18],.8,'#222');dot([p[0]+2,p[1]-18],.8,'#222');poly([[p[0],p[1]-17],[p[0]+5,p[1]-16],[p[0],p[1]-15.600]],'#f2802e');X.fillStyle='#33405f';X.fillRect(p[0]-5,p[1]-23,10,1.800);X.fillRect(p[0]-3.200,p[1]-28,6.400,5.500)}
function cap2(x,y,w,d,z){box(x-.05,y-.05,z,w+.1,d+.1,.12,'#fff','#eaf2f8','#d8e4ee')}
function lampS(x,y,now){ln(P(x,y,0),P(x,y,1.5),'#4a5568',2);var p=P(x,y,1.6),g=X.createRadialGradient(p[0],p[1],1,p[0],p[1],20);g.addColorStop(0,'rgba(255,216,130,.75)');g.addColorStop(1,'rgba(255,216,130,0)');X.fillStyle=g;X.fillRect(p[0]-20,p[1]-20,40,40);dot(p,3.600,'#fff0c2')}
function scene(cur,e,first,now){X.clearRect(0,0,W,H);scale(26,.8);ox=W/2-(L-D)*A/2;oy=86;var i,j;slab(L,D,'#f4f8fb','#cbd9e6','#b2c4d4');
 flat(0,2.55,.004,L,1.05,'#cfdae4');for(i=0;i<11;i++)flat(i*.88+.1,3.04,.006,.42,.06,'rgba(255,255,255,.9)');ln(P(0,2.8,.006),P(L,2.8,.006),'rgba(255,255,255,.75)',2);ln(P(0,3.35,.006),P(L,3.35,.006),'rgba(255,255,255,.75)',2);
 X.save();clipTo(L,D,7);
 // hotel in the tower on top of the station
 tower(2.95,.15,1.75,1.15,4.7,'#fff6ea','#f3e1c8','#dcc5a4',now,{b:1.5});cap2(2.95,.15,1.75,1.15,4.7);FY(3.05,1.31,4.18,1.55,.34,'#c2185b');txt(3.83,1.32,4.26,'HOTEL',9.500,'#fff');
 box(.2,.2,0,2.7,1.1,2.05,'#dfe8ef','#a9c4d6','#8fb2c8','#7fa3ba');cap2(.2,.2,2.7,1.1,2.05);for(i=0;i<9;i++)for(j=0;j<2;j++)FY(.27+i*.29,1.3,1.42+j*.28,.25,.24,(i+j)%3?'#cfe7f3':'#ffe6a6');
 // warm arcade: station to hotel, indoors
 box(.2,1.3,0,4.5,.75,.03,'#ffeec4','#e0c48a','#c9ab70');FY(.2,1.305,.03,4.5,1.12,'#ffe2a2');for(i=0;i<7;i++){FY(.4+i*.62,1.31,.03,.42,.7,i==5?'#fff6dc':'#f6c46a');box(.36+i*.62,1.31,.74,.5,.1,.06,i%2?'#c2185b':'#2f7fb0',i%2?'#c2185b':'#2f7fb0','#444')}
 if(cur){var m=cl((e-.5)/3.3),x=mix(1.15,4.05,m),mv=m>0&&m<1;if(e<5.2||1){upr(x-1.02,1.5,.03,TE);upr(x-.55,1.5,.03,OR);man(x,1.68,.03,mv,0,1,now)}}
 X.globalAlpha=.9;box(.2,2.03,0,4.5,.03,1.16,'rgba(255,255,255,.4)','rgba(215,238,248,.13)','rgba(205,232,244,.3)','rgba(110,145,170,.7)');for(i=1;i<9;i++)ln(P(.2+i*.5,2.06,0),P(.2+i*.5,2.06,1.16),'rgba(110,145,170,.55)',1);X.globalAlpha=1;box(.15,1.28,1.16,4.6,.8,.12,'#fff','#eaf2f8','#d8e4ee');FY(.35,2.085,1.17,3,.26,'#1c2541');txt(1.85,2.09,1.24,'SAPPORO STATION',7,'#fff');
 // the hotel down the street
 tower(7.1,.25,1.9,1.2,2.9,'#dfe5ec','#c3cfdb','#a5b4c4',now,{b:.95});cap2(7.1,.25,1.9,1.2,2.9);FY(7.7,1.455,0,.7,.66,'#ffd98c');box(7.5,1.45,.7,1.1,.32,.05,'#6b7a90','#5a687d','#4a576b');txt(8.05,1.47,.79,'HOTEL',8,'#1c2541');
 fir(5.35,.75,1.15);fir(6.2,1.05,.95);heap(5,2.3,4.5,.8);lampS(5.1,2.2,now);lampS(6.75,2.2,now);
 heap(.3,3.75,9,.5);
 if(!cur){var m2=cl((e-.4)/5.2),st2=Math.sin(e*3)*.06,x2=mix(1.3,7.7,m2)+(m2>0&&m2<1?st2:0),y2=4.55,mn=Math.max(1,Math.ceil(m2*10));ln(P(.2,y2+.02,.006),P(x2-.7,y2+.02,.006),'rgba(140,165,188,.6)',2.600);ln(P(.2,y2+.22,.006),P(x2-.7,y2+.22,.006),'rgba(140,165,188,.6)',2.600);
  X.save();var t=Math.sin(e*7)*.06;upr(x2-1.12,y2-.12,-.09+Math.abs(t),TE);upr(x2-.62,y2-.12,-.09+Math.abs(t)*.6,OR);man(x2,y2,0,m2>0&&m2<1,0,1,now,{sad:m2>.25,c:'#4d8f86',d:'#38736b'});X.restore();
  for(i=0;i<4;i++){var q=P(x2-1+i*.35,y2+.25,0);X.beginPath();X.ellipse(q[0],q[1],7,3.400,0,0,7);X.fillStyle='#fff';X.fill()}
  if(e>.6)pill(P(x2-.1,y2,2.15),mn+' min','#c2185b',back((e-.6)/.35))}
 else{if(e>.7)pill(P(mix(1.15,4.05,cl((e-.5)/3.3)),1.68,2.5),e<3.8?'warm inside':'check-in','#1f8a5b',back((e-.7)/.35));spark(P(4.1,1.7,.8),cl((e-3.8)/.8))}
 snowman(9,3.95,now);X.restore();
 for(i=0;i<46;i++){var v=.5+((i*37)%10)/14,sx=((i*61.7+now*.006*v*(i%3?1:-1))%W+W)%W,sy=((i*83.3+now*.022*v)%H+H)%H;dot([sx,sy],.9+v*1.1,i%4?'rgba(255,255,255,.95)':'rgba(178,203,224,.9)')}}
