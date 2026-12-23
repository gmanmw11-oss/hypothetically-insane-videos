import json
T=json.load(open("timing.json"));L=T["lines"];S=lambda i:L[i]["s"];E=lambda i:L[i]["e"]
wd=lambda i,q:next(w[1] for w in L[i]["words"] if w[0].lower().startswith(q))
D=T["total"]-S(27);P=lambda k:S(27)+k*D
ev=[(wd(0,"tonight")-.05,"whoosh",0),(S(4)+.34,"thud",0),(0,"pop",0),(.05,"servo",.95),(1.05,"clunk",0),(1.08,"thud",0),(wd(2,"climbed"),"footsteps",1),(wd(2,"and")+.2,"thud",0),(S(3)-.05,"lock",0),(S(4)+.05,"servo",.5),(wd(4,"mom"),"thud",0),(wd(4,"and"),"servo",.35),(wd(4,"and")+.35,"clunk",0),(wd(4,"and")+.55,"whoosh",0),
(S(6)+.1,"whoosh",0),(wd(6,"clouds")-.35,"whoosh",0),(S(7),"warp",.8),(S(8)+.05,"servo",.9),(E(8)-.35,"pop",0),(S(9),"chime",0),(wd(10,"even"),"ding",0),(wd(11,"stilts"),"boing",0),(wd(11,"six"),"pop",0),(wd(11,"giant"),"stretch",.6),(S(12),"thud",0),
(wd(13,"falls")-.3,"crack",0),(wd(13,"falls"),"whoosh",0),(wd(13,"and"),"fall",.6),(wd(13,"and")+.5,"whoosh",0),(S(15)-.05,"lock",0),(wd(16,"opened"),"crack",0),(wd(16,"opened")+.3,"whoosh",0),(wd(17,"grabbed"),"clunk",0),(S(19),"chime",0),
(S(21)+.12,"whoosh",0),(S(21)+.77,"thud",0),(S(21)+1.05,"clunk",0),(S(22)+.5,"thud",0),(S(23)+.1,"servo",1.6),(E(24)-.12,"clunk",0),(wd(25,"he"),"lock",0),(wd(25,"he")+.4,"crack",0),
(wd(27,"mom")-.1,"pop",0),(wd(27,"dad")-.08,"pop",0),(P(.02),"servo",1.2),(P(.4),"lock",0),(P(.45),"servo",1.4),(P(.62),"crack",0),(P(.8),"crack",0)]
ev+=[(S(i)-.08,"swish",0) for i in range(1,28) if i not in{3,15}]
json.dump(sorted(ev),open("events.json","w"));json.dump(dict(mood="none",root=38,bpm=96,twist=S(19)),open("meta.json","w"))
