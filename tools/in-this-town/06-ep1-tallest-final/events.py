import json
T=json.load(open("timing.json"));L=T["lines"];S=lambda i:L[i]["s"];E=lambda i:L[i]["e"]
wd=lambda i,q:next(w[1] for w in L[i]["words"] if w[0].lower().startswith(q))
ev=[(0,"pop",0),(.03,"servo",.72),(.8,"clunk",0),(.95,"whoosh",0),(S(1)+.1,"siren",1.4),(wd(1,"claw")-.1,"whoosh",0),(S(2)+.62,"thud",0),(wd(2,"not")-.08,"whoosh",0),(S(3),"pop",0),(S(4)+.1,"buzz",.8),(S(5)+.1,"footsteps",.9),(wd(6,"they"),"thud",0),(wd(6,"they")+.3,"boing",0),(S(7)+.2,"footsteps",1.3),(S(8),"chime",0),(S(9)-.05,"scratch",0),
(S(10)+.25,"stretch",.8),(S(10)+.6,"boing",0),(S(11)+.3,"crack",0),(S(11)+1.1,"crack",0),(S(11)+1.8,"crack",0),(S(13)+.1,"clunk",0),(S(15)+.05,"bang",0),(S(15)+.55,"thud",0),(S(16)-.05,"lock",0),(S(17)+.1,"servo",.8),(wd(17,"dove")-.1,"whoosh",0),(wd(17,"dove")+.2,"clunk",0),(wd(17,"dove")+.35,"thud",0),(wd(17,"noticed"),"ding",0),(wd(18,"and"),"whoosh",0),
(wd(19,"pulled")+.05,"whoosh",0),(wd(19,"pulled")+.35,"thud",0),(E(20)-.2,"thud",0),(S(21)-.05,"lock",0),(S(22)+.3,"servo",.45),(S(22)+.75,"clunk",0),(S(22)+1.1,"servo",2.2),(S(23)-.1,"cheer",3.4),(S(24)+.8,"pop",0),(S(25)+.05,"servo",1.1),([w[1] for w in L[25]["words"] if w[0].lower()=="the"][1],"siren",1.0),(wd(25,"stopped"),"lock",0),(wd(26,"stood"),"whoosh",0),(wd(26,"stood")+.7,"thud",0),
(S(27),"lock",0),(S(27)+.2,"servo",.9),(wd(29,"save")-.35,"footsteps",.5),(wd(30,"run")-.08,"pop",0),(wd(30,"save")-.08,"pop",0),(S(30)+.1,"servo",2.7),(T["total"]-.35,"clunk",0)]
ev+=[(S(i)-.08,"swish",0) for i in range(1,31) if i not in{9,16,21,27}]
json.dump(sorted(ev),open("events.json","w"));json.dump(dict(mood="none",root=38,bpm=96,twist=wd(26,"stood")),open("meta.json","w"))
