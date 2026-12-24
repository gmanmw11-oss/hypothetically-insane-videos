o=open("../08-unicorn/main.js").read()
top=o[:o.index("// ---------- faces ----------")]
i=o.index("// ---------- town ----------");town=o[i:o.index("// rule sign",i)]
i=o.index("// ---------- lens");lens=o[i:o.index("// ---------- captions")]
a="k=mix(vec3(l),k,1.12);";assert lens.count(a)==1
lens=lens.replace(a,"k+=max(texture2D(b,v).rgb-.62,vec3(0.))*.75;k=mix(vec3(l),k,1.08);float mx=max(k.r,max(k.g,k.b));if(mx>.6){float n=.6+.4*(1.-exp(-(mx-.6)*1.1));k=mix(k*n/mx,vec3(n,n*.82,n*.42),.34*smoothstep(.9,3.,mx));}").replace("*.85;}'","*.95;}'")
i=o.index("const skyT=");sky=o[i:o.index("\n",i)]
open("main.js","w").write(top+open("part_a.js").read().replace("/*TOWN*/",town).replace("/*SKY*/",sky)+lens+open("part_b.js").read())
