"""Digitise figures 3.6 (A) and 3.1 (B). Every calibration number below is measured from ticks/frame in the scan."""
import numpy as np, csv, sys
from PIL import Image
c=lambda s:np.array(s,float)
CAL={
'A':dict(file='figA-060.png',
 xt=c([908.5,1140.5,1373,1605.5,1836.5,2065,2294,2523,2751]), xv=c([0,10,20,30,40,50,60,70,80]), log=False,
 yt=c([1595,1484.5,1374.5,1264,1153.5,1042,931,818.5,709.5,597,483.7]), yv=np.arange(11)/10,
 L=(913,909), R=(2754.5,2751.5), T=(484.5,486), Bo=(1595,1594.3), xc=(910,2752), yc=(485,1595)),
'B':dict(file='figB-053.png',
 xt=c([1059,1185,1275.5,1344,1400.2,1447,1489.7,1525,1558,1587,1613.5,1661.5,1703,1739.2,1772,1897.5,1988.3,2114.7,2205.5,2242,2275.2,2303.5,2332,2379.5,2421.3,2458.2,2490.6]),
 xv=c([1,1.5,2,2.5,3,3.5,4,4.5,5,5.5,6,7,8,9,10,15,20,30,40,45,50,55,60,70,80,90,100]), log=True,
 yt=c([1666.4,1480.5,1294.2,1107.2,919.5,733.5,546]), yv=np.arange(7)*5.,
 L=(1066,1059), R=(2921,2913.5), T=(547,549), Bo=(1665.7,1667), xc=(1060,2915), yc=(547,1666)),
}
for k in CAL.values():
    k['ink']=np.array(Image.open(k['file']).convert('L')).astype(float)
    xv=np.log10(k['xv']) if k['log'] else k['xv']
    # smooth tick calibration: cubic in pixels, averages the +-0.5 px tick error
    k['px']=np.polynomial.Polynomial.fit(xv,k['xt'],3); k['py']=np.polynomial.Polynomial.fit(k['yv'],k['yt'],3)
    k['rx']=k['xt']-k['px'](xv); k['ry']=k['yt']-k['py'](k['yv'])
def to_px(k,X,Y):
    """data -> pixel, with side-wall lean and top/bottom tilt from the frame"""
    x=k['px'](np.log10(X) if k['log'] else X); y=k['py'](Y)
    f=(k['yc'][1]-y)/(k['yc'][1]-k['yc'][0]); g=(x-k['xc'][0])/(k['xc'][1]-k['xc'][0])
    lean=((k['L'][0]-k['L'][1])*(1-g)+(k['R'][0]-k['R'][1])*g)*f
    tilt=((k['T'][1]-k['T'][0])*f+(k['Bo'][1]-k['Bo'][0])*(1-f))*g
    return x+lean,y+tilt
def y_from_px(k,X,py):
    Y=np.linspace(k['yv'][0],k['yv'][-1],6001); return float(np.interp(-py,-to_px(k,X,Y)[1],Y))
YP={'A':[10,15,20,25,30,40,50,60],'B':[5,10,15,20,25,30,40,50,60,80]}
CN=['channel','da5','da11']
G={('A','channel'):[.345,.54,.645,.69,.708,.695,.66,.612],('A','da5'):[.28,.42,.47,.48,.468,.425,.378,.333],('A','da11'):[.21,.31,.345,.35,.33,.29,.247,.212],
('B','channel'):[4.8,8.4,10.6,12,12.9,13.6,14.5,15.1,15.6,16.4],('B','da5'):[4.7,7.9,9.9,11,11.8,12.4,13.1,13.6,14,14.5],('B','da11'):[4.5,7.4,9.2,10.2,10.9,11.3,11.9,12.2,12.5,12.9]}
# rows read by eye on 8x crops, before the tracer below was written
EYE={('A','channel'):[1221,998,879.2,827,809.9,824.9,867.1,917.4],('A','da5'):[1286,1132.7,1073.1,1062.5,1074,1121.9,1177.4,1226.1],('A','da11'):[1355.4,1244.1,1210,1213.5,1229.6,1275.8,1320.9,1359.1],
('B','channel'):[1492.5,1351.4,1265.6,1212,1176.6,1154.7,1123.2,1101.7,1084.3,1054.9],('B','da5'):[1495.8,1368.5,1293.9,1250.3,1219.8,1201.2,1174.1,1157,1143.6,1126.3],('B','da11'):[1503.6,1388.8,1323.5,1284.1,1259.2,1243.1,1222.2,1208.2,1198.4,1185.1]}
GAP={('A','channel',20),('B','channel',25)}|{('A','da11',v) for v in(10,15,30,60)}|{('B','da11',v) for v in(5,15,20,25,40,50,60,80)}
from scipy.ndimage import label
def col_runs(I,x,y0,y1):
    d=np.diff(np.r_[0,(I[y0:y1,x]<128).astype(int),0]);return [(a+y0,b-1+y0) for a,b in zip(np.where(d==1)[0],np.where(d==-1)[0])]
def trace(f,cn,j):
    k=CAL[f];X=YP[f];s=X[j];xs=to_px(k,s,G[f,cn][j])[0]
    # guide: rough look values, only used to pick which ink belongs to the curve
    P=[to_px(k,a,b) for a,b in zip(X,G[f,cn])]
    from scipy.interpolate import CubicSpline
    g=CubicSpline([p[0] for p in P],[p[1] for p in P]); W=45; tol=9
    if f=='B' and s==5 and cn!='da11': return merged(k,cn,xs,g)
    if cn=='da11':
        x0=int(xs)-75;x1=int(xs)+76;y0=int(min(g(np.arange(x0,x1))))-20;y1=int(max(g(np.arange(x0,x1))))+20
        L,n=label(k['ink'][y0:y1,x0:x1]<128); pts=[]
        for i in range(1,n+1):
            yy,xx=np.where(L==i)
            if xx.min()==0 or xx.max()==x1-x0-1 or not 40<len(xx)<200: continue
            cx,cy=xx.mean()+x0,yy.mean()+y0
            sl=abs(g(cx,1))
            if abs(cy-g(cx))<tol*np.hypot(1,sl) and abs(cx-xs)<65: pts.append((cx,cy,1))
        pts=np.array(pts)
    else:
        sl=abs(g(xs,1)); W=30 if sl>1.5 else W; pts=[]
        for x in range(int(xs)-W,int(xs)+W+1):
            gy=float(g(x))
            for a,b in col_runs(k['ink'],x,int(gy)-50,int(gy)+50):
                if abs((a+b)/2-gy)<tol*np.hypot(1,sl): pts.append((x,(a+b)/2,b-a+1))
        pts=np.array(pts);m=np.median(pts[:,2]);pts=pts[(pts[:,2]>.7*m)&(pts[:,2]<1.4*m)]
    for _ in range(3):
        p=np.polyfit(pts[:,0]-xs,pts[:,1],2);r=pts[:,1]-np.polyval(p,pts[:,0]-xs);pts=pts[abs(r)<max(3*r.std(),.5)]
    return p[2],p[1],r.std(),len(pts)
def merged(k,cn,xs,g):
    """B at y+=5: solid and channel overlap. Solid from lower edge, channel dash from upper edge, minus/plus half a line."""
    t=5.5/2; pts=[]
    for x in range(int(xs)+2,int(xs)+32) :
        rr=[r for r in col_runs(k['ink'],x,int(g(x))-15,int(g(x))+15) if r[1]-r[0]>4]
        if rr:
            a,b=min(rr,key=lambda r:abs(sum(r)/2-g(x))); pts.append((x,a-.5+t if cn=='channel' else b+.5-t))
    pts=np.array(pts);p=np.polyfit(pts[:,0]-xs,pts[:,1],1);return p[1],p[0],np.std(pts[:,1]-np.polyval(p,pts[:,0]-xs)),len(pts)
if __name__=='__main__':
    rows=[];V={}
    for f in 'AB':
        k=CAL[f];u=(k['yv'][-1]-k['yv'][0])/(k['yt'][0]-k['yt'][-1])
        for cn in CN:
            for j,s in enumerate(YP[f]):
                py,sl,rms,n=trace(f,cn,j);a=y_from_px(k,s,py);b=y_from_px(k,s,EYE[f,cn][j])
                cen=.7 if cn!='da11' and (f,cn,s) not in GAP else 1.; 
                if f=='B' and s==5: cen=2.
                cen=np.hypot(cen,abs(a-b)/u/2)   # px, 1 sigma: centring in line thickness, dashes, script-eye
                xe=(1.5 if f=='B' else 1.)*abs(sl)   # 1-1.5 px in x: ticks, lean
                e=2*u*np.sqrt(cen**2+1.+xe**2)   # +1 px in y: ticks, tilt; quoted at 2 sigma
                v=(a+b)/2;V[f,cn,s]=(v,cen,xe,u)
                rows.append(['3.6' if f=='A' else '3.1',cn,s]+[round(q,4 if f=='A' else 3) for q in (v,e,a,b)])
                print(*rows[-1],'diff %.4f'%(a-b),'slope %.2f rms %.2f n %d'%(sl,rms,n),'GAP' if (f,cn,s) in GAP else '')
    with open('blind.csv','w',newline='') as h:
        w=csv.writer(h);w.writerow('figure curve yplus value error by_script by_eye'.split());w.writerows(rows)
    for cn in CN:
        for p,q in((30,15),(60,30)):
            A,B_=V['B',cn,p],V['B',cn,q];e=2*A[3]*np.sqrt(A[1]**2+B_[1]**2+A[2]**2+B_[2]**2+2*.7**2)
            print(cn,f'U({p})-U({q}) = {A[0]-B_[0]:.2f} +- {e:.2f}')
    for s,py in((30,1132.5),(60,1071.9)): print('check: dotted log line at',s,round(y_from_px(CAL['B'],s,py),2),'caption formula',round(2.5*np.log(s)+5.5,2))
