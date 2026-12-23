import * as T from 'three';
import {RoundedBoxGeometry as RB} from 'rb';
const W=1080,H=1920,PI=Math.PI;
const TM=await (await fetch('timing.json')).json(), L=TM.lines, TOTAL=TM.total;
const out=document.getElementById('out');out.width=W;out.height=H;const g2=out.getContext('2d');
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;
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

// ---------- faces ----------
const FC={};
function face(kind){return FC[kind]??=tex(256,256,(g)=>{
 const [e,m]=kind.split('|');g.lineCap='round';g.lineJoin='round';const K='#17121a';
 const eye=(x)=>{g.strokeStyle=K;g.fillStyle=K;const d=x<128?1:-1;
  if(e=='blink'){g.lineWidth=8;g.beginPath();g.moveTo(x-14,122);g.lineTo(x+14,122);g.stroke();return}
  if(e=='joy'){g.lineWidth=9;g.beginPath();g.arc(x,130,17,PI+.25,-.25);g.stroke();return}
  if(e=='shut'){g.lineWidth=9;g.beginPath();g.moveTo(x-15*d,106);g.lineTo(x+14*d,121);g.lineTo(x-15*d,136);g.stroke();return}
  const w=e=='wide'?17:13,h=e=='wide'?24:18,dx=e=='side'?14:e=='sideL'?-14:0,dy=e=='up'?-12:0;
  g.beginPath();g.ellipse(x+dx,120+dy,w,h,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x+dx+4,112+dy,e=='wide'?6.5:4.5,0,7);g.fill()};
 eye(84);eye(172);g.strokeStyle=K;g.lineWidth=9;const br=(a,b)=>{g.beginPath();g.moveTo(62,a);g.lineTo(102,b);g.moveTo(194,a);g.lineTo(154,b);g.stroke()};
 if(e=='wide')br(82,74);else if(e=='sad')br(98,82);else if(e=='angry')br(84,100);
 g.fillStyle='#5b1620';g.strokeStyle=K;g.lineWidth=8;g.beginPath();
 if(m=='smile'){g.arc(128,160,22,.35,PI-.35);g.stroke()}
 else if(m=='grin'){g.arc(128,164,29,0,PI);g.closePath();g.fill();g.fillStyle='#ef6a78';g.beginPath();g.ellipse(128,185,15,7,0,0,7);g.fill()}
 else if(m=='flat'){g.moveTo(110,178);g.lineTo(146,178);g.stroke()}
 else if(m=='frown'){g.arc(128,198,22,PI+.45,-.45);g.stroke()}
 else if(m=='o'){g.ellipse(128,180,13,16,0,0,7);g.fill()}
 else if(m=='scream'){g.ellipse(128,186,23,27,0,0,7);g.fill();g.fillStyle='#ef6a78';g.beginPath();g.ellipse(128,201,14,8,0,0,7);g.fill()}
 else if(m=='wob'){g.moveTo(104,180);for(let i=1;i<=6;i++)g.lineTo(104+i*8,180+(i%2?-5:5));g.stroke()}
})}
const LIP={n:0};
function speaking(who,t){for(const l of L)if(l.who==who&&t>=l.s&&t<=l.e)return Math.sin(t*24)+Math.sin(t*37)>-.2;return false}

// ---------- characters (original blocky people) ----------
const ALL=[];
const headG=(()=>{const p=[[0,0]],R0=.4,b=.14,h=.76;for(let i=0;i<=8;i++){const a=-PI/2+i/8*PI/2;p.push([R0-b+b*Math.cos(a),b+b*Math.sin(a)])}for(let i=0;i<=8;i++){const a=i/8*PI/2;p.push([R0-b+b*Math.cos(a),h-b+b*Math.sin(a)])}p.push([0,h]);return new T.LatheGeometry(p.map(q=>new T.Vector2(...q)),36)})();
const faceG=new T.CylinderGeometry(.408,.408,.74,24,1,true,-.95,1.9),capG=(()=>{const p=[[.445,0]];for(let i=0;i<=10;i++){const a=i/10*PI/2;p.push([.25+.2*Math.cos(a),.12+.2*Math.sin(a)])}p.push([0,.33]);return new T.LatheGeometry(p.map(q=>new T.Vector2(...q)),36)})(),backG=new T.CylinderGeometry(.445,.43,.46,24,1,true,PI*.55,PI*.9);
function person(o){
 const c={o,L:o.L??.55,id:ALL.length},r=c.root=new T.Group();S.add(r);
 const sk=M(o.skin??0xf2c199),sh=M(o.shirt),pt=M(o.pants??0x34405e),hr=M(o.hair??0x3a2416),shoe=M(o.shoe??0x222230);
 const hips=c.hips=new T.Group();r.add(hips);const up=c.up=new T.Group();hips.add(up);
 box(.96,.98,.56,sh,up,0,.475,0,.17);
 if(0)box(.98,.2,.58,M(o.stripe),up,0,.5,0,.09);
 if(o.num){const p=mesh(new T.PlaneGeometry(.6,.6),new T.MeshLambertMaterial({map:tex(128,128,g=>{g.fillStyle='#fff';g.font='900 96px Inter';g.textAlign='center';g.fillText(o.num,64,98)}),transparent:true}),up,0,.52,.286,false)}
 const hd=c.head=new T.Group();hd.position.y=.97;up.add(hd);
 mesh(headG,sk,hd,0,.02,0);if(o.hood){const t=mesh(new T.TorusGeometry(.36,.12,10,24),sh,up,0,.98,-.03);t.rotation.x=PI/2-.12;for(const x of[-.13,.13]){box(.045,.34,.04,M(0xffffff),up,x,.7,.285,.018)}box(.5,.24,.06,M(o.hood),up,0,.24,.27,.03)}
 c.face=mesh(faceG,new T.MeshBasicMaterial({transparent:true}),hd,0,.4,0,false);c.face.receiveShadow=false;
 const h=c.hair=new T.Group();h.position.y=.55;hd.add(h);
 const st=o.style??'short';const part=(g,x,y,z,sx=1,sy=1,sz=1)=>{const k=mesh(g,hr,h,x,y,z);k.scale.set(sx,sy,sz);return k};hr.side=2;
 if(st!='bald'){part(capG,0,-.02,-.01);part(backG,0,-.2,0)}
 if(st=='tall')part(new T.SphereGeometry(.47,26,18),0,.42,-.02,1,1.1,.95);
 if(st=='spiky')for(const[x,z,a]of[[-.27,.16,.45],[0,.22,0],[.27,.16,-.45],[-.17,-.12,.3],[.17,-.12,-.3]]){const k=part(new T.ConeGeometry(.17,.42,10),x,.33,z);k.rotation.z=a;k.rotation.x=.2}
 if(st=='bun')part(new T.SphereGeometry(.21,18,14),0,.42,-.12);
 if(st=='long'){part(new T.CylinderGeometry(.46,.5,.95,26,1,true,PI*.42,PI*1.16),0,-.42,-.01)}
 if(o.hat){const b=M(0x1d1a26);h.position.y=.68;box(1.15,.09,1.1,b,h,0,.15,0,.04);const k=mesh(new T.CylinderGeometry(.4,.38,.55,20),b,h,0,.46,0);mesh(new T.CylinderGeometry(.4,.4,.13,20),M(0xf0b429),h,0,.27,0)}
 const limb=(p,x,y,w,len,m1,m2)=>{const a=new T.Group();a.position.set(x,y,0);p.add(a);box(w,len,w,m1,a,0,-len/2+.05,0,.15);box(w*.93,.32,w*.93,m2,a,0,-len+.02,0,.14);return a};
 c.aL=limb(up,.68,.86,.4,.8,sh,sk);c.aR=limb(up,-.68,.86,.4,.8,sh,sk);
 c.legs=[.235,-.235].map(x=>{const a=new T.Group();a.position.x=x;hips.add(a);box(.45,c.L+.1,.5,pt,a,0,-c.L/2,0,.13);const k=new T.Group();k.position.y=-c.L;a.add(k);box(.44,c.L+.04,.49,pt,k,0,-c.L/2+.02,0,.12);box(.47,.24,.62,shoe,k,0,-c.L+.12,.06,.1);return{a,k}});
 if(o.skirt){c.skirt=mesh(new T.CylinderGeometry(.44,.66,.62,4,1),M(o.skirt),hips,0,-.2,0);c.skirt.rotation.y=PI/4;}
 r.scale.setScalar(o.s??1);ALL.push(c);r.visible=false;return c}
// p: x,z,y,ry,crouch(rad),kneel,walk(phase),aL,aR(arm raise fwd rad),out(arm spread),face,lean,hx,hy,lie
function put(c,p={},t=0){const r=c.root;r.visible=true;r.position.set(p.x??0,p.y??0,p.z??0);r.rotation.set(p.lie?-PI/2:0,p.ry??0,p.rz??0);
 const lg=c.L;let a=p.crouch??0;const w=p.walk!=null?Math.sin(p.walk)*(p.amp??.6):0;
 if(p.kneel){c.hips.position.y=lg+.2;c.legs.forEach((l,i)=>{l.a.rotation.x=(i?1:-1)*w*.5;l.k.rotation.x=PI/2})}
 else{c.hips.position.y=2*lg*Math.cos(a);c.legs.forEach((l,i)=>{l.a.rotation.x=-a+(i?1:-1)*w;l.k.rotation.x=2*a+(p.walk!=null?Math.max(0,(i?-1:1)*Math.cos(p.walk))*.5:0);if(p.dangle!=null){l.a.rotation.x=Math.sin(t*9+i*2.4)*.55;l.k.rotation.x=.3+.3*Math.sin(t*11+i)}})}
 if(p.sit){c.hips.position.y=.23;c.hips.position.z=0}
 c.up.rotation.x=p.lean??0;c.up.rotation.z=Math.sin(t*2+c.id)*.012;
 c.aL.rotation.set(-(p.aL??0)-w*.8+(p.aL?0:.03*Math.sin(t*2.1+c.id)),0,(p.out??.06));c.aR.rotation.set(-(p.aR??p.aL??0)+w*.8,0,-(p.out??.06));
 c.head.rotation.set(p.hx??0,p.hy??0,p.hz??0);c.hair.scale.y=p.hs??1;
 let[e,m]=(p.face??'open|smile').split('|');const bl=(t*.31+c.id*.37)%1;if(bl<.035&&e!='shut'&&e!='wide'&&e!='joy'&&!p.nb)e='blink';
 if(p.who&&speaking(p.who,t))m=m=='frown'||m=='wob'||m=='scream'?'scream':'o';
 c.face.material.map=face(e+'|'+m);c.face.material.needsUpdate=true}
const skins=[0xf2c199,0xc98a5b,0x8a5a3a,0xffd9b8,0x6e452c,0xe3a878];
const theoS=person({shirt:0xffc93c,pants:0x3566c9,hair:0x5b341b,style:'spiky',hood:0xe0a81f,L:.36,s:.86,shoe:0xe5383b});
const theoT=person({shirt:0xffc93c,pants:0x3566c9,hair:0x5b341b,style:'spiky',hood:0xe0a81f,L:.86,s:.92,shoe:0xe5383b});
const mom=person({shirt:0xd94f8a,pants:0x4a3f8f,hair:0x5b341b,style:'long',L:1.12});
const mayor=person({shirt:0xf5f0e6,pants:0x4b2a78,hair:0xcfcfd6,hat:1,L:1.45,skin:0xf0b89a});
const victim=person({shirt:0x2fa66b,pants:0x4d3b2f,hair:0x1c1410,style:'tall',L:.78,skin:skins[1]});
const cols=[0x3fa7f5,0xf25f4c,0x7a5cf0,0x2cb67d,0xff9f1c,0x13b5b1,0xe85d9b,0x8d99ae,0xb5e048,0xef476f];
const styles=['short','bun','spiky','long','short','bald','bun','short','long','spiky'],hairs=[0x2b1b12,0xc9822b,0x1c1410,0x8c3b1b,0xe0b04f,0,0x3a2416,0x555555,0x1c1410,0xa8481f];
const folk=cols.map((c,i)=>person({shirt:c,pants:[0x34405e,0x5a4632,0x2d2d3a][i%3],hair:hairs[i],style:styles[i],skin:skins[i%6],L:.5+.012*i,stripe:i%4==0?0xffffff:null}));
const team=[0,1,2,3].map(i=>person({shirt:0xf26419,pants:0xf26419,hair:hairs[i],style:i==1?'bald':'short',skin:skins[(i*2+1)%6],L:.95,num:''+[7,23,11,4][i]}));
const barber=person({shirt:0xffffff,pants:0x222222,hair:0x1c1410,L:.5,skin:skins[2]});
const poof=person({shirt:0x7a5cf0,pants:0x333333,hair:0xd2691e,style:'tall',L:.5});
// mayor robe
const robe=new T.Group();S.add(robe);{const a=M(0xa3142b,{side:2});mesh(new T.CylinderGeometry(.62,1.12,2.45,28,1,true),a,robe,0,1.225,0);const f=M(0xfff6e6);const t1=mesh(new T.TorusGeometry(1.1,.13,10,32),f,robe,0,.12,0);t1.rotation.x=PI/2;const t2=mesh(new T.TorusGeometry(.6,.14,10,28),f,robe,0,2.42,0);t2.rotation.x=PI/2;box(.24,2.3,.1,f,robe,0,1.22,.9,.04).rotation.x=-.2}
const chain=mesh(new T.TorusGeometry(.33,.05,8,24),M(0xf0b429,{emissive:0x604000}),mayor.up,0,.72,.22);chain.rotation.x=-.25;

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
{const w=M(0xe9dcc3);box(5,13,4,w,town,0,6.5,-42,.15);box(5.8,.6,4.8,M(0x8a5a44),town,0,13.2,-42,.1);const k=mesh(new T.ConeGeometry(3.6,4,4),M(0x7c2f3e),town,0,15.4,-42);k.rotation.y=PI/4}
const clock=mesh(new T.CircleGeometry(1.9,40),B(0xffffff,{map:tex(256,256,g=>{g.fillStyle='#fffbe8';g.fillRect(0,0,256,256);g.strokeStyle='#222';g.lineWidth=12;g.beginPath();g.arc(128,128,118,0,7);g.stroke();for(let i=0;i<12;i++){const a=i*PI/6;g.lineWidth=8;g.beginPath();g.moveTo(128+92*Math.sin(a),128-92*Math.cos(a));g.lineTo(128+106*Math.sin(a),128-106*Math.cos(a));g.stroke()}g.lineWidth=16;g.lineCap='round';g.beginPath();g.moveTo(128,128);g.lineTo(128+58*Math.sin(4*PI/3),128-58*Math.cos(4*PI/3));g.stroke();g.lineWidth=10;g.beginPath();g.moveTo(128,128);g.lineTo(128,40);g.stroke()})}),town,0,10.6,-39.95,false);
// rule sign
const sign=new T.Group();town.add(sign);box(.2,3,.2,M(0x8a8f99),sign,-1,1.5,-.1,.03);box(.2,3,.2,M(0x8a8f99),sign,1,1.5,-.1,.03);
box(3.1,2,.16,M(0xffffff),sign,0,3,0,.08);mesh(new T.PlaneGeometry(2.9,1.8),B(0xffffff,{map:tex(580,360,g=>{g.fillStyle='#c81d2d';g.fillRect(0,0,580,360);g.fillStyle='#fff';g.textAlign='center';g.font='900 54px Inter';g.fillText('TOWN RULE #1',290,78);g.fillRect(40,100,500,7);g.font='900 74px Inter';g.fillText('DO NOT BE',290,200);g.fillText('THE TALLEST',290,290)})}),sign,0,3,.09,false);
// siren pole
const siren=new T.Group();town.add(siren);siren.position.set(3.6,0,-3);box(.24,7,.24,M(0x777d88),siren,0,3.5,0,.04);const horns=new T.Group();horns.position.y=7;siren.add(horns);for(const a of[0,1,2,3]){const h=mesh(new T.CylinderGeometry(.55,.16,.9,16,1,true),M(0xffb703,{side:2,emissive:0x5a3200}),horns,Math.sin(a*PI/2)*.55,0,Math.cos(a*PI/2)*.55);h.rotation.set(PI/2,0,-a*PI/2,'YXZ');h.rotation.y=a*PI/2;h.rotation.z=0}
const bulb=mesh(new T.SphereGeometry(.33,16,12),B(0xff2222),siren,0,7.6,0,false);
// scanner eye
const eye=new T.Group();S.add(eye);mesh(new T.SphereGeometry(.95,28,20),M(0x3a3f4d),eye);for(const s of[-1,1])box(.3,1.5,.9,M(0x272b36),eye,s*.98,0,0,.1);
const ring=mesh(new T.TorusGeometry(.6,.13,12,32),M(0x99a1b3),eye,0,0,.72);const lens=mesh(new T.CircleGeometry(.56,30),B(0xff1e1e),eye,0,0,.86,false);const pup=mesh(new T.CircleGeometry(.2,20),B(0xffffff),eye,0,0,.88,false);
const beam=new T.Mesh(new T.CylinderGeometry(.35,1.25,1,32,1,true),new T.MeshBasicMaterial({color:0xff2a2a,transparent:true,opacity:.26,side:2,depthWrite:false,blending:T.AdditiveBlending}));S.add(beam);
const pool=new T.Mesh(new T.RingGeometry(1.05,1.25,40),B(0xff4040,{transparent:true,opacity:.8}));pool.rotation.x=-PI/2;S.add(pool);
// claw
const claw=new T.Group();S.add(claw);const cm=M(0x8e97a8),cy=M(0xffb703);mesh(new T.CylinderGeometry(.09,.09,30,8),M(0x30343f),claw,0,16,0);mesh(new T.CylinderGeometry(.5,.62,.6,20),cy,claw,0,1,0);mesh(new T.CylinderGeometry(.64,.64,.14,20),M(0x22252e),claw,0,.75,0);
const prongs=[0,1,2,3].map(i=>{const y=new T.Group();y.rotation.y=i*PI/2+PI/4;claw.add(y);const p=new T.Group();p.position.set(0,.8,.4);y.add(p);const a=box(.2,1.15,.2,cm,p,0,-.35,.3,.05);a.rotation.x=-.65;const b=box(.2,1.15,.2,cm,p,0,-1.2,.42,.05);b.rotation.x=.32;return p});
function setClaw(x,y,z,op){claw.visible=true;claw.position.set(x,y,z);prongs.forEach(p=>p.rotation.x=-op*.75)}
// hole
const hole=new T.Group();S.add(hole);{const d=mesh(new T.CircleGeometry(.95,28),B(0x120c0a),hole,0,.012,0,false);d.rotation.x=-PI/2;for(let i=0;i<16;i++){const a=i/16*2*PI;const k=box(.34+.2*rnd(),.2+.14*rnd(),.34,M(i%2?0x6e4a2f:0x59606e),hole,Math.sin(a)*1.05,.06,Math.cos(a)*1.05,.05);k.rotation.y=a}box(1.3,.7,1.1,M(0x6e4a2f),hole,1.9,.2,-1.2,.3)}
const shovel=new T.Group();hole.add(shovel);box(.09,1.6,.09,M(0xb5793f),shovel,0,1,0,.03);box(.4,.5,.07,M(0x9aa3b2),shovel,0,.15,0,.05);shovel.position.set(1.8,.4,-.9);shovel.rotation.z=-.25;
// bedroom
const room=new T.Group();S.add(room);room.position.set(200,0,0);box(9,.2,12,M(0xb98656),room,0,-.1,0,0);box(9,8,.2,M(0x8ecae6),room,0,4,-4,0);for(const s of[-1,1])box(.2,8,12,M(0x7db9d6),room,s*4,4,0,0);
box(2,.5,2.6,M(0x9c6137),room,0,.35,-2.3,.08);box(1.9,.3,2.5,M(0xffffff),room,0,.7,-2.3,.12);box(2.1,1.6,.2,M(0x7d4c2a),room,0,.9,-3.6,.08);box(1.3,.24,.6,M(0xf5f5ff),room,0,.92,-3.05,.1);
const blanket=box(1.8,.62,.95,M(0xe5533d),room,0,1.02,-1.55,.2);
box(1.7,1.9,.1,M(0xffffff),room,2.1,4.2,-3.88,.04);box(1.45,1.65,.12,B(0xfff3b0),room,2.1,4.2,-3.86,.02);
mesh(new T.PlaneGeometry(2.9,.9),B(0xffffff,{map:tex(580,180,g=>{g.fillStyle='#ffd166';g.fillRect(0,0,580,180);g.fillStyle='#c81d2d';g.font='900 78px Inter';g.textAlign='center';g.fillText('HAPPY 13th!',290,118)})}),room,-.55,4.35,-3.87,false);
for(const[i,c]of[0xef476f,0x06d6a0,0x118ab2].entries()){const b=mesh(new T.SphereGeometry(.42,18,14),M(c),room,-2.7+i*.65,2.8+(i%2)*.55,-3.2);b.scale.y=1.2;mesh(new T.CylinderGeometry(.012,.012,2,4),M(0xffffff),room,-2.7+i*.65,1.3+(i%2)*.55,-3.2)}
box(1,1.2,.9,M(0x8a5a34),room,-2.2,.6,-3.2,.06);
// barber / court
const shop=new T.Group();S.add(shop);shop.position.set(300,0,0);box(12,.2,12,M(0xe8e8ee),shop,0,-.1,0,0);box(12,9,.2,M(0x9fd8cb),shop,0,4,-3,0);box(2.6,2.8,.12,M(0xffffff),shop,0,3.3,-2.86,.06);box(2.3,2.5,.14,B(0xcdeefc),shop,0,3.3,-2.84,.04);for(let i=0;i<8;i++)box(.5,.32,.5,M([0xe5383b,0xffffff,0x2b59c3][i%3]),shop,-2.1,1.4+i*.32,-2.4,.04);
box(1.2,.35,1.1,M(0xc1121f),shop,0,.45,0,.12);box(1.2,1.3,.25,M(0xc1121f),shop,0,1.1,-.55,.1);mesh(new T.CylinderGeometry(.25,.5,.4,16),M(0x999999),shop,0,.15,0);
const clip=new T.Group();S.add(clip);box(.2,.2,.62,M(0x222831),clip,0,0,0,.05);box(.26,.07,.14,M(0xdddddd),clip,0,0,.36,.02);
const tufts=[...Array(16)].map((_,i)=>({m:box(.2,.16,.2,M(0xd2691e),S,0,0,0,.05),vx:(rnd()-.5)*3.4,vz:rnd()*2,vy:1+rnd()*3,d:rnd()*.8}));
const court=new T.Group();S.add(court);court.position.set(400,0,0);box(16,.2,26,M(0xd9914e),court,0,-.1,-4,0);for(const x of[-3.5,3.5])box(.12,.02,20,M(0xffffff),court,x,.01,-4,0);{const c=mesh(new T.TorusGeometry(2,.06,6,48),M(0xffffff),court,0,.01,0);c.rotation.x=PI/2}
box(16,11,.2,M(0x5b8fb9),court,0,5,-10,0);box(.3,5,.3,M(0x444444),court,0,2.5,-8.6,.04);box(3,2,.14,M(0xffffff),court,0,5.6,-8.3,.05);box(1.1,.8,.16,M(0xe5383b),court,0,5.4,-8.28,0);const hoop=mesh(new T.TorusGeometry(.5,.06,8,28),M(0xff6b00),court,0,4.8,-7.6);hoop.rotation.x=PI/2;
const ball=mesh(new T.SphereGeometry(.34,24,18),M(0xe8702a),court);const bl2=mesh(new T.TorusGeometry(.345,.015,6,30),M(0x222222),ball);const bl3=mesh(new T.TorusGeometry(.345,.015,6,30),M(0x222222),ball);bl3.rotation.y=PI/2;
// confetti
const conf=[...Array(150)].map((_,i)=>{const m=mesh(new T.PlaneGeometry(.16,.24),B(cols[i%10],{side:2}),S,0,0,0,false);return{m,x:(rnd()-.5)*8,z:-7+rnd()*10,y:rnd()*9,s:1+rnd()*1.4,r:rnd()*6}});
// sky + lights
const skyT=(a,b,c,st)=>tex(64*4,512,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,a);q.addColorStop(.6,b);q.addColorStop(1,c);g.fillStyle=q;g.fillRect(0,0,w,h);if(st){g.fillStyle='#fff';for(let i=0;i<70;i++){g.globalAlpha=.3+.6*rnd();g.fillRect(rnd()*w,rnd()*h*.55,1,1.6)}}});
const SK={day:skyT('#3a9bf0','#9fdcff','#e6f7ff'),night:skyT('#1c2747','#2c3b68','#46558a',1),in:skyT('#8ecae6','#8ecae6','#8ecae6')};
const hemi=new T.HemisphereLight(0xffffff,0x88a077,1.6);S.add(hemi);const sun=new T.DirectionalLight(0xfff0d0,2.4);S.add(sun,sun.target);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-11,right:11,top:14,bottom:-11,near:1,far:60});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;
const pl=[0xff4fa0,0x3fd0ff,0xffc040].map(c=>{const l=new T.PointLight(c,0,16,1.1);S.add(l);return l});
const red=new T.SpotLight(0xff2020,0,40,.22,.35,0);S.add(red,red.target);
function env(k,cx=0,cz=0,pt=null){const pty=k=='party';if(pty)k='night';pl.forEach((l,i)=>{l.intensity=pty?26*(.6+.4*Math.sin((pt??0)*7+i*2.1)):0;l.position.set(Math.sin((pt??0)*2.2+i*2.1)*3.4,3.6,1.2+Math.cos((pt??0)*1.7+i*2.1)*2.4)});const n=k=='night';S.background=SK[k];S.fog=k=='in'?null:new T.Fog(n?0x34447a:0xbfe6ff,n?16:28,n?62:90);hemi.color.set(n?0xd6c8ea:0xffffff);hemi.groundColor.set(n?0x5a4260:0x9aa77f);hemi.intensity=n?1.5:1.9;sun.color.set(n?0xffdcc0:0xfff0d0);sun.intensity=n?1.5:2.3;sun.position.set(cx+6,16,cz+11);sun.target.position.set(cx,0,cz);winM.emissive.set(n?0xffc94d:0);winM.color.set(n?0xffd97a:0xbfe6ff);bulb.visible=n;}
let focus=8;const ROT=new Set([3,6,9,10,11,23,24]),NEAR=new Set([16,21]);let SHI=0,U=0,K1=0,mid=9;
function C(px,py,pz,tx,ty,tz,f=50,sh=0,t=0){let dx=px-tx,dy=py-ty,dz=pz-tz;const two=mid>0&&U>=mid;
 if(two&&ROT.has(SHI)){const a=(SHI%2?.34:-.34);[dx,dz]=[(dx*Math.cos(a)+dz*Math.sin(a))*.74,(dz*Math.cos(a)-dx*Math.sin(a))*.74];dy*=.6}
 else if(two&&NEAR.has(SHI)){dx*=.8;dy*=.8;dz*=.8}
 const lu=two?U-mid:U,z=1-.045*Math.min(lu,2.2)+.10*Math.exp(-lu*11);dx*=z;dy*=z;dz*=z;
 cam.position.set(tx+dx+(sh+.012)*Math.sin(t*(sh?61:1.9)),ty+dy+(sh+.012)*Math.sin(t*(sh?73:2.3)+1),tz+dz);cam.fov=f;cam.updateProjectionMatrix();cam.lookAt(tx,ty,tz);focus=Math.hypot(dx,dy,dz);K1=SHI?Math.exp(-lu*13):0}
const EY=[-2.7,8.2,-4.5];
function scan(x,y,z,on=1,t=0,hot=0,e=EY){eye.visible=true;eye.position.set(e[0],e[1]+.12*Math.sin(t*1.8),e[2]);eye.lookAt(x,y+1.2,z);
 if(!on)return;const a=new T.Vector3().copy(eye.position),b=new T.Vector3(x,.03,z),d=b.clone().sub(a),n=d.length();beam.visible=pool.visible=true;beam.scale.set(1,n,1);beam.position.copy(a).addScaledVector(d,.5);beam.quaternion.setFromUnitVectors(new T.Vector3(0,-1,0),d.normalize());beam.material.opacity=hot?.34+.14*Math.sin(t*26):.24;pool.position.set(x,.04,z);
 red.position.copy(a);red.target.position.set(x,1,z);red.intensity=hot?9:6}
// crowd lineup
const LN=[[-1.9,-1.5],[1.9,-1.7],[0,-2.6],[-2.9,-3.5],[2.8,-3.6],[-1.2,-4.4],[1.3,-4.6],[-2.6,-6],[2.5,-6.2],[0,-6.6]];
function crowd(t,f,n=10){for(let i=0;i<n;i++){const p=f?f(i,LN[i][0],LN[i][1]):{};if(p)put(folk[i],{x:LN[i][0],z:LN[i][1],kneel:i%3==0,crouch:i%3?(.5+.1*(i%4)):0,face:'side|wob',...p},t)}}
const mayorPut=(x,z,t,p={},rb={})=>{put(mayor,{x,z,kneel:!p.stand,face:'open|smile',aL:.25,out:.35,...p},t);if(rb!==null){robe.visible=true;robe.position.set(rb.x??x,rb.y??0,rb.z??z);robe.rotation.set(rb.rx??0,rb.ry??0,rb.rz??0);robe.scale.set(1,rb.sy??1,1)}};
const wd=(i,s)=>{const w=L[i].words.find(w=>w[0].toLowerCase().startsWith(s));return w?w[1]:L[i].s};
const flashes=[];

// ---------- shots: [start, fn(u,k,t)] ----------
const s=i=>L[i].s,e=i=>L[i].e;
const grab=(c,x,z,u,t0,h,p,t,sl=0)=>{ // claw arrives by t0, grips, lifts
 const top=h; const dn=back(cl((u-(t0-.7))/.7));const lift=Math.max(0,u-t0-.25);const ly=sl?lift*lift*.42+lift*.25:lift*lift*3.2+lift*.8;setClaw(x,mix(top+9,top,dn)+ly,z,1-ss(u,t0,t0+.18));put(c,{x,z,y:ly,...(ly>.02?{dangle:1,aL:2.7+.4*Math.sin(t*15),aR:2.7-.4*Math.sin(t*15),out:.5,face:'wide|scream'}:{}),...p(ly)},t);return ly};
// ---------- Part 2 cast + the town above the clouds ----------
const dad=person({shirt:0xffc93c,pants:0x2f4a86,hair:0x5b341b,style:'spiky',hood:0xe0a81f,L:.95,shoe:0x7a4a2a});
{const bt=tex(256,256,g=>{g.fillStyle='#4a2a15';g.beginPath();g.moveTo(0,120);g.lineTo(26,120);g.quadraticCurveTo(44,158,96,154);g.quadraticCurveTo(128,142,160,154);g.quadraticCurveTo(212,158,230,120);g.lineTo(256,120);g.lineTo(256,256);g.lineTo(0,256);g.fill();g.globalCompositeOperation='destination-out';g.beginPath();g.ellipse(128,184,38,26,0,0,7);g.fill()});const bm=mesh(new T.CylinderGeometry(.4055,.4055,.74,24,1,true,-.95,1.9),new T.MeshLambertMaterial({map:bt,transparent:true}),dad.head,0,.4,0,false);bm.renderOrder=-1}
const sky2=new T.Group();S.add(sky2);const X=500,puffM=M(0xffffff,{emissive:0x4a3a5c}),puffG=new T.SphereGeometry(1,20,14);
const puff=(p,x,y,z,s,sy=.6)=>{const m=mesh(puffG,puffM,p,x,y,z,false);m.scale.set(s,s*sy,s);return m};
{const f=mesh(new T.CircleGeometry(26,48),M(0xf6efff,{emissive:0x3a2f4a}),sky2,X,0,-8);f.rotation.x=-PI/2;
 for(let i=0;i<46;i++){const a=i/46*2*PI,r=13+rnd()*9,x=Math.sin(a)*r,z=Math.cos(a)*r-9;if(z>3&&Math.abs(x)<9)continue;puff(sky2,X+x,-.2,z,1.6+rnd()*1.8)}
 for(const q of[-1,1])for(let i=0;i<4;i++){const x=X+q*(6.5+i*.35),z=-3-i*5,h=10+((i*3+(q>0?1:0))%3)*1.6,w=3.4;box(3.4,h,w,hc[(i*2+(q>0?3:0))%6],sky2,x,h/2,z,.1);const k=mesh(new T.ConeGeometry(2.9,3.4,4),rc[i%3],sky2,x,h+1.7,z);k.rotation.y=PI/4;
  for(let y=0;y<3;y++){box(.14,1.7,1.2,wh,sky2,x-q*1.72,3.4+y*2.6,z,.03);box(.18,1.45,.95,B(0xffe08a),sky2,x-q*1.72,3.4+y*2.6,z,.02)}box(.16,4.6,1.2,M(0x8a4f7d),sky2,x-q*1.72,2.3,z,.05);puff(sky2,x-q*1.6,.1,z+2,.8)}
 const mo=mesh(new T.CircleGeometry(4.2,48),B(0xfff3cf,{fog:false}),sky2,X+3,15,-34,false)}
const sign2=new T.Group();sky2.add(sign2);box(.2,3,.2,M(0x8a8f99),sign2,-1,1.5,-.1,.03);box(.2,3,.2,M(0x8a8f99),sign2,1,1.5,-.1,.03);box(3.1,2,.16,M(0xffffff),sign2,0,3,0,.08);
mesh(new T.PlaneGeometry(2.9,1.8),B(0xffffff,{map:tex(580,360,g=>{g.fillStyle='#5b2bb0';g.fillRect(0,0,580,360);g.fillStyle='#fff';g.textAlign='center';g.font='900 54px Inter';g.fillText('TOWN RULE #1',290,78);g.fillRect(40,100,500,7);g.font='900 74px Inter';g.fillText('DO NOT BE',290,200);g.fillText('THE SHORTEST',290,290)})}),sign2,0,3,.09,false);
const pit=new T.Group();S.add(pit);{const d=mesh(new T.CircleGeometry(1,36),B(0xffffff,{map:tex(256,256,g=>{const q=g.createRadialGradient(128,128,10,128,128,128);q.addColorStop(0,'#000');q.addColorStop(.7,'#07040f');q.addColorStop(1,'#2a1550');g.fillStyle=q;g.fillRect(0,0,256,256);for(let i=0;i<120;i++)rnd()})}),pit,0,.02,0,false);d.rotation.x=-PI/2;for(let i=0;i<14;i++){const a=i/14*2*PI;puff(pit,Math.sin(a)*1.08,.03,Math.cos(a)*1.08,.27+.09*rnd(),.7)}}
const fly=[...Array(22)].map((_,i)=>{const m=puff(S,0,0,0,1);m.userData={x:(i%2?1:-1)*(1.7+rnd()*4.5),z:-5+rnd()*5.2,y:rnd()*16,s:.7+rnd()*1.2};return m});
SK.sky=skyT('#38287a','#b765c4','#ffc79a',1);
function envS(){env('in',X,0);S.background=SK.sky;S.fog=new T.Fog(0xd79ad0,22,60);hemi.color.set(0xffe6f4);hemi.groundColor.set(0xb99ad8);hemi.intensity=1.75;sun.color.set(0xffd9b0);sun.intensity=1.9}
// stilts + six hats
const ST=1.7,stilt=folk.concat([victim,dad]).map(c=>{const g=new T.Group();c.root.add(g);for(const q of[-1,1]){box(.17,ST+.5,.17,M(0xc98b4a),g,q*.235,-ST/2+.2,0,.05);box(.34,.12,.5,M(0x8a5a34),g,q*.235,-.03,.05,.03)}g.visible=false;return[c,g]});
const lone=new T.Group();S.add(lone);for(const q of[-1,1]){box(.17,ST,.17,M(0xc98b4a),lone,q*.235,-ST/2,0,.05);box(.34,.12,.5,M(0x8a5a34),lone,q*.235,-.03,.05,.03)}const VOID=new T.Color(0x0d0722);let FB=0;
const hats6=new T.Group();folk[3].head.add(hats6);[0xef476f,0xffd166,0x06d6a0,0x3fa7f5,0x9d5cf0,0xff9f1c].forEach((c,i)=>{const g=new T.Group();g.position.set(.05*Math.sin(i*2.1),.86+i*.44,0);g.rotation.z=.07*Math.sin(i*1.7);hats6.add(g);mesh(new T.CylinderGeometry(.62,.62,.07,28),M(c),g,0,0,0);mesh(new T.CylinderGeometry(.36,.4,.4,24),M(c),g,0,.2,0);mesh(new T.CylinderGeometry(.405,.41,.09,24),M(0xffffff),g,0,.07,0)});
function onStilts(c,p,t){put(c,{...p,x:X+p.x,y:ST,rz:.035*Math.sin(t*2.6+c.id)},t);stilt.find(q=>q[0]==c)[1].visible=true;c.root.scale.setScalar(1.08)}
const SL=[[-2.7,-2.2],[2.6,-2.4],[-1.2,-4.2],[3.9,-4.4],[1.3,-4.8],[-3.9,-5],[0,-6.6],[-2.6,-7.4],[2.7,-7.2]],SI=[0,1,2,4,5,6,7,8,9];
function up(t,f,n=9){for(let k=0;k<n;k++){const p=f?f(k,SL[k][0],SL[k][1]):{};if(p){const c=folk[SI[k]];onStilts(c,{x:SL[k][0],z:SL[k][1],face:'open|smile',ry:-SL[k][0]*.12,...p},t)}}}
const clawOn=(x,y,z,op)=>setClaw(x,y,z,op);
// Noah riding on Dad's shoulders
function ride(x,z,t,pd={},pn={}){put(dad,{x,z,aL:1.9,aR:1.9,out:-.08,...pd},t);put(theoT,{x:x-Math.sin(pd.ry??0)*.12,z:z-.30,y:2.98,sit:1,ry:pd.ry??0,...pn},t);theoT.legs.forEach((l,i)=>{l.a.position.x=i?-.6:.6;l.a.rotation.x=-PI/2;l.k.rotation.x=PI/2-.15+.08*Math.sin(t*3+i)})}
const holeAt=(x,z,r)=>{pit.visible=r>.02;pit.position.set(x,0,z);pit.scale.set(r,1,r)};
const NOAH=X;
const SH=[
 [0,(u,k,t)=>{env('night');const g=.8,l=Math.max(0,u-g-.12),ly=l*l*1.5+l*.9;sign.visible=true;sign.position.set(-.95,0,-1.9);sign.rotation.y=.1;C(.5-.2*k,2.1,8.3-.7*ss(u,g,g+.2),.05,2.72+.25*ly,-1.5,57,u>g&&u<g+.4?.08:.025,t);scan(1.25,2,-1,1,t,1,[2.7,9.4,-6]);setClaw(1.25,mix(5.9,4.3,cl(u/g)**2)+ly,-1,1-ss(u,g-.06,g+.08));put(victim,{x:1.25,z:-1,y:ly,...(ly>.02?{dangle:1,aL:2.7+.4*Math.sin(t*15),aR:2.7-.4*Math.sin(t*15),out:.5}:{aL:1.5,out:.4,hx:-.3}),face:'wide|scream'},t);crowd(t,(i,x,z)=>i>2&&i<9?{x:x*1.2,z:z-1.6,hx:-.3,face:'wide|o'}:null)}],
 [s(1),(u,k,t)=>{env('night');const v=wd(1,'claw')-s(1)-.12;if(u<v){const x=mix(-3.1,3.1,ss(u/v)),sk=Math.abs(x-.15)<.75;C(.5-.8*k,2.3,8.0,.1,2.35,-2,52);scan(x,1.2,-1.6,!sk,t);if(sk){eye.lookAt(.15,8,4)}mayorPut(.15,-2.3,t,{face:'joy|smile'});crowd(t,(i,px,z)=>i==2||i==9?null:{x:px*1.12,hy:cl((x-px)*.25,-.6,.6),face:Math.abs(x-px)<.8?'shut|wob':(x<px?'sideL|wob':'side|wob')})}
   else{const w=u-v,y=8+w*7;C(.3,y-3.2,6.6,0,y+1.6,0,58,.02,t);setClaw(0,y+4.1,0,0);put(victim,{x:0,z:0,y,dangle:1,aL:2.7+.4*Math.sin(t*15),aR:2.7-.4*Math.sin(t*15),out:.5,face:'wide|scream',hx:.35},t)}}],
 [s(2),(u,k,t)=>{env('night');const dv=wd(2,'not')-s(2)-.08;if(u>=dv){FB=1;const w=u-dv,y=.8+w*w*.55+w*.4;C(.5,2.2+y*.8,5.0+.3*w,0,2.9+y,-1.4,50,.02,t);scan(0,2,-1.4,1,t,1,[2.4,9.5,-6]);setClaw(0,y+4.7,-1.4,0);put(dad,{x:0,z:-1.4,y,ry:.12,dangle:1,aL:2.6+.4*Math.sin(t*15),aR:2.6-.4*Math.sin(t*15),out:.5,face:'wide|scream',hx:.2},t);return}C(0,2.6-.3*k,5.5+k,0,1.6,-2,48);const f=mesh2shoe;f.visible=true;const y=Math.max(0,4-u*u*9);f.position.set(0,y+.12,-1);f.rotation.z=y>0?u*6:.1;crowd(t,(i,x,z)=>i==2||i>6?null:{x:x*1.1,z:z-.6,hx:.25,ry:-x*.25,face:'sad|frown'})}],
 [s(3),(u,k,t)=>{env('day');C(-.2,1.9,7.2-.6*k,0,1.75,-2,50);crowd(t,(i,x,z)=>({x:x*.9,face:i%2?'side|smile':'sideL|smile',hy:.3*Math.sin(t*3+i*2)}))}],
 [s(4),(u,k,t)=>{env('in',300,0);C(300.4,2.35,5.3-.4*k,300,1.95,0,44);const h=1-.93*ss(k,.15,.75);put(poof,{x:300,z:.05,sit:1,y:.5,hs:h,face:k>.7?'sad|frown':'side|flat'},t);poof.legs.forEach(l=>{l.a.rotation.x=-PI/2;l.k.rotation.x=PI/2});put(barber,{x:301.15,z:-.35,ry:-.7,aR:2.1,aL:.2,face:'joy|grin'},t);
   clip.visible=true;clip.position.set(300.5-.9*(.5+.5*Math.sin(t*9)),2.9+.72*h,.35);clip.rotation.y=-1.3;tufts.forEach(q=>{const w=u-.15-q.d;q.m.visible=w>0;const y=Math.max(.1,2.9+q.vy*w-7*w*w);q.m.position.set(300+q.vx*Math.min(w,1),y,.4+q.vz*Math.min(w,1));q.m.rotation.set(w*5,w*4,0)})}],
 [s(5),(u,k,t)=>{env('day');C(.2,1.15,6.4,.1,1.5,-1,48);[0,1,2,3,4].forEach(i=>put(folk[i],{x:[-2.1,.2,-1,1.6,-3.6][i]+u*.9,z:[0,.2,-2,-2.2,-1][i],ry:1.2,kneel:1,walk:t*9+i*1.7,amp:.9,lean:.06,hy:-.5,face:i%2?'open|flat':'open|smile'},t))}],
 [s(6),(u,k,t)=>{env('in',400,0);const v=wd(6,'they')-s(6);C(400.3,3.4+2.2*ss(u,v-.1,v+.7),8.2,400,1.8-1.2*ss(u,v-.1,v+.7),-1,52);const ly=u>v;team.forEach((c,i)=>{const x=400+[-2,-.7,.7,2][i];put(c,ly?{x,z:.9,y:.28,lie:1,face:i==1?'blink|smile':'up|flat',out:.1}:{x,z:-1.4,face:'joy|grin',aL:i==1?1.4:0},t)});
   if(ly){const w=u-v;ball.position.set(.7*0+Math.min(w*1.1,3)-1.2,.34+Math.abs(Math.cos(w*5.5))*2.2*Math.exp(-w*1.5),2.2);ball.rotation.x=w*5}else ball.position.set(-.7,2.4+.0*u,-.45)}],
 [s(7),(u,k,t)=>{env('day');const x=-1.05+u*.5;C(.4,1.55,6.5-1.1*k,-.2+.4*k,1.55,-1,46);put(theoS,{x,z:.3,ry:.55,walk:t*8,amp:.7,face:'joy|grin'},t);crowd(t,(i,px,z)=>i>1&&i<8?{z:z-1,face:'side|frown',kneel:1}:null)}],
 [s(8),(u,k,t)=>{env('in',200,0);C(200.7-.3*k,4.7-.3*k,3.6-.2*k,200,1.0,-1.5,46);put(theoT,{x:200,z:.12,y:1.08,lie:1,face:'blink|smile'},t);theoT.legs.forEach((l,i)=>{l.a.rotation.x=0;l.k.rotation.x=.75+.22*Math.sin(t*5+i*2.5)});bed(theoT)}],
 [s(9),(u,k,t)=>{env('in',200,0);C(200.7-.2*k,2.5,4.9-.7*k,200,1.95,-1.5,50);put(theoT,{x:200,z:-1.72,y:.82,sit:1,who:'theo',face:'wide|wob',aL:.75,hx:u<1?.35:0,hy:.25*Math.sin(u*2)},t);theoT.legs.forEach((l,i)=>{l.a.rotation.x=-PI/2;l.k.rotation.x=PI/2-.1+.2*Math.sin(t*6+i*3)});blanket.visible=false}],
 [s(10),(u,k,t)=>{env('day');C(.5,1.5,7.2,0,2.3,-1.5,50);const g=back(cl((u-.25)/.7));const c=g<.5?theoS:theoT;put(c,{x:.75,z:-1,face:'wide|o',aL:.5,out:.3},t);c.root.scale.y=(c.o.s)*(g<.5?1+g*.8:mix(.72,1,cl((g-.5)*2)));c.root.scale.x=c.o.s;put(mom,{x:-1.05,z:-1.3,crouch:1.1,lean:.12,ry:.5,hx:-.25,face:'wide|scream',aL:1.3,out:.3},t)}],
 [s(11),(u,k,t)=>{env('day');hole.visible=true;hole.position.set(.3,0,-1);shovel.visible=false;C(-.6+.6*k,2.9,6.8,.1,1.4,-1.2,50);const d=Math.sin(t*7);put(mom,{x:-1.25,z:-1,ry:1.1,crouch:1.1,lean:.35+.2*d,aL:1+.5*d,face:'angry|flat'},t);
   tufts.forEach((q,i)=>{const w=((t*1.2+i/16)%1);q.m.visible=true;q.m.material=dirt;q.m.position.set(.3+w*2.2*(.6+q.d*.6),.3+4.5*w-5*w*w,-1.2-q.vz*w);q.m.rotation.set(w*6,w*3,0)});put(theoT,{x:1.9,z:-2.8,ry:-.5,face:'side|wob',crouch:.3},t)}],
 [s(12),(u,k,t)=>{env('day');hole.visible=true;hole.position.set(0,0,-.1);C(.05*Math.sin(t*1.7),.62,.75,-.05,1.5-.1*k,-2.6,62,.004,t);put(mom,{x:-.1,z:-2.7+.25*k,crouch:1.12,lean:.28,aL:.9,aR:1.25+.25*Math.sin(t*4),out:.15,hx:.05,who:'mom',face:'sad|frown'},t);crowd(t,(i,x,z)=>i>2&&i<7?{z:z-3,face:'open|flat'}:null)}],
 [s(13),(u,k,t)=>{env('night');hole.visible=true;hole.position.set(0,0,-.6);const v=wd(13,'the')-s(13);if(u<v){C(0,4,-14,0,9.6,-42,38-4*u,.0,t);return}
   const q=(u-v)/(e(13)+.3-s(13)-v);const x=mix(-2.6,2.8,ss(q));C(.4,2.4,6.6,0,1.9,-1.5,52);scan(x,1,-.7,1,t);put(theoT,{x:0,z:-.6,y:-1.4,face:Math.abs(x)<.9?'shut|wob':x<0?'sideL|wob':'side|smile'},t);crowd(t,(i,px,z)=>i==2?null:{x:px*1.1,face:'side|wob'});put(mom,{x:1.35,z:-2.2,crouch:1.12,ry:-.3,face:'sad|wob'},t)}],
 [s(14),(u,k,t)=>{env('night');hole.visible=true;hole.position.set(0,0,-.6);C(.15,1.5,3.6-.5*k,0,1.05,-.6,42);const a=ss(k,.1,1);put(theoT,{x:0,z:-.6,y:-1.4,hx:-.45*a,face:k>.3?'shut|o':'up|wob',aR:0},t);crowd(t,(i,x,z)=>i>2&&i<7?{face:'side|wob'}:null)}],
 [s(15),(u,k,t)=>{env('night');hole.visible=true;hole.position.set(0,0,-.6);const j=back(u/.22);const hop=Math.max(0,Math.sin(cl(u/.6)*PI))*.9;C(.3,1.7,6.6,0,2.1,-.6,50,u<.35?.05:0,t);put(theoT,{x:0,z:.45*j-.6+.45,y:mix(-1.4,0,cl(j))+hop,hx:u<.25?.5:0,who:'theo',face:u<.45?'shut|scream':'wide|wob',out:.8*cl(j)},t);crowd(t,(i,x,z)=>i==2?null:{x:x*1.15,z:z-.6,face:'wide|o'})
   tufts.forEach((q)=>{q.m.visible=u<1.2;q.m.material=dirt;const w=u;q.m.position.set(q.vx*w,.2+q.vy*1.4*w-6*w*w,.2+q.vz*w)})}],
 [s(16),(u,k,t)=>{env('night');hole.visible=true;hole.position.set(0,0,-1.6);C(-.4,2.1,5.2-.6*ss(u,0,.3),0,2.7,-.4,48,.03,t);scan(0,2,-.3,1,t,1,[1.8,7.4,-5]);put(theoT,{x:0,z:-.3,face:'wide|scream',aL:.6,out:.4,hx:-.15},t);crowd(t,(i,x,z)=>i==2||i>6?null:{x:x*1.15,z:z-1.2,ry:x>0?-.5:.5,face:'wide|o'})}],
 [s(17),(u,k,t)=>{env('night');const n=wd(17,'then')-s(17)-.05,d0=wd(17,'dove')-s(17)-.12,b=u>n;if(u>=d0&&!b){const w=cl((u-d0)/.42),x=mix(-.7,.45,w);C(1.2,1.8,8.6,1.05,1.9,-1,54,w>.5?.05:0,t);scan(-.7,2,-1,1,t,1,[-2.6,8.6,-5.5]);setClaw(-.7,mix(5.6,3.0,cl((u-d0)/.3)),-1,1-ss(u-d0,.18,.34));put(theoT,{x,z:-.8,y:.95*Math.sin(PI*w)+.36*w,rz:-1.1*ss(w,0,.45)-.42*ss(w,.7,1),aL:2.9,aR:2.9,dangle:1,face:'wide|scream'},t);crowd(t,(i,px,z)=>i>2&&i<9?{x:px*1.25,z:z-1.4,face:'wide|o'}:null)}else if(!b){const q=u/d0;C(0,2.75,-.6,.05,7,1.7,68,.03,t);scan(0,3,-.6,0,t,1,[-1.7,7.6,3.4]);setClaw(.05,mix(9.5,5.2,q*q),1.15,1);hands.forEach((h,i)=>{const g=i?1:-1;h.visible=true;cam.updateMatrixWorld();h.position.copy(cam.localToWorld(new T.Vector3(g*(.33+.02*Math.sin(t*19+i)),-.42+.05*Math.sin(t*16+i*2),-1.5)));h.quaternion.copy(cam.quaternion);h.rotateZ(g*.22);h.rotateX(-.5)})}
   else{C(-.1,2.6,3.2,0,2.75,-.6,38);scan(0,2,-.6,1,t,1);const q=u-(wd(17,'i')-s(17));put(theoT,{x:0,z:-.6,hy:.55*ss(q,.2,.5),face:q>.3?'side|o':'wide|wob'},t)}crowd(t,(i,x,z)=>i>2&&i<7?{z:z-1.5,face:'wide|wob'}:null)}],
 [s(18),(u,k,t)=>{env('night');const v=wd(18,'and')-s(18);if(u<v){const x=mix(-3.0,3.0,ss(u,.15,v-.1)),sk=Math.abs(x)<.95;C(.4-.3*k,2.3,6.9,0,2.25,-1,50);scan(x,1.2,-.9,!sk,t);mayorPut(0,-1,t,{face:sk?'joy|smile':'sideL|smile',aR:.5+.15*Math.sin(t*5)});crowd(t,(i,px,z)=>i==2?null:{x:px*1.15,z:z-.2,face:Math.abs(x-px)<.8?'shut|wob':'side|wob'})}
   else{const q=ss(u-v,0,1.1);C(.7,mix(2.6,.55,q),mix(4.6,3.7,q),0,mix(2.6,.45,q),-1,44);mayorPut(0,-1,t,{face:'side|flat',hy:.2})}}],
 [s(19),(u,k,t)=>{env('night');const v=wd(19,'pulled')-s(19)+.05,q=cl((u-v)/.5);C(-.2,2.1,7,-.1,1.95,-1,50,u>v&&q<1?.04:0,t);const gx=mix(-2.6,-1.55,ss(u,0,.5))-1.2*q*0;put(theoT,{x:gx-1.1*ss(q),z:-.4,ry:1.35,lean:u<v?.35:-.35,crouch:.45,aL:1.35,face:'angry|flat'},t);
   mayorPut(.35,-1,t,{ry:.95*ss(q,.2,1),face:u>v?'wide|scream':'sideL|flat',out:.4+.5*q},{x:.35-2.1*ss(q),z:mix(-1,.1,q),y:q*.3*(1-q)*4,rz:.9*q,sy:1-.45*q});crowd(t,(i,x,z)=>i>2&&i<9?{z:z-1,face:q>.3?'wide|o':'side|wob'}:null)}],
 [s(20),(u,k,t)=>{env('night');const a=e(20)-s(20)-.45,q=ss(u,a,a+.8);C(.5,mix(1.2,.7,q),mix(7,7.8,q),0,mix(1.75,3.1,q),-1,mix(46,56,q),q>0&&q<1?.04:0,t);
   const cr=1.05*(1-q);put(mayor,{x:0,z:-1,ry:1.05*(1-q),hy:-.55*(1-q),...(q<=0?{kneel:1}:{crouch:cr}),face:q>.4?'side|wob':'wide|wob',out:.3+.4*q,hx:q>.4?.25:0},t);crowd(t,(i,x,z)=>i==2||i>8?null:{x:x*1.2,z:z-1.2,hx:-.45*q,ry:x>0?-.4:.4,face:'wide|'+(q>.4?'scream':'o')});put(theoT,{x:-2,z:-.4,ry:.7,hx:-.5*q,face:'wide|o'},t)}],
 [s(21),(u,k,t)=>{env('night');C(.7,3.1,4.9-.5*ss(u,0,.3),0,4.35,-1,48,.03,t);scan(0,3,-1,1,t,1,[-2.1,8.6,-5]);put(mayor,{x:0,z:-1,face:'wide|frown',aL:.8,out:.5},t)}],
 [s(22),(u,k,t)=>{env('night');C(.6,1,8.4,0,3.7+3.4*ss(k,.3,1),-1,58,.02,t);scan(0,3,-1,1,t,1);grab(mayor,0,-1,u,.75,6.05,ly=>ly>.02?{who:'mayor'}:{who:'mayor',face:'wide|scream',aL:2,out:.4},t,1);crowd(t,(i,x,z)=>i==2||i>8?null:{x:x*1.25,z:z-1.2,hx:-.45,face:'wide|grin'});put(theoT,{x:-1.7,z:.3,ry:.6,hx:-.45,face:'joy|grin'},t)}],
 [s(23),(u,k,t)=>{env('party',0,0,t);C(-.5+.8*k,1.75,8.6-.5*k,0,2.25,-2,52);const v=wd(23,'and')-s(23);crowd(t,(i,x,z)=>{const q=ss(u,v+i*.05,v+.6+i*.05),h=Math.abs(Math.sin(t*6+i*1.3))*.4*(q<1?.4:1);return{kneel:false,crouch:1.25*(1-q),y:q<.3?0:h,aL:2.7+.3*Math.sin(t*9+i),out:.35,face:'joy|grin'}});put(theoT,{x:-.95,z:-3.4,y:Math.abs(Math.sin(t*6))*.45,aL:2.8,out:.35,face:'joy|grin'},t);confet(t)}],
 [s(24),(u,k,t)=>{env('party',0,0,t);const q=ss(k,.1,.8);C(.3*(1-q),2.2-.2*q,6.4-1.9*q,mix(0,0,q),1.75,-1.2,46);put(mom,{x:0,z:-1.2,crouch:1.12,lean:.1,aL:.35,out:-.1,face:k>.5?'sad|frown':'side|smile',hy:.15},t);[0,1,3,4,5,6,7,8].forEach(i=>put(folk[i],{x:LN[i][0]*1.15,z:LN[i][1]-1.3,y:Math.abs(Math.sin(t*6+i))*.35,aL:2.7,out:.35,face:'joy|grin'},t));confet(t)}],
 [s(25),(u,k,t)=>{env('night');const nx=L[25].words.filter(w=>/^the$/i.test(w[0]))[1][1]-s(25)-.05;if(u<nx){const w=ss(u,0,.9);C(.6,2.5,6.6-.5*u,.1,3.7,-1,52,.015,t);scan(1.4*Math.sin(t*3),1.4,-2.6,1,t,1,[2.2,8.2,-5.5]);setClaw(.1+.35*Math.sin(t*2.4),5.9-.3*w,-1.2,.5+.5*Math.sin(t*9));crowd(t,(i,px,z)=>i>5?null:{x:px*1.1,z:z-.4,kneel:false,crouch:.1,hx:-.35,aL:.8,out:.3,face:'wide|scream'});return}const v=wd(25,'stopped')-s(25),x=u<v?mix(-3.4,-.95,ss(u,nx,v)):-.95,h=u>v;C(.1-.5*ss(u,v,v+.3),2.3,7.2-1.5*ss(u,v,v+.3),mix(.1,-.35,ss(u,v,v+.3)),2.3,-1,50,h&&u<v+.3?.05:0,t);scan(x,1.5,-1,1,t,h,[-2.4,8.4,-5]);put(theoT,{x:-.95,z:-1,face:h?'wide|scream':'sideL|wob',hx:h?-.3:0,aL:h?.8:0,out:h?.5:.06},t);put(mom,{x:1.05,z:-1.1,crouch:1.12,lean:.1,aL:.3,hy:-.4,face:h?'wide|scream':'sideL|wob'},t);crowd(t,(i,px,z)=>i>2&&i<9&&i!=5?{z:z-1,kneel:false,crouch:.1,face:h?'wide|o':'side|wob'}:null)}],
 [s(26),(u,k,t)=>{env('night');const v=wd(26,'stood')-s(26),q=ss(u,v-.1,v+.75);C(mix(.7,.4,q),mix(1.35,1.3,q),mix(4.3,7.6,q),mix(.9,.15,q),mix(1.45,2.75,q),-1,mix(44,52,q),.01,t);scan(-1.05,2,-.8,1,t,1,[-2.6,9,-6]);setClaw(-1.05,mix(9.5,6.6,k),-.8,1);put(mom,{x:1,z:-1,crouch:1.12*(1-q),lean:.1*(1-q),aL:.25,ry:-.2,face:q>.3?'angry|flat':'sad|frown',hy:-.35},t);put(theoT,{x:-1.05,z:-.8,ry:.45,hy:.5,hx:-.42*q,face:q>.2?'wide|o':'wide|scream',aL:.5},t);crowd(t,(i,px,z)=>i>2&&i<9?{z:z-1,kneel:false,crouch:.1,hx:-.3*q,face:'wide|o'}:null)}],
 [s(27),(u,k,t)=>{env('night');const q=ss(u,0,.35);C(.5,2.1,6.6-.6*ss(u,.3,.6),mix(-.2,.55,q),3.15,-1,50,.03,t);scan(mix(-1.05,1,q),2,-1,1,t,1,[-2.4,8.6,-5.5]);setClaw(mix(-1.05,1,ss(u,.1,.7)),mix(6.4,6.0,k),-1,1);put(mom,{x:1,z:-1,face:'wide|wob',hx:-.25,aL:.5,out:.4},t);put(theoT,{x:-1.05,z:-.7,ry:.7,hx:-.3,face:'wide|scream',aL:1.2*q},t);crowd(t,(i,px,z)=>i>2&&i<9?{z:z-1.2,kneel:false,crouch:.1,hx:-.3,face:'wide|o'}:null)}],
 [s(28),(u,k,t)=>{env('night');C(.35,3.1,3.1-.3*k,0,3.4,-1,42,.02,t);scan(0,3,-1,1,t,1,[-2,9,-6]);setClaw(0,6.0-.3*k,-1,1);put(mom,{x:0,z:-1,who:'mom',face:'sad|frown',ry:-.25,hx:.12,aL:1.2,out:.2},t)}],
 [s(29),(u,k,t)=>{env('night');const v=wd(29,'save')-s(29)-.35;if(u<v){C(-.3,2.4,4.4-.3*u,-.2,2.45,0,44);put(theoT,{x:-.2,z:0,ry:-.35,hy:.75*Math.sin(u*2.6),face:'sad|wob'},t);scan(1.6,2,-3.4,1,t,1,[-1.4,9,-8]);setClaw(1.6,5.9,-3.4,1);put(mom,{x:1.6,z:-3.4,face:'wide|scream',hx:-.3,aL:1.4,out:.4},t)}else{const w=u-v;C(-.4,1.7,6.9-.4*w,-.1,2.9,-1,52,.02,t);scan(.35,2,-1,1,t,1,[-2.4,8.6,-5.5]);setClaw(.35,5.9-.15*w,-1,1);const q=ss(w,0,.35);put(theoT,{x:mix(-2.4,-.75,q),z:-.6,ry:1.0,lean:-.1,walk:q<1?t*14:null,aL:1.5,aR:1.5,face:'wide|scream',hx:-.2},t);put(mom,{x:.65,z:-1,ry:-.25,hx:.2,hy:-.3,face:'sad|scream',aR:1.1,aL:.3},t)}crowd(t,(i,px,z)=>i>2&&i<9?{x:px*1.2,z:z-1.6,kneel:false,crouch:.1,hx:-.3,face:'wide|o'}:null)}],
 [s(30),(u,k,t)=>END(t)],
 [s(31),(u,k,t)=>END(t)],
];
// one continuous, tightening final shot: the claw closes on Noah while the ground cracks open under Dad
function END(t){const u=t-s(30),k=cl(u/(TOTAL-s(30)));env('night');C(.55-.3*k,2.0,8.4-1.3*k,0,3.25+.05*k,-1,54,.012+.035*k,t);scan(.45,2.5,-1,1,t,1,[-2.6,8.8,-5.5]);setClaw(.45,mix(6.7,4.95,ss(k,0,.97)),-1,1-.4*ss(k,.75,1));put(mom,{x:.45,z:-1,face:'wide|scream',hx:-.3*k,hy:-.35,aL:.9+.8*k+.15*Math.sin(t*18),aR:1.25,out:.3},t);put(theoT,{x:-1.0,z:-.65,ry:1.05,lean:-.12-.1*k,aL:1.55,aR:1.55,face:'wide|scream',hx:-.25},t);crowd(t,(i,px,z)=>i>2&&i<9?{x:px*1.25,z:z-1.6,kneel:false,crouch:.1,hx:-.35,face:'wide|o'}:null)}
const armY=new T.Group();S.add(armY);box(.4,2.6,.4,M(0xffc93c),armY,0,1.55,0,.15);box(.39,.36,.39,M(0xf2c199),armY,0,.12,0,.14);
const dirt=M(0x6e4a2f),brown=tufts[0].m.material;
const mesh2shoe=new T.Group();S.add(mesh2shoe);box(.42,.24,.62,M(0x222230),mesh2shoe,0,0,0,.08);box(.36,.2,.32,M(0x3a3a50),mesh2shoe,0,.17,-.13,.07);
function bed(c){blanket.visible=true}
const pH=[...folk,theoT].map((c,i)=>{const g=new T.Group();g.position.y=.86;const k=mesh(new T.ConeGeometry(.24,.55,18),M([0x4aa8ff,0xffb52e,0xff5f9e,0x55d07a][i%4]),g,0,.22,0);mesh(new T.SphereGeometry(.08,10,8),M(0xffffff),g,0,.52,0);c.head.add(g);g.visible=false;return g});
function confet(t){pH.forEach(h=>h.visible=true);conf.forEach(c=>{c.m.visible=true;c.m.position.set(c.x+.3*Math.sin(t*2+c.r),9-((t*c.s*1.6+c.y)%9),c.z);c.m.rotation.set(t*3+c.r,t*2+c.r,0)})}
const hands=[0,1].map(()=>{const h=new T.Group();S.add(h);box(.2,.62,.2,M(0xffc93c),h,0,-.4,0,.05);box(.2,.2,.2,M(0xf2c199),h,0,0,0,.06);return h});
// ---------- lens: soft backgrounds + zoom blur ----------
const rt=new T.WebGLRenderTarget(W,H,{samples:4,type:T.HalfFloatType});rt.depthTexture=new T.DepthTexture(W,H);const qw=W/4,qh=H/4,qa=new T.WebGLRenderTarget(qw,qh,{type:T.HalfFloatType}),qb=qa.clone();
const Q=new T.Scene(),qc=new T.OrthographicCamera(-1,1,1,-1,0,1),qm=new T.Mesh(new T.PlaneGeometry(2,2));qm.frustumCulled=false;Q.add(qm);const VS='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const DZ='uniform sampler2D d;uniform float fo,rg;float coc(vec2 p){float z=texture2D(d,p).x*2.-1.;float l=2.*.1*200./(200.1-z*199.9);return smoothstep(fo+2.,fo+2.+rg,l)*.85;}';
const un=()=>({c:{value:null},b:{value:null},d:{value:rt.depthTexture},fo:{value:8},rg:{value:9},dir:{value:new T.Vector2()},zb:{value:0}});
const mB=new T.ShaderMaterial({uniforms:un(),vertexShader:VS,fragmentShader:DZ+'varying vec2 v;uniform sampler2D c;uniform vec2 dir;void main(){vec3 s=vec3(0.);float w=0.;for(int i=-6;i<=6;i++){vec2 p=v+dir*float(i);float g=exp(-float(i*i)/14.)*(.02+coc(p));s+=texture2D(c,p).rgb*g;w+=g;}gl_FragColor=vec4(s/w,1.);}'});
const mC=new T.ShaderMaterial({uniforms:un(),vertexShader:VS,fragmentShader:DZ+'varying vec2 v;uniform sampler2D c,b;uniform float zb;vec3 G(vec2 p){return mix(texture2D(c,p).rgb,texture2D(b,p).rgb,coc(p));}void main(){vec3 k=G(v);if(zb>.004){for(int i=1;i<7;i++)k+=G(.5+(v-.5)*(1.-zb*float(i)/6.));k/=7.;}float l=dot(k,vec3(.3,.59,.11));k=mix(vec3(l),k,1.12);gl_FragColor=vec4(max(k,0.),1.);\n#include <colorspace_fragment>\n}'});
function shoot(){R.setRenderTarget(rt);R.render(S,cam);for(const m of[mB,mC]){m.uniforms.fo.value=focus;m.uniforms.rg.value=26}
 qm.material=mB;mB.uniforms.c.value=rt.texture;mB.uniforms.dir.value.set(1.5/qw,0);R.setRenderTarget(qa);R.render(Q,qc);mB.uniforms.c.value=qa.texture;mB.uniforms.dir.value.set(0,1.5/qh);R.setRenderTarget(qb);R.render(Q,qc);
 qm.material=mC;mC.uniforms.c.value=rt.texture;mC.uniforms.b.value=qb.texture;mC.uniforms.zb.value=K1*.09;R.setRenderTarget(null);R.render(Q,qc)}
// ---------- captions ----------
const caps=L.flatMap(l=>{const tk=l.text.split(' ');return tk.map((w,i)=>{const x=l.words[Math.min(i,l.words.length-1)];const loud=l.who=='mach'||l.who!='n'&&/!$/.test(w)&&w!='baby!';let q=w.replace(w=='baby!'||l.who=='n'?/[.,!]/g:/[.,]/g,'');return{w:loud?q.toUpperCase():q=='I'||/^(Noah|Main|Street)/.test(q)?q:q.toLowerCase(),s:x[1],e:x[2]}})});
caps.forEach((c,i)=>c.e=Math.min(c.e+.45,caps[i+1]?caps[i+1].s:1e9));
function caption(t){const c=caps.find(c=>t>=c.s-.02&&t<c.e-.02);if(!c)return;const p=.9+.1*cl((t-c.s+.02)/.07);g2.save();g2.translate(W/2,1125);g2.scale(p,p);g2.font='600 92px Cap';g2.textAlign='center';g2.textBaseline='middle';g2.lineJoin='round';g2.shadowColor='rgba(0,0,0,.45)';g2.shadowBlur=10;g2.shadowOffsetY=5;g2.lineWidth=17;g2.strokeStyle='#15131a';g2.strokeText(c.w,0,0);g2.shadowColor='transparent';g2.fillStyle='#fff';g2.fillText(c.w,0,0);g2.restore()}
const machs=L.filter(l=>l.who=='mach');
function overlay(t){const m=machs.find(l=>t>=l.s&&t<l.e+.15);if(m){const a=.5+.5*Math.sin((t-m.s)*20);const q=g2.createRadialGradient(W/2,H/2,500,W/2,H/2,1150);q.addColorStop(0,'rgba(255,0,0,0)');q.addColorStop(1,`rgba(255,0,0,${.35+.35*a})`);g2.fillStyle=q;g2.fillRect(0,0,W,H);}
 else{const q=g2.createRadialGradient(W/2,H/2,700,W/2,H/2,1250);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,'rgba(0,0,0,.2)');g2.fillStyle=q;g2.fillRect(0,0,W,H)}
}
// ---------- vote cards (readable with the sound off) ----------
function vote(t){const q=[wd(30,'run')-.08,wd(30,'save')-.08];[['🏃','RUN','#2f7de1',-262,170,52],['💪','SAVE HER','#d94f8a',132,258,60]].forEach(([em,tx,c,x,hw,o],i)=>{if(t<q[i])return;const p=.86*back((t-q[i])/.28)*(1+.025*Math.sin(t*7+i*PI));g2.save();g2.translate(W/2-45+x,1335);g2.scale(p,p);g2.shadowColor='rgba(0,0,0,.45)';g2.shadowBlur=22;g2.shadowOffsetY=8;g2.fillStyle=c;g2.beginPath();g2.roundRect(-hw,-82,2*hw,164,44);g2.fill();g2.shadowColor='transparent';g2.lineWidth=9;g2.strokeStyle='#fff';g2.stroke();g2.textAlign='center';g2.textBaseline='middle';g2.fillStyle='#fff';g2.font='92px "Noto Color Emoji"';g2.fillText(em,-hw+72,8);g2.font='600 74px Cap';g2.fillText(tx,o,6);g2.restore()})}
window.frame=(t)=>{let i=SH.length-1;while(i>0&&t<SH[i][0]-.02)i--;const a=i?SH[i][0]-.02:0,b=i<SH.length-1?SH[i+1][0]-.02:TOTAL;
 ALL.forEach(c=>{c.root.visible=false;c.head.visible=true;c.root.scale.setScalar(c.o.s??1);c.legs.forEach((l,i)=>l.a.position.x=i?-.235:.235)});[...hands,lone,armY,pit,hats6,sign2,...fly,...stilt.map(q=>q[1]),robe,eye,beam,pool,claw,hole,clip,sign,mesh2shoe].forEach(o=>o.visible=false);tufts.forEach(q=>{q.m.visible=false;q.m.material=brown});conf.forEach(c=>c.m.visible=false);pH.forEach(h=>h.visible=false);shovel.visible=true;blanket.visible=true;red.intensity=0;bulb.scale.setScalar(1);
 FB=0;SHI=i;U=t-a;mid=0;if(b-a>1.5){const c=(a+b)/2;mid=L.flatMap(l=>l.words).map(w=>w[1]).reduce((m,x)=>Math.abs(x-c)<Math.abs(m-c)?x:m,1e9)-a;if(mid<.6||b-a-mid<.5)mid=0}
 SH[i][1](t-a,cl((t-a)/(b-a)),t);const w=cam.position.x<100;town.visible=w;room.visible=cam.position.x>150&&cam.position.x<250;shop.visible=cam.position.x>250&&cam.position.x<350;court.visible=cam.position.x>350&&cam.position.x<450;sky2.visible=cam.position.x>450;
 shoot();g2.drawImage(R.domElement,0,0);if(FB){g2.save();g2.globalCompositeOperation='color';g2.globalAlpha=.8;g2.fillStyle='#b98a56';g2.fillRect(0,0,W,H);g2.globalCompositeOperation='source-over';g2.globalAlpha=1;const q=g2.createRadialGradient(W/2,H/2,520,W/2,H/2,1120);q.addColorStop(0,'rgba(255,240,215,0)');q.addColorStop(1,'rgba(255,240,215,.75)');g2.fillStyle=q;g2.fillRect(0,0,W,H);g2.restore()}overlay(t);caption(t);vote(t);return out.toDataURL('image/jpeg',.93).slice(23)};
window.shots=SH.map((x,i)=>[Math.max(0,x[0]),i<SH.length-1?SH[i+1][0]:TOTAL]);window.ready=true;
