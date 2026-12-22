import ssl,os,json,asyncio,subprocess,edge_tts,edge_tts.communicate as c
c._SSL_CTX=ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
exec(open("script.py").read());V=dict(n=TEEN,theo=TEEN,mom=MOM,mach=MACH,mayor=MAYOR)
sem=asyncio.Semaphore(3)
import re
def dur(p):return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
async def take(gid,items):   # items: consecutive lines by one speaker, spoken in ONE take so the delivery flows
    who=items[0][1];text=" ".join(x[2] for x in items)
    async with sem:
        for a in range(12):
            try:
                o=V[who];au=b"";w=[]
                async for ch in edge_tts.Communicate(text,o["voice"],rate=o["rate"],pitch=o["pitch"],boundary="WordBoundary",proxy=os.environ["HTTPS_PROXY"]).stream():
                    if ch["type"]=="audio":au+=ch["data"]
                    else:w.append(dict(w=ch["text"],s=ch["offset"]/1e7,e=(ch["offset"]+ch["duration"])/1e7))
                if au and w:break
            except Exception as e:await asyncio.sleep(1+a)
        else:raise SystemExit("failed "+text)
    p=f"audio/g{gid}.mp3";open(p,"wb").write(au);D=dur(p);n=[len(x[2].split()) for x in items]
    w2=[]
    for q in w:
        ps=q["w"].split();tot=sum(map(len,ps));s0=q["s"]
        for z in ps:d=(q["e"]-q["s"])*len(z)/tot;w2.append(dict(w=z,s=s0,e=s0+d));s0+=d
    w=w2
    assert sum(n)==len(w),(text,[q["w"] for q in w])
    out={};k=0
    for (i,_,t),c in zip(items,n):
        q=w[k:k+c];s=max(0,q[0]["s"]-.06) if k else 0;nx=w[k+c]["s"]-.06 if k+c<len(w) else D;e=min(nx,q[-1]["e"]+.12);k+=c
        f=f"audio/l{i}.wav";subprocess.run(["ffmpeg","-y","-loglevel","error","-i",p,"-ss",str(s),"-to",str(e),"-ar","48000","-ac","1",f],check=True)
        out[i]=dict(text=t,file=f,words=[dict(w=z["w"],s=z["s"]-s,e=z["e"]-s) for z in q],dur=e-s,who=who)
    return out
async def main():
    it=[l for l in LINES if l];gs=[];sc=0;i=0;prev=None
    for l in LINES:
        if not l:prev=None;continue
        if prev==l[0]:gs[-1].append((i,l[0],l[1]))
        else:gs.append([(i,l[0],l[1])])
        prev=l[0];i+=1
    r={}
    for d in await asyncio.gather(*[take(g,x) for g,x in enumerate(gs)]):r.update(d)
    scenes=[[]];flat=[];t=.05;k=0
    for l in LINES:
        if not l:scenes.append([]);continue
        x=r[k];k+=1;l=(l[0],l[1],l[2]*.35 if l[2]<=.15 else l[2]*.8);x["pause"]=l[2];scenes[-1].append(x)
        flat.append(dict(s=t,e=t+x["dur"],who=x["who"],text=x["text"],words=[[q["w"],t+q["s"],t+q["e"]] for q in x["words"]]));print(k-1,round(t,2),x["text"]);t+=x["dur"]+l[2]
    json.dump(scenes,open("audio/lines.json","w"));json.dump(dict(total=t+.3,lines=flat),open("timing.json","w"));print("total",t+.3)
asyncio.run(main())
