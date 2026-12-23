import json
T=json.load(open("timing.json"));L=T["lines"];S=lambda i:L[i]["s"];E=lambda i:L[i]["e"]
wd=lambda i,q,n=0:[w[1] for w in L[i]["words"] if w[0].lower().startswith(q)][n]
ev=[(0,"footsteps",1.7),(S(1)+.32,"clunk",0),(wd(1,"disappear")-.05,"sizzle",.8),(wd(1,"disappear")+.75,"thud",0),(wd(2,"even")-.06,"pop",0),(wd(2,"even")+.15,"warp",.6),(S(3),"crowd",1.9),(S(3)+.7,"boing",0),
(S(4)+.2,"bang",0),(S(4)+.5,"bang",0),(S(4)+.8,"bang",0),(wd(5,"sets")-.2,"clunk",0),(wd(5,"sets")+.25,"clunk",0),(wd(5,"three")+.2,"clunk",0),(E(7)-.05,"ding",0),(S(8),"footsteps",1.9),(S(9),"footsteps",.6),(wd(9,"they")+.18,"thud",0),
(wd(10,"found"),"whoosh",0),(wd(10,"found")+.3,"chime",0),(wd(11,"somebody")-.12,"riser",.35),(wd(11,"somebody")+.05,"thud",0),(S(15)+.3,"ding",0),(S(16),"bang",0),(wd(16,"looked")+.2,"sizzle",.8),(S(17)+.05,"footsteps",1.3),
(S(18)+.1,"warp",.7),(S(18)+.45,"boom",0),(S(20),"heartbeat",2.2),(wd(21,"but")-.1,"warp",.6),(wd(22,"i")-.1,"sizzle",1.4),(wd(23,"would")-.05,"pop",0),(S(23)+.1,"heartbeat",2.6),(wd(24,"because")-.12,"swish",0)]
ev+=[(S(i)-.08,"swish",0) for i in(1,2,3,4,5,8,10,16,17,21)]
json.dump(sorted(ev),open("events.json","w"));json.dump(dict(mood="none",root=38,bpm=96,twist=wd(11,"somebody")+.1),open("meta.json","w"))
