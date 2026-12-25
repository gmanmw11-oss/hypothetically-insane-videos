import json,numpy as np
from scipy.signal import butter,sosfilt
d=json.load(open("timing.json"));L=d["lines"];z=np.load("audio/stems.npz");sr=6000;h=butter(2,200,"high",fs=sr,output="sos");v=sosfilt(h,z["v"]);b_=sosfilt(h,z["m"]+z["s"]);o=[]
for i,l in enumerate(L):
    a,b=int(l["s"]*sr),int(l["e"]*sr);r=lambda x:np.sqrt((x[a:b]**2).mean())+1e-6
    o.append((round(float(20*np.log10(r(v)/r(b_))),1),i,round(float(np.sqrt((v[b-90:b]**2).mean())/r(v)),2)))
q=[l for l in L if l["who"]=="n"];print("quietest vs bed",sorted(o)[:4],"tail",max(x[2] for x in o),"narr wpm",round(60*sum(len(l["text"].split()) for l in q)/sum(l["e"]-l["s"] for l in q)))
