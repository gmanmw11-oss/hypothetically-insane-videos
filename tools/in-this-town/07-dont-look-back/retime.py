# give some lines more air without re-recording: rebuild timing.json from audio/lines.json
import json,sys
X={7:.15,9:.12,18:.95,15:.8}
s=json.load(open("audio/lines.json"));t=.05;i=0;f=[]
for sc in s:
    for x in sc:
        if i in X:x["pause"]=X[i]
        f.append(dict(s=t,e=t+x["dur"],who=x["who"],text=x["text"],words=[[q["w"],t+q["s"],t+q["e"]] for q in x["words"]]));t+=x["dur"]+x["pause"];i+=1
json.dump(s,open("audio/lines.json","w"));json.dump(dict(total=t+.02,lines=f),open("timing.json","w"));print(t+.02)
