import certifi; certifi.where=lambda:"/root/.ccr/ca-bundle.crt"
import asyncio,json,os,subprocess,edge_tts
L=["July 17th, 1981. A packed hotel lobby in Kansas City. Above the crowd hang two walkways, one directly over the other.",
"At 7:05 p.m., both come down. 114 people die.",
"And it traces back to a change so small, it barely shows on the drawing.",
"In the original design, long steel rods ran from the ceiling, down through both walkways. Each walkway held on to the rod separately.",
"But rods that long were awkward to build. So each one was split in two. One rod from the ceiling to the upper walkway. A second, from the upper walkway to the lower.",
"It looks almost the same. It isn't.",
"Now the lower walkway hangs from the upper one. So this single connection carries both. Double the load.",
"The nut was pulling on a hollow steel beam. The steel bent open, and the rod tore straight through.",
"Here's the worst part. Investigators found even the original design had only about 60 percent of the strength the building code called for.",
"It was already too weak. The change made it deadly. And nobody caught it in time."]
SEM=asyncio.Semaphore(4)
async def one(i,t):
 async with SEM:
  for k in range(5):
   try: return await asyncio.wait_for(one_(i,t),30)
   except Exception as e: print('retry',i,type(e).__name__); await asyncio.sleep(1+k)
  raise SystemExit('fail %d'%i)
async def one_(i,t):
  words=[];a=b""
  async for c in edge_tts.Communicate(t,"en-US-AndrewNeural",rate="+4%",boundary="WordBoundary",proxy=os.environ.get("HTTPS_PROXY")).stream():
    if c["type"]=="audio":a+=c["data"]
    elif c["type"]=="WordBoundary":words.append([c["offset"]/1e7,(c["offset"]+c["duration"])/1e7,c["text"]])
  open(f"v{i}.mp3","wb").write(a);return words
async def main():
  t=0.5;out=[]
  W=await asyncio.gather(*[one(i,s) for i,s in enumerate(L)])
  gaps=[.35,1.3,.5,.35,.4,.5,.6,.6,.5,0]
  for i,s in enumerate(L):
    w=W[i]
    subprocess.run(["ffmpeg","-y","-v","error","-i",f"v{i}.mp3","-ar","48000","-ac","1",f"v{i}.wav"],check=True)
    end=w[-1][1]
    out.append(dict(text=s,start=round(t,3),end=round(t+end,3),words=[[round(t+x,3),round(t+y,3),z] for x,y,z in w]))
    t+=end+gaps[i]
  json.dump(out,open("timing.json","w"),indent=0)
  for o in out:print(o["start"],o["end"],o["text"][:50])
  for i in (1,4,6,7,8,9): print(i,[(w[0],w[2]) for w in out[i]["words"]])
asyncio.run(main())
