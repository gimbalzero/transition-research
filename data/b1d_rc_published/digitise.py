"""Traces Figure 3 of the note (see README.md).  Run from a directory holding img/p-000.png and img/p-002.png, made by
`pdfimages -f 9 -l 9 -png <the note's pdf> img/p`; writes the CSV to stdout."""
import numpy as np, matplotlib.image as m
out={}
for name,x0,x1,ymax,legend in (('p-000',84,609,1.8,(185,450,325,416)),('p-002',74,609,30.0,(300,600,20,105))):
    a=m.imread('img/%s.png'%name)[...,:3]*255
    r,g,b=a[...,0],a[...,1],a[...,2]
    black=(a.max(axis=2)<90)
    green=(r<90)&(g>110)&(b>70)&(b<170)
    l,rr,t,bot=legend
    black[t:bot,l:rr]=False; green[t:bot,l:rr]=False
    for col,mask in (('shur',black),('alletto',green)):
        for s in np.arange(0.05,0.96,0.05):
            x=int(round(x0+s*(x1-x0)))
            ys=[]
            for dx in (0,-1,1,-2,2):
                ys=np.where(mask[30:409,x+dx])[0]+30
                if len(ys): break
            v=(419-ys.mean())/400*ymax if len(ys) else float('nan')
            out.setdefault((name,round(float(s),2)),{})[col]=v
print('quantity,y_over_H,shur2000,alletto')
for (n,s),d in out.items():
    print('%s,%.2f,%.4g,%.4g'%('U_over_Um' if n=='p-000' else 'nut_over_nu',s,d['shur'],d['alletto']))
