// ---------- Part 3 extras ----------
const cryF=(a,c)=>{};
// the hole in the sky, seen from the street
const skyHole=new T.Group();S.add(skyHole);{const d=mesh(new T.CircleGeometry(3.1,40),B(0xffffff,{fog:false,map:tex(256,256,g=>{const q=g.createRadialGradient(128,128,10,128,128,128);q.addColorStop(0,'#fff1d6');q.addColorStop(.5,'#ffb7d8');q.addColorStop(1,'#8a4fc0');g.fillStyle=q;g.fillRect(0,0,256,256)})}),skyHole,0,0,0,false);d.rotation.x=PI/2;for(let i=0;i<15;i++){const a=i/15*2*PI;puff(skyHole,Math.sin(a)*3.3,0,Math.cos(a)*3.3,.95+.3*rnd(),.6)}}
const hole2=(x,y,z,r=1)=>{skyHole.visible=true;skyHole.position.set(x,y,z);skyHole.scale.setScalar(r)};
// the plug that powers the claw
const plug=new T.Group();S.add(plug);const plugHead=new T.Group();plug.add(plugHead);
{box(2.1,2.5,1.1,M(0xffc21a),plug,0,1.25,-.6,.1);box(1.75,1.2,.08,M(0x23262f),plug,0,1.25,0,.06);
 mesh(new T.PlaneGeometry(1.8,.5),B(0xffffff,{map:tex(460,128,g=>{g.fillStyle='#c81d2d';g.fillRect(0,0,460,128);g.fillStyle='#fff';g.font='900 84px Inter';g.textAlign='center';g.fillText('CLAW POWER',230,94,430)})}),plug,0,2.15,-.03,false);
 for(let i=0;i<7;i++){const q=box(.2,.34,.04,M(i%2?0x23262f:0xffc21a),plug,-.9+i*.3,.3,-.03,.01);q.rotation.z=.5}
 for(const x of[-.18,.18])box(.09,.09,.5,M(0xd8dde8),plugHead,x,1.25,.2,.02);
 box(.86,.72,.62,M(0xe5383b),plugHead,0,1.25,.62,.14);box(.5,.44,.3,M(0xa3142b),plugHead,0,1.25,1.0,.08);
 const cur=new T.CatmullRomCurve3([[0,1.25,1.1],[-.1,.9,1.5],[-.7,.12,1.5],[-1.7,.1,.9],[-2.1,.5,-.6],[-2.2,6,-1.6],[-2.3,30,-2]].map(p=>new T.Vector3(...p)));mesh(new T.TubeGeometry(cur,90,.1,10),M(0x23262f),plugHead,0,0,0)}
const spark=mesh(new T.SphereGeometry(.12,10,8),B(0x7dff9a),plug,.82,2.62,-.4,false);
const plugAt=(x,z,ry=0,out=0,s=1)=>{plug.visible=true;plug.position.set(x,0,z);plug.rotation.y=ry;plug.scale.setScalar(s);plugHead.position.z=out};
const neigh=(t,p={},n=9)=>crowd(t,(i,x,z)=>i>2&&i<n?{x:x*1.25,z:z-2,kneel:i%3==0,crouch:.35,face:'side|o',...p}:null);
const fallV=(x,u,t,far=0)=>{env('in',x,0);S.background=VOID;S.fog=new T.Fog(0x0d0722,9,24);hemi.intensity=2.2;hemi.color.set(0xd8ccff);sun.intensity=1.6;fly.forEach(f=>{const d=f.userData;f.visible=true;f.scale.set(d.s*.13,d.s*1.5,d.s*.13);f.position.set(x+d.x*.9,((t*17+d.y*1.3)%20)-10,d.z*.8-1)})};
// Mom holding Dad like a baby
const held=(t,dy=0,pm={},pd={})=>{put(mom,{x:0,z:-1,aL:1.05,aR:1.05,out:.3,y:0,face:'joy|grin',...pm},t);put(dad,{x:2.0,y:1.22+dy,z:-.3,rz:1.2,hx:.05,face:'wide|o',aL:.15,out:.06,...pd},t)};
const cutAt=(i,q)=>wd(i,q)-s(i)-.04;
const SH=[
 // same start as Part 2: one shot, danger already on screen, a hit at one second, a push in and a second jolt on "tonight"
 [0,(u,k,t)=>{envS();const g=.6,z=ss(u,g,g+.18),hit=u>g&&u<g+.35,tn=wd(0,'tonight')-.05,q=back(cl((u-tn)/.4)),dr=.75*back(cl((u-g)/.3))+.35*q,nx=X-1.62,dx=X+1,tug=.05*Math.sin(t*17),y=1.42-dr+tug;
  C(X+mix(-.2,-.35,z)-.1*k,mix(2.2,3.2,z),mix(7.8,6.5,z)-.3*k,X+mix(-.3,-.33,z),mix(2.7,2.45,z)-.3*q,-1,53,u>tn&&u<tn+.3?.08:hit?.1:.03,t);
  scan(dx,2,-1,1,t,1,[X+2.6,9.4,-6]);if(u>g)pool.visible=false;holeAt(dx,-.85,mix(.75,1.0,cl(u/g))+.45*z);setClaw(nx,y+4.02,-1.1,0);
  put(theoT,{x:nx,z:-1,y,dangle:1,hx:.3,hy:.55,face:u>tn?'cry|scream':'wide|scream',out:.95},t);theoT.aL.rotation.set(-.12,0,.98);theoT.aR.rotation.set(-2.5+.3*Math.sin(t*14),0,-.35);
  put(dad,{x:dx,z:-1,y:-.1-dr,hx:-.3,hy:-.5,rz:.05*Math.sin(t*12),face:'wide|scream',nb:1},t);dad.aR.rotation.set(-.12,0,-2.35-tug);dad.aL.rotation.set(-1.2+.5*Math.sin(t*17),0,.9);
  up(t,(i,x,zz)=>({x:x*1.35,z:zz-1.4,hx:.25,face:'wide|o'}),7)}],
 [s(1),(u,k,t)=>{envS();C(X-.7,4.0,3.0-.2*k,X+.05,1.55,-1,46,.02,t);holeAt(X,-1,1.35);put(dad,{x:X,z:-1,y:-1.55,who:'dad',hx:-.5,hy:-.2,face:'sad|smile',aL:.6,out:.5,nb:1},t);dad.aR.rotation.set(-2.75,0,-.1+.04*Math.sin(t*15))}],
 [s(2),(u,k,t)=>{envS();const g=wd(2,'dropped')-s(2),r=1.3*back((u-g+.35)/.4),w=Math.max(0,u-g-.05),y=-5*w*w;if(u<cutAt(2,'the')-.05){C(X+.6-.5*u,3.0,9.6-.8*u,X+.3,2.35,-1,56);sign2.visible=true;sign2.position.set(X+.5,0,.6);sign2.rotation.y=-.12;up(t,(i,x,z)=>({hx:.15,face:'side|wob'}),9);return}
  C(X+.5,3.7-.3*k,6.4,X,1.7,-1,50,u>g-.3&&u<g+.3?.05:0,t);scan(X,2,-1,1,t,1,[X-1.9,8.6,-5.5]);if(r>.02)pool.visible=false;holeAt(X,-1,Math.max(0,r));if(y>-4)put(barber,{x:X,z:-1,y,rz:w*.1,face:'wide|scream',aL:u>g-.25?2.6:.4,out:.6,hx:-.2},t);up(t,(i,x,z)=>({x:x*1.12,z:z-.4,lean:.12,hx:.4,face:u>g-.2?'wide|o':'side|wob'}),7)}],
 [s(3),(u,k,t)=>{envS();const v=cutAt(3,'and'),nx=X-1.62,dx=X+1,tug=.05*Math.sin(t*17),y=.32+tug;if(u<v)C(X-2.2,1.5,5.6-.4*u,X-1.4,2.55,-1.05,56,.02,t);else C(X-.35,3.1,5.7-.4*(u-v),X-.33,2.2,-1,53,.035,t);
  holeAt(dx,-.85,1.45);setClaw(nx,y+4.02,-1.1,0);put(theoT,{x:nx,z:-1,y,dangle:1,hx:u<v?-.35:.3,hy:u<v?.1:.55,face:u<v?'up|wob':'cry|scream',out:.95,nb:1},t);theoT.aL.rotation.set(-.12,0,.98);theoT.aR.rotation.set(-2.5+.3*Math.sin(t*14),0,-.35);
  put(dad,{x:dx,z:-1,y:-1.2,hx:-.3,hy:-.5,rz:.05*Math.sin(t*12),face:'wide|scream',nb:1},t);dad.aR.rotation.set(-.12,0,-2.35-tug);dad.aL.rotation.set(-1.2+.5*Math.sin(t*17),0,.9);up(t,(i,x,zz)=>({x:x*1.35,z:zz-1.4,hx:.25,face:'wide|o'}),7)}],
 [s(4),(u,k,t)=>{envS();const v=cutAt(4,'let')+.12,w0=cutAt(4,'so'),q=ss(u,v,v+.7),y=.32+2.6*q*q,nx=X-1.62,dx=X+1;if(u<w0)C(X-1.0,2.9,3.5-.3*u,X-1.3,2.75,-1,46,.02,t);else C(X-.5,2.7,6.5,X-.38,2.1+.5*q,-1,48,.015,t);holeAt(dx,-.85,1.35);setClaw(nx,y+4.02,-1.1,0);put(theoT,{x:nx,z:-1,y,dangle:1,hx:.3,hy:.55,face:'cry|scream',out:.95},t);theoT.aL.rotation.set(-.12-.5*q,0,.98+.2*q);theoT.aR.rotation.set(-2.5,0,-.35);
  put(dad,{x:dx,z:-1,y:-1.2-3.2*q*q,hx:-.35,hy:-.5,face:'sad|smile'},t);dad.aR.rotation.set(-.12,0,-2.35);dad.aL.rotation.set(-1.1,0,.85);up(t,(i,x,zz)=>({x:x*1.35,z:zz-1.4,hx:.25,face:'wide|o'}),7)}],
 [s(5),(u,k,t)=>{const v=cutAt(5,'gone')-.3;if(u<v){const x=750;fallV(x,u,t);const d=u*4.2;C(x+.2,5.4,.9,x,0,0,56,.02,t);put(dad,{x,y:1.2-d,z:1.3,lie:1,face:'sad|o',aL:1.5+.25*Math.sin(t*11),aR:1.5-.25*Math.sin(t*11),out:.35},t);fly.forEach((f,i)=>{const q=f.userData;f.scale.set(q.s*.4,q.s*.4,q.s*.4);const a=i*2.4;f.position.set(x+Math.sin(a)*(2.2+q.s),((t*13+q.y)%18)-13,Math.cos(a)*(2.2+q.s))})}
  else{envS();const w=u-v;C(X+.5,4.4-.3*w,5.0-.4*w,X,.5,-1,46);holeAt(X,-1,1.3*(1-ss(w,.05,.45)));lone.visible=true;lone.position.set(X+1.0,.16,-.4);lone.rotation.z=1.45}}],
 [s(6),(u,k,t)=>{env('night');const v=cutAt(6,'took')+.1,h=99;if(u<v){const y=30-u*5.5;put(theoT,{x:0,z:0,y,dangle:1,aL:.5,out:.35,face:'cry|frown',hx:.3,ry:.2},t);setClaw(0,y+3.95,0,0);if(u<h)C(.6,y+3.1,6.9-.5*u,0,y+2.35,0,50,.015,t);else C(-.35,y+2.75,3.7-.3*(u-h),0,y+2.6,0,44,.015,t);fly.forEach(m=>{const d=m.userData;m.visible=true;m.scale.set(d.s,d.s*.6,d.s);m.position.set(d.x*1.15,y-8+((t*9+d.y)%18),d.z-1)})}
  else{const w=u-v,D=e(6)-s(6)-v,q=ss(w,0,D-.1),y=mix(7,0,q),o=ss(w,D-.1,D+.15);setClaw(0,y+3.95+3*o,-1.5,o);C(.9,1.5,7.4-.5*w,.3,2.9+1.6*(1-q),-1.5,54);put(theoT,{x:0,z:-1.5,y,...(q<.97?{dangle:1,aL:.6,out:.3}:{}),face:'cry|frown'},t);put(mom,{x:2.1,z:-1.9,crouch:.95,ry:-.7,hx:-.45*(1-q),face:'wide|o',aL:.8+.5*q,out:.2},t);neigh(t)}}],
 [s(7),(u,k,t)=>{env('night');C(-.25,2.35,3.4-.35*k,0,2.55,-1,42);put(mom,{x:0,z:-1,crouch:.95,who:'mom',face:'joy|grin',aL:1.35+.1*Math.sin(t*9),out:.45,ry:.08},t);neigh(t,{face:'open|smile'})}],
 [s(8),(u,k,t)=>{env('night');const L6=L[8].words.filter(w=>/^i$/i.test(w[0])),v=L6[1][1]-s(8)-.04,b=cutAt(8,'but');
  if(u<v){C(-.5,2.3,5.4-.4*u,0,1.8,-1,44);put(theoT,{x:-.62,z:-.9,ry:.75,hx:-.12,face:'cry|o',aL:.9,out:.05},t);put(mom,{x:.7,z:-1.1,kneel:1,ry:-.7,lean:.12,hx:.1,face:'sad|smile',aL:1.15,out:.05},t);neigh(t)}
  else if(u>cutAt(8,'up')&&u<b){FB=1;const w=u-cutAt(8,'up'),y=.5+w*w*.4+w*.5;C(.5,2.2+y*.8,5.4+.3*w,0,2.5+y,-1.4,50,.02,t);scan(0,2,-1.4,1,t,1,[2.4,9.5,-6]);setClaw(0,y+4.7,-1.4,0);put(dad,{x:0,z:-1.4,y,ry:.12,dangle:1,aL:2.6+.4*Math.sin(t*15),aR:2.6-.4*Math.sin(t*15),out:.5,face:'wide|scream',hx:.2},t);neigh(t,{face:'wide|o'})}
  else if(u<b){C(.15,2.7,2.9-.2*(u-v),0,2.75,-1,40);put(theoT,{x:0,z:-1,face:'cry|o',aL:.9,hx:-.05},t);neigh(t)}
  else{C(.3,2.6,3.4,0,2.45,-1,42);put(mom,{x:0,z:-1,kneel:1,face:'wide|wob',aL:1.9,out:-.2,hx:.05},t);neigh(t)}}],
 [s(9),(u,k,t)=>{fallV(750,u,t);C(750.3,3.4+1.2*k,5.2+2*k,750,1.7,0,50,.02,t);put(dad,{x:750,z:0,y:.1,rz:.4*Math.sin(t*4.4),face:'wide|scream',aL:2.6+.4*Math.sin(t*13),aR:2.4-.4*Math.sin(t*13),out:.7,dangle:1},t)}],
 [s(10),(u,k,t)=>{env('night');C(.4,2.6,3.1-.4*k,0,2.65,-1,40);put(mom,{x:0,z:-1,kneel:1,who:'mom',face:u>(e(10)-s(10))*.45?'up|flat':'sideL|flat',hx:-.28*ss(k,.3,.8),aL:.4},t);neigh(t)}],
 [s(11),(u,k,t)=>{env('night');const v=(L[11].words.filter(w=>/^i$/i.test(w[0]))[1]||[0,s(11)+1])[1]-s(11)-.04;if(u<v){C(.3,1.6,3.5,0,2.8,-1,46);put(theoT,{x:0,z:-1,face:'up|o',hx:-.5*ss(u,.05,.4)},t)}else{const w=u-v;C(.25,4.6,2.4,0,2.0,-1,48);put(theoT,{x:0,z:-1,face:'wide|flat',hx:.55*ss(w,.05,.35),nb:1},t)}neigh(t)}],
 [s(12),(u,k,t)=>{env('night');S.fog=null;C(.3,33-3.2*k,8,0,0,-3,40);put(theoT,{x:-.7,z:-1.4,hx:-.9,face:'wide|o',s:1},t);put(mom,{x:.9,z:-1.6,crouch:.9,hx:-.9,face:'wide|o'},t);neigh(t,{hx:-.8});for(let i=0;i<14;i++){const m=fly[i],a=i/14*2*PI;m.visible=true;const y=24;m.position.set(Math.sin(a)*(3.3+.6*k),y,5.2+Math.cos(a)*(5.4+.8*k));m.scale.set(1.5,.7,1.5)}}],
 [s(13),(u,k,t)=>{env('night');S.fog=null;const y=mix(38,11,k**1.5);C(.4,1.0,5.5,0,mix(26,13,k),-7,58,.012,t);hole2(0,42,-12,1.6);put(dad,{x:.2,z:mix(-7,-3.2,k),y,rz:.5*Math.sin(t*5),face:'wide|scream',hx:.45,aL:2.4+.5*Math.sin(t*14),aR:2.4-.5*Math.sin(t*14),out:.8,dangle:1},t)}],
 [s(14),(u,k,t)=>{env('night');C(.5,1.1,6.4-.4*k,0,2.6,-1.5,56);hole2(1.5,20,-14,.9);const P=[[-1.7,-1],[1.7,-1.1],[0,-1.7],[-2.8,-2.9],[2.8,-3],[-1,-3.6],[1.2,-3.7]];P.forEach((p,i)=>put(folk[i],{x:p[0],z:p[1],y:.75*Math.max(0,Math.sin(t*8+i*1.7)),hx:-.5,face:'wide|o',aL:2.8+.15*Math.sin(t*15+i),out:.18},t))}],
 [s(15),(u,k,t)=>{env('night');const a=cutAt(15,'but'),b=cutAt(15,'so');
  if(u<a){C(.3,2.3,4.4-.4*u,0,2.3,-1,44);put(mom,{x:0,z:-1,crouch:1.0,face:'up|flat',hx:-.35},t);neigh(t,{hx:-.5})}
  else if(u<b){const w=u-a;sign.visible=true;sign.position.set(-.55,0,-1.5);sign.rotation.y=.06;C(.05,2.3,8.6-.4*w,.05,2.3,-1.2,46);put(mom,{x:1.55,z:-.7,crouch:.95,ry:-.25,face:'sideL|flat',hy:-.2},t);neigh(t)}
  else{const w=u-b;C(1.7,1.0,2.9-.12*w,.05,1.05,-1,44);put(mom,{x:0,z:-1,crouch:1.0+.03*Math.sin(t*22),ry:.75,face:'angry|flat'},t);neigh(t)}
  }],
 [s(16),(u,k,t)=>{env('night');{const w=u,D=e(16)-s(16),q=ss(w,.25,D-.1);C(-.5,.7+.3*q,6.6,0,mix(1.9,3.0,q),-1,54,q>.05&&q<.95?.025:0,t);put(mom,{x:0,z:-1,crouch:1.0*(1-q),face:'angry|flat',hx:-.3,aL:.2+1.5*ss(w,D-.5,D),out:.25},t);crowd(t,(i,x,z)=>i>2&&i<9?{x:x*1.2,z:z-1.6,crouch:.3,hx:-.5,face:'wide|o'}:null)}}],
 [s(17),(u,k,t)=>{env('night');const h=wd(17,'got')-s(17)+.04,p=cl(u/h),hit=u>h,w=u-h;const dy=hit?-.55*Math.exp(-w*7)*Math.cos(w*13):9*(1-p*p);C(-.4,1.7+.5*ss(u,h,h+.3),7.4-1.0*k,.05,3.3,-1,52,hit&&w<.35?.1:.015,t);held(t,dy,{who:'mom',crouch:hit?.55*Math.exp(-w*5):0,face:hit?'shut|scream':'wide|scream',hx:hit?0:-.35,aL:hit?1.05:1.9,aR:hit?1.05:1.9},{face:hit?'shut|o':'wide|scream'});neigh(t,{face:'wide|o',hx:-.4});for(let i=0;i<8;i++){const m=fly[i],q=cl(w*2);m.visible=hit&&q<1;const a=i/8*2*PI;m.position.set(Math.sin(a)*(.6+1.8*q),.2+.3*q,-1+Math.cos(a)*(.6+1.6*q));m.scale.setScalar(.28*(1-q)+.02)}}],
 [s(18),(u,k,t)=>{env('night');C(-.6,3.3,4.8-.35*k,-.4,3.0,-.6,46);held(t,.03*Math.sin(t*3),{hx:.3,hy:-.35,face:'cry|smile'},{who:'dad',face:'open|smile',hz:-.35})}],
 [s(19),(u,k,t)=>{env('night');C(-.3,2.7,6.0-.7*k,0,2.6,-1,46);put(theoT,{x:0,z:-.55,face:'joy|grin',aL:0,out:.95,hz:.08*Math.sin(t*3)},t);put(dad,{x:-1.08,z:-1,ry:.35,face:'joy|smile',hz:-.12,aL:.6,out:.3},t);put(mom,{x:1.05,z:-1.05,ry:-.35,hx:.3,hz:.1,face:'joy|smile',aR:.6,out:.3},t);neigh(t,{face:'open|smile'})}],
 [s(20),(u,k,t)=>{env('night');const v=cutAt(20,'light');sign.visible=true;sign.position.set(-2.0,0,-2.6);sign.rotation.y=.12;C(-.4,1.7,8.4-.5*k,-.2,3.0,-1.6,52);const f=u<v?'joy|smile':'wide|o';put(theoT,{x:-.1,z:-.55,face:f,hx:u<v?0:-.35},t);put(dad,{x:-1.25,z:-.9,ry:.3,face:f,hx:u<v?0:-.35},t);put(mom,{x:1.2,z:-1.05,ry:-.2,face:u<v?'open|smile':'wide|wob',aL:.2},t);scan(mix(6,1.2,ss(u,v-.2,e(20)-s(20))),2,-1.05,1,t,0,[2.8,9.4,-6]);neigh(t)}],
 [s(21),(u,k,t)=>{env('night');C(.4,2.5,5.2-.8*ss(u,0,.3),.1,3.2,-1,46,.03,t);scan(0,3,-1,1,t,1,[-2,9,-6]);put(mom,{x:0,z:-1,face:'wide|scream',aL:.7,out:.5,hx:-.1},t);put(theoT,{x:-1.25,z:-1.3,ry:.7,hx:-.3,face:'wide|scream'},t);neigh(t,{face:'wide|o'})}],
 [s(22),(u,k,t)=>{env('night');const v=cutAt(22,'but'),b=cutAt(22,'plug')-.25;
  if(u<v){const g=.5;C(-.3,2.3,8.0-.4*u,0,3.6+.5*ss(u,g,v),-1,54,u>g&&u<g+.3?.09:.03,t);scan(0,2.5,-1,1,t,1,[-2.6,9.6,-6]);const dn=back(cl(u/g)),l=Math.max(0,u-g-.1),y=Math.min(1.1,l*1.3);setClaw(0,mix(12,5.05,dn)+y,-1,1-ss(u,g-.05,g+.1));put(mom,{x:0,z:-1,y,...(y>.02?{dangle:1}:{}),aL:1.7+.3*Math.sin(t*18),out:.45,face:'wide|scream'},t);put(theoT,{x:-1.7,z:-.6,ry:.8,hx:-.4,aL:1.6,face:'wide|scream'},t);put(dad,{x:1.8,z:-.8,ry:-.8,hx:-.4,aL:1.7,face:'wide|scream'},t);neigh(t,{face:'wide|o'},8)}
  else if(u<b){C(.2,2.75,3.1,0,2.8,-1,42);put(theoT,{x:0,z:-1,face:u-v<.45?'wide|scream':'side|o',hy:.55*ss(u,v+.3,v+.6),nb:1},t);neigh(t)}
  else{const w=u-b;C(-.8,2.2,mix(6.0,4.7,ss(w,0,.35)),.1,1.5,-1.5,46);plugAt(0,-1.8,-.12);neigh(t,{face:'side|o'},6)}}],
 [s(23),(u,k,t)=>{const v=cutAt(23,'but');if(u<v){env('night');C(.35,2.6,5.6-.4*u,-.15,1.95,-.8,46,.012,t);plugAt(-1.15,-1.3,1.2);plugHead.position.z=.06*Math.max(0,Math.sin(t*9));put(theoT,{x:.5,z:-.62,ry:-1.94,hy:1.15,aL:1.2,aR:1.2,out:-.1,lean:-.05,face:u%1.6<.8?'angry|flat':'wide|wob',nb:1},t);neigh(t,{},6)}
  else{envS();C(X+.3-.6*(u-v)*.4,4.5,4.6,X,4.6,-2.5,48);up(t,(i,x,z)=>({z:z+.6,x:x*.8,face:i%2?'cry|frown':'sad|wob',hx:.12,aL:i==2?2.7:0}),7);onStilts(victim,{x:.1,z:-1.4,face:'cry|frown'},t)}}],
 [s(24),(u,k,t)=>{env('night');const y=1.2+.5*k;C(.4,3.3+.4*k,5.6-.6*k,0,3.4+.4*k,-1,48,.02,t);scan(0,2.5,-1,1,t,1,[-2.6,10,-6]);setClaw(0,y+4.95,-1,0);put(mom,{x:0,z:-1,y,dangle:1,face:'cry|wob',hx:.35,aL:.9,out:.4,hy:-.2},t);put(dad,{x:.95,z:-.45,ry:-2.6,hx:-.5,aL:2.3,face:'sad|o'},t);neigh(t,{face:'wide|o'},8)}],
 [s(25),(u,k,t)=>END(t)],
 [s(26),(u,k,t)=>END(t)],
];
// one tightening last shot: Noah's hands on the plug, Mom going up, Dad hanging on
function END(t){const u=t-s(25),k=cl(u/(TOTAL-s(25)));env('night');const y=1.5+1.0*k+.08*Math.sin(t*13);C(-.1-.2*k,2.7,9.6-1.1*k,-.1,3.25,-1.2,55,.012+.03*k,t);
 scan(1.75,2.5,-1.6,1,t,1,[3.6,10.4,-6]);setClaw(1.75,y+4.95,-1.6,0);put(mom,{x:1.75,z:-1.6,y,dangle:1,face:'wide|scream',hx:.3,hy:-.4,aR:2.0+.3*Math.sin(t*12),out:.4},t);
 put(dad,{x:1.75,z:-1.05,y:Math.max(0,y-2.2),ry:-.5,hx:-.35,aL:2.7,out:.05,face:'wide|scream',crouch:.0},t);
 plugAt(-2.45,-1.7,1.2,.05*Math.max(0,Math.sin(t*11))+.1*k);put(theoT,{x:-.85,z:-1.05,ry:-1.94,hy:1.15,hx:-.05,aL:1.2,aR:1.2,out:-.1,lean:-.05,face:k>.55?'cry|wob':'wide|wob',nb:1},t);
 neigh(t,{face:'wide|o',z:-7},8)}
