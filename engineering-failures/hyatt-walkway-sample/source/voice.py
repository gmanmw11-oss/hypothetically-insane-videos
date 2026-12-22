import certifi; certifi.where=lambda:"/root/.ccr/ca-bundle.crt"
import asyncio,json,os,subprocess,edge_tts
L=["One of these designs killed 114 people. The difference is almost invisible.",
"July 17th, 1981. A dance at the Hyatt Regency in Kansas City. About 1,600 people. Dozens are watching from the walkways above.",
"At 7:05 p.m., two of those walkways fall.",
"This is what was supposed to hold them up. One long steel rod, running through both walkways. Picture two people on one rope. Each grip only holds one person.",
"But rods that long were awkward to build. So each one became two.",
"Now the lower person is hanging from the upper person's ankles. Nobody got heavier. But that top grip is holding double.",
"In the hotel, that grip was a nut and washer under a hollow steel beam. With double the load pressing down, the steel bent open, and the beam slid right off the rod. This is the real beam, photographed by investigators.",
"The original design had only about 60 percent of the strength the code called for. As built, it failed at just 31 percent.",
"114 people never came home. Two engineers lost their Missouri licenses. When a small change moves the load, someone has to ask where it went.",
"Next: a New York skyscraper, already full of people, with a flaw almost nobody was told about."]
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
  t=0.0;out=[]
  W=await asyncio.gather(*[one(i,s) for i,s in enumerate(L)])
  gaps=[.6,.3,1.7,.3,1.1,1.0,.6,1.5,.6,0]
  for i,s in enumerate(L):
    w=W[i]
    subprocess.run(["ffmpeg","-y","-v","error","-i",f"v{i}.mp3","-ar","48000","-ac","1",f"v{i}.wav"],check=True)
    end=w[-1][1]
    out.append(dict(text=s,start=round(t,3),end=round(t+end,3),words=[[round(t+x,3),round(t+y,3),z] for x,y,z in w]))
    t+=end+gaps[i]
  json.dump(out,open("timing.json","w"),indent=0)
  for o in out:print(o["start"],o["end"],o["text"][:50])
  for i in []: print(i,[(w[0],w[2]) for w in out[i]["words"]])
asyncio.run(main())
