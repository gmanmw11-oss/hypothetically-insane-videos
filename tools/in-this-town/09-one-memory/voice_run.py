import ssl,os,json,asyncio,subprocess,edge_tts,edge_tts.communicate as c
c._SSL_CTX=ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
exec(open("script.py").read());V=dict(n=TEEN,theo=SHOUT,mom=MOM,mach=MACH,mayor=MAYOR,dad=DAD,maya=MAYA)
sem=asyncio.Semaphore(4)
import re
def dur(p):return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
def tighten(f,words,keep=.24):   # cut silences inside a line down to `keep` seconds; returns (words,duration)
    import wave,numpy as np
    w=wave.open(f);sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float);w.close()
    n=int(.01*sr);m=len(x)//n;e=np.sqrt((x[:m*n].reshape(m,n)**2).mean(1));q=e<e.max()*.035
    cuts=[];i=0
    while i<m:
        if q[i]:
            j=i
            while j<m and q[j]:j+=1
            k=.01 if i==0 else (.05 if j==m else keep)
            if (j-i)*.01>k+.02:h=k/2;cuts.append((i*.01+h if i else 0,j*.01-h if j<m else m*.01-0) if 0<i and j<m else ((0,j*.01-k) if i==0 else (i*.01+k,len(x)/sr)))
            i=j
        else:i+=1
    mp=lambda t:t-sum(min(max(t-a,0),b-a) for a,b in cuts)
    out=[];p=0
    for a,b in cuts:out.append(x[int(p*sr):int(a*sr)]);p=b
    out.append(x[int(p*sr):]);fd=int(.004*sr)
    out=[o for o in out if len(o)>2*fd]
    for o in out:o[:fd]*=np.linspace(0,1,fd);o[-fd:]*=np.linspace(1,0,fd)
    y=np.concatenate(out).astype(np.int16);w=wave.open(f,"wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes());w.close()
    print("tightened",f,[(round(a,2),round(b,2)) for a,b in cuts])
    return [dict(w=z["w"],s=mp(z["s"]),e=mp(z["e"])) for z in words],len(y)/sr
import numpy as np
def steady(b):   # how far a take sits from the shared note, plus how much it swings (semitones); lower is steadier
    x=np.frombuffer(subprocess.run(["ffmpeg","-loglevel","error","-i","-","-f","f32le","-ac","1","-ar","12000","-"],input=b,capture_output=True).stdout,np.float32);o=[]
    for k in range(0,len(x)-600,240):
        w=x[k:k+600]*np.hanning(600)
        if np.sqrt((w**2).mean())<.01:continue
        a=np.correlate(w,w,"full")[599:];q=a[40:170].argmax()+40
        if a[q]>.55*a[0]:o.append(12000/q)
    s=12*np.log2(np.array(o)/133);return abs(float(np.median(s)))+.2*float(np.percentile(s,90)-np.percentile(s,10))
async def record(who,items,text,off=0):
    async with sem:
        for a in range(12):
            try:
                o=V[who]
                if who=='n':o=dict(voice=NOAH,rate=NOAH_RATE,pitch=f'{EVEN[items[0][0]]+off:+d}Hz')
                au=b"";w=[]
                async for ch in edge_tts.Communicate(text,o["voice"],rate=o["rate"],pitch=o["pitch"],boundary="WordBoundary",proxy=os.environ["HTTPS_PROXY"]).stream():
                    if ch["type"]=="audio":au+=ch["data"]
                    else:w.append(dict(w=ch["text"],s=ch["offset"]/1e7,e=(ch["offset"]+ch["duration"])/1e7))
                if au and w:break
            except Exception as e:await asyncio.sleep(1+a)
        else:raise SystemExit("failed "+text)
    return au,w
async def take(gid,items):   # items: consecutive lines by one speaker, spoken in ONE take so the delivery flows
    who=items[0][1];text=" ".join(SAY.get(x[0],x[2]) for x in items)
    if who=='n':
        OFF=(0,-7,7,-14,14);T=await asyncio.gather(*[record(who,items,text,o) for o in OFF]);sc=[steady(a) for a,_ in T];b=int(np.argmin(sc));au,w=T[b];print("line",items[0][0],"takes",[round(x,2) for x in sc],"kept",EVEN[items[0][0]]+OFF[b],'Hz')
    else:au,w=await record(who,items,text)
    p=f"audio/g{gid}.mp3";open(p,"wb").write(au);D=dur(p);n=[len(x[2].split()) for x in items]
    w2=[]
    for q in w:
        ps=q["w"].split();tot=sum(map(len,ps));s0=q["s"]
        for z in ps:d=(q["e"]-q["s"])*len(z)/tot;w2.append(dict(w=z,s=s0,e=s0+d));s0+=d
    w=w2
    assert sum(n)==len(w),(text,[q["w"] for q in w])
    out={};k=0
    for (i,_,t),c in zip(items,n):
        q=w[k:k+c];s=max(0,q[0]["s"]-.06) if k else 0;nx=w[k+c]["s"]-.06 if k+c<len(w) else D;e=min(nx,q[-1]["e"]+.45);k+=c;G=0
        f=f"audio/l{i}.wav";subprocess.run(["ffmpeg","-y","-loglevel","error","-ss",str(s),"-t",str(e-s),"-i",p,"-af",f"afade=t=in:d=0.008,afade=t=out:st={e-s-.05}:d=0.05","-ar","48000","-ac","1",f],check=True)
        out[i]=dict(text=t,file=f,words=[dict(w=z["w"],s=z["s"]-s,e=z["e"]-s) for z in q],dur=e-s,who=who,gain=G)
        if who in("mom","dad","maya"):out[i]["words"],out[i]["dur"]=tighten(f,out[i]["words"])
    return out
async def main():
    it=[l for l in LINES if l];gs=[];sc=0;i=0;prev=None
    for l in LINES:
        if not l:prev=None;continue
        if prev==l[0]:gs[-1].append((i,l[0],l[1]))
        else:gs.append([(i,l[0],l[1])])
        prev=l[0];i+=1
    one=[x for g in gs for x in g if x[1]=='n'];gs=[[x] for x in one]+[g for g in gs if g[0][1]!='n']   # one take per Noah line
    r={}
    for d in await asyncio.gather(*[take(g,x) for g,x in enumerate(gs)]):r.update(d)
    scenes=[[]];flat=[];t=.05;k=0
    for l in LINES:
        if not l:scenes.append([]);continue
        x=r[k];k+=1;l=(l[0],l[1],l[2]*.6 if l[2]<=.15 else l[2]*.95);le=x["words"][-1]["e"]+.05;x["pause"]=max(0,l[2]-(x["dur"]-le));scenes[-1].append(x)
        flat.append(dict(s=t,e=t+min(x["dur"],le),who=x["who"],text=x["text"],words=[[q["w"],t+q["s"],t+q["e"]] for q in x["words"]]));print(k-1,round(t,2),x["text"]);t+=x["dur"]+x["pause"]
    json.dump(scenes,open("audio/lines.json","w"));json.dump(dict(total=t+.02,lines=flat),open("timing.json","w"));print("total",t+.02)
asyncio.run(main())
