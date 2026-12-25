import json
T=json.load(open("timing.json"));L=T["lines"];S=lambda i:L[i]["s"];E=lambda i:L[i]["e"]
wd=lambda i,q,n=0:[w[1] for w in L[i]["words"] if w[0].lower().startswith(q)][n]
D=T["total"]-S(22);P=lambda k:S(22)+k*D
ev=[(0,"pop",0),(.03,"crack",0),(.05,"servo",.55),(.6,"clunk",0),(.63,"thud",0),(wd(0,"tonight")-.05,"whoosh",0),(wd(0,"tonight"),"crack",0),(wd(2,"you")-.05,"ding",0),(wd(2,"let")+.1,"clunk",0),(wd(2,"let")+.15,"fall",.6),(S(3),"whoosh",0),(S(3)+.7,"whoosh",0),(wd(3,"gone")-.25,"thud",0),
(S(4)+.05,"servo",.9),(wd(4,"all"),"servo",.7),(E(4)-.1,"thud",0),(S(5),"chime",0),(wd(6,"but"),"crack",0),(S(7),"fall",.6),(S(7)+.5,"whoosh",0),(S(10)-.05,"boom",0),(wd(11,"falling"),"fall",.6),(S(11)+.3,"whoosh",0),
(wd(12,"nobody"),"boing",0),(wd(12,"enough"),"boing",0),(wd(13,"she"),"stretch",.6),(wd(13,"so")+.2,"riser",1.2),(wd(13,"way"),"thud",0),(S(14),"fall",.4),(wd(14,"got")+.04,"thud",0),(wd(14,"got")+.06,"boom",0),(S(16),"chime",0),
(wd(17,"illegal"),"servo",.6),(S(18)-.05,"lock",0),(S(19)+.05,"servo",.4),(S(19)+.5,"clunk",0),(S(19)+.7,"servo",.7),(wd(19,"plug")-.25,"whoosh",0),(wd(19,"plug"),"ding",0),(S(20)+.3,"clunk",0),(S(20)+1.2,"clunk",0),(wd(20,"but"),"whoosh",0),
(S(21),"servo",1.2),(wd(22,"pull")-.08,"pop",0),(wd(22,"leave")-.08,"pop",0),(P(.3),"servo",1.4),(P(.5),"clunk",0),(P(.8),"clunk",0)]
ev+=[(S(i)-.08,"swish",0) for i in range(1,23) if i not in{3,10,18}]
json.dump(sorted(ev),open("events.json","w"));json.dump(dict(mood="none",root=38,bpm=96,twist=S(18)),open("meta.json","w"))
