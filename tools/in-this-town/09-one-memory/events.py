import json
T=json.load(open("timing.json"));L=T["lines"];S=lambda i:L[i]["s"];E=lambda i:L[i]["e"];O=T["total"]
wd=lambda i,q,n=0:[w[1] for w in L[i]["words"] if w[0].lower().startswith(q)][n]
ev=[(0,"chime",0),(wd(1,"pick"),"swish",0),(wd(1,"lid")+.1,"clunk",0),(wd(1,"lid")+.2,"chime",0),(wd(2,"every"),"wind",1.8),(S(4),"chime",0),(wd(4,"neighbor")-.15,"cash",0),(S(7),"footsteps",1.9),(E(7)+.1,"footsteps",1.4),(S(8),"wind",1.8),(wd(9,"then",0),"swish",0),(wd(9,"grandma's")+.2,"relief",0),
(S(10),"cheer",1.3),(wd(10,"ran"),"footsteps",.5),(E(11)-.05,"heartbeat",1.0),(wd(14,"one"),"swish",0),(wd(14,"two")-.05,"swish",0),(wd(14,"whole"),"wind",1.8),(S(15),"buzz",.5),(S(15)+.8,"buzz",.45),(S(17),"footsteps",1.3),(S(17),"wind",1.5),(wd(17,"looked")+.3,"riser",.9),(S(18)-.03,"chime",0),(S(19),"pop",0),(wd(20,"fell"),"fall",0),(wd(20,"fell")+.3,"thud",0),(wd(20,"and"),"footsteps",3.2),
(wd(22,"kept"),"heartbeat",1.6),(S(25),"footsteps",3.2),(wd(27,"grabbed"),"pop",0),(E(27)+.5,"footsteps",1.2),(wd(28,"closed")+.2,"clunk",0),(wd(28,"closed")+.32,"chime",0)]
json.dump(sorted(ev),open("events.json","w"));json.dump(dict(mood="none",root=38,bpm=80,twist=S(12)),open("meta.json","w"))
