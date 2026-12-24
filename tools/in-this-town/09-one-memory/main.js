import * as T from 'three';
import {RoundedBoxGeometry as RB} from 'rb';
const W=1080,H=1920,PI=Math.PI;
const TM=await (await fetch('timing.json')).json(), L=TM.lines, TOTAL=TM.total;
const out=document.getElementById('out');out.width=W;out.height=H;const g2=out.getContext('2d');
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H,false);R.shadowMap.enabled=true;R.localClippingEnabled=true;R.shadowMap.type=T.PCFShadowMap;
const S=new T.Scene();const cam=new T.PerspectiveCamera(50,W/H,.1,200);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(x,a=0,b=1)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k;
const back=x=>{x=cl(x);const c=1.7;return 1+(c+1)*(x-1)**3+c*(x-1)**2};
const rnd=(s=>()=>{s=(s*16807)%2147483647;return s/2147483647})(77);
const M=(c,o={})=>new T.MeshLambertMaterial({color:c,...o}),B=(c,o={})=>new T.MeshBasicMaterial({color:c,...o});
const mesh=(g,m,p,x=0,y=0,z=0,sh=true)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=sh;o.receiveShadow=true;p.add(o);return o};
const box=(w,h,d,m,p,x,y,z,r=.06)=>mesh(r?new RB(w,h,d,3,Math.min(r,w/2.1,h/2.1,d/2.1)):new T.BoxGeometry(w,h,d),m,p,x,y,z);
const tex=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return t};
await document.fonts.load('900 40px Inter');
{const f=new FontFace('Cap','url(node_modules/@fontsource/fredoka/files/fredoka-latin-600-normal.woff2)');await f.load();document.fonts.add(f)}

// ---------- faces: big glossy eyes, brows, real tears ----------
const FC={},FW=512,FH=392;
function face(kind,o){const key=kind+(o.fid??'');return FC[key]??=tex(FW,FH,g=>{
 const [e,m,tr]=kind.split('|');g.lineCap='round';g.lineJoin='round';const K='#1a1013',BR=o.brow??K;
 const eye=x=>{const d=x<256?1:-1;g.strokeStyle=K;
  if(e=='blink'||e=='shut'){g.lineWidth=12;g.beginPath();g.arc(x,172,30,.35,PI-.35);g.stroke();return}
  if(e=='joy'){g.lineWidth=13;g.beginPath();g.arc(x,212,31,PI+.3,-.3);g.stroke();return}
  if(e=='cry'){g.lineWidth=13;g.beginPath();g.moveTo(x-30*d,180);g.lineTo(x+26*d,200);g.lineTo(x-30*d,218);g.stroke();return}
  const dx={side:20,sideL:-20,down:0,downR:14,downL:-14}[e]??0,dy=e.startsWith('down')?16:e=='up'?-14:0,W1=e=='wide'?38:31,H1=e=='wide'?52:43;
  if(e=='wide'){g.fillStyle='#fff';g.beginPath();g.ellipse(x,196,50,60,0,0,7);g.fill();g.lineWidth=5;g.stroke()}
  const q=g.createRadialGradient(x+dx,205+dy,6,x+dx,196+dy,H1);q.addColorStop(0,'#6a3d1e');q.addColorStop(.55,'#2a150c');q.addColorStop(1,'#0d0708');g.fillStyle=q;const k=e=='wide'?.62:1;g.beginPath();g.ellipse(x+dx,196+dy,W1*k,H1*k,0,0,7);g.fill();
  g.fillStyle='#fff';g.beginPath();g.ellipse(x+dx-9*k,180+dy,11*k,14*k,0,0,7);g.fill();g.beginPath();g.arc(x+dx+11*k,213+dy,6*k,0,7);g.fill();
  if(tr){g.fillStyle='rgba(215,240,255,.8)';g.beginPath();g.ellipse(x+dx,230+dy*.4,W1*.85,9,0,0,7);g.fill()}
  if(e=='sad'||e.startsWith('down')){g.strokeStyle=o.lid??'rgba(90,50,30,.8)';g.lineWidth=9;g.beginPath();g.moveTo(x-34*d,158+dy*.6);g.lineTo(x+32*d,150+dy*.6);g.stroke()}};
 if(o.old){g.strokeStyle='rgba(110,60,35,.4)';g.lineWidth=5;for(const s of[-1,1])for(let i=0;i<3;i++){g.beginPath();g.moveTo(256+s*152,190+i*13);g.lineTo(256+s*176,182+i*20);g.stroke()}for(const y of[66,84]){g.beginPath();g.moveTo(190,y);g.quadraticCurveTo(256,y-10,322,y);g.stroke()}}
 g.fillStyle='rgba(255,110,90,.2)';for(const x of[118,394]){g.beginPath();g.ellipse(x,262,34,20,0,0,7);g.fill()}
 eye(168);eye(344);g.strokeStyle=BR;g.lineWidth=o.old?19:14;const br=(a,b)=>{for(const s of[-1,1]){g.beginPath();g.moveTo(256+s*124,a);g.quadraticCurveTo(256+s*92,(a+b)/2-9,256+s*58,b);g.stroke()}};
 if(e=='wide')br(118,104);else if(['sad','cry'].includes(e)||tr||e.startsWith('down')||m=='frown'||m=='wob')br(136,108);else br(122,122);
 if(tr){for(const s of[-1,1]){const x=256+s*96;g.fillStyle='rgba(205,236,255,.92)';g.beginPath();g.roundRect(x-9,232,18,tr=='2'?120:66,9);g.fill();g.beginPath();g.ellipse(x,tr=='2'?352:300,14,17,0,0,7);g.fill();g.fillStyle='rgba(255,255,255,.8)';g.fillRect(x-4,242,5,tr=='2'?90:44)}}
 const y=o.old?14:0;g.strokeStyle=K;g.fillStyle='#5b1620';g.lineWidth=11;g.beginPath();
 if(m=='smile'){g.arc(256,262+y,38,.4,PI-.4);g.stroke()}
 else if(m=='grin'){g.arc(256,276+y,46,.05,PI-.05);g.closePath();g.fill();g.fillStyle='#fff';g.beginPath();g.roundRect(222,276+y,68,12,4);g.fill();g.fillStyle='#ef6a78';g.beginPath();g.ellipse(256,310+y,24,9,0,0,7);g.fill()}
 else if(m=='flat'){g.moveTo(226,292+y);g.lineTo(286,292+y);g.stroke()}
 else if(m=='frown'){g.arc(256,326+y,38,PI+.5,-.5);g.stroke()}
 else if(m=='o'){g.ellipse(256,294+y,20,24,0,0,7);g.fill()}
 else if(m=='ajar'){g.ellipse(256,294+y,28,13,0,0,7);g.fill()}
 else if(m=='sob'){g.arc(256,320+y,42,PI,0);g.quadraticCurveTo(256,304+y,214,320+y);g.fill()}
 else if(m=='wob'){g.moveTo(216,296+y);for(let i=1;i<=6;i++)g.lineTo(216+i*13,296+y+(i%2?-8:8));g.stroke()}
})}
function speaking(who,t){for(const l of L)if(l.who==who&&t>=l.s&&t<=l.e)return Math.sin(t*24)+Math.sin(t*37)>-.2;return false}
// ---------- materials ----------
const P=(c,sp=.12,sh=22,o={})=>new T.MeshPhongMaterial({color:c,specular:new T.Color(sp,sp,sp),shininess:sh,...o});
const knit=tex(128,128,g=>{g.fillStyle='#fff';g.fillRect(0,0,128,128);for(let y=0;y<16;y++)for(let x=0;x<8;x++){g.strokeStyle='rgba(0,0,0,.17)';g.lineWidth=2.4;g.beginPath();g.moveTo(x*16,y*8);g.lineTo(x*16+8,y*8+6);g.lineTo(x*16+16,y*8);g.stroke()}});knit.wrapS=knit.wrapT=T.RepeatWrapping;knit.repeat.set(3,3);
const KN=c=>new T.MeshPhongMaterial({color:c,map:knit,specular:0x0c0c0c,shininess:8});
const wood=(c,d)=>tex(256,256,g=>{g.fillStyle=c;g.fillRect(0,0,256,256);for(let i=0;i<4;i++){g.fillStyle=d;g.fillRect(i*64,0,3,256);g.globalAlpha=.25;for(let k=0;k<7;k++){g.fillRect(i*64+8+k*8,(k*53+i*90)%200,2,60)}g.globalAlpha=1}});
// ---------- people ----------
const ALL=[];
const latheR=(R0,b,h,n=9)=>{const p=[[0,0]];for(let i=0;i<=n;i++){const a=-PI/2+i/n*PI/2;p.push([R0-b+b*Math.cos(a),b+b*Math.sin(a)])}for(let i=0;i<=n;i++){const a=i/n*PI/2;p.push([R0-b+b*Math.cos(a),h-b+b*Math.sin(a)])}p.push([0,h]);return new T.LatheGeometry(p.map(q=>new T.Vector2(...q)),44)};
const headG=latheR(.52,.17,.84),faceG=new T.CylinderGeometry(.527,.527,.8,30,1,true,-1.02,2.04),ball=new T.SphereGeometry(1,18,14);
function person(o){const c={o,L:o.L??.62,id:ALL.length},r=c.root=new T.Group();S.add(r);const sk=P(o.skin,.16,30),sh=KN(o.shirt),pt=P(o.pants,.04,6),hr=P(o.hair??0x3a2416,.22,28),shoe=P(o.shoe??0x3a2a22,.3,40);
 const hips=c.hips=new T.Group();r.add(hips);const up=c.up=new T.Group();hips.add(up);box(1.0,1.0,.6,sh,up,0,.48,0,.17);
 const hd=c.head=new T.Group();hd.position.y=.96;up.add(hd);mesh(headG,sk,hd,0,.02,0);c.face=mesh(faceG,new T.MeshLambertMaterial({transparent:true}),hd,0,.43,0,false);c.face.receiveShadow=false;
 if(o.hood){const t=mesh(new T.TorusGeometry(.4,.13,12,30),sh,up,0,.99,-.03);t.rotation.x=PI/2-.12;for(const x of[-.14,.14])mesh(new T.CylinderGeometry(.022,.022,.36,8),P(0xffffff),up,x,.68,.315);box(.52,.26,.07,KN(o.hood),up,0,.22,.29,.03)}
 if(o.cardi){box(.3,.99,.05,P(0xf7f1e4),up,0,.49,.295,.02);for(const s of[-1,1]){box(.07,.98,.07,KN(o.cardi),up,s*.17,.48,.3,.025);const w=box(.2,.16,.05,P(0xf7f1e4),up,s*.1,.93,.31,.02);w.rotation.z=s*.5;for(let i=0;i<3;i++)mesh(new T.CylinderGeometry(.03,.03,.03,12),P(0xd8a13a,.4),up,.17,.2+i*.24,.34).rotation.x=PI/2}
  for(const s of[-1,1]){const b=mesh(new T.ConeGeometry(.085,.17,12),P(o.bow??0xc22f3a),up,s*.085,.86,.36);b.rotation.z=s*PI/2}mesh(ball,P(o.bow??0xc22f3a),up,0,.86,.37).scale.setScalar(.045)}
 const h=c.hair=new T.Group();hd.add(h);const pc=(g,x,y,z,sx=1,sy=sx,sz=sx,m=hr)=>{const k=mesh(g,m,h,x,y,z);k.scale.set(sx,sy,sz);return k};
 const st=o.style;if(st!='cap'){const k=pc(ball,0,.66,-.05,.575,.36,.56);const b=pc(new T.CylinderGeometry(.56,.53,.5,30,1,true,PI*.5,PI),0,.47,-.02);hr.side=2}
 if(st=='spiky'){for(let j=0;j<3;j++)for(let i=0;i<[7,9,8][j];i++){const n=[7,9,8][j],a=j==2?PI*.62+i/(n-1)*PI*.76:-1.25+i/(n-1)*2.5+(j?.14:0),R1=[.5,.34,.5][j],y=[.76,.92,.58][j];const k=pc(new T.ConeGeometry(.155,[.36,.42,.36][j],7),Math.sin(a)*R1,y,Math.cos(a)*R1-.03);k.lookAt(new T.Vector3(Math.sin(a)*3,[4.6,5.5,.2][j],Math.cos(a)*3).applyMatrix4(h.matrixWorld));k.rotateX(PI/2)}}
 if(st=='bun'){pc(ball,0,1.05,-.2,.26);for(let i=0;i<7;i++){const a=-1.1+i*.37;pc(ball,Math.sin(a)*.44,.8,Math.cos(a)*.42,.16,.13,.14)}}
 if(st=='long'){pc(new T.CylinderGeometry(.57,.62,.95,30,1,true,PI*.43,PI*1.14),0,.24,-.02);for(let i=0;i<7;i++){const a=-1.1+i*.37;pc(ball,Math.sin(a)*.45,.79,Math.cos(a)*.43,.17,.13,.15)}}
 if(st=='curl')for(let j=0;j<3;j++)for(let i=0;i<[13,10,6][j];i++){const a=i/[13,10,6][j]*2*PI+j*.3;pc(ball,Math.sin(a)*[.5,.38,.18][j],[.74,.93,1.04][j],Math.cos(a)*[.5,.38,.18][j]-.05,.165)}
 if(st=='short')for(let i=0;i<8;i++){const a=-1.15+i*.33;pc(ball,Math.sin(a)*.45,.78,Math.cos(a)*.43,.15,.11,.14)}
 if(st=='cap'){const w=P(o.hair,.15,12),t=KN(0x8a6242);for(const s of[-1,1])for(let i=0;i<9;i++){const a=s*(1.12+i%5*.42);pc(ball,Math.sin(a)*.52,.42+(i>4?.2:0),Math.cos(a)*.52,.14,.14,.14,w)}
  const k=pc(ball,0,.8,-.03,.62,.23,.6,t);const v=pc(new T.CylinderGeometry(.42,.42,.06,28),0,.74,.33,1,1,.72,t);v.rotation.x=.18;mesh(ball,t,h,0,1.02,-.03).scale.setScalar(.05);
  for(const s of[-1,1]){const m=pc(ball,s*.13,.24,.52,.17,.085,.09,w);m.rotation.z=-s*.28;const m2=pc(ball,s*.26,.215,.47,.09,.065,.07,w);m2.rotation.z=-s*.6}}
 if(o.glass){const gm=P(0xc9962e,.8,80);for(const s of[-1,1]){const k=mesh(new T.TorusGeometry(.142,.02,10,30),gm,hd,s*.176,.45,.527);k.rotation.y=s*.34}const b=mesh(new T.CylinderGeometry(.014,.014,.09,8),gm,hd,0,.46,.56);b.rotation.z=PI/2}
 const limb=(x)=>{const a=new T.Group();a.position.set(x,.86,0);up.add(a);box(.38,.72,.42,sh,a,0,-.28,0,.14);box(.41,.13,.45,KN(o.cuff??o.shirt),a,0,-.6,0,.05);box(.34,.34,.37,sk,a,0,-.78,0,.13);const k=new T.Group();k.position.set(0,-.8,0);a.add(k);return{a,h:k}};
 const l=limb(.68),rr=limb(-.68);c.aL=l.a;c.aR=rr.a;c.hL=l.h;c.hR=rr.h;
 c.legs=[.245,-.245].map(x=>{const a=new T.Group();a.position.x=x;hips.add(a);box(.46,c.L+.12,.52,pt,a,0,-c.L/2,0,.13);const k=new T.Group();k.position.y=-c.L;a.add(k);box(.45,c.L+.04,.5,pt,k,0,-c.L/2+.02,0,.12);box(.48,.24,.66,shoe,k,0,-c.L+.12,.07,.1);return{a,k}});
 r.scale.setScalar(o.s??1);ALL.push(c);r.visible=false;return c}
function put(c,p={},t=0){const r=c.root;r.visible=true;r.position.set(p.x??0,p.y??0,p.z??0);r.rotation.set(p.rx??0,p.ry??0,p.rz??0);const lg=c.L,w=p.walk!=null?Math.sin(p.walk)*(p.amp??.5):0;
 c.hips.position.y=p.sit?.27:2*lg;c.legs.forEach((l,i)=>{l.a.rotation.set(p.sit?-(p.leg??PI/2):(i?1:-1)*w,0,p.spr?(i?-1:1)*p.spr:0);l.k.rotation.x=p.sit?(p.knee??PI/2):p.walk!=null?Math.max(0,(i?-1:1)*Math.cos(p.walk))*.45:0});
 c.up.rotation.set(p.lean??0,0,Math.sin(t*1.7+c.id)*.012);c.up.scale.y=1+.008*Math.sin(t*2.3+c.id);
 c.aL.rotation.set(-(p.aL??0)-w*.8,0,p.oL??p.out??.05);c.aR.rotation.set(-(p.aR??p.aL??0)+w*.8,0,-(p.oR??p.out??.05));
 c.head.rotation.set((p.hx??0)+.012*Math.sin(t*1.9+c.id),(p.hy??0)+.015*Math.sin(t*1.3+c.id*2),p.hz??0);
 let[e,m,tr]=(p.face??'open|smile').split('|');const bl=(t*.29+c.id*.37)%1;if(t>1.5&&bl<.03&&!['shut','wide','joy','cry'].includes(e))e='blink';if(p.who&&speaking(p.who,t))m=m=='wob'||m=='frown'?'sob':'ajar';
 c.face.material.map=face([e,m,tr].filter(Boolean).join('|'),{old:c.o.old,brow:c.o.brow,fid:c.id==c.id&&(c.o.old?'o'+c.id:c.o.brow??'')});c.face.material.needsUpdate=true;return c}
const SK1=0xd99a66;
const noah=person({shirt:0xffc22e,pants:0x3566c9,hair:0x54301a,style:'spiky',hood:0xe3a11c,L:.5,s:.86,skin:SK1,shoe:0xe5383b});
const tiny=person({shirt:0xffc22e,pants:0x3566c9,hair:0x54301a,style:'spiky',hood:0xe3a11c,L:.34,s:.64,skin:SK1,shoe:0xe5383b});
const gp=person({shirt:0x34508c,cardi:0x2a4278,pants:0x7a6348,hair:0xf1efe9,style:'cap',L:.62,s:1,skin:0xd99a66,old:1,brow:'#e9e6df',glass:1,shoe:0x5a3420});
const gma=person({shirt:0xb48ae0,cardi:0x9a6fd0,bow:0xffffff,pants:0x8d7ab8,hair:0xe9e4ee,style:'bun',L:.58,s:.96,skin:0xc98a5b,old:1,brow:'#cfc8d6'});
const gmaY=person({shirt:0xfffaf2,pants:0xfffaf2,hair:0x3a2116,style:'long',L:.58,s:.96,skin:0xc98a5b});
const gpY=person({shirt:0x2b2f45,cardi:0x22263a,pants:0x22263a,hair:0x4a2c18,style:'short',L:.62,s:1,skin:0xd99a66});
const nurse=person({shirt:0xa98be8,pants:0xa98be8,hair:0x1d1418,style:'bun',L:.6,s:.97,skin:0x8a5a3a,shoe:0xffffff,cuff:0xc9b4f5});
const teach=person({shirt:0xf27aa5,cardi:0xe0608f,bow:0x7a5cf0,pants:0x5a4a7a,hair:0xb5562a,style:'curl',L:.6,s:.98,skin:0xf0bf98});
const neigh=person({shirt:0x2cb67d,pants:0x2d3350,hair:0x1c1410,style:'short',L:.62,s:1,skin:0x6e452c,cuff:0xffd23f});
{const v=mesh(new T.CylinderGeometry(.56,.86,1.7,26,1,true,PI*.42,PI*1.16),new T.MeshLambertMaterial({color:0xffffff,transparent:true,opacity:.75,side:2}),gmaY.head,0,.0,-.06);v.receiveShadow=false;for(let i=0;i<7;i++)mesh(ball,P([0xffc4d8,0xffffff][i%2]),gmaY.head,Math.sin(-1.1+i*.37)*.5,.92,Math.cos(-1.1+i*.37)*.44).scale.setScalar(.09)}
{const b=box(.34,.2,.04,P(0xffffff),nurse.up,.24,.68,.31,.02);box(.1,.03,.02,B(0xe5383b),nurse.up,.24,.68,.335,0);box(.03,.1,.02,B(0xe5383b),nurse.up,.24,.68,.335,0)}
{const k=P(0x15151c,.6,60);for(const s of[-1,1])box(.3,.2,.05,k,neigh.head,s*.17,.45,.53,.05).rotation.y=s*.3;box(.2,.04,.04,k,neigh.head,0,.5,.55,0);mesh(new T.TorusGeometry(.3,.035,10,30),P(0xffd23f,.8,70),neigh.up,0,.78,.2).rotation.x=-.35}
const hat=new T.Group();noah.head.add(hat);hat.position.set(0,.98,-.02);mesh(new T.ConeGeometry(.24,.56,22),P(0x4aa8ff),hat,0,.24,0);mesh(ball,P(0xffffff),hat,0,.55,0).scale.setScalar(.09);for(let i=0;i<6;i++)mesh(ball,P(0xffe066),hat,Math.sin(i*2.2)*.15,.1+i*.05,Math.cos(i*2.2)*.15,false).scale.setScalar(.035);
// ---------- town ----------
const town=new T.Group();S.add(town);
const grass=mesh(new T.PlaneGeometry(120,140),M(0x67b84c),town,0,-.02,-20);grass.rotation.x=-PI/2;
const road=mesh(new T.PlaneGeometry(9,120),M(0x59606e),town,0,0,-20);road.rotation.x=-PI/2;
for(let z=-60;z<30;z+=5)box(.22,.02,2.2,M(0xf4e8b0),town,0,.005,z,0);
for(const s of[-1,1]){box(3,.18,120,M(0xc9c5bb),town,s*6,.05,-20,0);box(.3,.24,120,M(0xe8e4da),town,s*4.5,.06,-20,0)}
const winM=M(0xbfe6ff,{emissive:0x000000}),bc=[0xf2a65a,0x7cc6d6,0xf28482,0xf6d365,0x9d8df1,0x84c69b,0xf5b8cf];
const siding=(c)=>tex(64,256,g=>{g.fillStyle=c;g.fillRect(0,0,64,256);for(let y=0;y<256;y+=16){g.fillStyle='rgba(0,0,0,.13)';g.fillRect(0,y,64,2.5);g.fillStyle='rgba(255,255,255,.10)';g.fillRect(0,y+3,64,3)}});
const roofT=c=>tex(128,128,g=>{g.fillStyle=c;g.fillRect(0,0,128,128);for(let y=0;y<128;y+=16){g.fillStyle='rgba(0,0,0,.2)';g.fillRect(0,y,128,2);for(let x=(y/16%2)*12;x<128;x+=24)g.fillRect(x,y,2,16)}});
const hc=['#f0793a','#f6e3a8','#7fb7d9','#ef8f86','#9ccf8f','#c9a4e0'].map(c=>new T.MeshLambertMaterial({map:siding(c)})),rc=['#8c3340','#a8483a','#4d5674'].map(c=>{const t=roofT(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(3,2);return new T.MeshLambertMaterial({map:t})}),wh=M(0xfdf8ee);
for(const s of[-1,1])for(let i=0;i<9;i++){const z=8-i*6.9-(s>0?2.5:0),x=s*10.2,h=3.9+(i*5+(s>0?2:0))%3*.35,w=5.3,m=hc[(i*2+(s>0?1:0))%6],pk=2.5,fx=x-s*2.6;
 box(5.2,h,w,m,town,x,h/2,z,0);const tri=new T.Shape([new T.Vector2(-w/2,0),new T.Vector2(w/2,0),new T.Vector2(0,pk)]);const gb=mesh(new T.ExtrudeGeometry(tri,{depth:5.2,bevelEnabled:false}),m.clone(),town,x-2.6,h,z);gb.material.map=null;gb.material.color.set(['#e06f34','#eadba4','#76a9c8','#dd857c','#90c084','#ba98d0'][(i*2+(s>0?1:0))%6]);gb.rotation.y=PI/2;
 const ln=Math.hypot(w/2,pk)+.55,an=Math.atan2(pk,w/2);for(const q of[-1,1]){const p=box(6,.2,ln,rc[(i+(s>0?1:0))%3],town,x,h+pk/2+.02,z+q*(w/4+.1),0);p.rotation.x=q*an;const e=box(.16,.3,ln,wh,town,x-s*3.02,h+pk/2+.02,z+q*(w/4+.1),0);e.rotation.x=q*an}
 const rw=mesh(new T.CylinderGeometry(.5,.5,.12,24),wh,town,fx-s*.03,h+.85,z);rw.rotation.z=PI/2;const rg=mesh(new T.CylinderGeometry(.38,.38,.16,24),winM,town,fx-s*.03,h+.85,z);rg.rotation.z=PI/2;box(.18,.76,.06,wh,town,fx-s*.04,h+.85,z,0);box(.18,.06,.76,wh,town,fx-s*.04,h+.85,z,0);
 for(const dz of[-1.55,1.55]){box(.14,1.5,1.25,wh,town,fx,2.3,z+dz,.03);box(.18,1.25,1,winM,town,fx,2.3,z+dz,.02);box(.22,1.25,.07,wh,town,fx,2.3,z+dz,0);box(.22,.07,1,wh,town,fx,2.3,z+dz,0)}
 box(.16,2,1.05,M([0x2f6f9f,0xb23a48,0x3d7a4a][i%3]),town,fx,1.1,z,.05);
 for(let q=0;q<5;q++)box(.12,.9,.3,wh,town,s*7.35,.6,z-2.4+q*.55+(q>2?1.6:0),.04);
 if(i%2==0){const tx=s*6.2,tz=z+3.4;mesh(new T.CylinderGeometry(.17,.22,1.6,10),M(0x7a4e2d),town,tx,.9,tz);mesh(new T.SphereGeometry(1,18,14),M(0x3f9b46),town,tx,2.4,tz);mesh(new T.SphereGeometry(.72,18,14),M(0x55b558),town,tx+.25,3.2,tz)}}
// clock tower
const TW0=town.children.length;
{const w=M(0xe9dcc3);box(5,13,4,w,town,0,6.5,-42,.15);box(5.8,.6,4.8,M(0x8a5a44),town,0,13.2,-42,.1);const k=mesh(new T.ConeGeometry(3.6,4,4),M(0x7c2f3e),town,0,15.4,-42);k.rotation.y=PI/4}
const clock=mesh(new T.CircleGeometry(1.9,40),B(0xffffff,{map:tex(256,256,g=>{g.fillStyle='#fffbe8';g.fillRect(0,0,256,256);g.strokeStyle='#222';g.lineWidth=12;g.beginPath();g.arc(128,128,118,0,7);g.stroke();for(let i=0;i<12;i++){const a=i*PI/6;g.lineWidth=8;g.beginPath();g.moveTo(128+92*Math.sin(a),128-92*Math.cos(a));g.lineTo(128+106*Math.sin(a),128-106*Math.cos(a));g.stroke()}g.lineWidth=16;g.lineCap='round';g.beginPath();g.moveTo(128,128);g.lineTo(128+58*Math.sin(4*PI/3),128-58*Math.cos(4*PI/3));g.stroke();g.lineWidth=10;g.beginPath();g.moveTo(128,128);g.lineTo(128,40);g.stroke()})}),town,0,10.6,-39.95,false);
const TW=town.children.slice(TW0);TW.forEach(o=>o.userData.x=o.position.x);

const skyT=(a,b,c,st)=>tex(64*4,512,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,a);q.addColorStop(.6,b);q.addColorStop(1,c);g.fillStyle=q;g.fillRect(0,0,w,h);if(st){g.fillStyle='#fff';for(let i=0;i<70;i++){g.globalAlpha=.3+.6*rnd();g.fillRect(rnd()*w,rnd()*h*.55,1,1.6)}}});
const SK={};SK.gold=skyT('#5b8fd6','#ffc37a','#ff9a62');SK.dusk=skyT('#262b52','#5a4f86','#a9709a',1);SK.spring=skyT('#4aa3ec','#a9dcff','#ffe9cf');SK.dark=skyT('#0c0a18','#120f24','#1a1430');SK.nite=skyT('#0e1430','#1b2550','#33427a',1);
const hemi=new T.HemisphereLight(0xffffff,0x88a077,1.6);S.add(hemi);const sun=new T.DirectionalLight(0xfff0d0,2.4);S.add(sun,sun.target);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-9,right:9,top:11,bottom:-9,near:1,far:60});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;
const rim=new T.DirectionalLight(0xffffff,0);S.add(rim,rim.target);
const JL=[0,1].map(()=>{const l=new T.PointLight(0xffb347,0,9,1.6);S.add(l);return l});const lampL=new T.PointLight(0xffa95a,0,16,1.3);S.add(lampL);
// key: [sky, hemi colour, ground, int, key colour, int, key offset, rim colour, int, fog colour, near, far]
const LT={gold:['gold',0xffd9b0,0x9a6a4a,1.35,0xffb066,3.0,[-9,8,7],0xffe0b0,1.6,0xffc08a,14,70],dusk:['dusk',0x9fa6e0,0x4a3f5a,1.1,0xb9a6ff,1.0,[6,10,8],0xff9ac0,.7,0x6a5a90,12,55],spring:['spring',0xffffff,0xa8b58a,1.7,0xffe6bf,2.5,[7,13,10],0xfff4dd,.8,0xcfeaff,24,90],
 snow:['nite',0x93a6e6,0x5a6690,1.15,0xa9bcff,1.1,[5,14,9],0xffc98a,.9,0x2b3866,10,48],dark:['dark',0x6a6fb0,0x2a2038,.5,0x7d8bd8,.55,[5,9,8],0x8a7bff,.8,null],warm:['dark',0xffe3c2,0x7a5038,1.0,0xffc98f,1.7,[5,9,8],0xffd9a8,.7,null],cold:['dark',0xa9bbea,0x3a3a5a,.8,0x9db4ff,1.0,[5,9,8],0xbfd0ff,.7,null],room:['dark',0xffdcb8,0x5a3a30,.55,0xffb877,.75,[-5,9,8],0x8fa4ff,.6,null]};
function light(k,cx=0,cz=0){const q=LT[k];S.background=SK[q[0]];hemi.color.set(q[1]);hemi.groundColor.set(q[2]);hemi.intensity=q[3];sun.color.set(q[4]);sun.intensity=q[5];sun.position.set(cx+q[6][0],q[6][1],cz+q[6][2]);sun.target.position.set(cx,0,cz);rim.color.set(q[7]);rim.intensity=q[8];rim.position.set(cx-q[6][0]*.8,6,cz-9);rim.target.position.set(cx,1.5,cz);S.fog=q[9]?new T.Fog(q[9],q[10],q[11]):null;const n=k=='snow'||k=='dusk';winM.emissive.set(n?0xffb040:0);winM.color.set(n?0xffd07a:0xbfe6ff);const w=k=='snow';grass.material.color.set(w?0xdfe8ff:k=='gold'?0x9a9a48:0x67b84c);road.material.color.set(w?0xb9c4e2:0x6b6670);flakes.visible=w}
const flakes=(()=>{const n=420,p=new Float32Array(n*3),g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(p,3));const m=new T.Points(g,new T.PointsMaterial({color:0xffffff,size:.11,transparent:true,opacity:.9,map:tex(32,32,q=>{const r=q.createRadialGradient(16,16,0,16,16,16);r.addColorStop(0,'#fff');r.addColorStop(1,'rgba(255,255,255,0)');q.fillStyle=r;q.fillRect(0,0,32,32)}),depthWrite:false}));m.frustumCulled=false;S.add(m);const s=[...Array(n)].map(()=>[rnd()*18-9,rnd()*10,rnd()*22-14,rnd()*6]);m.upd=(t,cx,cz)=>{s.forEach((q,i)=>{p[i*3]=cx+q[0]+.4*Math.sin(t+q[3]);p[i*3+1]=((q[1]-t*1.5)%10+10)%10;p[i*3+2]=cz+q[2]});g.attributes.position.needsUpdate=true};return m})();
// ---------- jars ----------
const glowT=tex(256,256,g=>{const r=g.createRadialGradient(128,128,0,128,128,128);r.addColorStop(0,'rgba(255,225,150,1)');r.addColorStop(.25,'rgba(255,185,80,.55)');r.addColorStop(.6,'rgba(255,140,40,.14)');r.addColorStop(1,'rgba(255,120,20,0)');g.fillStyle=r;g.fillRect(0,0,256,256)});
const glassM=new T.ShaderMaterial({transparent:true,depthWrite:false,side:2,vertexShader:'varying vec3 n,p;void main(){vec4 q=modelViewMatrix*vec4(position,1.);n=normalMatrix*normal;p=-q.xyz;gl_Position=projectionMatrix*q;}',fragmentShader:'varying vec3 n,p;void main(){float f=pow(1.-abs(dot(normalize(n),normalize(p))),2.2);gl_FragColor=vec4(vec3(1.,.93,.82),.03+.5*f);}'}),jarG=(()=>{const p=[[0,0],[.26,0],[.31,.04],[.32,.12],[.32,.6],[.29,.7],[.23,.76],[.23,.84]];return new T.LatheGeometry(p.map(q=>new T.Vector2(...q)),34)})();
const fig=(g,x,y,s,o={})=>{g.save();g.translate(x,y);g.scale(s,s);g.beginPath();g.roundRect(-15,-104,30,28,9);g.roundRect(-17,-74,34,38,8);g.fill();g.beginPath();g.roundRect(-16,-38,14,38,5);g.roundRect(2,-38,14,38,5);g.fill();if(o.hat){g.beginPath();g.ellipse(4,-104,24,8,0,0,7);g.fill()}if(o.dress){g.beginPath();g.moveTo(-14,-60);g.lineTo(-32,0);g.lineTo(32,0);g.lineTo(14,-60);g.fill()}g.restore()};
const PIC={carry:g=>{fig(g,132,216,1.35,{hat:1});g.save();g.translate(96,150);g.rotate(-.12);fig(g,0,0,.78);g.restore();g.fillRect(104,112,46,11);g.font='40px Inter';g.fillText('♪',176,70);g.fillText('♫',206,110)},
 walk:g=>{fig(g,92,216,1.35,{hat:1});fig(g,164,216,1.08);g.fillRect(100,150,60,11);g.font='40px Inter';g.fillText('♪',196,70);g.fillText('♫',50,60)},
 wed:g=>{fig(g,96,216,1.3);fig(g,160,216,1.24,{dress:1});g.font='54px Inter';g.fillStyle='#ff4f7a';g.fillText('♥',106,66)},
 cash:g=>{g.font='74px "Noto Color Emoji"';g.fillText('💵',28,120);g.fillText('💰',122,132);g.fillText('💵',76,206)}};
const picT={};for(const k in PIC)picT[k]=tex(256,256,g=>{g.fillStyle='#4a1602';g.textAlign='left';PIC[k](g)});
function mkJar(){const g=new T.Group();S.add(g);const gl=mesh(jarG,glassM,g,0,0,0,false);gl.renderOrder=5;const ri=mesh(new T.TorusGeometry(.235,.03,10,30),glassM,g,0,.84,0,false);ri.rotation.x=PI/2;for(const s of[-1,1]){const h=mesh(new T.PlaneGeometry(.05,.5),B(0xffffff,{transparent:true,opacity:s<0?.6:.22,depthWrite:false}),g,s*.2,.36,.262,false);h.rotation.y=s*.65;h.renderOrder=7}
 const lid=new T.Group();g.add(lid);mesh(new T.CylinderGeometry(.25,.21,.2,24),P(0xb07a45,.05),lid,0,.9,0);mesh(new T.CylinderGeometry(.27,.27,.07,24),P(0xc9925a,.05),lid,0,1.0,0);
 const core=mesh(new T.CylinderGeometry(.285,.27,.62,26),B(0xffa22e,{transparent:true,opacity:.5,depthWrite:false}),g,0,.36,0,false);core.renderOrder=3;const pic=mesh(new T.PlaneGeometry(.52,.52),B(0xffffff,{transparent:true,depthWrite:false}),g,0,.36,.3,false);pic.renderOrder=4;
 const halo=new T.Sprite(new T.SpriteMaterial({map:glowT,transparent:true,blending:T.AdditiveBlending,depthWrite:false}));halo.position.set(0,.4,0);g.add(halo);const sp=[...Array(9)].map(()=>{const m=new T.Sprite(new T.SpriteMaterial({map:glowT,transparent:true,blending:T.AdditiveBlending,depthWrite:false}));g.add(m);return m});return{g,lid,core,pic,halo,sp}}
const J=[mkJar(),mkJar()];
function jar(i,{x=0,y=0,z=0,s=1,g=1,pic=null,lid=0,ry=0,li=1}={},t=0){const j=J[i];j.g.visible=true;j.g.position.set(x,y,z);j.g.scale.setScalar(s);j.g.rotation.y=ry;const f=g*(1+.07*Math.sin(t*5+i)+.04*Math.sin(t*13));j.lid.position.set(lid*1.75,-lid*.5+.12*Math.sin(Math.min(1,lid*2.4)*PI),lid*.5);j.lid.rotation.z=-lid*.9;j.core.material.opacity=.5*Math.min(1.5,f);j.core.visible=j.halo.visible=g>.01;j.halo.scale.setScalar(2.9*(.6+.4*f));j.halo.material.opacity=.42*Math.min(1.5,f);
 j.pic.visible=!!pic&&g>.05;if(pic){j.core.material.opacity=Math.min(.85,j.core.material.opacity*1.5);j.halo.material.opacity*=.55;j.pic.material.map=picT[pic];j.pic.material.opacity=cl(g);j.pic.material.needsUpdate=true}j.sp.forEach((m,k)=>{m.visible=g>.05;const a=t*(.7+k*.11)+k*2.1;m.position.set(.2*Math.sin(a),.12+((k*.13+t*.12)%1)*.62,.2*Math.cos(a));m.scale.setScalar(.11+.05*Math.sin(t*6+k));m.material.opacity=cl(g)});
 JL[i].intensity=2.9*f*li;JL[i].position.set(x,y+.45*s,z+.35*s)}
const VV=new T.Vector3();
function hold(c,i,q={},t=0,y=.12,z=.92){c.root.updateMatrixWorld(true);VV.set(0,y-.1,z-.04).applyMatrix4(c.up.matrixWorld);jar(i,{x:VV.x,y:VV.y,z:VV.z,ry:c.root.rotation.y,...q,s:(q.s??1)*.74*c.root.scale.x**.3},t)}
const HOLD={aL:1.12,out:-.5};
const cloth=new T.Group();S.add(cloth);{const m=new T.MeshPhongMaterial({color:0x3a3f9e,emissive:0x2a1a06,specular:0x333355,shininess:14,side:2,map:knit}),R1=[.02,.3,.39,.42,.42,.4,.34,.22,.15,.15,.22,.31,.35],Y1=[0,.0,.06,.2,.4,.56,.7,.82,.9,.96,1.04,1.12,1.16];const g=new T.LatheGeometry(R1.map((r,i)=>new T.Vector2(r,Y1[i])),54),q=g.attributes.position;for(let i=0;i<q.count;i++){const x=q.getX(i),y=q.getY(i),z=q.getZ(i),n=Math.atan2(x,z),k=1+(y>.65?.13:.035)*Math.sin(n*9);q.setX(i,x*k);q.setZ(i,z*k)}g.computeVertexNormals();mesh(g,m,cloth);const gd=P(0xe8b23a,.6,50);for(const y of[.9,.95]){const r=mesh(new T.TorusGeometry(.165,.028,8,26),gd,cloth,0,y,0);r.rotation.x=PI/2}for(const s of[-1,1]){const r=mesh(new T.TorusGeometry(.09,.02,8,20),gd,cloth,s*.1,.9,.2);r.scale.y=.7;const t=mesh(new T.CylinderGeometry(.018,.018,.26,8),gd,cloth,s*.07,.76,.27);t.rotation.set(-.35,0,s*.2);mesh(ball,gd,cloth,s*.1,.63,.33).scale.setScalar(.035)}}
// jar wall
const wall=new T.Group();S.add(wall);wall.position.x=500;const NJ=9*9;{const wt=wood('#5a3620','#2e180d');box(16,14,.3,new T.MeshPhongMaterial({color:0x6b4128,specular:0,shininess:1}),wall,0,6,-1.2,0);const f=mesh(new T.PlaneGeometry(20,16),new T.MeshPhongMaterial({map:wt,specular:0x111111}),wall,0,0,4);f.rotation.x=-PI/2;for(let r=0;r<9;r++)box(16,.12,1,P(0x7a4a2c),wall,0,.3+r*1.25,-.6,.02)}
const wj=[];for(let r=0;r<9;r++)for(let c=0;c<9;c++){const g=new T.Group();wall.add(g);g.position.set((c-4)*1.0+.12*Math.sin(r*3+c*5),.36+r*1.25,-.5);mesh(jarG,glassM,g,0,0,0,false);mesh(new T.CylinderGeometry(.26,.22,.2,14),P(0xb07a45,.05),g,0,.9,0,false);const k=mesh(new T.CylinderGeometry(.28,.26,.6,14),B(0xffffff),g,0,.35,0,false);const h=new T.Sprite(new T.SpriteMaterial({map:glowT,transparent:true,blending:T.AdditiveBlending,depthWrite:false}));h.position.set(0,.4,.3);h.scale.setScalar(1.7);g.add(h);wj.push({k,h,r,c,o:rnd()})}
function jars(f,t){wj.forEach((j,i)=>{const g=f(i,j)*(1+.12*Math.sin(t*3+j.o*20));j.k.material.color.setRGB(.10+.9*g,.09+.52*g,.12+.12*g);j.h.material.opacity=.62*g})}
// floating days
const EM=['🎂','🏖️','🐶','🎓','⚽','🎄','🚲','🎢','🍦','🎸','🛶','🎆'];const pol=EM.map((e,i)=>{const m=mesh(new T.PlaneGeometry(.95,1.12),new T.MeshBasicMaterial({map:tex(240,284,g=>{g.fillStyle='#fffaf0';g.fillRect(0,0,240,284);const q=g.createLinearGradient(0,18,0,222);q.addColorStop(0,['#7cc8ff','#ffd27a','#b9e88f','#ffb3c7'][i%4]);q.addColorStop(1,'#fff0d0');g.fillStyle=q;g.fillRect(18,18,204,204);g.font='130px "Noto Color Emoji"';g.textAlign='center';g.textBaseline='middle';g.fillText(e,120,128)}),side:2}),S,0,0,0,false);return m});
// notes
const notes=['♪','♫','♪','♩','♫','♪'].map((c,i)=>{const m=new T.Sprite(new T.SpriteMaterial({map:tex(128,128,g=>{g.font='900 104px Inter';g.textAlign='center';g.textBaseline='middle';g.shadowColor='#ff9a2e';g.shadowBlur=16;g.fillStyle='#ffe28a';g.fillText(c,64,66);g.fillText(c,64,66)}),transparent:true,depthWrite:false,fog:false}));S.add(m);return m});
function hum(x,y,z,t,o={}){notes.forEach((m,i)=>{const k=((t*.5+i/6)%1);m.visible=true;m.position.set(x+(o.dx??.5)*k*(i%2?1:.4)+.14*Math.sin(t*3+i*2),y+1.25*k-(o.fall??0)*k*2.2,z+.1);m.scale.setScalar((o.s??.55)*(.6+.4*Math.sin(PI*k)));m.material.opacity=Math.sin(PI*k)*(o.a??1);m.material.color.set(o.c??0xffffff)})}
// ---------- rooms ----------
function mkRoom(x,o){const r=new T.Group();S.add(r);r.position.x=x;const fl=wood('#9a6238','#5d3518');fl.wrapS=fl.wrapT=T.RepeatWrapping;fl.repeat.set(3,3);const f=mesh(new T.PlaneGeometry(14,14),new T.MeshPhongMaterial({map:fl,specular:0x221811,shininess:20}),r,0,0,2);f.rotation.x=-PI/2;
 const wp=tex(256,256,g=>{g.fillStyle=o.wall;g.fillRect(0,0,256,256);g.fillStyle=o.stripe;for(let i=0;i<4;i++)g.fillRect(i*64,0,26,256)});wp.wrapS=wp.wrapT=T.RepeatWrapping;wp.repeat.set(4,2);r.wm=new T.MeshPhongMaterial({map:wp,specular:0,shininess:1});box(14,9,.2,r.wm,r,0,4.5,-3.1,0);box(.2,9,14,r.wm,r,-5.2,4.5,2,0);box(14,1.5,.12,P(o.trim??0xf3e8d6),r,0,.75,-2.95,.02);box(14,.14,.24,P(o.trim??0xf3e8d6),r,0,1.55,-2.9,.03);
 const w=r.win=new T.Group();r.add(w);w.position.set(o.wx??1.7,3.55,-2.95);r.sky=B(0xffffff,{fog:false});mesh(new T.PlaneGeometry(2.1,2.3),r.sky,w,0,0,.02,false);box(2.4,.14,.2,wh,w,0,1.2,.06,.02);box(2.5,.16,.4,wh,w,0,-1.2,.12,.03);for(const s of[-1,1])box(.14,2.5,.2,wh,w,s*1.12,0,.06,.02);box(.08,2.3,.12,wh,w,0,0,.05,0);box(2.1,.08,.12,wh,w,0,.1,.05,0);
 const cm=new T.MeshPhongMaterial({color:o.cur,specular:0,shininess:1});for(const s of[-1,1])for(let i=0;i<4;i++)mesh(new T.CylinderGeometry(.13,.15,3,12),cm,w,s*(1.2+i*.17),-.1,.28);const rod=mesh(new T.CylinderGeometry(.045,.045,4,10),P(0xb8863a,.6,50),w,0,1.42,.3);rod.rotation.z=PI/2;return r}
const winT={day:tex(256,280,g=>{const q=g.createLinearGradient(0,0,0,280);q.addColorStop(0,'#6fbdf5');q.addColorStop(1,'#e6f7ff');g.fillStyle=q;g.fillRect(0,0,256,280);g.fillStyle='#5fae4c';g.beginPath();g.arc(70,260,90,0,7);g.arc(210,280,90,0,7);g.fill()}),
 fall:tex(256,280,g=>{const q=g.createLinearGradient(0,0,0,280);q.addColorStop(0,'#e8a45c');q.addColorStop(1,'#ffe2b0');g.fillStyle=q;g.fillRect(0,0,256,280);g.strokeStyle='#4a2c18';g.lineWidth=16;g.beginPath();g.moveTo(150,280);g.lineTo(146,120);g.moveTo(146,180);g.lineTo(80,100);g.moveTo(146,150);g.lineTo(210,80);g.stroke();for(let i=0;i<60;i++){g.fillStyle=['#d9541e','#e88a1e','#b83a1a'][i%3];g.beginPath();g.arc(60+rnd()*180,20+rnd()*130,13,0,7);g.fill()}}),
 snow:tex(256,280,g=>{const q=g.createLinearGradient(0,0,0,280);q.addColorStop(0,'#0f1738');q.addColorStop(1,'#3c4d86');g.fillStyle=q;g.fillRect(0,0,256,280);g.fillStyle='#dfe8ff';g.beginPath();g.ellipse(128,290,190,50,0,0,7);g.fill();for(let i=0;i<70;i++){g.globalAlpha=.4+.6*rnd();g.beginPath();g.arc(rnd()*256,rnd()*270,1.5+rnd()*2.6,0,7);g.fill()}g.globalAlpha=1})};
const RG=mkRoom(100,{wall:'#e9cfa6',stripe:'#e2c294',cur:0x4f8a86}),RB2=mkRoom(200,{wall:'#4d6aa8',stripe:'#46619c',cur:0x2f3f74,trim:0x8fa3cf}),RP=mkRoom(300,{wall:'#f0a860',stripe:'#eb9d50',cur:0xe5575a});
const setWin=(r,k)=>{r.sky.map=winT[k];r.sky.needsUpdate=true;r.sky.color.set(k=='snow'?0xffffff:0xffffff)};
function chair(p,x,z,c,ry=0){const g=new T.Group();p.add(g);g.position.set(x,0,z);g.rotation.y=ry;const m=KN(c);box(1.7,.75,1.5,m,g,0,.55,0,.18);box(1.7,2.0,.5,m,g,0,1.5,-.7,.2);for(const s of[-1,1])box(.4,1.25,1.5,m,g,s*.88,.75,.02,.17);for(const a of[-.6,.6])for(const b of[-.5,.5])mesh(new T.CylinderGeometry(.07,.05,.2,10),P(0x5a3420),g,a,.1,b);return g}
const ch1=chair(RG,-.5,-.9,0x8a4a3c),ch2=chair(RG,2.0,-1.0,0x7c8f6a,-.35);
const tbl=new T.Group();RG.add(tbl);tbl.position.set(.95,0,-.35);mesh(new T.CylinderGeometry(.55,.55,.1,30),P(0x8a5a34,.25,30),tbl,0,1.25,0);mesh(new T.CylinderGeometry(.09,.12,1.2,14),P(0x6e4426),tbl,0,.62,0);mesh(new T.CylinderGeometry(.36,.4,.08,24),P(0x6e4426),tbl,0,.05,0);
const lamp=new T.Group();RG.add(lamp);lamp.position.set(-2.4,0,-1.8);mesh(new T.CylinderGeometry(.05,.05,3.1,10),P(0xb8863a,.5,50),lamp,0,1.55,0);mesh(new T.CylinderGeometry(.38,.4,.1,24),P(0xb8863a,.5,50),lamp,0,.05,0);const shade=mesh(new T.CylinderGeometry(.34,.6,.7,28,1,true),B(0xffd694,{side:2}),lamp,0,3.3,0,false);
const frames=[[-1.5,4.0,'🌷'],[-.6,4.5,'⛵'],[-.55,3.45,'🐕']].map(([x,y,e])=>{box(.8,.8,.08,P(0x7a4a2c),RG,x,y,-2.95,.03);mesh(new T.PlaneGeometry(.64,.64),B(0xffffff,{map:tex(128,128,g=>{g.fillStyle='#fff2d8';g.fillRect(0,0,128,128);g.font='74px "Noto Color Emoji"';g.textAlign='center';g.textBaseline='middle';g.fillText(e,64,70)})}),RG,x,y,-2.9,false)});
// bedroom
{box(3.6,.6,2.4,P(0x7a4a2c),RB2,-.4,.45,-1.6,.1);box(3.5,.45,2.3,P(0xeaf0ff),RB2,-.4,.85,-1.6,.17);box(2.4,.5,2.36,KN(0x3f7fc4),RB2,.2,.95,-1.58,.18);box(.3,2,2.5,P(0x6b3f24),RB2,-2.3,1,-1.6,.08);box(.9,.35,1.4,P(0xffffff),RB2,-1.65,1.2,-1.6,.15)}
const desk=new T.Group();RB2.add(desk);desk.position.set(2.6,0,-.6);box(2.2,.12,1.3,P(0x9a6238,.2,20),desk,0,1.5,0,.03);for(const a of[-1,1])for(const b of[-.5,.5])box(.12,1.5,.12,P(0x7a4a2c),desk,a*.98,.75,b,.02);
const phone=new T.Group();S.add(phone);box(.42,.8,.06,P(0x15151c,.6,60),phone,0,0,0,.05);const phS=mesh(new T.PlaneGeometry(.37,.72),B(0xffffff,{map:tex(222,432,g=>{const q=g.createLinearGradient(0,0,0,432);q.addColorStop(0,'#3a63d8');q.addColorStop(1,'#7a4fe0');g.fillStyle=q;g.fillRect(0,0,222,432);g.fillStyle='#fff';g.textAlign='center';g.font='900 27px Inter';g.fillText("GRANDPA'S",111,90);g.fillText('NURSE',111,122);g.font='76px "Noto Color Emoji"';g.fillText('👩🏾‍⚕️',111,222);g.fillStyle='#35d07a';g.beginPath();g.arc(60,350,34,0,7);g.fill();g.fillStyle='#f0484f';g.beginPath();g.arc(162,350,34,0,7);g.fill()})}),phone,0,0,.034,false);
// party
{box(3.4,.16,1.5,P(0x9a6238,.2,20),RP,-1.6,1.35,-1.6,.05);for(const x of[-3,-.2])box(.16,1.35,.16,P(0x7a4a2c),RP,x,.68,-1.6,.03);mesh(new T.CylinderGeometry(.55,.55,.45,32),P(0xff9ac6),RP,-1.4,1.65,-1.6);mesh(new T.CylinderGeometry(.57,.57,.12,32),P(0xffffff),RP,-1.4,1.9,-1.6);for(let i=0;i<5;i++){mesh(new T.CylinderGeometry(.03,.03,.24,8),P(cols0(i)),RP,-1.4+Math.sin(i*1.26)*.33,2.06,-1.6+Math.cos(i*1.26)*.33);mesh(ball,B(0xffd23f),RP,-1.4+Math.sin(i*1.26)*.33,2.23,-1.6+Math.cos(i*1.26)*.33,false).scale.set(.04,.065,.04)}
 mesh(new T.PlaneGeometry(2.9,.725),B(0xffffff,{map:tex(1000,250,g=>{g.fillStyle='#fff3c9';g.fillRect(0,0,1000,250);g.fillStyle='#e5383b';g.font='600 130px Cap';g.textAlign='center';g.fillText('HAPPY 13th NOAH!',500,166)})}),RP,-.55,4.35,-2.35,false);for(let i=0;i<7;i++){const b=mesh(ball,P(cols0(i),.5,60),RP,[-3.6,-3,-3.4,2.9,3.4,3.0,3.7][i],[3.4,3.9,4.5,3.2,3.8,4.5,4.6][i],-2.4);b.scale.set(.42,.52,.42)}}
function cols0(i){return[0x4aa8ff,0xffb52e,0xff5f9e,0x55d07a,0xb48cff][i%5]}
const bike=new T.Group();S.add(bike);{const k=P(0x22252e),r=P(0x2f8fe0,.5,50),m=P(0xb8bcc8,.6,60);for(const z of[-.55,.55]){const w=mesh(new T.TorusGeometry(.36,.06,10,28),k,bike,0,.4,z);w.rotation.y=PI/2;for(let i=0;i<3;i++){const q=box(.02,.68,.02,m,bike,0,.4,z,0);q.rotation.x=i*PI/3}}const b=(y,z,l,a)=>{const q=mesh(new T.CylinderGeometry(.045,.045,l,10),r,bike,0,y,z);q.rotation.x=a};b(.85,0,.9,PI/2);b(.62,-.1,.66,-.75);b(.62,.38,.62,.5);b(.62,-.42,.6,-.35);box(.2,.09,.36,k,bike,0,1.02,-.33,.04);const h=mesh(new T.CylinderGeometry(.035,.035,.7,10),m,bike,0,1.12,.42);h.rotation.z=PI/2;box(.3,.2,.2,P(0xffc22e),bike,0,.98,.62,.04)}
const ssign=new T.Group();S.add(ssign);mesh(new T.CylinderGeometry(.07,.07,3.6,12),P(0x8a8f99,.5),ssign,0,1.8,0);box(2.5,.62,.1,P(0x2a7a4a),ssign,.0,3.3,.12,.05);const ssT=mesh(new T.PlaneGeometry(2.3,.5),B(0xffffff,{transparent:true,map:tex(690,150,g=>{g.fillStyle='#fff';g.font='600 90px Cap';g.textAlign='center';g.fillText('MAPLE STREET',345,112)})}),ssign,0,3.3,.176,false);
const pfr=new T.Group();S.add(pfr);box(3.0,3.5,.16,P(0x8a5a34,.3,30),pfr,0,0,-.12,.08);const pfb=mesh(new T.PlaneGeometry(2.6,3.1),B(0xf3dcb8),pfr,0,0,-.03,false);
const petals=[...Array(46)].map((_,i)=>{const m=mesh(new T.CircleGeometry(.075,10),B([0xffb3cd,0xffd9e6,0xffffff][i%3],{side:2}),S,0,0,0,false);return{m,x:rnd()*9-4.5,y:rnd()*7,z:rnd()*9-6,s:.5+rnd()*.7,r:rnd()*6}});
function drift(t,cx=0,cz=0,c=null){petals.forEach(p=>{p.m.visible=true;p.m.position.set(cx+p.x+.5*Math.sin(t+p.r),((p.y-t*p.s)%7+7)%7,cz+p.z);p.m.rotation.set(t*2+p.r,t+p.r,0);if(c)p.m.material.color.set(c[Math.floor(p.r)%c.length]);else p.m.material.color.set([0xffb3cd,0xffd9e6,0xffffff][Math.floor(p.r)%3])})}
let focus=8,K1=0;
function C(px,py,pz,tx,ty,tz,f=40,sh=0,t=0){cam.position.set(px+(sh+.014)*Math.sin(t*(sh?55:1.3)),py+(sh+.012)*Math.sin(t*(sh?67:1.7)+1),pz);cam.fov=f;cam.updateProjectionMatrix();cam.lookAt(tx,ty,tz);focus=Math.hypot(px-tx,py-ty,pz-tz)}
const wd=(i,q,n=0)=>{const w=L[i].words.filter(w=>w[0].toLowerCase().startsWith(q))[n];return w?w[1]:L[i].s};
const s=i=>L[i].s,e=i=>L[i].e;
// ---------- lens: soft backgrounds + zoom blur ----------
const rt=new T.WebGLRenderTarget(W,H,{samples:4,type:T.HalfFloatType});rt.depthTexture=new T.DepthTexture(W,H);const qw=W/4,qh=H/4,qa=new T.WebGLRenderTarget(qw,qh,{type:T.HalfFloatType}),qb=qa.clone();
const Q=new T.Scene(),qc=new T.OrthographicCamera(-1,1,1,-1,0,1),qm=new T.Mesh(new T.PlaneGeometry(2,2));qm.frustumCulled=false;Q.add(qm);const VS='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const DZ='uniform sampler2D d;uniform float fo,rg;float coc(vec2 p){float z=texture2D(d,p).x*2.-1.;float l=2.*.1*200./(200.1-z*199.9);return smoothstep(fo+2.,fo+2.+rg,l)*.95;}';
const un=()=>({c:{value:null},b:{value:null},d:{value:rt.depthTexture},fo:{value:8},rg:{value:9},dir:{value:new T.Vector2()},zb:{value:0}});
const mB=new T.ShaderMaterial({uniforms:un(),vertexShader:VS,fragmentShader:DZ+'varying vec2 v;uniform sampler2D c;uniform vec2 dir;void main(){vec3 s=vec3(0.);float w=0.;for(int i=-6;i<=6;i++){vec2 p=v+dir*float(i);float g=exp(-float(i*i)/14.)*(.02+coc(p));s+=texture2D(c,p).rgb*g;w+=g;}gl_FragColor=vec4(s/w,1.);}'});
const mC=new T.ShaderMaterial({uniforms:un(),vertexShader:VS,fragmentShader:DZ+'varying vec2 v;uniform sampler2D c,b;uniform float zb;vec3 G(vec2 p){return mix(texture2D(c,p).rgb,texture2D(b,p).rgb,coc(p));}void main(){vec3 k=G(v);if(zb>.004){for(int i=1;i<7;i++)k+=G(.5+(v-.5)*(1.-zb*float(i)/6.));k/=7.;}float l=dot(k,vec3(.3,.59,.11));k+=max(texture2D(b,v).rgb-.62,vec3(0.))*.75;k=mix(vec3(l),k,1.08);float mx=max(k.r,max(k.g,k.b));if(mx>.6){float n=.6+.4*(1.-exp(-(mx-.6)*1.1));k=mix(k*n/mx,vec3(n,n*.82,n*.42),.34*smoothstep(.9,3.,mx));}gl_FragColor=vec4(max(k,0.),1.);\n#include <colorspace_fragment>\n}'});
function shoot(){R.setRenderTarget(rt);R.render(S,cam);for(const m of[mB,mC]){m.uniforms.fo.value=focus;m.uniforms.rg.value=26}
 qm.material=mB;mB.uniforms.c.value=rt.texture;mB.uniforms.dir.value.set(1.5/qw,0);R.setRenderTarget(qa);R.render(Q,qc);mB.uniforms.c.value=qa.texture;mB.uniforms.dir.value.set(0,1.5/qh);R.setRenderTarget(qb);R.render(Q,qc);
 qm.material=mC;mC.uniforms.c.value=rt.texture;mC.uniforms.b.value=qb.texture;mC.uniforms.zb.value=K1*.09;R.setRenderTarget(null);R.render(Q,qc)}
// ---------- captions: big yellow, one word ----------
const caps=L.flatMap(l=>{const tk=l.text.split(' ');return tk.map((w,i)=>{const x=l.words[Math.min(i,l.words.length-1)];const q=w.replace(/[.,!]/g,'');return{w:q=='I'||/^(Noah|Tuesday|I'm)/.test(q)?q:q.toLowerCase(),s:x[1],e:x[2]}})});
caps[0].s=0;caps.forEach((c,i)=>c.e=Math.min(c.e+.4,caps[i+1]?caps[i+1].s:1e9));
function caption(t){const c=caps.find(c=>t>=c.s-.02&&t<c.e-.02);if(!c)return;const p=.9+.1*cl((t-c.s+.02)/.07);g2.save();g2.translate(W/2,1330);g2.scale(p,p);g2.font='900 104px Inter';g2.textAlign='center';g2.textBaseline='middle';g2.lineJoin='round';g2.shadowColor='rgba(0,0,0,.55)';g2.shadowBlur=14;g2.shadowOffsetY=6;g2.lineWidth=22;g2.strokeStyle='#0c0a0a';g2.strokeText(c.w,0,0);g2.shadowColor='transparent';g2.fillStyle='#ffe93b';g2.fillText(c.w,0,0);g2.restore()}
// looking through the glass of the jar
let GLS=0,DIM=0,FL=0;
function glass(k){g2.save();let q=g2.createRadialGradient(W/2,H/2,520,W/2,H/2,1130);q.addColorStop(0,'rgba(255,170,60,0)');q.addColorStop(.7,'rgba(255,150,50,.28)');q.addColorStop(1,'rgba(120,50,10,.85)');g2.globalAlpha=k;g2.fillStyle=q;g2.fillRect(0,0,W,H);
 for(const s of[0,1]){q=g2.createLinearGradient(s?W:0,0,s?W-150:150,0);q.addColorStop(0,'rgba(60,24,6,.75)');q.addColorStop(.35,'rgba(255,240,210,.5)');q.addColorStop(.55,'rgba(255,220,160,.12)');q.addColorStop(1,'rgba(255,220,160,0)');g2.fillStyle=q;g2.fillRect(0,0,W,H)}g2.globalAlpha=k*.55;g2.fillStyle='#fff';g2.beginPath();g2.roundRect(92,260,26,760,13);g2.fill();g2.globalAlpha=k*.3;g2.beginPath();g2.roundRect(136,300,10,420,5);g2.fill();g2.restore()}
function finish(){if(DIM){g2.save();g2.globalCompositeOperation='saturation';g2.globalAlpha=DIM;g2.fillStyle='#777';g2.fillRect(0,0,W,H);g2.globalCompositeOperation='source-over';g2.globalAlpha=DIM*.62;g2.fillStyle='#07060e';g2.fillRect(0,0,W,H);g2.restore()}if(GLS)glass(GLS);
 const q=g2.createRadialGradient(W/2,H/2-60,620,W/2,H/2,1220);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,'rgba(10,4,0,.42)');g2.fillStyle=q;g2.fillRect(0,0,W,H);if(FL>0){g2.fillStyle=`rgba(255,236,190,${cl(FL)})`;g2.fillRect(0,0,W,H)}}
let CARD=null;
function card(){const[a,b,u]=CARD,p=back(cl(u/.3));g2.save();g2.translate(W/2,520);g2.rotate(-.04+.02*Math.sin(u*3));g2.scale(p,p);g2.shadowColor='rgba(0,0,0,.45)';g2.shadowBlur=40;g2.shadowOffsetY=16;g2.fillStyle='#fffaf0';g2.beginPath();g2.roundRect(-240,-210,480,420,34);g2.fill();g2.shadowColor='transparent';g2.fillStyle='#e5383b';g2.beginPath();g2.roundRect(-240,-210,480,120,[34,34,0,0]);g2.fill();g2.fillStyle='#fff';g2.textAlign='center';g2.textBaseline='middle';g2.font='900 58px Inter';g2.fillText(a,0,-146);g2.fillStyle='#2a1a14';g2.font='900 190px Inter';g2.fillText(b,0,66);g2.restore()}
// ---------- scene helpers ----------
const G=100,BX=200,PX=300,WX=500;
const room=(k,w,L2='warm')=>{light(L2,k);const r={[G]:RG,[BX]:RB2,[PX]:RP}[k];setWin(r,w);if(k==G){lampL.intensity=L2=='room'?16:7;lampL.position.set(G-2.4,3.3,-1.5)}};
const sitGp=(p,t)=>put(gp,{x:G-.5,y:.62,z:-.62,sit:1,...p},t);                         // Grandpa in his armchair
const covered=(x,y,z,t,g=1,sc=1)=>{jar(0,{x,y,z,g:g*.35,s:sc},t);J[0].halo.material.opacity=.42;cloth.visible=true;cloth.position.set(x,y,z);cloth.scale.setScalar(sc)};
const RIDE=(x,z,t,w,p={},q={})=>{put(gp,{x,z,walk:w,amp:.36,lean:.16,aL:-.35,out:.1,hx:-.06,...p},t);const ry=p.ry??0,b=.03*Math.abs(Math.sin(w));put(tiny,{x:x-Math.sin(ry)*.40+Math.cos(ry)*.5,z:z-Math.cos(ry)*.40-Math.sin(ry)*.5,y:1.92+b,sit:1,ry,leg:1.25,knee:.5,spr:.62,aL:1.62,out:-.28,lean:.12,...q},t)};
const WALK2=(x,z,t,w,a={},b={})=>{put(gp,{x:x-.6,z,walk:w,amp:.36,aL:.12,oL:.26,aR:0,...a},t);put(noah,{x:x+.74,z,walk:w+.6,amp:.42,aR:.12,oR:.42,aL:0,...b},t)};
const SH=[
 // 0 the rule
 [0,(u,k,t)=>{light('dark',WX);C(WX+.15,2.15,4.6-.5*k,WX+.02,1.72,1.4,38,0,t);put(noah,{x:WX,z:1.4,...HOLD,face:'down|smile',hx:.2},t);hold(noah,0,{g:1.15,s:1.05},t,.2,.95);jars((i,j)=>.75,t)}],
 [wd(0,'keep')-.05,(u,k,t)=>{light('dark',WX);C(WX+.3*k,2.6+.5*k,10.6+.4*k,WX,3.6,0,52,0,t);put(noah,{x:WX,z:3.4,ry:PI,...HOLD,hx:-.2},t);hold(noah,0,{g:1},t,.2,.95);jars(()=>.95,t)}],
 // 1 one jar, one day, close the lid
 [s(1),(u,k,t)=>{light('warm',WX);jars(()=>.3,t);C(WX+.1,1.9,3.9-.3*k,WX,1.62,1.2,36,0,t);put(noah,{x:WX,z:.9,...HOLD,face:'open|smile',hx:.08},t);hold(noah,0,{g:0,lid:.35+.05*Math.sin(t*3),s:1.05},t,.2,.95)}],
 [wd(1,'pick')-.05,(u,k,t)=>{light('warm',WX);jars(()=>.25,t);C(WX,2.3,6.6-.4*k,WX,2.2,1,46,0,t);put(noah,{x:WX,z:.9,aR:2.0+.1*Math.sin(t*6),aL:.2,oR:.2,face:'up|grin',hy:-.3+.5*k},t);pol.forEach((m,i)=>{m.visible=true;m.position.set(WX+[-1.12,0,1.12][i%3]+.1*Math.sin(t+i),1.0+Math.floor(i/3)*1.12+.08*Math.sin(t*2+i)+(i%3==1?.35:0),-.05);m.rotation.set(0,0,.13*Math.sin(i*3+t*.6));m.scale.setScalar(.95)})}],
 [wd(1,'close')-.05,(u,k,t)=>{light('dark',WX);const v=wd(1,'lid')+.12-s(1)-(wd(1,'close')-.05-s(1)),q=ss(u,v-.22,v);jars(()=>.12,t);C(WX+.1,2.0,4.5-.5*k,WX,1.72,1.2,34,u>v&&u<v+.15?.03:0,t);put(noah,{x:WX,z:.8,...HOLD,face:u>v?'wide|grin':'down|flat',hx:.12},t);hold(noah,0,{g:.25+1.1*ss(u,v,v+.25)+.5*Math.exp(-Math.max(0,u-v)*4)*(u>v?1:0),lid:.42*(1-q),s:1.1,pic:null},t,.2,.95)}],
 // 2 every other day goes dark
 [s(2),(u,k,t)=>{light('dusk',WX);S.fog=null;const v=wd(2,'every')-s(2);jars(()=>.05,t);C(WX,2.35,7.4-.7*k,WX,2.35,.9,46,0,t);put(gma,{x:WX,z:.8,...HOLD,face:u>v?'side|wob':'up|smile',hy:.3*Math.sin(u*2)},t);hold(gma,0,{g:.9},t,.2,.95);pol.forEach((m,i)=>{const d=ss(u,v+i*.085,v+.18+i*.085);m.visible=d<.99;m.position.set(WX+[-1.12,0,1.12][i%3]+.1*Math.sin(t+i),1.0+Math.floor(i/3)*1.12+(i%3==1?.35:0)-d*.6,-.05);m.rotation.set(0,0,.13*Math.sin(i*3)+d*.8);m.scale.setScalar(.95*(1-.5*d));m.material.color.setScalar(1-d*.95)})}],
 [wd(2,'goes')-.03,(u,k,t)=>{light('dark',WX);hemi.intensity=.2;sun.intensity=.12;jars(()=>0,t);C(WX+.1,2.2,4.4-.25*k,WX,1.95,.9,38,0,t);put(gma,{x:WX,z:.8,...HOLD,face:'down|frown',hx:.2},t);hold(gma,0,{g:.8},t,.2,.95)}],
 // 3-4 the big stuff
 [s(3),(u,k,t)=>{light('dark',WX);jars(()=>.95,t);C(WX-2+2.2*k,3.6,4.6,WX-1.8+2.2*k,3.7,-.6,44,0,t)}],
 [s(4),(u,k,t)=>{room(PX,'day');C(PX+.55,2.75,4.0-.3*k,PX+.5,2.35,.2,38,0,t);put(teach,{x:PX+.5,z:0,...HOLD,face:'joy|grin',hz:.1*Math.sin(t*3)},t);hold(teach,0,{g:.9,pic:'wed',s:1.12},t,.34,.98)}],
 [wd(4,'neighbor')-.18,(u,k,t)=>{light('spring');C(.1,2.7,4.4-.4*k,0,2.3,.2,40,0,t);put(neigh,{x:0,z:0,...HOLD,face:'open|grin',hx:-.08,hz:.08*Math.sin(t*7)},t);hold(neigh,0,{g:.8,pic:'cash',s:1.12},t,.34,.98);drift(t*2.2,0,0,[0x6fcf7a,0x4fae5e,0xa9e8a0]);petals.forEach(p=>p.m.scale.set(2.6,1.5,1))}],
 // 5-6 Grandpa's secret
 [s(5),(u,k,t)=>{room(G,'day');C(G+.95,2.75,6.6-.5*k,G+.75,2.0,-.5,44,0,t);sitGp({face:'open|smile',ry:.15,hy:.3},t);covered(G+.95,1.3,-.35,t);put(noah,{x:G+2.0,z:-.1,ry:-.95,lean:.25+.08*Math.sin(t*3),face:'downL|o',hz:-.12,aL:.5},t);ch2.visible=false}],
 [wd(5,"he'd",0)-.05,(u,k,t)=>{room(G,'day','room');C(G+1.35,2.2,3.7-.3*k,G+1.4,1.9,-.5,38,0,t);covered(G+.95,1.3,-.35,t,1.4);const p=ss(u,.35,.8);put(noah,{x:G+2.15-.12*p,z:-.95,ry:-.7,lean:.2,aL:.0,aR:1.0+.35*p,oR:-.2,face:'downL|smile'},t);ch2.visible=false}],
 [s(6),(u,k,t)=>{room(G,'day');C(G-.1,2.75,2.5-.25*k,G-.42,2.5,-.6,37,0,t);sitGp({face:u>1.0?'joy|smile':'side|smile',ry:.12,hy:.22,hz:.06,who:'dad',aL:.35},t)}],
 // 7 the walk home
 [s(7),(u,k,t)=>{light('gold');const z=-3+u*.9;C(-.2,2.2,z+7.4,0,1.95,z,42,0,t);WALK2(0,z,t,u*6.4,{face:'open|smile',hy:.3},{face:'open|grin',hy:-.35,hx:-.1});drift(t,0,z,[0xe88a1e,0xd9541e,0xffc24a])}],
 [wd(7,'and')-.05,(u,k,t)=>{light('gold');const z=u*.7;C(-.15,2.7,z+6.2,.05,2.35,z,40,0,t);WALK2(0,z,t,u*6.4,{face:'joy|'+(Math.sin(t*9)>0?'o':'smile'),hz:.12*Math.sin(t*4.6)},{face:u>1.1?'joy|smile':'side|flat',hy:-.2,hz:-.05});hum(-.35,3.0,z+.5,t);drift(t,0,z,[0xe88a1e,0xd9541e,0xffc24a])}],
 [e(7)+.1,(u,k,t)=>{light('gold');const z=2-u*1.0;C(.2,2.3,z+6.6,0,2.2,z,42,0,t);WALK2(0,z,t,u*6.4,{ry:PI,x:.6,aR:.12,oR:.26,aL:0,oL:.05,hz:.1*Math.sin(t*4.6)},{ry:PI,x:-.74,aL:.12,oL:.42,aR:0,oR:.05,hz:.1*Math.sin(t*4.6)});hum(.6,3.0,z,t);drift(t,0,z,[0xe88a1e,0xd9541e,0xffc24a])}],
 // 8 lost
 [s(8),(u,k,t)=>{light('dusk');C(1.2-.9*k,2.7,7.4-.5*k,0,2.0,0,44,0,t);put(gp,{x:-.4,z:0,face:'side|wob',hy:.9*Math.sin(u*2.6),ry:.25*Math.sin(u*2),aL:.3},t);put(noah,{x:1.1,z:.2,ry:-.7,face:'sad|flat',hy:-.2,aR:1.0,oR:.1},t)}],
 [wd(8,'way')-.05,(u,k,t)=>{light('dusk');C(-.1,2.75,3.0-.3*k,0,2.6,0,38,0,t);put(gp,{x:0,z:0,face:u>.55?'sideL|wob':'side|wob',hy:.35-.7*ss(u,.4,.7),hx:-.03,aR:1.9,oR:-.35},t)}],
 // 9 street, song, Grandma
 [s(9),(u,k,t)=>{light('dusk');const v=wd(9,'street')-s(9);C(.1,2.5,7.4-.4*k,.05,2.75,0,42,0,t);ssign.visible=true;ssign.scale.setScalar(.86);ssign.position.set(.42,.4,-.2);ssT.material.opacity=1-ss(u,v-.25,v+.3);put(gp,{x:-1.05,z:.9,ry:PI-.55,hx:-.25,hy:0},t)}],
 [wd(9,'then',0)-.05,(u,k,t)=>{light('dusk');C(.15,2.7,3.6-.2*k,0,2.6,0,40,0,t);put(gp,{x:0,z:0,face:'down|wob',hx:.08,hz:.05},t);const v=ss(u,.4,1);hum(.35,2.6,.45,t,{fall:v*1.2,a:1-.5*v,c:v>.4?0x8d8aa8:0xffffff,s:.46})}],
 [wd(9,'then',1)-.05,(u,k,t)=>{light('warm',G);const v=wd(9,"grandma's")-wd(9,'then',1),d=ss(u,v+.2,v+.65);RG.visible=false;C(G,40.1,7.4-.6*k,G,40,0,40,0,t);pfr.visible=true;pfr.position.set(G,40,0);put(gma,{x:G,y:37.75,z:.25,face:'joy|smile'},t);gma.root.scale.set(.96,.96,.3);DIM=.9*d;FL=.0;gma.face.visible=d<.55}],
 // 10-11 thirteenth birthday
 [s(10),(u,k,t)=>{room(PX,'day');hat.visible=true;C(PX-.45,2.7,7.0-.5*k,PX-.5,2.75,-1,46,0,t);put(noah,{x:PX-.3,z:-.3,y:.22*Math.abs(Math.sin(t*8)),face:'joy|grin',aL:2.6+.2*Math.sin(t*14),out:.35},t);put(teach,{x:PX-2.3,z:-.6,ry:.4,face:'joy|grin',aL:1.4+.2*Math.sin(t*16),out:-.4},t);put(neigh,{x:PX+1.9,z:-.9,ry:-.3,face:'open|grin',aL:2.4},t);drift(t*1.6,PX,0,[0x4aa8ff,0xffb52e,0xff5f9e,0x55d07a])}],
 [wd(10,'ran')-.05,(u,k,t)=>{room(PX,'day');hat.visible=true;const q=ss(u,0,.55);C(PX+3.1,2.7,4.7-.3*k,PX+.35,2.1,-.2,42,0,t);put(gp,{x:PX+1.0,z:-.3,ry:-PI/2+.35,face:'side|flat',aL:.1},t);put(noah,{x:PX-2.2+2.38*q,z:-.3,ry:PI/2,walk:q<1?u*17:null,amp:.8,face:'joy|grin',aL:1.5,out:mix(.5,.05,q)},t)}],
 [wd(10,'looked')-.05,(u,k,t)=>{room(PX,'day');hat.visible=true;C(PX-.1,2.75,3.7-.3*k,PX-.05,2.4,-.4,40,0,t);put(gp,{x:PX+.1,z:-.6,face:'down|flat',hx:.18,hy:-.12},t);put(noah,{x:PX-.62,z:.25,ry:PI-.35,hx:-.4,aL:1.4,out:.05},t)}],
 [s(11),(u,k,t)=>{room(PX,'day','cold');C(PX,2.75,2.35-.3*k,PX,2.58,-.6,37,0,t);put(gp,{x:PX,z:-.6,face:'sad|wob',who:'dad',hx:.06,hz:.07},t)}],
 [e(11)-.12,(u,k,t)=>{room(PX,'day','cold');hat.visible=true;const q=ss(u,.1,.7);hat.rotation.z=-.35*q;C(PX+.05,2.05,2.5-.55*k,PX,1.98,-.2,35,0,t);put(noah,{x:PX,z:-.2,face:u>.55?'sad|wob|1':'wide|flat',hx:-.08+.12*q},t)}],
 // 12-13 heartbreak
 [s(12),(u,k,t)=>{room(BX,'snow','cold');setWin(RB2,'day');RB2.sky.color.set(0x4a5a9a);C(BX+.4,2.35,3.4-.35*k,BX+.1,1.95,-1,40,0,t);put(noah,{x:BX+.1,y:1.0,z:-.75,sit:1,face:'cry|sob|2',hx:.12+.03*Math.sin(t*13),lean:.12+.025*Math.sin(t*13),aL:.5},t)}],
 [s(13),(u,k,t)=>{room(G,'fall','room');C(G+.8,2.15,3.9-.35*k,G+.6,1.95,-.35,38,0,t);covered(G+.95,1.3,-.35,t,1.3);sitGp({face:'down|flat',ry:.1},t);ch2.visible=false}],
 [wd(13,'one',1)-.05,(u,k,t)=>{room(BX,'snow','cold');RB2.sky.color.set(0x6a7ab8);C(BX-.05,2.3,2.2-.3*k,BX+.1,2.2,-1,38,0,t);put(noah,{x:BX+.1,y:1.0,z:-.75,sit:1,face:'downL|wob|2',hx:.08,hy:-.1,hz:.06},t)}],
 // 14 empty chair, three seasons
 ...[['s14','day','warm'],['one','day','warm'],['two','fall','warm'],['whole','snow','room']].map(([a,w,l],i)=>[a=='s14'?s(14):wd(14,a)-.06,(u,k,t)=>{room(G,w,l);C(G+.5,2.75-.05*i,7.2-.4*i-.2*k,G+.38,2.0,-.7,44,0,t);sitGp({face:['side|smile','side|flat','side|frown','downR|frown'][i],ry:.2,hy:i<3?.55:.3,hx:i==3?.15:0,hz:i==3?.08:0},t);covered(G+.95,1.3,-.35,t,1)}]),
 // 15-16 the call
 [s(15),(u,k,t)=>{room(BX,'snow','cold');hemi.intensity=.45;phone.visible=true;const b=.02*Math.sin(t*90)*(Math.sin(t*9)>0?1:0);phone.position.set(BX+.75+b,1.75,-.1);phone.rotation.set(-.25,-.25,.06);JL[1].color.set(0x7a8cff);JL[1].intensity=7;JL[1].position.set(BX+.6,1.9,.5);C(BX+.55,2.15,2.7-.3*k,BX+.45,1.95,-.6,40,0,t);put(noah,{x:BX+.05,y:1.0,z:-.9,sit:1,ry:.2,face:'downR|flat',hx:.14,hy:.35,aL:1.2,oL:.0,aR:.4},t)}],
 [s(16),(u,k,t)=>{room(G,'snow','room');C(G+1.1,2.8,4.5-.3*k,G+.72,2.3,-.2,42,0,t);put(nurse,{x:G+1.2,z:.15,ry:-.15,face:'side|flat',who:'maya',hy:-.2,aL:2.35,oL:-.22,aR:.1},t);phone.visible=true;phone.position.set(G+1.78,2.62,.28);phone.rotation.set(0,1.2,.1);sitGp({...HOLD,face:'down|smile',hx:.2},t);hold(gp,0,{g:1,pic:null},t,.12,.95);tbl.visible=ch2.visible=false}],
 [wd(16,'you')-.05,(u,k,t)=>{room(G,'snow','room');C(G-.2,2.6,3.0-.45*k,G-.48,2.2,-.4,38,0,t);sitGp({...HOLD,face:'down|smile',hx:.22},t);hold(gp,0,{g:1.15},t,.16,.95);tbl.visible=ch2.visible=false}],
 // 17 through the snow
 [s(17),(u,k,t)=>{light('snow');const z=-9+u*4.6;flakes.upd(t*1.6,0,z);C(.9,1.7,z+5.6,.1,1.75,z,46,.012,t);put(noah,{x:0,z,walk:u*13,amp:.95,lean:.22,face:'sad|ajar',hx:-.12,aL:.2},t)}],
 [wd(17,'looked')-.25,(u,k,t)=>{room(G,'snow','room');hemi.intensity=.35;C(G+.0,2.0,3.0-1.25*k*k,G,1.72,.6,38,0,t);put(noah,{x:G,z:-.2,lean:.12,...HOLD,face:u>.5?'wide|o':'down|flat',hx:.16},t);hold(noah,0,{g:1+.6*k,s:1.1},t,.26,.98);FL=ss(k,.86,1);RG.visible=true;ch1.visible=ch2.visible=tbl.visible=false}],
 // 18 not the wedding
 [s(18),(u,k,t)=>{light('spring');const v=wd(18,'wedding')-s(18),d=ss(u,v+.15,v+.55);FL=.9*(1-ss(u,0,.25));GLS=1;DIM=.95*d;C(.1,2.65,5.2-.4*k,0,2.3,0,42,0,t);put(gpY,{x:-.62,z:0,ry:.35,hy:.2,face:'joy|smile',aL:.8,oL:-.1,aR:0},t);put(gmaY,{x:.62,z:0,ry:-.35,hy:-.2,face:'joy|grin',aR:.8,oR:-.1,aL:0},t);drift(t)}],
 [wd(18,'it',1)-.05,(u,k,t)=>{light('gold');const v=wd(18,"grandma")-wd(18,'it',1),d=ss(u,v+.05,v+.4);GLS=1;DIM=.95*d;C(.3,2.6,6.6-.4*k,0,2.2,0,42,0,t);put(gpY,{x:-1.0,z:0,ry:.9,face:'open|smile',aL:1.3,oL:0,aR:0,hx:.05},t);put(gmaY,{x:1.0,z:0,ry:-.9,face:'open|smile',hz:.1,aL:.2},t);drift(t)}],
 // 19-20 some random Tuesday
 [s(19),(u,k,t)=>{light('gold');GLS=1;const z=-7+u*2.6;C(1.3,1.9,3.6,0,1.45,z*.35-1,44,0,t);CARD=[ 'OCTOBER','Tue',u];BIKE(0,z,u,t)}],
 [s(20),(u,k,t)=>{light('gold');GLS=1;const z=-3.6+u*2.8;C(1.6,1.7,z+4.4,0,1.35,z,42,0,t);BIKE(.12*Math.sin(u*9),z,u,t,'joy|grin')}],
 [wd(20,'fell')-.1,(u,k,t)=>{light('gold');GLS=1;const q=ss(u,0,.22);C(.5,1.45,4.4-.3*k,.1,.85,0,42,u>.18&&u<.4?.06:0,t);bike.visible=true;bike.position.set(-.75,.28*q,-.55);bike.rotation.set(0,.9,PI/2*.92*q);put(tiny,{x:.35,z:.25,y:.5*(1-q),sit:1,leg:1.35,knee:.25,spr:.2,ry:-.15,face:q<1?'wide|o':'cry|sob|1',aL:.4,hx:.08,lean:-.05},t)}],
 [wd(20,'and',0)-.05,(u,k,t)=>{light('gold');GLS=1;const z=-1+u*.85;C(2.7,2.9,z+4.9,.22,2.45,z-.1,42,0,t);RIDE(0,z,t,u*6,{face:'joy|smile',hz:.05*Math.sin(t*4)},{face:u>.8?'joy|smile':'sad|flat|1',hz:.1,hy:.35});drift(t,0,z,[0xe88a1e,0xd9541e,0xffc24a])}],
 [wd(20,'humming')-.08,(u,k,t)=>{light('gold');GLS=1;const z=.4+u*.8;C(2.4-.2*k,3.1,z+3.5,.26,2.8,z-.1,40,0,t);RIDE(0,z,t,u*6,{face:'joy|'+(Math.sin(t*9)>0?'o':'smile'),hz:.1*Math.sin(t*4.6),hy:.1},{face:'joy|grin',hy:.35,hz:.1+.08*Math.sin(t*4.6)});hum(-.5,2.75,z+.5,t,{dx:-.4});drift(t,0,z,[0xe88a1e,0xd9541e,0xffc24a])}],
 [e(20)+.35,(u,k,t)=>{light('gold');GLS=1;const z=1.5-u*1.0;C(.2,2.0,z+6.9+.5*k,0,2.3,z,42,0,t);RIDE(0,z,t,u*6,{ry:PI},{ry:PI,hz:-.2});hum(.4,3.2,z,t);drift(t,0,z,[0xe88a1e,0xd9541e,0xffc24a])}],
 // 21-22 he kept me
 [s(21),(u,k,t)=>{room(G,'snow','room');hemi.intensity=.4;C(G+.1,1.85,3.3-.45*k,G,1.22,.7,38,0,t);put(noah,{x:G,z:-.2,...HOLD,face:'down|ajar',hx:.18},t);hold(noah,0,{g:1,pic:'carry',s:1.15},t,.22,1);ch1.visible=ch2.visible=tbl.visible=false}],
 [s(22),(u,k,t)=>{room(G,'snow','room');hemi.intensity=.4;const v=wd(22,'kept')-s(22);C(G+.02,2.1,2.35-.35*k,G,1.98,-.2,37,0,t);put(noah,{x:G,z:-.2,...HOLD,face:u>v+.1?'sad|smile|2':'wide|wob|1',hx:.04},t);hold(noah,0,{g:1.2,pic:'carry'},t,.0,.95);ch1.visible=ch2.visible=tbl.visible=false}],
 [e(22)+.12,(u,k,t)=>{room(G,'snow','room');C(G+.9,2.5,4.7-.4*k,G+.15,2.0,-.5,40,0,t);sitGp({face:'joy|smile',hy:.2,aL:.8,oL:.3,aR:.2},t);put(noah,{x:G+.72,z:-.05,ry:-2.0,lean:.28,aL:1.5,aR:1.4,out:.05,hx:.1,hz:-.15,face:'shut|smile|2'},t);jar(0,{x:G+1.75,y:1.3,z:-.75,g:1,pic:'carry'},t);tbl.position.x=1.75;tbl.position.z=-.75;ch2.visible=false}],
 // 23-24 who is it?
 [s(23),(u,k,t)=>{room(G,'snow','room');C(G+.5,2.75,5.5-.4*k,G+.3,2.15,-.4,42,0,t);sitGp({...HOLD,face:'down|smile',hx:.18},t);hold(gp,0,{g:1.05,pic:'carry',s:1.1},t,.18,.98);put(nurse,{x:G+1.25,z:-.05,ry:-.75,lean:.2,face:'downL|smile',aR:1.15+.05*Math.sin(t*5),oR:-.25,aL:.1},t);tbl.visible=ch2.visible=false}],
 [wd(23,'asks')-.08,(u,k,t)=>{room(G,'snow','room');C(G-.6,2.1,3.0-.4*k,G-.5,1.4,.4,37,0,t);sitGp({...HOLD,face:'down|flat',hx:.2},t);hold(gp,0,{g:1.15,pic:'carry',s:1.15},t,.24,.98);tbl.visible=ch2.visible=false}],
 [s(24),(u,k,t)=>{room(G,'snow','room');const v=wd(24,'but')-s(24);C(G-.42,2.55,2.2-.35*k,G-.5,2.4,-.5,37,0,t);sitGp({...HOLD,face:u>v+.45?'joy|smile|1':u>v?'open|smile|1':'down|flat',who:'dad',hx:u>v?.0:.12,hz:.07*ss(u,v,v+.3)},t);hold(gp,0,{g:1.1,pic:'carry'},t,-.02,.92);tbl.visible=ch2.visible=false}],
 [e(24)+.05,(u,k,t)=>{room(G,'snow','room');hemi.intensity=.42;JL[1].color.set(0xffb347);JL[1].intensity=9;JL[1].position.set(G-.5,1.8,1.4);C(G+.05,2.05,2.5-.45*k,G,1.98,-.2,36,0,t);put(noah,{x:G,z:-.2,face:u>.55?'joy|smile|2':'sad|wob|2',hx:.02,hz:-.06*ss(u,.4,.8)},t);ch1.visible=ch2.visible=tbl.visible=false}],
 // 25-27 now I walk him home
 [s(25),(u,k,t)=>{light('spring');const z=-2+u*.85;C(.3,2.3,z+7.0-.3*k,0,2.0,z,42,0,t);WALK2(0,z,t,u*6,{face:'open|smile',hy:-.1},{face:'open|smile',hy:-.3,hx:-.08});drift(t,0,z)}],
 [s(26),(u,k,t)=>{light('spring');const z=u*.6;C(.1,2.7,z+6.1-.3*k,.05,2.35,z,40,0,t);WALK2(0,z,t,u*5.4,{face:'side|ajar',hy:.5,hz:.08},{face:u>.7?'joy|smile':'up|smile',hy:-.45,hx:-.12});drift(t,0,z)}],
 [s(27),(u,k,t)=>{light('gold');const v=wd(27,'grabbed')-s(27),q=ss(u,v-.1,v+.12);C(.05,1.6,3.3-.2*k,.05,1.35,0,38,0,t);put(gp,{x:-.72,z:0,aL:.5*(1-q)+.1,oL:mix(-.05,.12,q),face:'open|smile'},t);put(noah,{x:1.0,z:.02,aR:.1,oR:mix(.1,.74,q)},t);drift(t)}],
 [wd(27,'and')-.05,(u,k,t)=>{light('gold');const v=wd(27,'humming')-wd(27,'and'),z=u*.35;C(0,2.7,z+6.0-.6*k,.05,2.35,z,39,0,t);WALK2(0,z,t,u*4,{face:'joy|'+(u>v-.1&&Math.sin(t*9)>0?'o':'smile'),hz:u>v-.1?.12*Math.sin(t*4.6):0},{face:u>v+.55?'joy|smile|2':u>v?'wide|o|1':'open|flat',hy:-.4,hx:-.12});if(u>v-.1)hum(-.35,3.0,z+.5,t);drift(t,0,z,[0xe88a1e,0xffc24a,0xffb3cd])}],
 [e(27)+.55,(u,k,t)=>{light('gold');const z=2-u*1.0;C(.2,2.0,z+6.9+.5*k,0,2.3,z,42,0,t);WALK2(0,z,t,u*6,{ry:PI,x:.6,aR:.12,oR:.26,aL:0,oL:.05,hz:.1*Math.sin(t*4.6)},{ry:PI,x:-.74,aL:.12,oL:.42,aR:0,oR:.05,hz:.1*Math.sin(t*4.6)});hum(.5,3.0,z,t);drift(t,0,z,[0xe88a1e,0xffc24a,0xffb3cd])}],
 // 28 my jar
 [s(28),(u,k,t)=>{room(BX,'snow','room');lampL.intensity=0;const v=wd(28,'closed')-s(28),q=ss(u,v-.05,v+.25);C(BX+.1,2.1,3.2-.4*k,BX,1.72,.6,38,u>v+.25&&u<v+.35?.02:0,t);put(noah,{x:BX,z:-.1,...HOLD,face:u>v+.25?'joy|smile|1':'down|smile',hx:.14},t);hold(noah,0,{g:.35+.85*ss(u,v+.2,v+.5)+.8*Math.exp(-Math.max(0,u-v-.25)*4)*(u>v+.25?1:0),lid:.4*(1-q),pic:'walk',s:1.12},t,.24,.98)}],
 [e(28)+.05,(u,k,t)=>{room(BX,'snow','room');lampL.intensity=0;C(BX+2.6,2.3,3.0+.35*k,BX+2.6,2.02,-.5,38,0,t);jar(0,{s:.88,x:BX+2.22,y:1.56,z:-.5,g:1.05,pic:'carry'},t);jar(1,{s:.88,x:BX+2.98,y:1.56,z:-.5,g:1.05,pic:'walk'},t)}],
];
function BIKE(x,z,u,t,f='open|smile'){bike.visible=true;bike.position.set(x,0,z);bike.rotation.set(0,0,.07*Math.sin(u*9));put(tiny,{x,z:z-.26,y:.86,sit:1,leg:1.0+.35*Math.sin(u*10),knee:.7,aL:1.05,out:-.02,lean:.1,face:f,rz:.07*Math.sin(u*9)},t);tiny.legs.forEach((l,i)=>{l.a.rotation.x=-1.05+(i?1:-1)*.35*Math.sin(u*10);l.a.rotation.z=i?-.2:.2})}
SH.forEach((q,i)=>{if(i&&q[0]<=SH[i-1][0])console.log('ERR order',i,q[0],SH[i-1][0])});
window.frame=t=>{let i=SH.length-1;while(i>0&&t<SH[i][0]-.02)i--;const a=i?SH[i][0]-.02:0,b=i<SH.length-1?SH[i+1][0]-.02:TOTAL;
 ALL.forEach(c=>{c.root.visible=false;c.face.visible=true;c.root.scale.setScalar(c.o.s??1)});J.forEach(j=>j.g.visible=false);JL.forEach(l=>{l.intensity=0;l.color.set(0xffb347)});lampL.intensity=0;[cloth,phone,bike,ssign,pfr,hat,...pol,...notes,...petals.map(p=>p.m)].forEach(o=>o.visible=false);petals.forEach(p=>p.m.scale.setScalar(1));pol.forEach(m=>m.material.color.set(0xffffff));hat.rotation.z=0;ch1.visible=ch2.visible=tbl.visible=true;tbl.position.set(.95,0,-.35);[RG,RB2,RP].forEach(r=>{r.visible=true;r.sky.color.set(0xffffff)});GLS=DIM=FL=0;CARD=null;K1=0;
 SH[i][1](t-a,cl((t-a)/(b-a)),t);const x=cam.position.x;town.visible=x<50;RG.visible=RG.visible&&x>50&&x<150;RB2.visible=x>150&&x<250;RP.visible=x>250&&x<350;wall.visible=x>450;if(!town.visible)flakes.visible=false;
 shoot();g2.drawImage(R.domElement,0,0);finish();if(CARD)card();caption(t);return out.toDataURL('image/jpeg',.93).slice(23)};
window.shots=SH.map((x,i)=>[Math.max(0,x[0]),i<SH.length-1?SH[i+1][0]:TOTAL]);window.ready=true;
