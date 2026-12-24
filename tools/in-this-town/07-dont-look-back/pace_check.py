import json,sys,numpy as np,re
# reference: (onset of first word, onset of last word, words) per sentence, read from the captions
R=[(1.77,3.5,8),(4.1,5.8,8),(6.33,8.3,9),(8.97,10.13,7),(10.5,11.73,5),(12.2,12.63,2),(13.05,13.33,2),(13.93,14.17,2),(14.77,15.9,5),(16.4,18.13,8),(18.57,22.0,13),(22.45,24.3,11),(24.97,26.0,6),(26.6,26.77,3),(27.3,29.5,10),(30.17,31.13,5),(31.83,32.87,6),(33.37,33.93,5),(34.37,34.7,3),(35.27,37.2,7),(37.67,38.03,2),(38.77,40.03,7)]
def rep(n,R):
    a=sum(l-f for f,l,_ in R)/sum(w-1 for *_,w in R);b=[y[0]-x[1] for x,y in zip(R,R[1:])]
    print(f"{n:12} inside sentence {60/a:.0f} wpm | last word to next sentence {np.mean(b):.2f}s (min {min(b):.2f}, max {max(b):.2f}) | overall {60*sum(w for *_,w in R[:-1])/(R[-1][0]-R[0][0]):.0f} wpm")
def ours(p):
    o=[]
    for l in json.load(open(p))["lines"]:
        c=[]
        for t,w in zip(l["text"].split(),l["words"]):
            c.append(w)
            if re.search(r"[.!?]$",t):o.append((c[0][1],c[-1][1],len(c)));c=[]
        if c:o.append((c[0][1],c[-1][1],len(c)))
    return o
if __name__=="__main__":
    rep("reference",R)
    for p in sys.argv[1:]:rep(p.split("/")[-1][:12],ours(p))
