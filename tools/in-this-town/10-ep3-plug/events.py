import json
T=json.load(open("timing.json"));L=T["lines"];S=lambda i:L[i]["s"];E=lambda i:L[i]["e"]
wd=lambda i,q,n=0:[w[1] for w in L[i]["words"] if w[0].lower().startswith(q)][n]
D=T["total"]-S(25);P=lambda k:S(25)+k*D
ev=[(0,"pop",0),(.03,"crack",0),(.05,"servo",.55),(.6,"clunk",0),(.63,"thud",0),(wd(0,"tonight")-.05,"whoosh",0),(wd(0,"tonight"),"crack",0),(wd(4,"you")-.05,"ding",0),(wd(4,"let")+.1,"clunk",0),(wd(4,"let")+.15,"fall",.6),(S(5),"whoosh",0),(S(5)+.7,"whoosh",0),(wd(5,"gone")-.25,"thud",0),
(S(6)+.05,"servo",.9),(S(2)+.05,"whoosh",0),(wd(2,"dropped")-.3,"crack",0),(wd(2,"dropped"),"whoosh",0),(S(3)+.1,"servo",.6),(wd(3,"and"),"clunk",0),(wd(6,"took"),"servo",.7),(E(6)-.1,"thud",0),(S(7),"chime",0),(wd(8,"but"),"crack",0),(wd(8,"up")-.05,"warp",.5),(S(9),"fall",.6),(S(9)+.5,"whoosh",0),(S(12)-.05,"boom",0),(wd(13,"falling"),"fall",.6),(S(13)+.3,"whoosh",0),
(wd(14,"nobody"),"boing",0),(wd(14,"enough"),"boing",0),(wd(15,"so"),"stretch",.6),(S(16)+.1,"riser",1.0),(wd(16,"way"),"thud",0),(S(17),"fall",.4),(wd(17,"got")+.04,"thud",0),(wd(17,"got")+.06,"boom",0),(S(19),"chime",0),
(wd(20,"light"),"servo",.6),(S(21)-.05,"lock",0),(S(22)+.05,"servo",.4),(S(22)+.5,"clunk",0),(S(22)+.7,"servo",.7),(wd(22,"plug")-.25,"whoosh",0),(wd(22,"plug"),"ding",0),(S(23)+.3,"clunk",0),(S(23)+1.2,"clunk",0),(wd(23,"but"),"whoosh",0),
(S(24),"servo",1.2),(wd(25,"pull")-.08,"pop",0),(wd(25,"leave")-.08,"pop",0),(P(.3),"servo",1.4),(P(.5),"clunk",0),(P(.8),"clunk",0)]
ev+=[(S(i)-.08,"swish",0) for i in range(1,26) if i not in{5,12,21}]
json.dump(sorted(ev),open("events.json","w"));json.dump(dict(mood="none",root=38,bpm=96,twist=S(21)),open("meta.json","w"))
