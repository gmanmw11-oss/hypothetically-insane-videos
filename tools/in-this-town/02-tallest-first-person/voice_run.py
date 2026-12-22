import ssl,os,json,asyncio,subprocess,edge_tts,edge_tts.communicate as c
c._SSL_CTX=ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
exec(open("script.py").read());V=dict(n=KID,theo=KID,mom=MOM,mach=MACH,mayor=MAYOR)
sem=asyncio.Semaphore(3)
async def one(i,who,text):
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
    p=f"audio/l{i}.mp3";open(p,"wb").write(au);d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
    return dict(text=text,file=p,words=w,dur=min(d,w[-1]["e"]+.1),who=who)
async def main():
    it=[l for l in LINES if l];r=await asyncio.gather(*[one(i,l[0],l[1]) for i,l in enumerate(it)])
    scenes=[[]];flat=[];t=.05;k=0
    for l in LINES:
        if not l:scenes.append([]);continue
        x=r[k];k+=1;x["pause"]=l[2];scenes[-1].append(x)
        flat.append(dict(s=t,e=t+x["dur"],who=x["who"],text=x["text"],words=[[q["w"],t+q["s"],t+q["e"]] for q in x["words"]]));print(k-1,round(t,2),x["text"]);t+=x["dur"]+l[2]
    json.dump(scenes,open("audio/lines.json","w"));json.dump(dict(total=t+.3,lines=flat),open("timing.json","w"));print("total",t+.3)
asyncio.run(main())
