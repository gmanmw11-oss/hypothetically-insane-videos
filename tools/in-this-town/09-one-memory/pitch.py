import json,wave,numpy as np,sys
from scipy.signal import resample_poly
for d in sys.argv[1:]:
    L=json.load(open(d+"/timing.json"))["lines"];m=[]
    for i,l in enumerate(L):
        if l["who"]!="n":continue
        f=wave.open(f"{d}/audio/l{i}.wav");x=resample_poly(np.frombuffer(f.readframes(10**9),np.int16)/32768.,1,4);o=[]
        for k in range(0,len(x)-600,240):
            w=x[k:k+600]*np.hanning(600)
            if np.sqrt((w**2).mean())<.01:continue
            a=np.correlate(w,w,"full")[599:];p=a[40:170].argmax()+40
            if a[p]>.55*a[0]:o.append(12000/p)
        m.append((i,round(float(np.median(o)))))
    v=np.array([b for _,b in m]);q=[l for l in L if l["who"]=="n"]
    print(d,"wpm",round(60*sum(len(l["text"].split()) for l in q)/sum(l["e"]-l["s"] for l in q)),"line pitch",m,"spread(semitones) %.2f"%np.std(12*np.log2(v/np.median(v))))
