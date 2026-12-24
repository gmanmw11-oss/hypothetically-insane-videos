# emo.py: give Andrew a different feeling on every line. Run after voice_run.py, before retime.py.
# Each line is recorded again inside its own group (so it still flows) with its own speed, pitch and punctuation,
# then the ups and downs of the voice are stretched a little (same voice, same length).
import json,asyncio,subprocess,parselmouth
from parselmouth.praat import call
src=open("voice_run.py").read();exec(src[:src.index("async def main")])
# line: (spoken text or None, speed %, pitch Hz, stretch)   base narrator = TEEN in script.py
E={0:(None,-3,-4,1.35),                                              # spooky secret
1:("Look back once... and you disappear!",0,2,1.4),                  # warning
2:("And everybody forgets you. Even your own mom...",-6,-10,1.3),    # hurt
3:("My teacher hasn't seen our class in nine years!",7,14,1.4),      # laughing about it
4:("Even mirrors are illegal! Nobody says why...",1,2,1.2),          # suspicious
5:("But every night, my mom sets three plates. There's only two of us...",0,2,1.35), # puzzled
6:("Mom? Who's that for?",0,8,1.35),
8:("And everywhere I go, I hear footsteps behind me...",-1,-8,1.35), # scared
9:("When I stop... they stop.",-6,-12,1.3),                          # very scared
10:("Then I found an old metal spoon!",6,14,1.4),                    # excited
11:("And somebody was standing right behind me!",4,20,1.45),         # shock
13:("Who are you?!",3,18,1.4),
15:("Three plates...",-12,-16,1.3),                                  # it clicks
17:("So I took the spoon outside.",4,4,1.2),                        # determined
18:("And everybody had somebody behind them!",-1,16,1.45),           # amazed
19:("Everyone we ever forgot... Still walking us home.",-9,-12,1.3), # sad
21:("Mom would get her back! But she'd forget me...",-4,0,1.4),      # torn
23:("So, would you turn around?",-3,8,1.4),                          # pleading
24:("Comment, and follow for part two! Because...",3,6,1.3)}
def stretch(f,k):
    s=parselmouth.Sound(f);m=call(s,"To Manipulation",.01,90,480);p=call(m,"Extract pitch tier");n=call(p,"Get number of points")
    if n<3:return
    med=call(s.to_pitch(None,90,480),"Get quantile",0,0,.5,"Hertz")
    pts=[(call(p,"Get time from index",i),call(p,"Get value at index",i)) for i in range(1,n+1)];call(p,"Remove points between",0,s.duration)
    for t,v in pts:call(p,"Add point",t,min(430,max(95,med*(v/med)**k)))
    call([m,p],"Replace pitch tier");o=call(m,"Get resynthesis (overlap-add)");o.save(f,"WAV")
async def main():
    it=[l for l in LINES if l];gs=[];prev=None;i=0
    for l in LINES:
        if not l:prev=None;continue
        (gs[-1].append if prev==l[0] else lambda x:gs.append([x]))((i,l[0],l[1]));prev=l[0];i+=1
    sc=json.load(open("audio/lines.json"));flat=[x for q in sc for x in q];keep={}
    async def one(i):
        g=next(g for g in gs if any(x[0]==i for x in g));who=g[0][1];b=V[who];_,r,p,k=E[i]
        key=f"{who}_{i}";V[key]=dict(voice=b["voice"],rate=f"{int(b['rate'][:-1])+r:+d}%",pitch=f"{int(b['pitch'][:-2])+p:+d}Hz")
        # own file ids so parallel takes of the same group do not overwrite each other
        d=await take(f"e{i}",[(1000+i*30+j,key,E[x[0]][0] or x[2] if x[0] in E else x[2]) for j,x in enumerate(g)])
        j=next(j for j,x in enumerate(g) if x[0]==i);keep[i]=d[1000+i*30+j]
    await asyncio.gather(*[one(i) for i in E])
    for i,d in keep.items():
        f=f"audio/l{i}.wav";subprocess.run(["ffmpeg","-y","-loglevel","error","-i",d["file"],"-ar","48000","-ac","1",f],check=True)
        stretch(f,E[i][3]);flat[i].update(words=d["words"],dur=d["dur"])
    json.dump(sc,open("audio/lines.json","w"));print("directed",len(keep),"lines")
asyncio.run(main())
