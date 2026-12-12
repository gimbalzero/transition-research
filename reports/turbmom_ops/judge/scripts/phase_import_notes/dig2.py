import numpy as np, sys
from PIL import Image
a=np.array(Image.open(sys.argv[1]).convert('L'))<128
top,bot,left,right=365.0,836.5,976.0,1778.5
def clusters(tau,half=1.5):
    c0=int(round(left+(tau-half)/150*(right-left))); c1=int(round(left+(tau+half)/150*(right-left)))
    ys=[]
    for c in range(c0,c1+1):
        r=np.where(a[int(top)+4:int(bot)-3,c])[0]+int(top)+4
        ys+=list(r)
    ys=sorted(set(ys)); out=[]; cur=[]
    for y in ys:
        if cur and y-cur[-1]>4: out.append(cur); cur=[]
        cur.append(y)
    if cur: out.append(cur)
    return [round((bot-np.mean(g))/(bot-top),3) for g in out]
for t in (45,55,70,90,110):
    print(t, clusters(t))
