import numpy as np,json,wave
S=48000;D=json.load(open("cues.json"))["end"];n=int(S*D);t=np.arange(n)/S;T=json.load(open("timing.json"));rng=np.random.default_rng(1)
def rd(f):
  w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
v=np.zeros(n)
for i,o in enumerate(T):
  a=rd(f"v{i}.wav");s=int(o["start"]*S);a=a[:n-s];v[s:s+len(a)]+=a
v*=.17/np.sqrt(np.mean(v[np.abs(v)>.02]**2))
bed=np.zeros(n);ch=[[55,110,164.8,220],[43.65,130.8,174.6,220],[49,98,146.8,233.1],[55,110,164.8,261.6]]
for k in range(9):
  c=ch[k%4];e=np.clip(1-np.abs(t-(k*8+3))/7,0,1);e=e*e*(3-2*e)
  for j,f in enumerate(c): bed+=e*np.sin(2*np.pi*f*t+.6*np.sin(2*np.pi*.13*t+j))/(1+j)*.03
fx=np.zeros(n)
def add(at,x):
  s=int(at*S);x=x[:n-s];fx[s:s+len(x)]+=x
def boom(a,d=2.2):
  u=np.arange(int(S*d))/S;return a*(np.sin(2*np.pi*(38*u+9*(1-np.exp(-u*9))))*np.exp(-u*2.2)+.35*np.convolve(rng.normal(size=len(u)),np.ones(60)/60,'same')*np.exp(-u*5)*3)
def tick(f=900,a=.09):
  u=np.arange(int(S*.12))/S;return a*(np.sin(2*np.pi*f*u)+.5*np.sin(2*np.pi*f*2.7*u))*np.exp(-u*45)
def groan(d,a=.09):
  u=np.arange(int(S*d))/S;p=2*np.pi*np.cumsum(95+40*u/d+7*np.sin(2*np.pi*5*u))/S;return a*(np.sin(p)+.5*np.sin(2.76*p)+.3*np.sin(5.4*p))*np.sin(np.pi*u/d)
C=json.load(open("cues.json"))
def swell(d=1.6,a=.12):
  u=np.arange(int(S*d))/S;x=np.convolve(rng.normal(size=len(u)),np.ones(25)/25,'same');return a*3*x*(u/d)**3
add(0.02,boom(.3,1.5));add(C['ph'],tick(500,.12));add(C['ph']+2.05,tick(500,.12));add(C['cut']-1.6,swell());add(C['cut'],boom(.6,2.6))
for k in('split','two','g1','sixty'):add(C[k],tick())
add(C['g1']+.35,tick(1100));add(C['stamp'],boom(.35,1));add(C['two'],boom(.32,1.2));add(C['load'],boom(.22,1))
add(C['bent']-.15,groan(1.2,.12));add(C['slid'],boom(.5,1.6));add(C['tone'],boom(.35,1.4));add(C['c9']-.9,swell(.9,.08))
# muffled room murmur while the lobby is alive
r=np.convolve(rng.normal(size=n),np.ones(90)/90,'same')*(1+.4*np.sin(2*np.pi*.7*t))
bed+=r*.10*((t>C['c1'])&(t<C['cut']))
bed[(t>C['cut'])&(t<C['cut']+1.3)]*=.1
m=(v+bed+fx)*np.clip((D-t)/1.2,0,1)
w=wave.open("mix.wav","wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(S);w.writeframes((np.tanh(m)*32000).astype(np.int16).tobytes())
def f(x):return "%02d:%02d:%02d,%03d"%(x//3600,x//60%60,int(x)%60,round(x%1*1000)%1000)
out=[];k=1
import re
for o in T:
  toks=o["text"].split();W=o["words"];cues=[];cur=[]
  j=0;pos=0
  # locate word timings by position in the text
  st=[]
  for a,b,z in W:
    q=o["text"].find(z,pos);assert q>=0,z;st.append((q,a,b));pos=q+len(z)
  p=0;parts=[]
  for w in toks:
    q=o["text"].find(w,p);p=q+len(w);cur.append((w,q))
    L=" ".join(x for x,_ in cur)
    if (len(L)>=30 and re.search(r"[.,?]$",w)) or len(L)>=42 or (w.endswith('.') and w!='p.m.'):parts.append(cur);cur=[]
  if cur:parts.append(cur)
  g=[next((a for q,a,b in st if q>=c[0][1]),W[-1][0]) for c in parts]
  for i,c in enumerate(parts):
    e=g[i+1]-.02 if i+1<len(parts) else o["end"]+.15
    out.append(f"{k}\n{f(g[i])} --> {f(e)}\n{' '.join(x for x,_ in c)}\n");k+=1
open("subs.srt","w").write("\n".join(out))
