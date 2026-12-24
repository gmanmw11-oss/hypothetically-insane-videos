# original score: a soft piano waltz + Grandpa's hummed tune (the hum is story sound, so it is in both copies)
import json,wave,numpy as np
from scipy.signal import butter,sosfilt
T=json.load(open("timing.json"));L=T["lines"];SR=48000
wd=lambda i,q,n=0:[w[1] for w in L[i]["words"] if w[0].lower().startswith(q)][n]
hz=lambda m:440*2**((m-69)/12);lp=lambda x,f,o=2:sosfilt(butter(o,f,"low",fs=SR,output="sos"),x)
def rd(p):
    w=wave.open(p);x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).astype(float)/32768;assert w.getframerate()==SR;return x
def wr(p,x):
    w=wave.open(p,"wb");w.setnchannels(x.shape[1]);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes());w.close()
base=rd("audio/mix_nomusic.wav");N=len(base)
def put(b,x,t):
    j=int(t*SR);n=min(len(x),N-j)
    if n>0:b[j:j+n]+=x[:n]
TUNE=[(64,1),(67,1),(74,2),(72,1),(69,1),(67,2),(64,1),(65,1),(69,2),(67,3)]   # (midi, beats)
B=.33
def hum(t0,t1,g):
    b=np.zeros(N);t=t0;k=0;ph=0.
    while t<t1-.15:
        m,d=TUNE[k%len(TUNE)];d=min(d*B,t1-t);n=int(d*SR);x=np.arange(n)/SR;f=hz(m-12)*(1-.03*np.exp(-x*22))*(1+.008*np.sin(2*np.pi*5.4*x)*np.minimum(1,x/.2))
        p=2*np.pi*np.cumsum(f)/SR;s=np.sin(p)+.55*np.sin(2*p)+.2*np.sin(3*p)+.1*np.sin(4*p);e=np.minimum(1,x/.05)*np.minimum(1,(d-x)/.05);put(b,lp(s*e,850)*g,t);t+=d;k+=1
    i0,i1=int(max(0,t1-.4)*SR),int(t1*SR);b[i0:i1]*=np.linspace(1,0,i1-i0);b[i1:]=0;return b
S=lambda i:L[i]["s"];E=lambda i:L[i]["e"];O=T["total"]
h=np.zeros(N)
for a,b,g in((wd(7,"hummed"),E(7),.022),(E(7),S(8)+.1,.075),(wd(20,"humming"),E(20),.024),(E(20),S(21)+.1,.08),(wd(27,"humming")+.1,E(27)+.1,.03),(E(27)+.1,S(28)+.1,.085)):h+=hum(a,b,g)
def key(m,v,d=2.6):
    x=np.arange(int(d*SR))/SR;f=hz(m);s=sum(a*np.sin(2*np.pi*f*n*(1+.0004*n*n)*x)*np.exp(-x*(1.3+.9*n)) for n,a in((1,1),(2,.42),(3,.16),(4,.07)));return lp(s*np.minimum(1,x/.012),2200)*v*np.minimum(1,(d-x)/.1)
pn=np.zeros(N);beat=.58;bar=beat*3;PR=[(45,60,64,69),(41,60,65,69),(48,60,64,67),(43,59,62,67)];PM=[(48,60,64,67),(43,59,62,67),(45,60,64,69),(41,60,65,69)]
t=0;k=0
while t<O:
    happy=t<S(8)-.3 or S(18)<t;quiet=E(11)-.1<t<S(12);c=(PM if happy else PR)[k%4];v=.05 if not quiet else 0
    if S(12)<=t<S(15):v=.042
    if t>=S(20):v=.062
    if v:
        put(pn,key(c[0],v*1.25,3),t);put(pn,key(c[1],v*.6),t+beat);put(pn,key(c[2],v*.55),t+beat*1.5);put(pn,key(c[3],v*.6),t+beat*2)
        if k%2==0:put(pn,key(c[3]+12,v*.5,3),t+.01)
    t+=bar;k+=1
x=np.arange(N)/SR;pad=np.zeros(N);t=0;k=0
while t<O:
    c=(PM if(t<S(8)-.3 or t>S(18)) else PR)[k%4];d=bar+1.2;q=np.arange(int(d*SR))/SR;s=sum(np.sin(2*np.pi*hz(m)*q+m)+.4*np.sin(2*np.pi*hz(m)*1.004*q) for m in c[1:])*np.sin(np.pi*q/d)**.7*(.008 if t<S(20) else .013);put(pad,s,t);t+=bar;k+=1
def verb(b):
    o=b.copy()
    for d,g in((.031,.3),(.047,.26),(.083,.2),(.127,.15),(.19,.1),(.28,.07)):
        n=int(d*SR);o[n:]+=b[:-n]*g
    return o
fo=np.ones(N);i=int((O-.5)*SR);fo[i:]=np.linspace(1,0,N-i);h=verb(h)
wr("audio/mix_nomusic.wav",base+h[:,None]);wr("audio/mix.wav",base+(h+verb(pn+pad)*fo*.7)[:,None]);print("scored",round(N/SR,2),"peak",round(float(np.abs(base+(h+pn)[:,None]).max()),2))
