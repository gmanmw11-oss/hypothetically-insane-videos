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

// ---------- faces ----------
const FC={};
function face(kind){return FC[kind]??=tex(256,256,(g)=>{
 const [e,m]=kind.split('|');g.lineCap='round';g.lineJoin='round';
 const eye=(x)=>{ if(e=='blink'){g.strokeStyle='#1b1420';g.lineWidth=9;g.beginPath();g.moveTo(x-20,108);g.lineTo(x+20,108);g.stroke();return}
  if(e=='shut'){g.strokeStyle='#1b1420';g.lineWidth=10;g.beginPath();const s=x<128?1:-1;g.moveTo(x-18*s,90);g.lineTo(x+16*s,106);g.lineTo(x-18*s,122);g.stroke();return}
  const big=e=='wide'?1.3:1;g.fillStyle='#fff';g.beginPath();g.ellipse(x,106,22*big,28*big,0,0,7);g.fill();
  const dx=e=='side'?9:e=='sideL'?-9:0,dy=e=='up'?-10:e=='sad'?5:0;g.fillStyle='#1b1420';g.beginPath();g.ellipse(x+dx,108+dy,e=='wide'?11:14,e=='wide'?13:19,0,0,7);g.fill();
  g.fillStyle='#fff';g.beginPath();g.arc(x+dx+5,100+dy,5,0,7);g.fill()};
 eye(80);eye(176);
 g.strokeStyle='#2a1c1c';g.lineWidth=10;const br=(a,b)=>{g.beginPath();g.moveTo(56,a);g.lineTo(102,b);g.moveTo(200,a);g.lineTo(154,b);g.stroke()};
 if(e=='wide')br(58,50);else if(e=='sad')br(76,58);else if(e=='angry')br(56,76);else br(66,64);
 g.strokeStyle='#5a1f24';g.fillStyle='#5a1f24';g.lineWidth=9;g.beginPath();
 if(m=='smile'){g.arc(128,160,34,.35,PI-.35);g.stroke()}
 else if(m=='grin'){g.arc(128,158,40,0,PI);g.closePath();g.fill();g.fillStyle='#fff';g.fillRect(94,158,68,12)}
 else if(m=='flat'){g.moveTo(102,188);g.lineTo(154,188);g.stroke()}
 else if(m=='frown'){g.arc(128,216,32,PI+.45,-.45);g.stroke()}
 else if(m=='o'){g.ellipse(128,192,17,24,0,0,7);g.fill()}
 else if(m=='scream'){g.ellipse(128,196,32,34,0,0,7);g.fill();g.fillStyle='#e0656d';g.beginPath();g.ellipse(128,216,20,11,0,0,7);g.fill()}
 else if(m=='wob'){g.moveTo(94,190);for(let i=1;i<=8;i++)g.lineTo(94+i*8.5,190+(i%2?-7:7));g.stroke()}
})}
const LIP={n:0};
function speaking(who,t){for(const l of L)if(l.who==who&&t>=l.s&&t<=l.e)return Math.sin(t*24)+Math.sin(t*37)>-.2;return false}

// ---------- characters (original blocky people) ----------
const ALL=[];
function person(o){
 const c={o,L:o.L??.55,id:ALL.length},r=c.root=new T.Group();S.add(r);
 const sk=M(o.skin??0xf2c199),sh=M(o.shirt),pt=M(o.pants??0x34405e),hr=M(o.hair??0x3a2416),shoe=M(o.shoe??0x222230);
 const hips=c.hips=new T.Group();r.add(hips);const up=c.up=new T.Group();hips.add(up);
 box(.92,.95,.5,sh,up,0,.475,0,.09);
 if(o.stripe!=null)box(.94,.2,.52,M(o.stripe),up,0,.5,0,.05);
 if(o.num){const p=mesh(new T.PlaneGeometry(.6,.6),new T.MeshLambertMaterial({map:tex(128,128,g=>{g.fillStyle='#fff';g.font='900 96px Inter';g.textAlign='center';g.fillText(o.num,64,98)}),transparent:true}),up,0,.52,.262,false)}
 const hd=c.head=new T.Group();hd.position.y=.97;up.add(hd);
 box(.82,.78,.76,sk,hd,0,.4,0,.17);
 c.face=mesh(new T.PlaneGeometry(.76,.76),new T.MeshBasicMaterial({transparent:true}),hd,0,.4,.386,false);c.face.receiveShadow=false;
 const h=c.hair=new T.Group();h.position.y=.7;hd.add(h);
 const st=o.style??'short';
 if(st!='bald'){box(.88,.2,.82,hr,h,0,.06,-.01,.09);box(.88,.42,.24,hr,h,0,-.18,-.3,.08)}
 if(st=='tall'){box(.8,.75,.74,hr,h,0,.45,0,.2)}
 if(st=='spiky')for(const x of[-.28,0,.28]){const k=mesh(new T.ConeGeometry(.16,.34,4),hr,h,x,.26,.12);k.rotation.y=.78}
 if(st=='bun')box(.4,.36,.4,hr,h,0,.28,-.12,.15);
 if(st=='long'){box(.92,.95,.26,hr,h,0,-.42,-.32,.1);for(const x of[-.42,.42])box(.13,.7,.5,hr,h,x,-.28,-.1,.06)}
 if(o.hat){const b=M(0x1d1a26);box(1.15,.09,1.1,b,h,0,.15,0,.04);const k=mesh(new T.CylinderGeometry(.4,.38,.55,20),b,h,0,.46,0);mesh(new T.CylinderGeometry(.4,.4,.13,20),M(0xf0b429),h,0,.27,0)}
 const limb=(p,x,y,w,len,m1,m2)=>{const a=new T.Group();a.position.set(x,y,0);p.add(a);box(w,len,w,m1,a,0,-len/2+.05,0,.07);box(w*.98,.22,w*.98,m2,a,0,-len+.0,0,.07);return a};
 c.aL=limb(up,.63,.86,.32,.82,sh,sk);c.aR=limb(up,-.63,.86,.32,.82,sh,sk);
 c.legs=[.235,-.235].map(x=>{const a=new T.Group();a.position.x=x;hips.add(a);box(.42,c.L+.06,.46,pt,a,0,-c.L/2,0,.06);const k=new T.Group();k.position.y=-c.L;a.add(k);box(.41,c.L,.45,pt,k,0,-c.L/2+.02,0,.06);box(.43,.2,.58,shoe,k,0,-c.L+.1,.06,.06);return{a,k}});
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
 let[e,m]=(p.face??'open|smile').split('|');const bl=(t*.31+c.id*.37)%1;if(bl<.035&&e!='shut'&&e!='wide')e='blink';
 if(p.who&&speaking(p.who,t))m=m=='frown'||m=='wob'||m=='scream'?'scream':'o';
 c.face.material.map=face(e+'|'+m);c.face.material.needsUpdate=true}
const skins=[0xf2c199,0xc98a5b,0x8a5a3a,0xffd9b8,0x6e452c,0xe3a878];
const theoS=person({shirt:0xffc93c,pants:0x3566c9,hair:0x5b341b,style:'spiky',L:.36,s:.86,shoe:0xe5383b});
const theoT=person({shirt:0xffc93c,pants:0x3566c9,hair:0x5b341b,style:'spiky',L:.86,s:.92,shoe:0xe5383b});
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
for(const s of[-1,1])for(let i=0;i<9;i++){const h=5+((i*7+(s>0?3:0))%5)*1.3,z=9-i*6.4,m=M(bc[(i*3+(s>0?2:0))%7]),x=s*10;
 box(5,h,5.8,m,town,x,h/2,z,.1);box(5.4,.4,6.1,M(0xffffff),town,x,h+.1,z,.1);
 for(let y=2.6;y<h-1;y+=1.9)for(const dz of[-1.6,0,1.6]){box(.12,1.15,.95,M(0xffffff),town,x-s*2.5,y+.4,z+dz,.03);box(.14,.95,.75,winM,town,x-s*2.52,y+.4,z+dz,.02)}
 box(.14,1.7,1.1,M(0x6b4226),town,x-s*2.5,.95,z,.04);
 const aw=box(1.2,.14,4.6,M(i%2?0xe5383b:0x2a9d8f),town,x-s*3,2.05,z,.04);aw.rotation.z=s*.25;
 if(i%2==0){const tx=s*5.8;box(.35,1.6,.35,M(0x7a4e2d),town,tx,.9,z+3.2,.08);box(1.7,1.4,1.7,M(0x3f9b46),town,tx,2.3,z+3.2,.3);box(1.1,.9,1.1,M(0x55b558),town,tx,3.3,z+3.2,.25)}}
// clock tower
{const w=M(0xe9dcc3);box(5,13,4,w,town,0,6.5,-42,.15);box(5.8,.6,4.8,M(0x8a5a44),town,0,13.2,-42,.1);const k=mesh(new T.ConeGeometry(3.6,4,4),M(0x7c2f3e),town,0,15.4,-42);k.rotation.y=PI/4}
const clock=mesh(new T.CircleGeometry(1.9,40),B(0xffffff,{map:tex(256,256,g=>{g.fillStyle='#fffbe8';g.fillRect(0,0,256,256);g.strokeStyle='#222';g.lineWidth=12;g.beginPath();g.arc(128,128,118,0,7);g.stroke();for(let i=0;i<12;i++){const a=i*PI/6;g.lineWidth=8;g.beginPath();g.moveTo(128+92*Math.sin(a),128-92*Math.cos(a));g.lineTo(128+106*Math.sin(a),128-106*Math.cos(a));g.stroke()}g.lineWidth=16;g.lineCap='round';g.beginPath();g.moveTo(128,128);g.lineTo(128+58*Math.sin(4*PI/3),128-58*Math.cos(4*PI/3));g.stroke();g.lineWidth=10;g.beginPath();g.moveTo(128,128);g.lineTo(128,40);g.stroke()})}),town,0,10.6,-39.95,false);
// rule sign
const sign=new T.Group();town.add(sign);box(.2,3,.2,M(0x8a8f99),sign,-1,1.5,-.1,.03);box(.2,3,.2,M(0x8a8f99),sign,1,1.5,-.1,.03);
box(3.1,2,.16,M(0xffffff),sign,0,3,0,.08);mesh(new T.PlaneGeometry(2.9,1.8),B(0xffffff,{map:tex(580,360,g=>{g.fillStyle='#c81d2d';g.fillRect(0,0,580,360);g.fillStyle='#fff';g.textAlign='center';g.font='900 54px Inter';g.fillText('TOWN RULE #1',290,78);g.fillRect(40,100,500,7);g.font='900 74px Inter';g.fillText('DO NOT BE',290,200);g.fillText('THE TALLEST',290,290)})}),sign,0,3,.09,false);
// siren pole
const siren=new T.Group();town.add(siren);siren.position.set(3.6,0,-3);box(.24,7,.24,M(0x777d88),siren,0,3.5,0,.04);const horns=new T.Group();horns.position.y=7;siren.add(horns);for(const a of[0,1,2,3]){const h=mesh(new T.CylinderGeometry(.55,.16,.9,16,1,true),M(0xffb703,{side:2}),horns,Math.sin(a*PI/2)*.55,0,Math.cos(a*PI/2)*.55);h.rotation.set(PI/2,0,-a*PI/2,'YXZ');h.rotation.y=a*PI/2;h.rotation.z=0}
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
mesh(new T.PlaneGeometry(2.9,.9),B(0xffffff,{map:tex(580,180,g=>{g.fillStyle='#ffd166';g.fillRect(0,0,580,180);g.fillStyle='#c81d2d';g.font='900 78px Inter';g.textAlign='center';g.fillText('HAPPY 12th!',290,118)})}),room,-.55,4.35,-3.87,false);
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
const SK={day:skyT('#3a9bf0','#9fdcff','#e6f7ff'),night:skyT('#0c0a26','#2b1f58','#6a3266',1),in:skyT('#8ecae6','#8ecae6','#8ecae6')};
const hemi=new T.HemisphereLight(0xffffff,0x88a077,1.6);S.add(hemi);const sun=new T.DirectionalLight(0xfff0d0,2.4);S.add(sun,sun.target);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-11,right:11,top:14,bottom:-11,near:1,far:60});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;
const red=new T.SpotLight(0xff2020,0,40,.22,.35,0);S.add(red,red.target);
function env(k,cx=0,cz=0){const n=k=='night';S.background=SK[k];S.fog=k=='in'?null:new T.Fog(n?0x4a2a5c:0xbfe6ff,n?16:28,n?62:90);hemi.color.set(n?0xd6c8ea:0xffffff);hemi.groundColor.set(n?0x5a4260:0x9aa77f);hemi.intensity=n?1.5:1.9;sun.color.set(n?0xffdcc0:0xfff0d0);sun.intensity=n?1.5:2.3;sun.position.set(cx+6,16,cz+11);sun.target.position.set(cx,0,cz);winM.emissive.set(n?0xffc94d:0);winM.color.set(n?0xffd97a:0xbfe6ff);bulb.visible=n;}
function C(px,py,pz,tx,ty,tz,f=50,sh=0,t=0){cam.position.set(px+sh*Math.sin(t*61),py+sh*Math.sin(t*73+1),pz);cam.fov=f;cam.updateProjectionMatrix();cam.lookAt(tx,ty,tz)}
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
const SH=[
 [0,(u,k,t)=>{env('day');sign.visible=true;sign.position.set(-.5,0,0);sign.rotation.y=.12;C(.7-.3*k,2.4+.1*k,9.6-1.5*k,.12,2.35,0,46);
   put(victim,{x:1.75,z:-.9-.2*k,ry:-.35,face:u>.7?'wide|wob':'open|smile',hx:-.12,hy:-.5,aL:u>.9?2.2*ss(u,.9,1.3):0,out:-.12},t);
   crowd(t,(i,x,z)=>i<7&&i!=1?{x:x*1.25,z:z-3+u*(i%2?.7:-.4),ry:i%2?.2:PI*.9,walk:t*7+i,amp:.35,face:'open|flat'}:null)}],
 [s(1),(u,k,t)=>{env('night');const T0=wd(1,'taken')-s(1);C(.5,1.6,8.6,0,3.1+1.6*ss(u,T0,T0+1),-1,52,u>T0?.03:0,t);scan(0,2,-1,1,t,1);crowd(t,(i,x,z)=>i==2?null:{x:x*1.15,z:z-1.4,ry:0,hy:-x*.2,hx:-.25,face:'wide|wob'});
   grab(victim,0,-1,u,T0,4.35,ly=>ly>.02?{}:{face:'wide|wob',hx:-.3},t)}],
 [s(2),(u,k,t)=>{env('night');C(1.2,4.2,3.6-.5*k,3.4,7.1,-3,44,.02,t);horns.rotation.y=u*3;bulb.scale.setScalar(1+.25*Math.sin(t*22));red.position.set(3.6,9,1);red.target.position.set(3.6,7,-3);red.intensity=5+5*Math.sin(t*22)}],
 [s(3),(u,k,t)=>{env('night');const x=mix(-2.4,2.2,ss(k,.02,.95));C(.6-1.2*k,2.5,8.2,.1,2.7,-3,54);scan(x,1.2,-1.8,1,t);put(victim,{x:2.6,z:-2.3,crouch:.25,face:'sideL|wob'},t);crowd(t,(i,px,z)=>i==1||i==4?null:{hy:cl((x-px)*.25,-.6,.6),face:Math.abs(x-px)<.8?'shut|wob':(x<px?'sideL|wob':'side|wob')})}],
 [s(4),(u,k,t)=>{env('night');C(.5,2.2,5.4-.7*ss(u,0,.3),0,2.75,-2,46,.025,t);scan(0,2,-2,1,t,1,[-1.5,7.2,-6]);put(victim,{x:0,z:-2,face:'wide|scream',aL:1.6*back(u*3),out:.5},t);crowd(t,(i,x,z)=>i==2||i>6?null:{x:x*1.1,z:z-1.5,ry:x>0?-.6:.6,face:'wide|o'})}],
 [s(5),(u,k,t)=>{env('night');C(-.9,.55,5.6,.05,3.6+1.6*ss(k,.55,1),-2,58,.02,t);scan(0,2,-2,1,t,1);grab(victim,0,-2,u,.95,4.35,ly=>ly>.02?{}:{hx:-.45,face:'wide|scream'},t);crowd(t,(i,x,z)=>i==2||i>6?null:{x:x*1.2,z:z-1.3,hx:-.4,face:'wide|o'})}],
 [s(6),(u,k,t)=>{env('night');C(0,2.6-.3*k,5.5+k,0,1.6,-2,48);const f=mesh2shoe;f.visible=true;const y=Math.max(0,4-u*u*9);f.position.set(0,y+.12,-1);f.rotation.z=y>0?u*6:.1;crowd(t,(i,x,z)=>i==2||i>6?null:{x:x*1.1,z:z-.6,hx:.25,ry:-x*.25,face:'sad|frown'})}],
 [s(7),(u,k,t)=>{env('day');C(-.2,1.9,7.2-.6*k,0,1.75,-2,50);crowd(t,(i,x,z)=>({x:x*.9,face:i%2?'side|smile':'sideL|smile',hy:.3*Math.sin(t*3+i*2)}))}],
 [s(8),(u,k,t)=>{env('in',300,0);C(300.4,2.35,5.3-.4*k,300,1.95,0,44);const h=1-.93*ss(k,.15,.75);put(poof,{x:300,z:.05,sit:1,y:.5,hs:h,face:k>.7?'sad|frown':'side|flat'},t);poof.legs.forEach(l=>{l.a.rotation.x=-PI/2;l.k.rotation.x=PI/2});put(barber,{x:301.15,z:-.35,ry:-.7,aR:2.1,aL:.2,face:'open|grin'},t);
   clip.visible=true;clip.position.set(300.5-.9*(.5+.5*Math.sin(t*9)),2.9+.72*h,.35);clip.rotation.y=-1.3;tufts.forEach(q=>{const w=u-.15-q.d;q.m.visible=w>0;const y=Math.max(.1,2.9+q.vy*w-7*w*w);q.m.position.set(300+q.vx*Math.min(w,1),y,.4+q.vz*Math.min(w,1));q.m.rotation.set(w*5,w*4,0)})}],
 [s(9),(u,k,t)=>{env('day');C(.2,1.15,6.4,.1,1.5,-1,48);[0,1,2,3,4].forEach(i=>put(folk[i],{x:[-2.1,.2,-1,1.6,-3.6][i]+u*.9,z:[0,.2,-2,-2.2,-1][i],ry:1.2,kneel:1,walk:t*9+i*1.7,amp:.9,lean:.06,hy:-.5,face:i%2?'open|flat':'open|smile'},t))}],
 [s(10),(u,k,t)=>{env('in',400,0);const v=wd(10,'they')-s(10);C(400.3,3.4+2.2*ss(u,v-.1,v+.7),8.2,400,1.8-1.2*ss(u,v-.1,v+.7),-1,52);const ly=u>v;team.forEach((c,i)=>{const x=400+[-2,-.7,.7,2][i];put(c,ly?{x,z:.9,y:.28,lie:1,face:i==1?'blink|smile':'up|flat',out:.1}:{x,z:-1.4,face:'open|grin',aL:i==1?1.4:0},t)});
   if(ly){const w=u-v;ball.position.set(.7*0+Math.min(w*1.1,3)-1.2,.34+Math.abs(Math.cos(w*5.5))*2.2*Math.exp(-w*1.5),2.2);ball.rotation.x=w*5}else ball.position.set(-.7,2.4+.0*u,-.45)}],
 [s(11),(u,k,t)=>{env('day');const x=-1.6+u*.55;C(.4,1.55,6.5-1.1*k,-.2+.4*k,1.55,-1,46);put(theoS,{x,z:.3,ry:.55,walk:t*8,amp:.7,face:'open|grin'},t);crowd(t,(i,px,z)=>i>1&&i<8?{z:z-1,face:'side|frown',kneel:1}:null)}],
 [s(12),(u,k,t)=>{env('in',200,0);C(200.7-.3*k,4.7-.3*k,3.6-.2*k,200,1.0,-1.5,46);put(theoT,{x:200,z:.12,y:1.08,lie:1,face:'blink|smile'},t);theoT.legs.forEach((l,i)=>{l.a.rotation.x=0;l.k.rotation.x=.75+.22*Math.sin(t*5+i*2.5)});bed(theoT)}],
 [s(13),(u,k,t)=>{env('in',200,0);C(200.7-.2*k,2.5,4.9-.7*k,200,1.95,-1.5,50);put(theoT,{x:200,z:-1.72,y:.82,sit:1,who:'theo',face:'wide|wob',aL:.75,hx:u<1?.35:0,hy:.25*Math.sin(u*2)},t);theoT.legs.forEach((l,i)=>{l.a.rotation.x=-PI/2;l.k.rotation.x=PI/2-.1+.2*Math.sin(t*6+i*3)});blanket.visible=false}],
 [s(14),(u,k,t)=>{env('day');C(.5,1.5,7.2,0,2.3,-1.5,50);const g=back(cl((u-.25)/.7));const c=g<.5?theoS:theoT;put(c,{x:.75,z:-1,face:'wide|o',aL:.5,out:.3},t);c.root.scale.y=(c.o.s)*(g<.5?1+g*.8:mix(.72,1,cl((g-.5)*2)));c.root.scale.x=c.o.s;put(mom,{x:-1.05,z:-1.3,crouch:1.1,lean:.12,ry:.5,hx:-.25,face:'wide|scream',aL:1.3,out:.3},t)}],
 [s(15),(u,k,t)=>{env('day');hole.visible=true;hole.position.set(.3,0,-1);shovel.visible=false;C(-.6+.6*k,2.9,6.8,.1,1.4,-1.2,50);const d=Math.sin(t*7);put(mom,{x:-1.25,z:-1,ry:1.1,crouch:1.1,lean:.35+.2*d,aL:1+.5*d,face:'angry|flat'},t);
   tufts.forEach((q,i)=>{const w=((t*1.2+i/16)%1);q.m.visible=true;q.m.material=dirt;q.m.position.set(.3+w*2.2*(.6+q.d*.6),.3+4.5*w-5*w*w,-1.2-q.vz*w);q.m.rotation.set(w*6,w*3,0)});put(theoT,{x:1.9,z:-2.8,ry:-.5,face:'side|wob',crouch:.3},t)}],
 [s(16),(u,k,t)=>{env('day');hole.visible=true;hole.position.set(0,0,-.1);C(.05*Math.sin(t*1.7),.62,.75,-.05,1.5-.1*k,-2.6,62,.004,t);put(mom,{x:-.1,z:-2.7+.25*k,crouch:1.12,lean:.28,aL:.9,aR:1.25+.25*Math.sin(t*4),out:.15,hx:.05,who:'mom',face:'sad|frown'},t);crowd(t,(i,x,z)=>i>2&&i<7?{z:z-3,face:'open|flat'}:null)}],
 [s(17),(u,k,t)=>{env('night');hole.visible=true;hole.position.set(0,0,-.6);const v=wd(17,'the')-s(17);if(u<v){C(0,4,-14,0,9.6,-42,38-4*u,.0,t);return}
   const q=(u-v)/(e(17)+.3-s(17)-v);const x=mix(-2.6,2.8,ss(q));C(.4,2.4,6.6,0,1.9,-1.5,52);scan(x,1,-.7,1,t);put(theoT,{x:0,z:-.6,y:-1.4,face:Math.abs(x)<.9?'shut|wob':x<0?'sideL|wob':'side|smile'},t);crowd(t,(i,px,z)=>i==2?null:{x:px*1.1,face:'side|wob'});put(mom,{x:1.35,z:-2.2,crouch:1.12,ry:-.3,face:'sad|wob'},t)}],
 [s(18),(u,k,t)=>{env('night');hole.visible=true;hole.position.set(0,0,-.6);C(.15,1.5,3.6-.5*k,0,1.05,-.6,42);const a=ss(k,.1,1);put(theoT,{x:0,z:-.6,y:-1.4,hx:-.45*a,face:k>.3?'shut|o':'up|wob',aR:0},t);crowd(t,(i,x,z)=>i>2&&i<7?{face:'side|wob'}:null)}],
 [s(19),(u,k,t)=>{env('night');hole.visible=true;hole.position.set(0,0,-.6);const j=back(u/.22);const hop=Math.max(0,Math.sin(cl(u/.6)*PI))*.9;C(.3,1.7,6.6,0,2.1,-.6,50,u<.35?.05:0,t);put(theoT,{x:0,z:.45*j-.6+.45,y:mix(-1.4,0,cl(j))+hop,hx:u<.25?.5:0,who:'theo',face:u<.45?'shut|scream':'wide|wob',out:.8*cl(j)},t);crowd(t,(i,x,z)=>i==2?null:{x:x*1.15,z:z-.6,face:'wide|o'})
   tufts.forEach((q)=>{q.m.visible=u<1.2;q.m.material=dirt;const w=u;q.m.position.set(q.vx*w,.2+q.vy*1.4*w-6*w*w,.2+q.vz*w)})}],
 [s(20),(u,k,t)=>{env('night');hole.visible=true;hole.position.set(0,0,-1.6);C(-.4,2.1,5.2-.6*ss(u,0,.3),0,2.7,-.4,48,.03,t);scan(0,2,-.3,1,t,1,[1.8,7.4,-5]);put(theoT,{x:0,z:-.3,face:'wide|scream',aL:.6,out:.4,hx:-.15},t);crowd(t,(i,x,z)=>i==2||i>6?null:{x:x*1.15,z:z-1.2,ry:x>0?-.5:.5,face:'wide|o'})}],
 [s(21),(u,k,t)=>{env('night');const n=wd(21,'i')-s(21),b=u>n;if(!b){const q=u/n;C(0,2.75,-.6,.05,7,1.7,68,.03,t);scan(0,3,-.6,0,t,1,[-1.7,7.6,3.4]);setClaw(.05,mix(9.5,5.2,q*q),1.15,1);hands.forEach((h,i)=>{const g=i?1:-1;h.visible=true;cam.updateMatrixWorld();h.position.copy(cam.localToWorld(new T.Vector3(g*(.33+.02*Math.sin(t*19+i)),-.42+.05*Math.sin(t*16+i*2),-1.5)));h.quaternion.copy(cam.quaternion);h.rotateZ(g*.22);h.rotateX(-.5)})}
   else{C(-.1,2.6,3.2,0,2.75,-.6,38);scan(0,2,-.6,1,t,1);const q=u-(wd(21,'i')-s(21));put(theoT,{x:0,z:-.6,hy:.55*ss(q,.2,.5),face:q>.3?'side|o':'wide|wob'},t)}crowd(t,(i,x,z)=>i>2&&i<7?{z:z-1.5,face:'wide|wob'}:null)}],
 [s(22),(u,k,t)=>{env('night');const v=wd(22,'and')-s(22);if(u<v){C(.5,2.2,6.2-.5*k,0,2.15,-1,46);mayorPut(0,-1,t,{face:'sideL|smile',aR:.5+.15*Math.sin(t*5)});crowd(t,(i,x,z)=>i==2?null:{x:x*1.25,z:z-1.5,face:'sideL|wob'})}
   else{const q=ss(u-v,0,1.7);C(.7,mix(2.6,.55,q),mix(4.6,3.7,q),0,mix(2.6,.45,q),-1,44);mayorPut(0,-1,t,{face:'side|flat',hy:.2})}}],
 [s(23),(u,k,t)=>{env('night');const v=wd(23,'pulled')-s(23)+.05,q=cl((u-v)/.5);C(-.2,2.1,7,-.1,1.95,-1,50,u>v&&q<1?.04:0,t);const gx=mix(-2.6,-1.55,ss(u,0,.5))-1.2*q*0;put(theoT,{x:gx-1.1*ss(q),z:-.4,ry:1.35,lean:u<v?.35:-.35,crouch:.45,aL:1.35,face:'angry|flat'},t);
   mayorPut(.35,-1,t,{ry:.95*ss(q,.2,1),face:u>v?'wide|scream':'sideL|flat',out:.4+.5*q},{x:.35-2.1*ss(q),z:mix(-1,.1,q),y:q*.3*(1-q)*4,rz:.9*q,sy:1-.45*q});crowd(t,(i,x,z)=>i>2&&i<9?{z:z-1,face:q>.3?'wide|o':'side|wob'}:null)}],
 [s(24),(u,k,t)=>{env('night');const a=e(24)-s(24)-.25,q=ss(u,a,a+.8);C(.5,mix(1.2,.7,q),mix(7,7.8,q),0,mix(1.75,3.1,q),-1,mix(46,56,q),q>0&&q<1?.04:0,t);
   const cr=1.05*(1-q);put(mayor,{x:0,z:-1,ry:1.05*(1-q),hy:-.55*(1-q),...(q<=0?{kneel:1}:{crouch:cr}),face:q>.4?'side|wob':'wide|wob',out:.3+.4*q,hx:q>.4?.25:0},t);crowd(t,(i,x,z)=>i==2||i>8?null:{x:x*1.2,z:z-1.2,hx:-.45*q,ry:x>0?-.4:.4,face:'wide|'+(q>.4?'scream':'o')});put(theoT,{x:-2,z:-.4,ry:.7,hx:-.5*q,face:'wide|o'},t)}],
 [s(25),(u,k,t)=>{env('night');C(.7,3.1,4.9-.5*ss(u,0,.3),0,4.35,-1,48,.03,t);scan(0,3,-1,1,t,1,[-2.1,8.6,-5]);put(mayor,{x:0,z:-1,face:'wide|frown',aL:.8,out:.5},t)}],
 [s(26),(u,k,t)=>{env('night');C(.6,1,8.4,0,3.7+3.4*ss(k,.3,1),-1,58,.02,t);scan(0,3,-1,1,t,1);grab(mayor,0,-1,u,.75,6.05,ly=>ly>.02?{who:'mayor'}:{who:'mayor',face:'wide|scream',aL:2,out:.4},t,1);crowd(t,(i,x,z)=>i==2||i>8?null:{x:x*1.25,z:z-1.2,hx:-.45,face:'wide|grin'});put(theoT,{x:-1.7,z:.3,ry:.6,hx:-.45,face:'open|grin'},t)}],
 [s(27),(u,k,t)=>{env('day');C(-.6+1.0*k,2.7,8.2-.4*k,0,2.4,-2,52);const v=wd(27,'for')-s(27);crowd(t,(i,x,z)=>{const q=ss(u,v+i*.05,v+.6+i*.05),h=Math.abs(Math.sin(t*6+i*1.3))*.4*(q<1?.4:1);return{kneel:false,crouch:1.1*(1-q),y:h,aL:2.7+.3*Math.sin(t*9+i),out:.35,face:'open|grin'}});put(theoT,{x:.1,z:-.4,y:Math.abs(Math.sin(t*6))*.45,aL:2.8,out:.35,face:'open|grin'},t);confet(t)}],
 [s(28),(u,k,t)=>{env('day');const q=ss(k,.1,.8);C(.3*(1-q),2.2-.2*q,6.4-1.9*q,mix(0,0,q),1.75,-1.2,46);put(mom,{x:0,z:-1.2,crouch:1.12,lean:.1,aL:.35,out:-.1,face:k>.5?'sad|frown':'side|smile',hy:.15},t);[0,1,3,4,5,6,7,8].forEach(i=>put(folk[i],{x:LN[i][0]*1.15,z:LN[i][1]-1.3,y:Math.abs(Math.sin(t*6+i))*.35,aL:2.7,out:.35,face:'open|grin'},t));confet(t)}],
 [s(29),(u,k,t)=>{env('night');C(1.4,3.6+.4*k,4.2,3.3,7,-3,48,.02,t);horns.rotation.y=u*3;bulb.scale.setScalar(1+.25*Math.sin(t*22));red.position.set(3.6,9,1);red.target.position.set(3.6,7,-3);red.intensity=5+5*Math.sin(t*22)}],
 [s(30),(u,k,t)=>{env('night');const v=wd(30,'and')-s(30);const x=u<v?mix(-3,-.2,ss(u/v)):mix(-.2,.95,ss(u-v,0,.55));C(.1,2.3,6.9-.7*k,.1,2.1,-1,50);scan(x,1.5,-1,1,t,u>v+.6);put(theoT,{x:-.95,z:-1,face:u<v?(Math.abs(x+.95)<.8?'shut|wob':'sideL|wob'):'side|o',hy:u<v?-.2:.5*ss(u-v,0,.5)},t);put(mom,{x:.95,z:-1,crouch:1.12,lean:.1,aL:.3,face:u>v+.4?'wide|frown':'sideL|wob'},t);crowd(t,(i,px,z)=>i>2&&i<9?{z:z-.8,kneel:false,crouch:.1,face:'side|wob'}:null)}],
 [s(31),(u,k,t)=>{env('night');const q=ss(u,.5,e(31)-s(31)+.1);C(.7,mix(1.4,1,q),mix(5.2,7.4,q),.15,mix(1.6,2.75,q),-1,mix(46,52,q));scan(1,2.5,-1,1,t,1,[-2.4,9,-6]);put(mom,{x:1,z:-1,crouch:1.12*(1-q),lean:.1*(1-q),aL:.2,ry:-.2,face:q>.6?'sad|flat':'sad|frown',hx:q*.1,hy:-.3*q},t);put(theoT,{x:-1,z:-.8,ry:.45,hy:.4,hx:-.45*q,face:'wide|o'},t);crowd(t,(i,px,z)=>i>2&&i<9?{z:z-1,kneel:false,crouch:.1,hx:-.3*q,face:'wide|o'}:null)}],
 [s(32),(u,k,t)=>{env('night');C(.35,3.25,2.7-.35*k,0,3.35,-1,40);scan(0,3,-1,1,t,1,[-2,9,-6]);put(mom,{x:0,z:-1,who:'mom',face:'sad|smile',hx:.12,out:.1},t)}],
 [s(33),(u,k,t)=>{env('night');C(-.5+.12*Math.sin(t*1.3),2.75-.05*Math.sin(t*5),3.5-.9*k,.15,3.15+.25*k,-1,58,.012,t);scan(.3,2.5,-1,1,t,1,[-2.2,8.2,-5]);setClaw(.3,mix(11,5.35,ss(k)),-1,1);put(mom,{x:.3,z:-1,face:'sad|smile',ry:-.15,hx:.1,aR:1.1+.1*Math.sin(t*3),out:.1},t);crowd(t,(i,px,z)=>i>2&&i<9?{z:z-1.2,kneel:false,crouch:.1,hx:-.3,face:'wide|o'}:null)}],
];
const dirt=M(0x6e4a2f),brown=tufts[0].m.material;
const mesh2shoe=new T.Group();S.add(mesh2shoe);box(.42,.24,.62,M(0x222230),mesh2shoe,0,0,0,.08);box(.36,.2,.32,M(0x3a3a50),mesh2shoe,0,.17,-.13,.07);
function bed(c){blanket.visible=true}
function confet(t){conf.forEach(c=>{c.m.visible=true;c.m.position.set(c.x+.3*Math.sin(t*2+c.r),9-((t*c.s*1.6+c.y)%9),c.z);c.m.rotation.set(t*3+c.r,t*2+c.r,0)})}
const hands=[0,1].map(()=>{const h=new T.Group();S.add(h);box(.2,.62,.2,M(0xffc93c),h,0,-.4,0,.05);box(.2,.2,.2,M(0xf2c199),h,0,0,0,.06);return h});
// ---------- captions ----------
const chunks=[];for(const l of L){const tk=l.text.split(' ');let n=[];const ws=tk.map((w,i)=>{const x=l.words[Math.min(i,l.words.length-1)];return{w,s:x[1],e:x[2]}});
 for(const w of ws){if(n.length&&(n.map(x=>x.w).join(' ')+' '+w.w).length>15){chunks.push({who:l.who,ws:n});n=[]}n.push(w);if(n.length>=3||/[.,?!]$/.test(w.w)){chunks.push({who:l.who,ws:n});n=[]}}if(n.length)chunks.push({who:l.who,ws:n})}
chunks.forEach((c,i)=>{c.s=c.ws[0].s;c.e=Math.min(c.ws.at(-1).e+.3,chunks[i+1]?chunks[i+1].ws[0].s:1e9)});
const CC={n:'#fff',theo:'#ffe14d',mom:'#ff9ad0',mach:'#ff3b3b',mayor:'#c9a0ff'};
function caption(t){const c=chunks.find(c=>t>=c.s-.03&&t<c.e);if(!c)return;const up=c.ws.map(w=>w.w.toUpperCase());let fs=c.who=='mach'?124:98;g2.font=`900 ${fs}px Inter`;const tw=()=>up.reduce((a,w)=>a+g2.measureText(w).width,0)+(up.length-1)*fs*.27;while(tw()>940){fs-=4;g2.font=`900 ${fs}px Inter`}
 const pop=.86+.14*back((t-c.s+.03)/.13);g2.save();g2.translate(W/2,1395);g2.scale(pop,pop);let x=-tw()/2;g2.lineJoin='round';g2.textBaseline='middle';g2.textAlign='left';
 c.ws.forEach((w,i)=>{const on=t>=w.s-.03&&(i==c.ws.length-1||t<c.ws[i+1].s-.03);g2.lineWidth=fs*.24;g2.strokeStyle='#100c1c';g2.strokeText(up[i],x,0);g2.fillStyle=c.who=='n'?(on?'#ffd60a':'#fff'):CC[c.who];g2.fillText(up[i],x,0);x+=g2.measureText(up[i]).width+fs*.27});g2.restore()}
const machs=L.filter(l=>l.who=='mach');
function overlay(t){const m=machs.find(l=>t>=l.s&&t<l.e+.15);if(m){const a=.5+.5*Math.sin((t-m.s)*20);const q=g2.createRadialGradient(W/2,H/2,500,W/2,H/2,1150);q.addColorStop(0,'rgba(255,0,0,0)');q.addColorStop(1,`rgba(255,0,0,${.35+.35*a})`);g2.fillStyle=q;g2.fillRect(0,0,W,H);g2.strokeStyle='#ff3b3b';g2.lineWidth=12;const z=60*(1-ss(t-m.s,0,.25));for(const[x,y,sx,sy]of[[150-z,330-z,1,1],[W-150+z,330-z,-1,1],[150-z,1270+z,1,-1],[W-150+z,1270+z,-1,-1]]){g2.beginPath();g2.moveTo(x+90*sx,y);g2.lineTo(x,y);g2.lineTo(x,y+90*sy);g2.stroke()}}
 else{const q=g2.createRadialGradient(W/2,H/2,700,W/2,H/2,1250);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,'rgba(0,0,0,.32)');g2.fillStyle=q;g2.fillRect(0,0,W,H)}
}
window.frame=(t)=>{let i=SH.length-1;while(i>0&&t<SH[i][0]-.02)i--;const a=i?SH[i][0]-.02:0,b=i<SH.length-1?SH[i+1][0]-.02:TOTAL;
 ALL.forEach(c=>{c.root.visible=false;c.head.visible=true;c.root.scale.setScalar(c.o.s??1)});[...hands,robe,eye,beam,pool,claw,hole,clip,sign,mesh2shoe].forEach(o=>o.visible=false);tufts.forEach(q=>{q.m.visible=false;q.m.material=brown});conf.forEach(c=>c.m.visible=false);shovel.visible=true;blanket.visible=true;red.intensity=0;bulb.scale.setScalar(1);
 SH[i][1](t-a,cl((t-a)/(b-a)),t);const w=cam.position.x<100;town.visible=w;room.visible=cam.position.x>150&&cam.position.x<250;shop.visible=cam.position.x>250&&cam.position.x<350;court.visible=cam.position.x>350;
 R.render(S,cam);g2.drawImage(R.domElement,0,0);overlay(t);caption(t);return out.toDataURL('image/jpeg',.93).slice(23)};
window.shots=SH.map((x,i)=>[Math.max(0,x[0]),i<SH.length-1?SH[i+1][0]:TOTAL]);window.ready=true;
