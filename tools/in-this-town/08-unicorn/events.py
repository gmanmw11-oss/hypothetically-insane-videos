import json
T=json.load(open("timing.json"));L=T["lines"];S=lambda i:L[i]["s"];E=lambda i:L[i]["e"];O=T["total"]
wd=lambda i,q,n=0:[w[1] for w in L[i]["words"] if w[0].lower().startswith(q)][n]
k=wd(18,"knocked")
ev=[(0,"chime",0),(.1,"footsteps",1.8),(S(1),"cheer",.7),(wd(1,"except")-.06,"wind",1.4),(S(2),"boing",0),(wd(2,"comes")+.05,"whoosh",0),(wd(2,"comes")+.08,"thud",0),(wd(2,"pink"),"pop",0),(wd(2,"pink")+.05,"chime",0),
(S(4),"footsteps",1.2),(wd(4,"i")-.08,"engine",1.6),(S(5)+.1,"ding",0),(wd(5,"grandma")-.2,"whoosh",0),(wd(5,"even")-.05,"boing",0),(wd(6,"mailman")-.45,"footsteps",.9),(S(7)-.05,"pop",0),(S(9),"footsteps",1.6),(wd(10,"fell"),"fall",0),(wd(10,"fell")+.5,"clunk",0),(S(10)+.75,"crowd",.7),
(S(13),"ticking",1.0),(wd(13,"doorbell")-.05,"ding",0),(wd(13,"doorbell")+.33,"ding",0),(S(14)+.02,"doorcreak",0),(wd(14,"name")-.2,"hit",0),(S(15),"wind",2.4),(S(16)+.05,"boom",0),(wd(16,"chains")-.1,"rattle",0),(wd(16,"chains")-.05,"clunk",0),(S(17)-.03,"swish",0),(wd(17,"this"),"heartbeat",1.6),
(k+.12,"knock",0),(k+.86,"bang",0),(k+.9,"rattle",0),(S(19),"heartbeat",2.2),(wd(19,"comment")-.05,"pop",0),(wd(19,"part"),"riser",round(O-.55-wd(19,"part"),2)),(O-.55,"bang",0),(O-.5,"growl",.5)]
ev+=[(max(0,S(i)-.08),"swish",0) for i in(2,3,4,5,6,8,9,11,13)]
json.dump(sorted(ev),open("events.json","w"));json.dump(dict(mood="none",root=38,bpm=104,twist=S(15)),open("meta.json","w"))
