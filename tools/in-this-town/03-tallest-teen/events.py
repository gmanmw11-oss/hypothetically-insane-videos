import json
p=open("patch.py").read() if False else open("../town/patch.py").read()
ev=p[p.index("T=json.load"):p.index('json.dump(sorted(ev)')].replace("import json","")
ev=ev.replace("(S(5)+.4,\"servo\",.85),(S(5)+1.25,","(S(5)+.2,\"servo\",.7),(S(5)+.95,").replace("(S(5)+1.5,","(S(5)+1.2,").replace("(S(18),\"riser\",1.45)","(S(18),\"riser\",1.15)")
exec(ev)
json.dump(sorted(ev),open("events.json","w"));json.dump(dict(mood="none",root=38,bpm=96,twist=wd(23,"pulled")+.45),open("meta.json","w"))

