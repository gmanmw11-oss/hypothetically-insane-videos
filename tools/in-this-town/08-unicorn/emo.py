# emo.py: give Andrew a different feeling on every line. Run after voice_run.py, before retime.py.
# Each line is recorded again inside its own group (so it still flows) with its own speed, pitch and punctuation,
# then the ups and downs of the voice are stretched a little (same voice, same length).
import json,asyncio,subprocess,parselmouth
from parselmouth.praat import call
src=open("voice_run.py").read();exec(src[:src.index("async def main")])
# line: (spoken text or None, speed %, pitch Hz, stretch)   base narrator = TEEN in script.py
E={0:("In this town, everybody has a unicorn!",0,10,1.4),            # wonder
1:("Everybody. Except me...",-10,-12,1.3),                           # crushed
2:("Every kid gets one when they turn seven! It comes in a big pink box!",5,14,1.4), # excited
3:("I turned seven... four years ago.",-7,-12,1.3),                  # sad
4:("Kids ride them to school! I ride the bus. Alone...",-2,0,1.35),
5:("My teacher has one! My grandma has one! Even my dog has one!",6,16,1.4), # so unfair
6:(None,0,2,1.35),
7:("Is it here?!",2,22,1.35),
9:("One time, I even made my own!",3,12,1.4),                        # proud
10:("The horn fell off...",-9,-14,1.3),
12:("Four years late.",-8,-12,1.3),                                  # grumpy
13:("Then last night, at midnight... the doorbell rang!",-2,0,1.4),  # hushed, then thrilled
14:("And there was a box on my porch... with my name on it!",4,18,1.4),
15:("But it wasn't pink...",-8,-10,1.3),                             # uneasy
16:("It was black... With chains.",-8,-14,1.3),
17:("The note said, sorry for the wait... This one kept escaping.",-5,-6,1.35), # scared
18:("And then... it knocked!",-6,4,1.4),
19:("So, what's inside? Comment your guess, and follow for part two, when I open it!",3,10,1.4)}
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
