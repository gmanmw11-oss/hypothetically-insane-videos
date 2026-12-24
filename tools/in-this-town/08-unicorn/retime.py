# cut the pauses without re-recording or speeding up: trims silences inside each line and the gaps between lines
# (run once after voice_run.py)
import json,re,subprocess
src=open("voice_run.py").read();exec(src[src.index("def tighten"):src.index("async def take")])
KEEP={1:.26,3:.24,12:.24,14:.24,15:.26,16:.26,17:.28,18:.75,19:.35}   # the few story beats that need a breath
s=json.load(open("audio/lines.json"));t=.05;i=0;f=[]
for sc in s:
    for x in sc:
        x["words"],x["dur"]=tighten(x["file"],x["words"],0.2)
        x["pause"]=KEEP.get(i,0.16)
        f.append(dict(s=t,e=t+x["dur"],who=x["who"],text=x["text"],words=[[q["w"],t+q["s"],t+q["e"]] for q in x["words"]]));t+=x["dur"]+x["pause"];i+=1
json.dump(s,open("audio/lines.json","w"));json.dump(dict(total=t+.02,lines=f),open("timing.json","w"));print("total",t+.02)
