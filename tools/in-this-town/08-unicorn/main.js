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
 if(st=='curly')for(let i=0;i<15;i++){const a=i*2.4,r=.4*Math.sqrt((i+.5)/15);part(new T.SphereGeometry(.17,14,10),r*Math.sin(a),.27-.32*r*r*2,r*Math.cos(a)-.02)}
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
const folk=cols.map((c,i)=>person({shirt:c,pants:[0x34405e,0x5a4632,0x2d2d3a][i%3],hair:hairs[i],style:styles[i],skin:skins[i%6],L:.8+.02*i,stripe:i%4==0?0xffffff:null}));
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
const TW0=town.children.length;
{const w=M(0xe9dcc3);box(5,13,4,w,town,0,6.5,-42,.15);box(5.8,.6,4.8,M(0x8a5a44),town,0,13.2,-42,.1);const k=mesh(new T.ConeGeometry(3.6,4,4),M(0x7c2f3e),town,0,15.4,-42);k.rotation.y=PI/4}
const clock=mesh(new T.CircleGeometry(1.9,40),B(0xffffff,{map:tex(256,256,g=>{g.fillStyle='#fffbe8';g.fillRect(0,0,256,256);g.strokeStyle='#222';g.lineWidth=12;g.beginPath();g.arc(128,128,118,0,7);g.stroke();for(let i=0;i<12;i++){const a=i*PI/6;g.lineWidth=8;g.beginPath();g.moveTo(128+92*Math.sin(a),128-92*Math.cos(a));g.lineTo(128+106*Math.sin(a),128-106*Math.cos(a));g.stroke()}g.lineWidth=16;g.lineCap='round';g.beginPath();g.moveTo(128,128);g.lineTo(128+58*Math.sin(4*PI/3),128-58*Math.cos(4*PI/3));g.stroke();g.lineWidth=10;g.beginPath();g.moveTo(128,128);g.lineTo(128,40);g.stroke()})}),town,0,10.6,-39.95,false);
const TW=town.children.slice(TW0);TW.forEach(o=>o.userData.x=o.position.x);
// rule sign
const sign=new T.Group();town.add(sign);box(.2,3,.2,M(0x8a8f99),sign,-1,1.5,-.1,.03);box(.2,3,.2,M(0x8a8f99),sign,1,1.5,-.1,.03);
box(3.1,2,.16,M(0xffffff),sign,0,3,0,.08);mesh(new T.PlaneGeometry(2.9,1.8),B(0xffffff,{map:tex(580,360,g=>{g.fillStyle='#c81d2d';g.fillRect(0,0,580,360);g.fillStyle='#fff';g.textAlign='center';g.font='900 54px Inter';g.fillText('TOWN RULE #1',290,78);g.fillRect(40,100,500,7);g.font='900 74px Inter';g.fillText("DON'T",290,200);g.fillText('LOOK BACK',290,290)})}),sign,0,3,.09,false);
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
let focus=8,NZ=0,RF=null,PF=0,GL=null;const ROT=new Set([99]),NEAR=new Set([99]);let SHI=0,U=0,K1=0,mid=9;
function C(px,py,pz,tx,ty,tz,f=50,sh=0,t=0){let dx=px-tx,dy=py-ty,dz=pz-tz;const two=!NZ&&mid>0&&U>=mid;
 if(two&&ROT.has(SHI)){const a=(SHI%2?.34:-.34);[dx,dz]=[(dx*Math.cos(a)+dz*Math.sin(a))*.74,(dz*Math.cos(a)-dx*Math.sin(a))*.74];dy*=.6}
 else if(two&&NEAR.has(SHI)){dx*=.8;dy*=.8;dz*=.8}
 const lu=two?U-mid:U,z=NZ?1:1-.045*Math.min(lu,2.2)+.10*Math.exp(-lu*11);dx*=z;dy*=z;dz*=z;
 cam.position.set(tx+dx+(sh+.012)*Math.sin(t*(sh?61:1.9)),ty+dy+(sh+.012)*Math.sin(t*(sh?73:2.3)+1),tz+dz);cam.fov=f;cam.updateProjectionMatrix();cam.lookAt(tx,ty,tz);focus=Math.hypot(dx,dy,dz);K1=SHI&&!NZ?Math.exp(-lu*13):0}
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
// ---------- cast ----------
const SKN=0xd9a071;
const eli=person({shirt:0xe5484d,pants:0x2f3e63,hair:0x2a1810,style:'curly',hood:0xb93237,L:.72,s:.95,skin:SKN,shoe:0xf4f4f4});
const eliS=person({shirt:0xe5484d,pants:0x2f3e63,hair:0x2a1810,style:'curly',hood:0xb93237,L:.42,s:.8,skin:SKN,shoe:0xf4f4f4});
const maya=person({shirt:0xe0337f,hood:0xb3205f,pants:0x3d5a98,hair:0x2a1810,style:'long',L:.92,skin:SKN,shoe:0xf4f4f4});
const mum=person({shirt:0xd94f8a,pants:0x4a3f8f,hair:0x5b341b,style:'long',L:.98});
const man=person({shirt:0x3f8f5b,pants:0x4d3b2f,hair:0x3a2416,style:'short',L:1.0,skin:skins[0]});
const wife=person({shirt:0xf08a3c,pants:0x4b3f6b,hair:0x8c3b1b,style:'long',L:.92,skin:skins[3]});
const gran=person({shirt:0x9d8df1,pants:0x5a4a6a,hair:0xd8d8e0,style:'bun',L:.72,skin:skins[0]});
const teach=person({shirt:0x5a6fd6,pants:0x33384f,hair:0xb9b9c4,style:'bun',L:1.0,skin:skins[1]});
const GH=[0,1,2,3,4,5,6,7,8].map(i=>person({shirt:cols[(i*3+2)%10],pants:0x445069,hair:hairs[(i*3+1)%10]||0x333333,style:['long','short','bald','bun','spiky','short','long','bun','short'][i],L:.82+.05*(i%4),skin:skins[(i*5+1)%6]}));
const mkHat=()=>{const g=new T.Group(),b=M(0x6b4a2f);mesh(new T.CylinderGeometry(.66,.66,.06,28),b,g,0,0,0);mesh(new T.CylinderGeometry(.36,.42,.4,24),b,g,0,.2,0);mesh(new T.CylinderGeometry(.425,.43,.1,24),M(0x2a1d14),g,0,.07,0);return g};
const hatOn=mkHat();hatOn.position.y=.76;man.head.add(hatOn);const hatOff=mkHat();S.add(hatOff);
// see-through "forgotten" look + crumble plane
const PALE=new T.Color(0xa9c6f2),PLN=new T.Plane(new T.Vector3(0,-1,0),99);
const mats=c=>c.mats??=(()=>{const s=new Set(),ms=[];c.root.traverse(o=>{if(o.isMesh){s.add(o.material);ms.push(o)}});c.ms=ms;return[...s].map(x=>({x,c0:x.color.clone(),em:x.emissive?.clone(),tr:x.transparent}))})();
function ghost(c,op=.75,tint=.72){const g=op<1;for(const q of mats(c)){q.x.transparent=g||q.tr;q.x.opacity=op;const f=q.x==c.face.material;if(!f)q.x.color.copy(q.c0).lerp(PALE,g?tint*.52:0);if(q.x.emissive)q.x.emissive.setHex(g?0x18233f:0);if(f)q.x.depthWrite=false}c.ms.forEach(o=>o.castShadow=!g&&o!=c.face);c.face.renderOrder=2;c.isG=g}
for(const c of[man,maya])for(const q of mats(c))q.x.clippingPlanes=[PLN];
R.setTransparentSort((a,b)=>a.renderOrder-b.renderOrder||a.z-b.z);
const DU=[...Array(230)].map((_,i)=>{const o=mesh(new T.BoxGeometry(1,1,1),M(0xffffff),S,0,0,0,false);return{o,a:rnd(),b:rnd(),c:rnd(),d:rnd(),r:rnd()*6}});
function crumble(c,x,y,z,u,D=.75,H=3.9,cs){ // erodes from the top down, bits blow away
 const h=y+H*(1-cl(u/D));PLN.constant=u<=0?99:h;const lg=2*c.L;DU.forEach(p=>{const py=p.b*H,t0=D*(1-py/H),w=u-t0;p.o.visible=w>0&&w<.95;if(!p.o.visible)return;const s=.17*(1-w/.95)*(.5+p.c);p.o.scale.setScalar(s);const wd2=py>lg+.97?.4:.5;p.o.position.set(x+(p.a-.5)*2*wd2+w*w*2.6+w*(p.c-.2),y+py+w*(p.d*1.6-.1)+.25*Math.sin(w*6+p.r),z+(p.d-.5)*.6+w*(p.c-.5));p.o.rotation.set(p.r+w*5,p.r,w*4);p.o.material.color.setHex(cs??(py<lg?c.o.pants:py<lg+.97?c.o.shirt:py<lg+1.55?c.o.skin:c.o.hair))})}
function puffDust(x,y,z,u,n,r,hex){DU.slice(0,n).forEach(p=>{const w=(u-p.b*.9);p.o.visible=w>0&&w<1.1;if(!p.o.visible)return;p.o.scale.setScalar(.09*(1-w/1.1)*(.5+p.c));p.o.position.set(x+(p.a-.5)*r+w*.9,y+(p.d-.5)*r+w*.7,z+(p.c-.5)*r);p.o.rotation.set(p.r+w*4,p.r,0);p.o.material.color.setHex(hex)})}
const TWX=x=>TW.forEach(o=>o.position.x=x+o.userData.x);
// spoon
const mkSpoon=(mt)=>{const g=new T.Group();const b=mesh(new T.SphereGeometry(1,28,20),mt,g,0,.62,0);b.scale.set(.21,.29,.07);box(.085,1.15,.05,mt,g,0,-.2,0,.02);const e=mesh(new T.SphereGeometry(1,16,12),mt,g,0,-.74,0);e.scale.set(.075,.14,.04);return g};
const steel=new T.MeshPhongMaterial({color:0xcfd8e6,specular:0xffffff,shininess:120,emissive:0x2c3648}),spoon=mkSpoon(steel);eli.aL.add(spoon);
// kitchen
const KX=600,kit=new T.Group();S.add(kit);kit.position.x=KX;box(16,.2,16,M(0xb07a4c),kit,0,-.1,0,0);for(let i=-7;i<8;i++)box(.03,.01,16,M(0x8e5f38),kit,i,.01,0,0);box(16,10,.2,M(0xf4c987),kit,0,5,-4,0);box(16,1.9,.12,M(0xe8a765),kit,0,.95,-3.86,0);box(16,.12,.2,wh,kit,0,1.95,-3.8,0);
box(2.5,2.6,.14,wh,kit,2.5,4.6,-3.86,.05);const kwin=box(2.2,2.3,.16,B(0x2b3a74),kit,2.5,4.6,-3.84,.03);box(.1,2.3,.2,wh,kit,2.5,4.6,-3.8,0);box(2.2,.1,.2,wh,kit,2.5,4.6,-3.8,0);
for(const x of[-3.6,-2.1]){box(1.4,1.9,.8,M(0xd9603f),kit,x,5.1,-3.5,.08);mesh(new T.SphereGeometry(.07,10,8),M(0xffe2a0),kit,x+.45,4.5,-3.06)}box(3.2,2,1.1,M(0xd9603f),kit,-2.85,1,-3.35,.08);box(3.4,.16,1.3,M(0xfff1da),kit,-2.85,2.08,-3.3,.05);
box(4.9,.18,1.9,M(0x9a5c33),kit,0,1.5,0,.08);for(const x of[-2.2,2.2])for(const z of[-.7,.7])box(.2,1.45,.2,M(0x7d4726),kit,x,.72,z,.04);
for(const x of[-1.55,0,1.55]){box(1,.14,.9,M(0x7d4726),kit,x,.86,-1.45,.05);for(const q of[-.38,.38])box(.12,1.6,.12,M(0x7d4726),kit,x+q,1.6,-1.88,.03);for(const y of[1.7,2.25])box(.88,.16,.1,M(0x9a5c33),kit,x,y,-1.88,.04)}
mesh(new T.ConeGeometry(.75,.6,28,1,true),M(0xffb703,{side:2,emissive:0x5a3a00}),kit,0,5.3,0);mesh(new T.CylinderGeometry(.02,.02,5,6),M(0x333333),kit,0,8,0);
const plate=()=>{const g=new T.Group();kit.add(g);mesh(new T.CylinderGeometry(.5,.36,.09,36),wh,g,0,0,0);const r=mesh(new T.CylinderGeometry(.34,.34,.02,36),M(0xd8e6f5),g,0,.05,0);return g};const pls=[plate(),plate(),plate()];
{const c=mesh(new T.CylinderGeometry(.24,.2,.5,20),M(0x5aa9e6),kit,2.05,1.84,.25);for(let i=0;i<4;i++){const s2=mkSpoon(M(0xb9793f));kit.add(s2);s2.scale.setScalar(.7);s2.position.set(2.05+(i%2?.08:-.08),2.25,.25+(i>1?.07:-.07));s2.rotation.set(.1*(i-1.5),0,.22*(i-1.5))}}
const sitAt=(c,x,p,t)=>{put(c,{x:KX+x,y:.72,z:-1.35,sit:1,...p},t);c.legs.forEach(l=>{l.a.rotation.x=-PI/2;l.k.rotation.x=PI/2})};
// classroom
const CX=700,cls=new T.Group();S.add(cls);cls.position.x=CX;box(16,.2,20,M(0xc99c66),cls,0,-.1,0,0);box(16,18,.2,M(0xbfe3d0),cls,0,9,-6,0);box(7.2,3.4,.16,M(0x8a5a34),cls,0,4.9,-5.86,.06);
mesh(new T.PlaneGeometry(6.8,3),B(0xffffff,{map:tex(1020,450,g=>{g.fillStyle='#2d6a4f';g.fillRect(0,0,1020,450);g.fillStyle='#eefbf2';g.font='600 104px Cap';g.fillText('Lesson 1:',60,140);g.font='600 84px Cap';g.fillText('horn safety',60,270);g.fillRect(60,320,560,6)})}),cls,0,4.9,-5.76,false);
const desks=[[-2.3,-1.6],[0,-1.6],[2.3,-1.6],[-2.3,1],[2.3,1]];desks.forEach(([x,z])=>{box(1.5,.14,.95,M(0xe0a458),cls,x,1.25,z,.05);for(const a of[-.6,.6])box(.12,1.2,.12,M(0x7f8796),cls,x+a,.6,z,.03)});
const fan=new T.Group();cls.add(fan);fan.position.set(1.0,8.1,-.4);box(.12,3,.12,M(0x777777),fan,0,1.5,0,0);const fanB=new T.Group();fan.add(fanB);for(let i=0;i<4;i++){const b=box(2.2,.07,.5,M(0x9a6a40),fanB,Math.cos(i*PI/2)*1.3,0,-Math.sin(i*PI/2)*1.3,.03);b.rotation.y=i*PI/2}
const planes=[...Array(7)].map((_,i)=>{const o=mesh(new T.ConeGeometry(.16,.6,3),wh,cls);return{o,s:.6+rnd()*.7,y:1.7+rnd()*1.7,z:-3+rnd()*5,p:rnd()*8,d:i%2?1:-1}}),balls=[...Array(9)].map((_,i)=>({o:mesh(new T.DodecahedronGeometry(.13),M([0xffffff,0xef476f,0xffd166][i%3]),cls),p:rnd()*3,x:(rnd()-.5)*5,z:-2.5+rnd()*4,d:i%2?1:-1}));
// boarded mirror
const MX=800,mir=new T.Group();S.add(mir);mir.position.x=MX;box(14,.2,12,M(0x7a4e3a),mir,0,-.1,0,0);box(14,11,.2,M(0x6f7fc0),mir,0,5.5,-3,0);for(let i=-9;i<10;i++)box(.22,11,.04,M(0x7f8fd0),mir,i*.75,5.5,-2.88,0);box(14,.5,.2,wh,mir,0,.25,-2.8,.03);
const mf=mesh(new T.CylinderGeometry(1.35,1.35,.2,48),M(0xe0a030),mir,.55,4,-2.75);mf.rotation.x=PI/2;mf.scale.set(1,1,1.45);const mg=mesh(new T.CylinderGeometry(1.14,1.14,.24,48),M(0xcfeaff,{emissive:0x35506a}),mir,.55,4,-2.73);mg.rotation.x=PI/2;mg.scale.set(1,1,1.5);
const planks=[[.55,4.9,.35],[.55,3.1,-.3],[.55,4.0,.05]].map(([x,y,r])=>{const g=new T.Group();mir.add(g);g.position.set(x,y,-2.5);g.rotation.z=r;box(3.7,.52,.14,M(0xb9793f),g,0,0,0,.04);for(const a of[-1.6,1.6])for(const b of[-.12,.12])mesh(new T.SphereGeometry(.05,8,6),M(0x333842),g,a,b,.08);return g});
// bike
const bike=new T.Group();S.add(bike);{const f=M(0x3fa7f5),w=M(0x22252e);for(const x of[-.75,.75])mesh(new T.TorusGeometry(.48,.07,10,28),w,bike,x,.5,0);for(const[x,y,l,a]of[[0,.95,1.2,0],[-.35,.75,.9,.95],[.35,.7,.95,-1.1]]){const b=box(l,.09,.09,f,bike,x,y,0,.03);b.rotation.z=a}box(.1,.6,.1,f,bike,.68,1.0,0,.03);box(.1,.08,.8,w,bike,.68,1.32,0,.03);box(.4,.1,.22,w,bike,-.45,1.2,0,.04)}
SK.dawn=skyT('#4a4a8c','#e58a7a','#ffd59a');
function dawn(q){if(q<=0)return;S.background=q>.5?SK.dawn:SK.night;S.fog.color.set(0x34447a).lerp(new T.Color(0xf0a98c),q);hemi.color.lerp(new T.Color(0xffd9c4),q);sun.color.lerp(new T.Color(0xffb27a),q);sun.intensity=1.5+1.0*q}
const walkers=(c,x,z,u,p={},t=0)=>put(c,{x,z,walk:u*8.5+c.id*1.3,amp:.5,face:'open|smile',...p},t);
const kin=()=>{env('in',KX,0);hemi.color.set(0xffe9cf);hemi.groundColor.set(0xc08a5a);hemi.intensity=1.5;sun.color.set(0xffe0b0);sun.intensity=1.9};
// ---------- unicorn town ----------
const noah=person({shirt:0xffc93c,pants:0x3566c9,hair:0x5b341b,style:'spiky',hood:0xe0a81f,L:.72,s:.95,shoe:0xe5383b});
const kid=person({shirt:0x35b56a,pants:0x3b3f63,hair:0x2b1b12,style:'curly',hood:0x25914f,L:.46,s:.85,skin:skins[1],shoe:0xffffff});
const mail=person({shirt:0x5aa2e8,pants:0x2f4b8a,hair:0x555555,style:'short',L:.98,skin:skins[5]});
{const b=M(0x2f4b8a);mesh(new T.CylinderGeometry(.47,.46,.26,26),b,mail.head,0,.8,0);const v=mesh(new T.CylinderGeometry(.36,.36,.05,24),b,mail.head,0,.7,.28);v.scale.z=.8;box(.7,.62,.3,M(0x9a6a40),mail.up,-.62,.05,.12,.08);const s=box(.09,1.35,.06,M(0x7d4f2c),mail.up,-.05,.5,.3,.02);s.rotation.z=-.75}
const RBW=[0xff6b8a,0xffb14e,0xffe066,0x6fdc8c,0x5cc8ff,0xb48cff];
function mkUni(body,off=0,one){const g=new T.Group();S.add(g);const b=M(body),in1=new T.Group();g.add(in1);const col=k=>M(one??RBW[(k+off)%6]);
 box(1.02,1.02,2.05,b,in1,0,1.95,0,.34);const n=box(.52,1.35,.62,b,in1,0,2.72,.92,.22);n.rotation.x=.42;
 const h=new T.Group();h.position.set(0,3.38,1.25);in1.add(h);box(.66,.68,.78,b,h,0,0,0,.24);box(.54,.42,.5,M(0xffd9e6),h,0,-.14,.5,.17);for(const s of[-1,1]){mesh(new T.SphereGeometry(.032,8,6),M(0x8a4a62),h,s*.11,-.08,.75,false);const e=mesh(new T.SphereGeometry(.115,16,12),B(0x1a1420),h,s*.285,.1,.3,false);e.scale.set(.75,1.15,.75);mesh(new T.SphereGeometry(.038,8,6),B(0xffffff),h,s*.325,.16,.375,false);const r=mesh(new T.ConeGeometry(.12,.32,10),b,h,s*.24,.42,-.12);r.rotation.z=-s*.25}
 const hn=new T.Group();hn.position.set(0,.36,.2);hn.rotation.x=.3;h.add(hn);const gd=M(0xffd23f,{emissive:0x6b4a00});mesh(new T.ConeGeometry(.13,.95,16),gd,hn,0,.45,0);for(let i=0;i<4;i++){const r=mesh(new T.TorusGeometry(.115-.024*i,.02,6,18),M(0xfff1b8),hn,0,.1+i*.19,0);r.rotation.x=PI/2+.25}
 for(let i=0;i<7;i++){const k=i/6;mesh(new T.SphereGeometry(.25-.03*k,14,10),col(i),in1,.05*Math.sin(i*2),3.86-1.55*k,.86-.72*k)}mesh(new T.SphereGeometry(.2,14,10),col(1),h,-.1,.4,.16);mesh(new T.SphereGeometry(.17,14,10),col(3),h,.13,.38,.2);
 const tl=new T.Group();tl.position.set(0,2.25,-1);in1.add(tl);for(let i=0;i<6;i++)mesh(new T.SphereGeometry(.25-.018*i,14,10),col(i),tl,0,-.23*i,-.14-.1*i-.02*i*(5-i));
 const legs=[[.3,.7],[-.3,.7],[.3,-.7],[-.3,-.7]].map(([x,z])=>{const a=new T.Group();a.position.set(x,1.6,z);in1.add(a);box(.36,1.5,.38,b,a,0,-.68,0,.14);box(.4,.28,.42,gd,a,0,-1.46,0,.08);return a});
 return{g,in1,h,tl,legs,hn}}
const UN=[[0xffffff,0],[0xffd6e8,4,0xff5fa2],[0xd9ecff,0,0x4f9dff],[0xffffff,3],[0xe9dcff,0,0x9a6bff],[0xfff3c9,0,0xff9f43],[0xd6f7e4,0,0x2cb67d],[0xffffff,1]].map(a=>mkUni(...a));
function uni(i,p={},t=0){const o=UN[i];o.g.visible=true;const s=p.s??1,r=p.run;o.g.scale.setScalar(s);o.g.position.set(p.x??0,p.y??0,p.z??0);o.g.rotation.set(0,p.ry??0,0);const bob=r!=null?Math.abs(Math.sin(r))*.14:0;o.in1.position.y=bob;o.in1.rotation.x=-(p.rear??0);o.in1.position.z=-(p.rear??0)*1.1;
 o.legs.forEach((l,k)=>{l.rotation.x=r!=null?Math.sin(r+(k%3?PI:0))*(p.amp??.55):0;if(p.rear&&k<2)l.rotation.x=-.9*p.rear-.35*Math.sin(t*12+k*2)});o.h.rotation.set((p.hx??0)+.05*Math.sin(t*2.2+i),p.hy??.1*Math.sin(t*1.3+i*2),p.hz??0);o.tl.rotation.set(.12*Math.sin(t*3+i),0,.22*Math.sin(t*4+i));return o}
// somebody sitting on unicorn i
function mountU(c,i,p,t,q={}){uni(i,p,t);const s=p.s??1,bob=p.run!=null?Math.abs(Math.sin(p.run))*.14:0,ry=p.ry??0,re=p.rear??0,bk=-.12-re*1.5;put(c,{sit:1,ry,aL:.75,face:'joy|grin',...q,x:(p.x??0)+Math.sin(ry)*bk*s,z:(p.z??0)+Math.cos(ry)*bk*s,y:(p.y??0)+(2.38+bob+re*.35)*s,lean:-re*.6},t);const k=(q.k??.82)*s;c.root.scale.setScalar(k);c.legs.forEach((l,j)=>{l.a.rotation.set(-.75,0,j?-.75:.75);l.k.rotation.x=.9})}
// dog
const dog=new T.Group();S.add(dog);const dgH=new T.Group(),dgT=new T.Group();{const b=M(0xb9793f),w=M(0xfff1dc),k=B(0x1a1420);box(.52,.5,.85,b,dog,0,.5,0,.16);box(.4,.3,.3,w,dog,0,.44,.35,.1);dgH.position.set(0,.98,.42);dog.add(dgH);box(.6,.54,.5,b,dgH,0,0,0,.17);box(.36,.27,.3,w,dgH,0,-.1,.34,.1);mesh(new T.SphereGeometry(.075,10,8),k,dgH,0,-.01,.5,false);for(const s of[-1,1]){mesh(new T.SphereGeometry(.055,10,8),k,dgH,s*.15,.1,.26,false);box(.15,.4,.2,M(0x7d4726),dgH,s*.34,-.02,-.02,.06);for(const z of[-.28,.3])box(.17,.4,.17,b,dog,s*.17,.18,z,.06)}box(.14,.2,.04,M(0xff6b8a),dgH,0,-.27,.44,.03);dgT.position.set(0,.7,-.42);dog.add(dgT);box(.12,.42,.12,b,dgT,0,.18,-.06,.05)}
// rainbow behind the town
const bow=new T.Group();S.add(bow);RBW.forEach((c,i)=>{const r=mesh(new T.TorusGeometry(25-i*1.1,.56,6,60,PI),B(c,{transparent:true,opacity:.6,fog:false,depthWrite:false}),bow,0,-3,-70,false);r.receiveShadow=false});
// school bus (faces +x)
const bus=new T.Group();S.add(bus);{const y=M(0xffc21a),k=M(0x24262e);box(7.4,1.25,2.5,y,bus,0,1.35,0,.16);box(7.4,.4,2.5,y,bus,0,4.35,0,.16);for(const x of[-3.55,-1.85,-.15,1.55,3.3])box(.24,2.2,.2,y,bus,x,3.05,1.12,.05);box(7.2,2.2,.12,M(0xe0a010),bus,0,3.05,-1.15,.04);box(1.3,1.2,2.4,y,bus,4.2,1.33,0,.2);box(7.42,.16,2.54,k,bus,0,1.55,0,.02);for(const x of[-2.4,2.6]){const w=mesh(new T.CylinderGeometry(.62,.62,.4,26),k,bus,x,.62,1.15);w.rotation.x=PI/2;const h=mesh(new T.CylinderGeometry(.28,.28,.44,18),M(0xb8bcc8),bus,x,.62,1.17);h.rotation.x=PI/2}
 for(const x of[-2.7,-1,.7,2.4])box(.24,1.3,1.6,M(0x3d5a80),bus,x-.55,2.5,-.1,.1);mesh(new T.PlaneGeometry(3,.42),B(0xffffff,{transparent:true,map:tex(600,84,g=>{g.fillStyle='#24262e';g.font='900 70px Inter';g.textAlign='center';g.fillText('SCHOOL BUS',300,66)})}),bus,.1,1.86,1.262,false)}
// front porch
const PX=900,por=new T.Group();S.add(por);por.position.x=PX;{const g=mesh(new T.PlaneGeometry(60,40),M(0x67b84c),por,0,-.02,0);g.rotation.x=-PI/2;const p=mesh(new T.PlaneGeometry(2.6,12),M(0xc9c5bb),por,-.9,0,7);p.rotation.x=-PI/2;const st=siding('#8ecae6');st.wrapS=st.wrapT=T.RepeatWrapping;st.repeat.set(4,2.2);box(20,12,.3,new T.MeshLambertMaterial({map:st}),por,0,6,-3,0);box(7.6,.4,3.6,M(0xb07a4c),por,0,.2,-1.3,.05);for(let i=-3;i<=3;i++)box(.04,.01,3.6,M(0x8e5f38),por,i,.405,-1.3,0);box(2.8,.2,.7,M(0xc48a58),por,-.9,.1,.85,.04);
 box(8.4,.35,4.2,M(0xa8483a),por,0,6.5,-1.2,.05);box(8.4,.3,.2,wh,por,0,6.2,.8,.04);for(const x of[-3.5,3.5])box(.34,5.9,.34,wh,por,x,3.2,.3,.06);box(2.3,4.1,.12,wh,por,-.9,2.4,-2.84,.05)}
const hall=box(1.9,3.7,.1,B(0x2a1c14),por,-.9,2.25,-2.8,.02),door=new T.Group();por.add(door);door.position.set(-1.85,.42,-2.72);box(1.9,3.66,.14,M(0xc1443c),door,.95,1.83,0,.05);for(const y of[1,2.6])box(1.3,1.1,.06,M(0xa5372f),door,.95,y,.08,.05);mesh(new T.SphereGeometry(.09,12,10),M(0xffd23f),door,1.65,1.75,.14);
const pw=box(1.6,1.7,.12,B(0xffe9a8),por,1.9,3.2,-2.82,.03);box(1.9,2,.08,wh,por,1.9,3.2,-2.86,.03);box(.08,1.7,.16,wh,por,1.9,3.2,-2.8,0);box(1.6,.08,.16,wh,por,1.9,3.2,-2.8,0);
const plamp=mesh(new T.SphereGeometry(.17,14,10),B(0xffe9a8),por,.42,3.9,-2.55,false),mbox=new T.Group();por.add(mbox);box(.16,1.7,.16,M(0x8a5a34),mbox,0,.85,0,.03);box(.6,.6,1,M(0x4b6cb7),mbox,0,1.95,0,.2);box(.06,.4,.14,M(0xe5383b),mbox,.34,2.15,.2,.02);
// pink delivery box
const pbx=new T.Group(),plid=new T.Group();S.add(pbx);{const p=M(0xff7fb6),r=M(0xfff3a8);box(1.9,1.7,1.9,p,pbx,0,.85,0,.06);box(.3,1.72,1.94,r,pbx,0,.86,0,.03);pbx.add(plid);box(2.05,.34,2.05,M(0xff5fa2),plid,0,0,0,.06);box(.32,.36,2.08,r,plid,0,0,0,.03);for(const s of[-1,1]){const b=mesh(new T.TorusGeometry(.24,.08,10,20),r,plid,s*.24,.34,0);b.rotation.z=s*.5}}
// THE box: black, chained, with air holes
const crate=new T.Group(),clid=new T.Group(),cbody=new T.Group();S.add(crate);crate.add(cbody);cbody.add(clid);const glowM=B(0x0a0610),dk=M(0x25222e),dk2=M(0x38333f),stl=new T.MeshPhongMaterial({color:0x9aa3b5,specular:0xffffff,shininess:80});
box(2.5,2.5,2.5,dk,cbody,0,1.25,0,.05);for(const x of[-1.17,1.17])box(.26,2.5,.1,dk2,cbody,x,1.25,1.26,.03);for(const y of[.13,2.36])box(2.5,.26,.1,dk2,cbody,0,y,1.26,.03);clid.position.set(0,2.6,-1.25);box(2.66,.26,2.66,dk2,clid,0,0,1.25,.05);
const holes=[[-.62,2.0],[-.3,2.0],[.3,2.0],[.62,2.0]].map(([x,y])=>mesh(new T.CircleGeometry(.105,20),glowM,cbody,x,y,1.262,false));
const link=(x,y,z,r,k)=>{const l=mesh(new T.TorusGeometry(.115,.036,8,16),stl,ch,x,y,z);l.scale.y=1.35;l.rotation.set(0,k%2?1.1:0,r);return l},ch=new T.Group();cbody.add(ch);for(let i=0;i<13;i++){const k=i/12,a=mix(-1.2,1.2,k);link(a,mix(.25,1.75,k),1.37,PI/2+.56,i);link(a,mix(1.75,.25,k),1.40,PI/2-.56,i)}
const plock=new T.Group();ch.add(plock);plock.position.set(0,.92,1.52);box(.5,.44,.18,M(0xe0a030),plock,0,0,0,.07);const sh2=mesh(new T.TorusGeometry(.16,.045,8,20,PI),stl,plock,0,.2,0);box(.07,.16,.02,M(0x1a1420),plock,0,-.02,.1,.01);
const label=mesh(new T.PlaneGeometry(1.15,.52),B(0xffffff,{map:tex(460,208,g=>{g.fillStyle='#fff8ea';g.fillRect(0,0,460,208);g.fillStyle='#c81d2d';g.fillRect(0,0,460,42);g.fillStyle='#fff';g.font='900 28px Inter';g.textAlign='center';g.fillText('SPECIAL DELIVERY',230,31);g.fillStyle='#1a1420';g.font='600 100px Cap';g.fillText('TO: NOAH',230,160)})}),cbody,0,1.62,1.45,false);
const eyeG=new T.Group();cbody.add(eyeG);eyeG.position.set(-.62,2.0,1.268);mesh(new T.CircleGeometry(.1,20),B(0xff8fd0),eyeG,0,0,0,false);mesh(new T.CircleGeometry(.05,16),B(0x1a0a18),eyeG,0,0,.004,false);
const gl=new T.PointLight(0xff5fd0,0,9,1.2);S.add(gl);
function box2(p={}){crate.visible=true;crate.position.set(PX+(p.x??.75),p.y??.02,p.z??1.1);crate.rotation.set(0,p.ry??0,0);crate.scale.setScalar(p.s??1);const j=p.j??0;cbody.position.set(j*.07*Math.sin(p.t*71),j*.16,0);cbody.rotation.set(0,0,j*.05*Math.sin(p.t*53));clid.rotation.x=-(p.lid??0);const g=p.glow??0;glowM.color.set(0x0a0610).lerp(new T.Color(0xff6fd6),g);gl.intensity=26*g;gl.position.set(crate.position.x,2.4,crate.position.z+2);eyeG.visible=!!p.eye;eyeG.scale.y=p.eye??1;label.visible=!p.nl}
// cake + banner + cardboard unicorn + bedG
const cake=new T.Group();kit.add(cake);{mesh(new T.CylinderGeometry(.5,.5,.42,30),M(0xff9ac6),cake,1.05,1.82,.1);mesh(new T.CylinderGeometry(.52,.52,.12,30),wh,cake,1.05,2.06,.1);mesh(new T.CylinderGeometry(.05,.05,.34,10),M(0x5cc8ff),cake,1.05,2.28,.1)}const flame=mesh(new T.SphereGeometry(.075,10,8),B(0xffc21a),cake,1.05,2.52,.1,false);
const ban=mesh(new T.PlaneGeometry(3.4,1.05),B(0xffffff,{map:tex(816,252,g=>{g.fillStyle='#fff3c9';g.fillRect(0,0,816,252);g.fillStyle='#ff5fa2';g.fillRect(0,0,816,18);g.fillRect(0,234,816,18);g.fillStyle='#3a2a4a';g.textAlign='center';g.font='600 96px Cap';g.fillText('STILL WAITING',408,122);g.font='600 74px Cap';g.fillStyle='#e5383b';g.fillText('YEAR 4',408,208)})}),kit,.1,4.75,-3.6,false);
const fake=new T.Group();S.add(fake);const fh=new T.Group();{const cb=M(0xc99c66),st=box(.12,.12,3,M(0x9a6a40),fake,0,0,.2,.04);fake.add(fh);fh.scale.setScalar(.8);fh.position.set(0,.3,1.6);box(.72,.8,.8,cb,fh,0,0,0,.03);box(.56,.42,.42,M(0xdbb07c),fh,0,-.16,.55,.03);for(const s of[-1,1])mesh(new T.CircleGeometry(.09,16),B(0x1a1420),fh,s*.2,.16,.405,false);for(let i=0;i<9;i++)box(.09,.42,.05,M(RBW[i%6]),fake,(i%3-1)*.12,.02-.05*(i%2),-1.35-.05*i,.02).rotation.x=1.1;for(let i=0;i<5;i++)box(.12,.3,.14,M(RBW[i]),fh,0,.42-.17*i,-.44,.03)}
const fhorn=mesh(new T.ConeGeometry(.14,.7,12),M(0xdbb07c),S);
const bedG=new T.Group();mir.add(bedG);{box(2.6,.5,3.6,M(0x8a5a34),bedG,-.3,.4,-1,.08);box(2.5,.32,3.5,wh,bedG,-.3,.78,-1,.12);box(2.7,1.9,.22,M(0x7d4726),bedG,-.3,1.2,-2.75,.1);box(1.5,.3,.6,M(0xeaf1ff),bedG,-.3,1.05,-2.35,.13);box(1,1.15,.9,M(0x8a5a34),bedG,1.75,.6,-2.2,.06)}const blk=box(2.55,.55,2.2,M(0x18a0b5),bedG,-.3,1.08,-.45,.2);
const clk=new T.Group();bedG.add(clk);clk.position.set(1.75,1.5,-2.0);box(.95,.55,.4,M(0x24262e),clk,0,0,0,.1);mesh(new T.PlaneGeometry(.82,.4),B(0xffffff,{map:tex(328,160,g=>{g.fillStyle='#14080a';g.fillRect(0,0,328,160);g.fillStyle='#ff4b4b';g.textAlign='center';g.font='600 128px Cap';g.fillText('12:00',164,124)})}),clk,0,0,.205,false);
const post=mesh(new T.PlaneGeometry(1.7,2.2),B(0xb9bfe0,{map:tex(425,550,g=>{g.fillStyle='#ffe9f3';g.fillRect(0,0,425,550);g.textAlign='center';g.font='270px "Noto Color Emoji"';g.fillText('🦄',212,330);g.fillStyle='#ff5fa2';g.font='600 82px Cap';g.fillText('SOMEDAY',212,480)})}),bedG,-.3,4.7,-2.84,false);
const pap=tex(280,360,g=>{g.fillStyle='#fffdf5';g.fillRect(0,0,280,360);g.fillStyle='#b9c4da';for(let i=0;i<7;i++)g.fillRect(28,44+i*42,224,7);g.fillStyle='#e5262f';g.font='600 190px Cap';g.textAlign='center';g.fillText('A+',140,250)}),papM=()=>B(0xffffff,{map:pap,side:T.DoubleSide});
const papers=[0,1,2,3,4].map(i=>{const p=mesh(new T.PlaneGeometry(.5,.64),papM(),UN[7].hn,.02*(i%2),.86-.13*i,.1+.03*i,false);p.rotation.set(-.35,(i%2?.12:-.12),(i%2?.25:-.2));return p});
const A1=[0,1,2,3,4].map(()=>mesh(new T.PlaneGeometry(.72,.92),papM(),S,0,0,0,false));
const pcM=M(0xe8a64e),pcT=M(0xffd58a);const pc=(par,x,y,z,r=.36)=>{const g=new T.Group();par.add(g);g.position.set(x,y,z);mesh(new T.CylinderGeometry(r,r,.085,24),pcM,g);mesh(new T.CylinderGeometry(r*.86,r*.86,.095,24),pcT,g);return g};
const cakes=[0,1,2,3,4].map(i=>pc(UN[6].hn,.02*(i%2),.1+.11*i,0,.36-.02*i)),flyc=pc(S,0,0,0,.4),pile=new T.Group();kit.add(pile);for(let i=0;i<6;i++)pc(pile,.03*Math.sin(i*3),1.72+.1*i,.15,.52);box(.24,.1,.24,M(0xfff3a8),pile,0,2.33,.15,.03);
const fball=mesh(new T.SphereGeometry(.17,18,14),M(0xff3b4e),S);
const rtrail=new T.Group();S.add(rtrail);RBW.forEach((c,i)=>{const b=box(.13,.15,13,B(c,{transparent:true,opacity:.85}),rtrail,0,.4-.15*i,-7.2,0);b.castShadow=b.receiveShadow=false});
function TR(x,y,z,ry){rtrail.visible=true;rtrail.position.set(x,y,z);rtrail.rotation.y=ry}
let SPD=0;
function spdo(w){g2.save();g2.strokeStyle='rgba(255,255,255,.55)';g2.lineCap='round';for(let i=0;i<34;i++){const a=i*2.399+Math.floor(w*30)*.7,r=620+170*((i*37%10)/10),l=260+140*((i*13%7)/7);g2.lineWidth=5+i%5;g2.beginPath();g2.moveTo(W/2+Math.cos(a)*r,900+Math.sin(a)*r*1.35);g2.lineTo(W/2+Math.cos(a)*(r+l),900+Math.sin(a)*(r+l)*1.35);g2.stroke()}
 const p=back(cl(w/.25)),n=Math.round(200*cl(w/.7));g2.translate(W/2,1390);g2.rotate(-.04);g2.scale(p,p);g2.fillStyle='#171a24';g2.beginPath();g2.roundRect(-250,-88,500,176,40);g2.fill();g2.lineWidth=9;g2.strokeStyle='#ffd23f';g2.stroke();g2.fillStyle='#ffd23f';g2.textAlign='center';g2.textBaseline='middle';g2.font='600 104px Cap';g2.fillText(n+' MPH',0,6);g2.restore()}
const UALL=[...papers,...A1,...cakes,flyc,pile,fball,rtrail,...UN.map(o=>o.g),dog,bow,bus,pbx,crate,fake,fhorn];
const night2=()=>{env('night',PX,0);hall.material.color.set(0x2a1c14);pw.material.color.set(0x55639a);plamp.visible=true};
const day2=()=>{env('day',PX,0);hall.material.color.set(0x2a1c14);pw.material.color.set(0xcdeeff);door.rotation.y=0};
let NT=-1;
const knocks=()=>{const v=wd(23,'knocked');return[v+.12,v+.42,v+.86]},kn=t=>Math.max(0,...knocks().map(k=>t>k?Math.exp(-(t-k)*7):0));
const SH=[
 // 0 everybody has a unicorn
 [0,(u,k,t)=>{env('day');bow.visible=true;C(.3,2.75,7.9-.7*k,.05,2.75,-1,50,0,t);put(noah,{x:0,z:.2+u*.35,walk:u*6,amp:.32,face:'sad|frown',hx:.1,hy:.25*Math.sin(u*2.2)},t);
  mountU(folk[1],0,{x:-1.75,z:-1.7+u*.75,run:u*9,ry:.12},t,{aR:2.7+.3*Math.sin(t*12)});mountU(folk[2],1,{x:1.8,z:-2.3+u*.8,run:u*9+1,ry:-.1},t,{aR:2.6});mountU(folk[4],2,{x:-2.6,z:-6.4+u,run:u*9+2},t);mountU(folk[6],4,{x:2.5,z:-7.2+u,run:u*9+3},t);mountU(folk[8],5,{x:-.95,z:-10.5+u,run:u*9+4},t)}],
 // 1 everybody. except me.
 [s(1),(u,k,t)=>{env('day');bow.visible=true;NZ=1;const v=wd(1,'except')-s(1)-.06;if(u<v){C(-.3+u*.8,3.9,6.6,0+u*.5,3.35,-1.5,50,0,t);[[-1.55,3],[0,6],[1.55,7]].forEach(([x,i],j)=>mountU(folk[[0,3,9][j]],i,{x,z:-1.5-.3*(j%2),hy:.1},t,{aR:2.6+.3*Math.sin(t*13+j),out:.2}))}
  else{const w=u-v;C(0,2.7-.1*w,7.2-1.1*ss(w,0,1.1),0,2.25,-.5,44,0,t);put(noah,{x:0,z:-.5,face:'sad|frown',hx:.12,aL:0,out:.03},t);[[-2.6,2],[2.7,4]].forEach(([x,i],j)=>uni(i,{x:x+(j?1:-1)*w*1.2,z:-6,ry:j?PI/2:-PI/2,run:t*9},t))}}],
 // 2 the pink box
 [s(2),(u,k,t)=>{day2();const a=wd(2,'comes')-s(2)-.25,b=wd(2,'pink')-s(2);if(u<a){NZ=0;C(PX-.2,2.4,5.2-.4*k,PX-.75,2.0,-.6,46,0,t);put(kid,{x:PX-.8,y:.4+.35*Math.abs(Math.sin(t*8)),z:-.6,face:'joy|grin',aL:2.7+.3*Math.sin(t*15),out:.4},t)}
  else{NZ=1;const w=u-a,f=cl(w/.32),l=cl((u-b)/.5);C(PX+.3,3.1,9.0-.5*w,PX+.12,2.5,0,48,f>=1&&w<.5?.06:0,t);pbx.visible=true;pbx.position.set(PX+.75,5.5*(1-f*f),.9);const sq=w>.32?1-.16*Math.exp(-(w-.32)*9)*Math.cos((w-.32)*26):1;pbx.scale.set(1/Math.sqrt(sq),sq,1/Math.sqrt(sq));plid.position.set(l*1.7,1.85+l*2.6-l*l*1.0,-l*1.6);plid.rotation.set(-l*2,0,-l*2.6);
   if(l>0){const p=back(l*1.25);uni(1,{x:PX+.75,y:-1.75+1.15*p,z:.55,s:.78,hz:.12*Math.sin(t*9)},t);UN[1].legs.forEach(q=>q.visible=false);UN[1].tl.visible=false;UN[1].in1.children[0].visible=false;confet(t+3);conf.forEach(c=>{c.m.position.x+=PX;c.m.position.z=Math.max(c.m.position.z,-2.4)})}
   put(kid,{x:PX-1.15,y:.25*Math.abs(Math.sin(t*9)),z:1.0,ry:.45,face:'joy|scream',aL:2.7+.3*Math.sin(t*15),out:.4},t)}}],
 // 3 every unicorn does something different
 [s(3),(u,k,t)=>{env('day');bow.visible=true;NZ=1;C(-.5+k*1.0,3.0,9.4-.5*k,0,3.0,-1.5,50,0,t);
  mountU(folk[0],3,{x:-2.1,z:-1.2,ry:.3,rear:.45*Math.abs(Math.sin(u*4))},t,{aR:2.8});mountU(folk[3],6,{x:0,z:-3.2,y:.9+.35*Math.sin(u*7)},t,{aR:2.6});mountU(folk[9],2,{x:2.1,z:-1.2,ry:u*7},t,{face:'joy|scream',aL:2.4})}],
 // 4 best friend: flies
 [s(4),(u,k,t)=>{env('day');NZ=1;const v=wd(4,'he')-s(4)-.06;if(u<v){const x=-4.6+u*4.6,y=4.5+.35*Math.sin(u*5);C(.2,2.3,9.2,.1+u*.2,4.0,-1,54,0,t);mountU(folk[2],0,{x,y,z:-1.6,ry:PI/2-.35,run:t*9,amp:.5,s:.85},t,{aR:2.8+.3*Math.sin(t*11),face:'joy|grin'});TR(x-.3,y+1.3,-1.6,PI/2-.35);put(noah,{x:-.4,z:2.2,ry:PI-.35+.3*u,hx:-.45,aL:.05},t)}
  else{const w=u-v,z=-32+w*21,y=5.2+.4*Math.sin(w*6);C(3.6,y+4.2,z+7.4,.1,y+2.7,z,56,.02,t);mountU(folk[2],0,{x:0,y,z,run:t*13,amp:.8,ry:.12*Math.sin(w*5)},t,{face:'joy|scream',aR:2.8,aL:2.8});TR(0,y+1.6,z-.4,0)}}],
 // 5 teacher: grades homework
 [s(5),(u,k,t)=>{env('in',CX,0);fan.visible=false;NZ=1;const v=wd(5,'grades')-s(5)-.05,w=Math.max(0,u-v),n=Math.min(5,1+Math.floor(w/.24));C(CX+.25,3.6,5.6-.5*k,CX+.05,3.35,-4,50,0,t);put(teach,{x:CX-1.35,z:-3.4,ry:.4,aL:.4,aR:1.7,face:'joy|smile'},t);uni(7,{x:CX+.95,z:-3.7,ry:-.3,s:1.05,hx:u>v&&n<5?.55*Math.abs(Math.sin(w*PI/.24)):.05},t);papers.forEach((p,i)=>p.visible=u>v&&i<n);
  if(u>v)A1.forEach((p,i)=>{const f=cl((w-i*.24)/.3);p.visible=f>0;p.position.set(CX+(-2.0+i*.98),1.45+Math.sin(PI*f)*1.2,-1.25+.1*i);p.rotation.set(-.55,0,(i%2?-.12:.12)+(1-f)*3)})}],
 // 6 grandma: 200 mph
 [s(6),(u,k,t)=>{env('day');NZ=1;const v=wd(6,'two')-s(6)-.1;if(u<v){C(3.4,3.7,4.9-.3*u,.15,3.0,-1.4,52,0,t);mountU(gran,3,{x:0,z:-1.4,ry:.35,rear:.12*Math.abs(Math.sin(u*16)),hx:.2},t,{face:'angry|grin',k:.95,aL:1.3})}
  else{const w=u-v,z=-36+w*23;C(3.7-.4*w,3.5,z+5.6,.1,2.9,z,60,.05,t);mountU(gran,3,{x:.12*Math.sin(t*9),z,run:t*26,amp:1,hx:.25},t,{face:'joy|scream',k:.95,aL:2.7,aR:2.7});TR(0,1.9,z-.8,0);SPD=w+.001}}],
 // 7 mom: pancakes
 [s(7),(u,k,t)=>{kin();pls.forEach(p=>p.visible=false);NZ=1;C(KX+.1,3.6,6.3-.35*k,KX-.05,3.15,-1,52,0,t);put(mum,{x:KX-1.15,z:-1.1,ry:.3,face:'joy|grin',aL:2.3+.3*Math.sin(t*13),out:.3},t);uni(6,{x:KX+1.0,z:-1.5,ry:-.25,s:.86,hx:.05},t);cakes.forEach((p,i)=>p.visible=u>.12+i*.2);
  const j=Math.floor((u-.12)/.2)+1,f=((u-.12)/.2)%1;if(u>0&&j<cakes.length){flyc.visible=true;flyc.position.set(KX+.75,6.3-1.3*Math.max(0,f),-1.0);flyc.rotation.set(f*4,0,.4)}pile.visible=true}],
 // 8 dog: plays fetch
 [s(8),(u,k,t)=>{env('day');NZ=1;const v=wd(8,'throws')-s(8)-.05;dog.visible=true;if(u<v){C(.25,1.6,4.0-.25*u,.05,1.4,-.8,46,0,t);const dx=-.45+u*.35;uni(4,{x:dx,z:-.8,s:.5,run:u*11,ry:1.05},t);dog.scale.setScalar(.8);dog.position.set(dx-.2,1.2+Math.abs(Math.sin(u*11))*.07,-.92);dog.rotation.set(0,1.05,0);dgH.rotation.set(0,-.65+.2*Math.sin(t*3),.12*Math.sin(t*6))}
  else{const w=u-v,f=cl((w-.15)/.75);C(.05,1.9,7.1-.2*w,.05,1.75,-.5,48,0,t);uni(4,{x:1.15,z:-1.2,s:.68,ry:-1.0,hx:w<.15?w*4:.6*Math.max(0,1-(w-.15)*6)-.12},t);fball.visible=true;const bx=mix(.35,-.75,f),by=mix(2.6,1.35,f)+1.5*Math.sin(PI*f)*.8;const j=ss(w,.45,.85),d=w>.9?Math.max(0,1-(w-.9)*4):1,dy=.75*j*d,x=mix(.55,-.3,ss(w,.1,.75));dog.scale.setScalar(1.0);dog.position.set(x,dy+.1*Math.abs(Math.sin(w*18)),.5);dog.rotation.set(0,w>.95?.2:-1.1,0);dgH.rotation.set(w<.9?-.45:0,0,.12*Math.sin(t*7));f<1?fball.position.set(bx,by,mix(-.2,.6,f)):fball.position.set(x+(w>.95?.12:-.5),dy+.92,w>.95?1.32:.85)}dgT.rotation.z=.7*Math.sin(t*22)}],
 // 9 me: the bus
 [s(9),(u,k,t)=>{env('day');const a=wd(9,'alone')-s(9)-.05;NZ=1;bus.visible=true;const y=.05*Math.abs(Math.sin(t*11));bus.position.set(-.6+u*.35,y,-1.2);const bx=bus.position.x;if(u<a)C(bx+.6,2.9,8.6-.4*u,bx+.3,2.7,-1,50,0,t);else C(bx+.55,3.25,3.7-.35*(u-a),bx+.62,3.1,-1.2,44,0,t);put(noah,{x:bx+.62,y:1.75+y,z:-.75,sit:1,ry:.3,face:'side|frown',hx:.08,hz:-.12},t);if(u<a)mountU(folk[7],5,{x:bx+u*4.2-3.9,z:1.6,ry:PI/2,run:t*14,amp:.8,s:.72},t)}],
 // 3 four years ago
 [s(10),(u,k,t)=>{kin();cake.visible=ban.visible=true;pls.forEach(p=>p.visible=false);NZ=1;C(KX+.15,3.2,5.6-.6*k,KX+.1,3.0,-1,50,0,t);flame.scale.y=1.5+.3*Math.sin(t*17);sitAt(noah,0,{face:u>.9?'sideL|frown':'sad|frown',hx:.12,aL:.5},t)}],
 // 6 waiting for the mailman
 [s(11),(u,k,t)=>{day2();NZ=1;mbox.position.set(1.9,0,2.2);C(PX+.3,2.6,8.6-.5*k,PX+.1,2.05,0,48,0,t);put(noah,{x:PX-.9,y:.42,z:.45,sit:1,face:u>1.2?'wide|o':'side|flat',hy:.55,hx:-.02,aL:.5},t);noah.legs.forEach(l=>{l.a.rotation.x=-1.35;l.k.rotation.x=1.3});const v=wd(11,'mailman')-s(11)-.5;put(mail,{x:PX+3.6-2.6*ss(u,v,v+.95),z:1.3,ry:-PI/2,walk:t*11,amp:.6,face:'open|smile'},t)}],
 [s(12),(u,k,t)=>{day2();NZ=1;C(PX-.4,3.0,2.4-.2*k,PX-.6,2.85,-.6,44,0,t);put(noah,{x:PX-.6,y:.4+.1*Math.abs(Math.sin(t*12)),z:-.6,who:'theo',face:'wide|grin',hy:.25,aL:1.3,out:-.1},t)}],
 [s(13),(u,k,t)=>{day2();C(PX+.75,3.35,3.1-.25*k,PX+.95,3.1,-.4,46,0,t);put(mail,{x:PX+.95,z:-.4,ry:-.2,who:'dad',face:'sad|smile',hz:.1,aL:1.75,out:.05},t);if(!mail.env2){mail.env2=box(.62,.42,.04,M(0xfff8ea),mail.aL,.0,-.95,.12,.01);mail.env2.rotation.x=PI/2;box(.12,.12,.05,M(0xe5383b),mail.env2,.2,.1,.01,0)}}],
 // 9 cardboard unicorn
 [s(14),(u,k,t)=>{env('day');bow.visible=true;NZ=1;const z=-1.4+u*.55,b=.16*Math.abs(Math.sin(u*9));C(3.0,2.95,z+6.9-.3*k,.12,2.0,z+.95,46,0,t);FK(0,z,b,t,1);put(noah,{x:0,y:b,z,walk:u*9,amp:.35,face:'joy|grin',aL:.95,out:-.12},t);mountU(folk[5],2,{x:-3.4,z:z-3.6,ry:.35},t,{face:'wide|flat',aL:.3});mountU(folk[9],6,{x:-.9,z:z-5.2,ry:.3},t,{face:'wide|flat',aL:.3})}],
 [s(15),(u,k,t)=>{env('day');bow.visible=true;NZ=1;const z=-.5,v=wd(15,'fell')-s(15)-.05,w=Math.max(0,u-v);C(3.0,2.8,z+6.5-.2*k,.12,1.85,z+1.0,46,0,t);FK(0,z,0,t,0);const y0=2.32,g=y0-w*w*7;fhorn.visible=true;fhorn.position.set(.05+w*.8,Math.max(.12,g),z+1.92+w*.5);fhorn.rotation.set(g<.12?PI/2:w*5,0,-w*3);put(noah,{x:0,z,face:w>.12?'sad|frown':'joy|grin',aL:.95,out:-.12,hx:w>.12?.3:0,hy:w>.12?.15:0},t);mountU(folk[5],2,{x:-3.3,z:z-3.4,ry:.35},t,{face:'joy|grin',aL:2.2+.4*Math.sin(t*14),hx:.1});mountU(folk[9],6,{x:-.9,z:z-5.0,ry:.3},t,{face:'joy|scream',aL:.3})}],
 [s(16),(u,k,t)=>{kin();pls.forEach(p=>p.visible=false);C(KX+.3,3.1,3.6-.3*k,KX+.25,2.95,-1,46,0,t);put(mum,{x:KX+.25,z:-1.0,who:'mom',face:'joy|smile',hz:.1*Math.sin(t*6),aL:1.2,out:.3},t)}],
 [s(17),(u,k,t)=>{kin();C(KX-1.2,2.45,2.5-.25*k,KX-1.55,2.05,-1.35,42,0,t);sitAt(noah,-1.55,{hx:.02,face:'side|flat',aL:1},t);NZ=0}],
 // 13 midnight
 [s(18),(u,k,t)=>{env('in',MX,0);hemi.color.set(0x8fa3e8);hemi.groundColor.set(0x3a3560);hemi.intensity=1.15;sun.color.set(0xa9bcff);sun.intensity=1.0;bedG.visible=true;const v=wd(18,'doorbell')-s(18)-.05,m=wd(18,'midnight')-s(18)-.1,q=ss(u,v,v+.16);NZ=1;if(u>=m&&u<v)C(MX+1.4,2.1,.9-.3*(u-m),MX+1.62,1.3,-2,42,0,t);else C(MX+.25,3.2,5.6-.5*k,MX+.15,2.55,-2,50,q>0&&u<v+.3?.04:0,t);
  put(noah,{x:MX-.3,y:.78,z:-1.9,sit:1,face:q>.4?'wide|o':'shut|flat',lean:mix(-.35,.05,q),hx:q>.4?0:.25,hz:q>.4?0:.3,aL:.3+.5*q},t);noah.legs.forEach(l=>{l.a.rotation.x=-PI/2;l.k.rotation.x=0})}],
 // 14 the box
 [s(19),(u,k,t)=>{night2();NZ=1;const v=wd(19,'name')-s(19)-.2,d=ss(u,0,.4);door.rotation.y=-1.75*d;hall.material.color.set(d>.05?0xffd98a:0x2a1c14);pw.material.color.set(0xffe9a8);if(u<v){C(PX+.45,3.2,9.9-.6*u,PX+.35,2.5,0,48,0,t);box2({x:.9,z:1.0,t})}else{C(PX+.9,1.7,6.0-.4*(u-v),PX+.9,1.3,2,42,0,t);box2({x:.9,z:1.0,t})}
  put(noah,{x:PX-.85,y:.4,z:-1.9+.7*ss(u,.35,.9),face:u>.8?'wide|o':'wide|flat',hy:.5*ss(u,.6,.9),aL:.1,walk:u>.35&&u<.9?u*9:null,amp:.3},t)}],
 [s(20),(u,k,t)=>{night2();door.rotation.y=-1.75;hall.material.color.set(0xffd98a);NZ=1;C(PX-.2,2.75,3.3-.4*k,PX-.75,2.85,-1.1,42,0,t);put(noah,{x:PX-.75,y:.4,z:-1.1,face:'wide|wob',hy:.4,hx:-.12,aL:.9,out:-.1},t)}],
 [s(21),(u,k,t)=>{night2();const v=wd(21,'chains')-s(21)-.12;NZ=1;if(u<v)C(PX+.75-.5,.75,6.6-.5*u,PX+.75,1.75,1.1,50,0,t);else C(PX+.9,1.3,4.9-.2*(u-v),PX+.75,1.05,2,44,u<v+.15?.05:0,t);box2({t,nl:u<v?0:1})}],
 [s(22),(u,k,t)=>{night2();NZ=1;C(PX+.75,2.0,5.2-.3*k,PX+.75,1.6,1.5,46,0,t);box2({t,nl:1});NT=u}],
 // 18 knock knock
 [s(23),(u,k,t)=>{night2();door.rotation.y=-1.75;hall.material.color.set(0xffd98a);const j=kn(t);NZ=1;C(PX+.45,2.8,9.5-.5*k,PX+.4,2.25,.4,48,j*.07,t);box2({x:.95,z:1.0,t,j,glow:j});const h=t>knocks()[0]?ss(t,knocks()[0],knocks()[0]+.25):0;put(noah,{x:PX-1.15-.25*h,z:1.5-.4*h,y:.35*Math.sin(PI*h),ry:.9,face:h>0?'wide|scream':'wide|wob',aL:h>0?1.9:.3,out:.25,hx:-.1},t)}],
 // 19 what's inside?
 [s(24),(u,k,t)=>{night2();door.rotation.y=-1.75;hall.material.color.set(0xffd98a);const a=wd(24,'comment')-s(24)-.05,b=wd(24,'follow')-s(24)-.05,o=TOTAL-s(24)-.55;NZ=1;const g=.45+.35*Math.sin(t*5);
  if(u<a){C(PX+.45,2.7,9.2-.4*u,PX+.42,2.15,.8,48,0,t);box2({x:.9,z:1.0,t,j:.12,glow:g*.7});put(noah,{x:PX-.95,z:1.35,ry:.7,face:'side|o',hz:-.3,lean:.1,hx:.05,aL:1.0},t)}
  else if(u<b){C(PX+.3,2.8,7.6-.4*(u-a),PX+.25,2.2,.8,48,0,t);box2({x:1.0,z:.6,t,j:.1,glow:g*.7});put(noah,{x:PX-.85,z:1.4,face:'wide|o',hy:.1,aL:.4,out:.15},t)}
  else{const e=ss(u,b+.35,b+.6),l=ss(u,o,o+.18);C(PX+.35-.25*ss(u,b,o),2.4,5.4-1.0*ss(u,b,o),PX+.4,2.0,1.5,46,l>0?.06:.008,t);const bl=Math.abs(((u-b)*1.1)%1-.5)<.04?.1:1;box2({t,nl:0,j:.1+.5*l,glow:mix(.25,1,l),eye:e*bl||.001,lid:.32*l})}}],
];
function FK(x,z,b,t,horn){fake.visible=true;fake.position.set(x,1.42+b,z+.1);fake.rotation.x=-.06;if(horn){fhorn.visible=true;fhorn.position.set(x,2.32+b,z+1.82);fhorn.rotation.set(.2,0,.08*Math.sin(t*20))}}
// the delivery note
function note(u){const p=back(u/.3),v=wd(22,'this')-s(22)-.05;g2.save();g2.fillStyle=`rgba(8,6,16,${.55*cl(u/.3)})`;g2.fillRect(0,0,W,H);g2.translate(W/2,820);g2.rotate(-.035);g2.scale(p,p);g2.shadowColor='rgba(0,0,0,.5)';g2.shadowBlur=40;g2.shadowOffsetY=16;g2.fillStyle='#fff6df';g2.beginPath();g2.roundRect(-430,-440,860,680,22);g2.fill();g2.shadowColor='transparent';g2.fillStyle='#ff5fa2';g2.fillRect(-430,-440,860,76);g2.fillStyle='#fff';g2.textAlign='center';g2.font='600 50px Cap';g2.fillText('UNICORN DELIVERY',0,-384);g2.fillStyle='#2a2036';g2.font='600 92px Cap';g2.fillText('Sorry for',0,-240);g2.fillText('the wait.',0,-140);
 if(u>v){const a=cl((u-v)/.18);g2.globalAlpha=a;g2.fillStyle='#d11f3a';g2.font='600 98px Cap';g2.fillText('This one kept',0,20);g2.fillText('ESCAPING.',0,130);g2.lineWidth=9;g2.lineCap='round';g2.strokeStyle='#d11f3a';g2.beginPath();g2.moveTo(-240,162);g2.lineTo(-240+480*a,154);g2.stroke()}g2.restore()}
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
const caps=L.flatMap(l=>{const tk=l.text.split(' ');return tk.map((w,i)=>{const x=l.words[Math.min(i,l.words.length-1)];const loud=l.who=='mach'||l.who!='n'&&/!$/.test(w)&&w!='baby!';let q=w.replace(w=='baby!'||l.who=='n'?/[.,!]/g:/[.,]/g,'');return{w:loud?q.toUpperCase():q=='I'||/^(Noah)/.test(q)?q:q.toLowerCase(),s:x[1],e:x[2]}})});
caps.forEach((c,i)=>c.e=Math.min(c.e+.45,caps[i+1]?caps[i+1].s:1e9));
function caption(t){const c=caps.find(c=>t>=c.s-.02&&t<c.e-.02);if(!c)return;const p=.9+.1*cl((t-c.s+.02)/.07);g2.save();g2.translate(W/2,1125);g2.scale(p,p);g2.font='600 92px Cap';g2.textAlign='center';g2.textBaseline='middle';g2.lineJoin='round';g2.shadowColor='rgba(0,0,0,.45)';g2.shadowBlur=10;g2.shadowOffsetY=5;g2.lineWidth=17;g2.strokeStyle='#15131a';g2.strokeText(c.w,0,0);g2.shadowColor='transparent';g2.fillStyle='#fff';g2.fillText(c.w,0,0);g2.restore()}
const machs=L.filter(l=>l.who=='mach');
function overlay(t){const m=machs.find(l=>t>=l.s&&t<l.e+.15);if(m){const a=.5+.5*Math.sin((t-m.s)*20);const q=g2.createRadialGradient(W/2,H/2,500,W/2,H/2,1150);q.addColorStop(0,'rgba(255,0,0,0)');q.addColorStop(1,`rgba(255,0,0,${.35+.35*a})`);g2.fillStyle=q;g2.fillRect(0,0,W,H);}
 else{const q=g2.createRadialGradient(W/2,H/2,700,W/2,H/2,1250);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,'rgba(0,0,0,.2)');g2.fillStyle=q;g2.fillRect(0,0,W,H)}
}
// ---------- vote cards (readable with the sound off) ----------
function vote(t){const a=wd(24,'comment')-.05;if(t<a)return;const p=back((t-a)/.28)*(1+.02*Math.sin(t*7));g2.save();g2.translate(W/2-30,1400);g2.scale(p,p);g2.shadowColor='rgba(0,0,0,.45)';g2.shadowBlur=22;g2.shadowOffsetY=8;g2.fillStyle='#ff4f9a';g2.beginPath();g2.roundRect(-400,-84,800,168,46);g2.fill();g2.shadowColor='transparent';g2.lineWidth=9;g2.strokeStyle='#fff';g2.stroke();g2.textAlign='center';g2.textBaseline='middle';g2.fillStyle='#fff';g2.font='600 68px Cap';g2.fillText("WHAT DOES IT DO?",-52,6);g2.font='86px "Noto Color Emoji"';g2.fillText('👇',318,8);g2.restore()}
// the picture becomes a reflection in the back of a spoon (k: 0 small .. 1 almost full screen)
const tc=document.createElement('canvas');tc.width=W;tc.height=H;const tg=tc.getContext('2d');
function reflect(k){tg.drawImage(out,0,0);const cx=W/2,cy=mix(760,930,k),rx=mix(250,600,k),ry=mix(350,1010,k);let q=g2.createLinearGradient(0,0,0,H);q.addColorStop(0,'#5b3a26');q.addColorStop(1,'#2a1a14');g2.fillStyle=q;g2.fillRect(0,0,W,H);
 q=g2.createLinearGradient(cx-rx-60,cy-ry,cx+rx+60,cy+ry);for(const[a,c]of[[0,'#f7fbff'],[.22,'#aab6c8'],[.45,'#eef4fb'],[.62,'#8492a8'],[.82,'#d9e2ee'],[1,'#6c788c']])q.addColorStop(a,c);g2.fillStyle=q;g2.beginPath();g2.roundRect(cx-52,cy+ry-30,104,H,40);g2.fill();const b=mix(34,64,k);g2.beginPath();g2.ellipse(cx,cy,rx+b,ry+b,0,0,7);g2.fill();
 g2.save();g2.beginPath();g2.ellipse(cx,cy,rx,ry,0,0,7);g2.clip();const sc=mix(.62,1.03,k);g2.translate(cx,cy);g2.scale(sc,sc);g2.drawImage(tc,-W/2,-H/2+mix(60,10,k));g2.setTransform(1,0,0,1,0,0);
 g2.fillStyle='rgba(150,185,235,.12)';g2.fillRect(0,0,W,H);q=g2.createRadialGradient(cx,cy,ry*.45,cx,cy,ry*1.02);q.addColorStop(0,'rgba(20,28,50,0)');q.addColorStop(1,'rgba(20,28,50,.55)');g2.fillStyle=q;g2.fillRect(0,0,W,H);
 g2.globalAlpha=.5;g2.strokeStyle='#fff';g2.lineCap='round';g2.lineWidth=mix(16,26,k);g2.beginPath();g2.ellipse(cx,cy,rx*.86,ry*.9,0,PI*1.08,PI*1.32);g2.stroke();g2.lineWidth*=.5;g2.beginPath();g2.ellipse(cx,cy,rx*.86,ry*.9,0,PI*.1,PI*.24);g2.stroke();g2.restore()}
function glint(u){const p=spoon.localToWorld(new T.Vector3(-.07,.74,.08)).project(cam),x=(p.x+1)*W/2,y=(1-p.y)*H/2,a=Math.sin(PI*cl(u/.6));if(a<=0)return;g2.save();g2.translate(x,y);g2.rotate(u*1.5);g2.fillStyle='#fff';g2.shadowColor='#fff';g2.shadowBlur=30;for(let i=0;i<4;i++){g2.rotate(PI/2);g2.beginPath();g2.moveTo(0,-14*a);g2.lineTo(150*a*(i%2?.6:1),0);g2.lineTo(0,14*a);g2.fill()}g2.restore()}
function photo(){g2.save();g2.fillStyle='#e9c46a';g2.fillRect(0,0,W,H);for(let y=0;y<H;y+=96){g2.fillStyle='rgba(180,110,40,.14)';g2.fillRect(0,y,W,48)}const a=120,b=330,w=840,h=1120;g2.shadowColor='rgba(0,0,0,.45)';g2.shadowBlur=40;g2.shadowOffsetY=18;g2.fillStyle='#7d4726';g2.beginPath();g2.roundRect(a-60,b-60,w+120,h+120,26);g2.fill();g2.shadowColor='transparent';g2.fillStyle='#fff8ea';g2.fillRect(a-14,b-14,w+28,h+28);g2.drawImage(tc,120,330,w,h,a,b,w,h);g2.restore()}
window.frame=(t)=>{let i=SH.length-1;while(i>0&&t<SH[i][0]-.02)i--;const a=i?SH[i][0]-.02:0,b=i<SH.length-1?SH[i+1][0]-.02:TOTAL;
 ALL.forEach(c=>{c.root.visible=false;c.head.visible=true;c.root.scale.setScalar(c.o.s??1);c.legs.forEach((l,i)=>{l.a.position.x=i?-.235:.235;l.a.rotation.z=0})});siren.visible=false;UALL.forEach(o=>o.visible=false);UN.forEach(o=>{o.legs.forEach(l=>l.visible=true);o.tl.visible=true;o.in1.children[0].visible=true});cake.visible=ban.visible=bedG.visible=false;fan.visible=true;mbox.position.set(2.9,0,2.2);glowM.color.set(0x0a0610);gl.intensity=0;NT=-1;SPD=0;dog.rotation.set(0,0,0);[spoon,hatOff,bike,...DU.map(p=>p.o),...planes.map(p=>p.o),...balls.map(p=>p.o),...hands,lone,armY,pit,hats6,sign2,...fly,...stilt.map(q=>q[1]),robe,eye,beam,pool,claw,hole,clip,sign,mesh2shoe].forEach(o=>o.visible=false);tufts.forEach(q=>{q.m.visible=false;q.m.material=brown});conf.forEach(c=>c.m.visible=false);pH.forEach(h=>h.visible=false);shovel.visible=true;blanket.visible=true;red.intensity=0;bulb.scale.setScalar(1);
 FB=0;NZ=0;RF=null;PF=0;GL=null;PLN.constant=99;hatOn.visible=true;ALL.forEach(c=>{if(c.isG)ghost(c,1)});maya.aL.children[1].visible=true;pls.forEach((g,i)=>{g.visible=true;g.position.set([-1.5,1.5,0][i],1.65,-.1);g.rotation.z=0});planks.forEach(g=>g.visible=true);SHI=i;TWX(0);U=t-a;mid=0;if(b-a>1.5){const c=(a+b)/2;mid=L.flatMap(l=>l.words).map(w=>w[1]).reduce((m,x)=>Math.abs(x-c)<Math.abs(m-c)?x:m,1e9)-a;if(mid<.6||b-a-mid<.5)mid=0}
 SH[i][1](t-a,cl((t-a)/(b-a)),t);const w=cam.position.x<100;town.visible=w;room.visible=cam.position.x>150&&cam.position.x<250;shop.visible=cam.position.x>250&&cam.position.x<350;court.visible=cam.position.x>350&&cam.position.x<450;sky2.visible=cam.position.x>450&&cam.position.x<550;kit.visible=cam.position.x>550&&cam.position.x<650;cls.visible=cam.position.x>650&&cam.position.x<750;mir.visible=cam.position.x>750&&cam.position.x<850;mf.visible=mg.visible=false;planks.forEach(g=>g.visible=false);por.visible=cam.position.x>850;
 shoot();g2.drawImage(R.domElement,0,0);if(FB){g2.save();g2.globalCompositeOperation='color';g2.globalAlpha=.8;g2.fillStyle='#b98a56';g2.fillRect(0,0,W,H);g2.globalCompositeOperation='source-over';g2.globalAlpha=1;const q=g2.createRadialGradient(W/2,H/2,520,W/2,H/2,1120);q.addColorStop(0,'rgba(255,240,215,0)');q.addColorStop(1,'rgba(255,240,215,.75)');g2.fillStyle=q;g2.fillRect(0,0,W,H);g2.restore()}if(PF){tg.drawImage(out,0,0);photo()}if(RF!==null)reflect(RF);if(GL!==null)glint(GL);overlay(t);if(NT>=0)note(NT);if(SPD)spdo(SPD);caption(t);vote(t);return out.toDataURL('image/jpeg',.93).slice(23)};
window.shots=SH.map((x,i)=>[Math.max(0,x[0]),i<SH.length-1?SH[i+1][0]:TOTAL]);window.ready=true;
