import json
T=json.load(open("timing.json"));L=T["lines"];S=lambda i:L[i]["s"];O=T["total"]
wd=lambda i,q,n=0:[w[1] for w in L[i]["words"] if w[0].lower().startswith(q)][n]
k=wd(23,"knocked");g=wd(5,"grades")
ev=[(0,"chime",0),(.1,"footsteps",1.7),(S(1),"cheer",.7),(wd(1,"except")-.06,"wind",1.3),(S(2),"boing",0),(wd(2,"comes")+.05,"whoosh",0),(wd(2,"comes")+.08,"thud",0),(wd(2,"pink"),"pop",0),(wd(2,"pink")+.05,"chime",0),(S(3),"cheer",1.2),
(S(4),"whoosh",0),(S(4)+.1,"chime",0),(wd(4,"he")-.06,"whoosh",0),(wd(4,"he"),"wind",1.3),(wd(6,"two")-.1,"whoosh",0),(wd(6,"two"),"engine",1.1),(wd(6,"two")+.3,"siren",.8),
(S(8),"boing",0),(wd(8,"throws")+.1,"whoosh",0),(wd(8,"throws")+.4,"jump",0),(wd(8,"throws")+.85,"pop",0),(S(9),"engine",1.4),
(wd(11,"mailman")-.45,"footsteps",.9),(S(12)-.05,"pop",0),(S(14),"footsteps",1.5),(wd(15,"fell"),"fall",0),(wd(15,"fell")+.5,"clunk",0),
(S(18),"ticking",1.0),(wd(18,"doorbell")-.05,"ding",0),(wd(18,"doorbell")+.33,"ding",0),(S(19)+.02,"doorcreak",0),(wd(19,"name")-.2,"hit",0),(S(20),"wind",2),(S(21)+.05,"boom",0),(wd(21,"chains")-.1,"rattle",0),(wd(21,"chains")-.05,"clunk",0),(S(22)-.03,"swish",0),(wd(22,"this"),"heartbeat",1.6),
(k+.12,"knock",0),(k+.86,"bang",0),(k+.9,"rattle",0),(S(24),"heartbeat",2.2),(wd(24,"comment")-.05,"pop",0),(wd(24,"part"),"riser",round(O-.55-wd(24,"part"),2)),(O-.55,"bang",0),(O-.5,"growl",.5)]
ev+=[(g+.24*i,"stamp",0) for i in range(4)]+[(S(7)+.12+.2*i,"pop",0) for i in range(5)]+[(max(0,S(i)-.08),"swish",0) for i in(2,3,5,7,8,10,11,13,14,16,18)]
json.dump(sorted(ev),open("events.json","w"));json.dump(dict(mood="none",root=38,bpm=104,twist=S(20)),open("meta.json","w"))
