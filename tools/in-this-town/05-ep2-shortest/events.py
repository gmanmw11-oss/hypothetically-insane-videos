import json
T=json.load(open("timing.json"));L=T["lines"];S=lambda i:L[i]["s"];E=lambda i:L[i]["e"]
wd=lambda i,q:next(w[1] for w in L[i]["words"] if w[0].lower().startswith(q))
ev=[(0,"pop",0),(.1,"servo",1),(S(1)+.05,"whoosh",0),(S(2)-.05,"clunk",0),(wd(4,"climbed"),"footsteps",1),(wd(4,"and")+.2,"thud",0),(S(5)-.05,"lock",0),(S(6)+.05,"servo",.5),(wd(6,"mom"),"thud",0),(wd(6,"and"),"servo",.35),(wd(6,"and")+.35,"clunk",0),(wd(6,"and")+.55,"whoosh",0),
(S(8)+.1,"whoosh",0),(wd(8,"clouds")-.35,"whoosh",0),(wd(9,"then"),"servo",1),(E(9)-.3,"pop",0),(S(10),"chime",0),(wd(11,"even"),"ding",0),(wd(12,"they"),"boing",0),(wd(13,"six"),"pop",0),(wd(13,"hats"),"pop",0),(wd(14,"made"),"stretch",.7),(wd(15,"sign")-.05,"ding",0),(S(16),"thud",0),
(wd(17,"opens")-.2,"crack",0),(wd(17,"and")+.3,"whoosh",0),(S(19)-.05,"lock",0),(wd(20,"opened"),"crack",0),(wd(20,"opened")+.3,"whoosh",0),(wd(21,"grabbed"),"clunk",0),(S(23),"chime",0),(S(25)+.15,"whoosh",0),(S(25)+.5,"thud",0),(S(26)+.1,"servo",1.6),(wd(28,"he"),"lock",0),(wd(28,"he")+.4,"crack",0),
(wd(29,"home")-.1,"pop",0),(wd(29,"stay")-.05,"pop",0),(S(29)+.2,"servo",3.6),(S(30)+.6,"crack",0),(T["total"]-.45,"clunk",0)]
ev+=[(S(i)-.08,"swish",0) for i in range(1,30) if i not in{2,5,19}]
json.dump(sorted(ev),open("events.json","w"));json.dump(dict(mood="none",root=38,bpm=96,twist=S(23)),open("meta.json","w"))
