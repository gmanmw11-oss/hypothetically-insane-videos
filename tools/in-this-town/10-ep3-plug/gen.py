# main.js = Part 2's town, cast and lens + shots.js (Part 3's shots). Part 2 itself is not changed.
import os
p="base.js" if os.path.exists("base.js") else "../05-ep2-shortest/main.js"
b=open(p).read();sh=open("shots.js").read()
i=b.index("const SH=[");j=b.index("const armY=");b=b[:i]+sh+b[j:]
def R(a,c,n=1):
    global b
    assert b.count(a)==n,(a,b.count(a));b=b.replace(a,c)
R("else if(e=='sad')br(98,82);","else if(e=='sad'||e=='cry')br(98,82);if(e=='cry'){g.fillStyle='#7fd0ff';for(const x of[78,178]){g.beginPath();g.ellipse(x,166,7,20,0,0,7);g.fill();g.beginPath();g.arc(x,184,10,0,7);g.fill()}g.fillStyle=K;}")
R("[...hands,lone,","[...hands,skyHole,plug,lone,")
i=b.index("// ---------- vote cards");j=b.index("window.frame=")
b=b[:i]+'''// ---------- cards (readable with the sound off) ----------
function card(em,tx,c,x,y,k,z=1,fs=84,w=236){g2.save();g2.translate(x,y);g2.scale(k*z,k*z);g2.shadowColor='rgba(0,0,0,.45)';g2.shadowBlur=22;g2.shadowOffsetY=8;g2.fillStyle=c;g2.beginPath();g2.roundRect(-w,-82,w*2,164,44);g2.fill();g2.shadowColor='transparent';g2.lineWidth=9;g2.strokeStyle='#fff';g2.stroke();g2.textAlign='center';g2.textBaseline='middle';g2.fillStyle='#fff';g2.font='96px "Noto Color Emoji"';g2.fillText(em,-w+82,8);g2.font=`600 ${fs}px Cap`;g2.fillText(tx,62,6);g2.restore()}
function vote(t){const a=wd(2,'you')-.05;if(t>=a&&t<wd(2,'let')-.1)card('👩','YOU PICKED MOM','#d94f8a',W/2-40,1390,back((t-a)/.25),.86,82,440);
 [['🔌','PULL','#e5383b',-1,wd(22,'pull')-.08],['✋','LEAVE','#2f7de0',1,wd(22,'leave')-.08]].forEach(([em,tx,c,x,q],i)=>{if(t>=q)card(em,tx,c,W/2-45+x*212,1425,back((t-q)/.28)*(1+.025*Math.sin(t*7+i*PI)),.84)})}
'''+b[j:]
R("/^(Noah|Main|Street)/","/^(Noah|Mom|Dad)/")
open("main.js","w").write(b)
