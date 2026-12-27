var DUR=6.4,L=9.6,D=5.6,GR=['#8fbf7a','#79ad66'],MA=['#f08a4b','#e06a3c'];
function roof(x,y,z,w,d,h,c,e){var o=.14;poly([P(x-o,y+d+o,z),P(x+w+o,y+d+o,z),P(x+w+o,y+d/2,z+h),P(x-o,y+d/2,z+h)],c,e);poly([P(x+w+o,y-o,z),P(x+w+o,y+d+o,z),P(x+w+o,y+d/2,z+h)],e,e);for(var i=1;i<w/.2;i++)ln(P(x-o+i*.2,y+d+o,z),P(x-o+i*.2,y+d/2,z+h),'rgba(255,255,255,.13)',.8)}
function house(x,w,h,now){shade(x,.25,w,.95,.12);box(x,.25,0,w,.95,h,'#6b4a33','#8a6245','#6f4d35');FY(x+.12,1.2,.02,w-.24,h*.52,'#ffd98c');for(var i=0;i<(w-.24)/.09;i++)ln(P(x+.12+i*.09,1.201,.02),P(x+.12+i*.09,1.201,h*.54),'#4b3222',.9);roof(x,.25,h,w,.95,.42,'#56616f','#434d59');box(x-.05,1.2,h*.56,w+.1,.26,.05,'#56616f','#434d59','#39424d');FY(x+w*.38,1.21,h*.24,w*.3,h*.3,'#c2185b')}
function pagoda(x,y,now){for(var i=0;i<5;i++){var s=1.05-i*.12,z=i*.52+.9;box(x-s/2,y-s/2,z,s,s,.32,'#a5492f','#b9563a','#96402a');FY(x-s*.3,y+s/2,z+.05,s*.6,.2,'#ffd98c');var r=s+.5;poly([P(x-r/2,y+r/2,z+.3),P(x+r/2,y+r/2,z+.3),P(x+s*.35,y+s*.35,z+.52),P(x-s*.35,y+s*.35,z+.52)],'#5a6675','#434d59');poly([P(x+r/2,y-r/2,z+.3),P(x+r/2,y+r/2,z+.3),P(x+s*.35,y+s*.35,z+.52),P(x+s*.35,y-s*.35,z+.52)],'#4a5563','#39424d')}ln(P(x,y,3.45),P(x,y,4.1),'#d9b45c',2)}
function scene(cur,e,first,now){X.clearRect(0,0,W,H);scale(26,.8);ox=W/2-(L-D)*A/2;oy=62;var i;slab(L,D,'#e9e2d6','#cdbfa6','#b8a988');
 flat(0,1.95,.004,L,1.65,'#8b93a3');flat(0,1.9,.006,L,.06,'#fff');flat(0,3.58,.006,L,.06,'#fff');for(i=0;i<12;i++)flat(i*.82+.1,2.74,.006,.42,.06,'rgba(255,255,255,.85)');for(i=1;i<L;i+=.6){ln(P(i,3.66,.004),P(i,D,.004),'rgba(120,100,70,.14)',.7);ln(P(i,1.3,.004),P(i,1.9,.004),'rgba(120,100,70,.14)',.7)}
 X.save();clipTo(L,D,6);pagoda(4.35,.05,now);
 // station
 shade(.15,.2,2.7,1.05,.12);box(.15,.2,0,2.7,1.05,2.15,'#dfe8ef','#a9c9dc','#8fb2c8','#7fa3ba');for(i=0;i<9;i++)for(var j=0;j<5;j++)FY(.22+i*.29,1.25,.72+j*.28,.25,.24,(i+j)%3?'#cfe7f3':'#ffe6a6');FY(.95,1.255,0,1.1,.58,'#ffe9b8');FY(1.47,1.26,0,.05,.58,'#7fa3ba');FY(.3,1.27,.58,2.4,.17,'#1c2541');txt(1.5,1.28,.62,'KYOTO STATION',7,'#fff');
 house(3.15,1.15,1.05,now);house(4.5,1.35,.95,now);tree(6.05,.95,1,MA,now);
 // hotel
 tower(6.5,.2,2.5,1.05,3.05,'#fff6ea','#f3e1c8','#dcc5a4',now,{b:.95});var ar=cur&&e>3.5;FY(7.35,1.255,0,.8,.68,ar?'#fff0b8':'#ffd98c');FY(7.73,1.26,0,.04,.68,'#b08450');box(7.15,1.25,.72,1.2,.35,.05,'#c2185b','#a3134b','#8c0f40');txt(7.75,1.27,.8,'HOTEL',8.200,'#c2185b');
 var m;if(cur){m=cl((e-.3)/3.1);var x=mix(1.5,7.35,m),mv=m>0&&m<1;upr(x-1.12,1.42,0,TE);upr(x-.62,1.42,0,OR);man(x,1.6,0,mv,0,1,now);if(e>.5)pill(P(x,1.6,2.05),m<1?'no bus needed':'at the door','#1f8a5b',back((e-.6)/.35));bus(mix(-4.2,10,cl((e-1.2)/3.6)),cl(Math.min((e-1.6)/.3,(4.3-e)/.3)),now);spark(P(7.7,1.3,.7),cl((e-3.4)/.8))}
 else{var bx=e<3.7?mix(-4,2.3,ez(e/1.4)):mix(2.3,10.5,Math.pow(cl((e-3.7)/1.3),2)),al=Math.min(cl((bx+3.2)/1.4),cl((7.6-bx)/1.4));bus(bx,al,now)}
 tree(.6,4.9,1,GR,now);tree(8.9,4.6,1.05,GR,now);
 // bus stop
 shade(3.05,3.95,.2,.2,.12);ln(P(3.15,4.05,0),P(3.15,4.05,1.35),'#6b7280',2.4);var bp=P(3.15,4.05,1.5);dot(bp,7.500,'#3f8f63');dot(bp,5.600,'#fff');X.fillStyle='#3f8f63';X.font='700 5.500px Inter,sans-serif';X.textAlign='center';X.fillText('BUS',bp[0],bp[1]+2);
 if(!cur){var sad=e>1.9;upr(4.05,4.25,0,TE);upr(4.6,4.25,0,OR);man(5.35,4.4,0,0,0,-1,now,{sad:sad});if(e>1.7&&e<3.9){pill(P(5.5,3.35,2.45),'bags too big','#c2185b',back((e-1.7)/.35)*(1-cl((e-3.6)/.3)))}else if(e>4.2){var q=P(5.35,4.4,1.75);bubble(q,'?',back((e-4.2)/.35))}}
 X.restore()}
