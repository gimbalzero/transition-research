"""Provenance only: the pixel pass used to digitise TAM 829 fig. 4 (PDF page 13). NOT run by make_fig4_profiles.py.

It needs the gitignored, owner-supplied scan (never committed). Reproduce outside the PDF's directory:
    pdftoppm -r 600 -gray -png -f 13 -l 13 <scan.pdf> <scratch>/h      # -> <scratch>/h-13.png (5100 x 6600 px)
    python -I fig4_pixel_extraction.py <scratch>/h-13.png > <scratch>/pix.csv
Calibration: tick centres measured on that image (x: 0, 0.5, 1.0, 1.5; y: 0 ... -1.0, the -1.0 tick partly hidden by
the curve). Output rows: 'solid' (bottom edge of the lowest single-line ink run minus half a line width), 'dashtop'
(top edge of the uppermost run plus half a line width), 'ref' (smoothed reference curve), 'dot' (centroid of each
printed dot of the dotted line), 'circle' (centroid of each experimental symbol). fig4_digitised_raw.csv takes the
dot and symbol centroids from this pass (two stray dot detections at y/b 0.567 and 0.776, which sit on the solid line,
were removed by hand) and the solid and dashed station values from this pass where the columns are free of symbols,
read by hand from the column ink runs and gridded zooms elsewhere (method column of the raw file).
"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.interpolate import UnivariateSpline
a=np.asarray(Image.open(sys.argv[1]).convert('L'))
B=a<140
L,T,R,Bo=1964,741,3568,1685
# calibration (tick centres, pixels at 600 dpi)
XT=np.array([1965.0,2497.0,3033.0,3569.5]); XV=np.array([0,0.5,1.0,1.5])
YT=np.array([821.5,977.5,1134.0,1291.0,1449.0,1607.0]); YV=np.array([0,-0.2,-0.4,-0.6,-0.8,-1.0])
fx=lambda p: np.interp(p,XT,XV,left=None,right=None)
cy_=np.polyfit(YT,YV,1)
def fy(p):
    p=np.asarray(p,float); return np.where((p>=YT[0])&(p<=YT[-1]),np.interp(p,YT,YV),np.polyval(cy_,p))
M=np.zeros_like(B); M[T+7:Bo-6, L+8:R-6]=True
B&=M
Bc=nd.binary_closing(a<170,structure=np.ones((3,3)))&M
yy,xx=np.mgrid[-11:12,-11:12]; disk=(xx**2+yy**2)<=11**2
core=nd.binary_opening(Bc,structure=disk)
lab,n=nd.label(core); cs=np.array(nd.center_of_mass(core,lab,range(1,n+1)))
Y,X=np.mgrid[0:a.shape[0],0:a.shape[1]]
circ=np.zeros_like(B)
for cy,cx in cs:
    y0,y1,x0,x1=int(cy)-30,int(cy)+31,int(cx)-30,int(cx)+31
    circ[y0:y1,x0:x1] |= ((Y[y0:y1,x0:x1]-cy)**2+(X[y0:y1,x0:x1]-cx)**2)<=23**2
B2=B&~circ
lab2,n2=nd.label(B2,structure=np.ones((3,3)))
objs=nd.find_objects(lab2); areas=nd.sum(B2,lab2,range(1,n2+1))
dots=[]; lineink=np.zeros_like(B)
for i,(sl,ar) in enumerate(zip(objs,areas)):
    w=sl[1].stop-sl[1].start; h=sl[0].stop-sl[0].start
    if ar<25: continue
    if ar<=130 and max(w,h)<=16:
        cy,cx=nd.center_of_mass(lab2[sl]==i+1); dots.append((sl[1].start+cx, sl[0].start+cy))
    else: lineink|= (lab2==i+1)
# reference curve through line ink (column medians), smoothed
xs=[];ys=[]
for x in range(L+8,R-6):
    r=np.where(lineink[:,x])[0]
    if len(r): xs.append(x); ys.append(np.median(r))
xs=np.array(xs,float); ys=np.array(ys)
ref=UnivariateSpline(xs,ys,s=len(xs)*40)
# drop outliers and refit
ok=np.abs(ys-ref(xs))<25; ref=UnivariateSpline(xs[ok],ys[ok],s=ok.sum()*20)
rows=[]
dS=ref.derivative()
for x in range(L+22,R-6):
    r0=float(ref(x)); lo,hi=int(r0-25),int(r0+26)
    col=(B2[lo:hi,x] & lineink[lo:hi,x]).astype(int)
    d=np.diff(np.r_[0,col,0]); st=np.where(d==1)[0]; en=np.where(d==-1)[0]
    runs=[(lo+i,lo+j-1) for i,j in zip(st,en) if j-i>=3]
    if not runs: continue
    tv=7.8*np.sqrt(1+float(dS(x))**2)
    good=[]
    for t_,b_ in runs:
        if circ[max(t_-4,0):b_+5,x].any(): continue        # touches a masked symbol: edge unreliable
        good.append((t_,b_))
    if not good: continue
    # lowest qualifying run = solid (its bottom edge); topmost = dashed (its top edge)
    lowest=max(good,key=lambda g:g[1]); upper=min(good,key=lambda g:g[0])
    if lowest[1]-lowest[0]+1>2.6*tv or upper[1]-upper[0]+1>2.6*tv: continue
    rows.append((x,upper[0],lowest[1],float(dS(x)),r0))
rows=np.array(rows)
s_=rows[:,3]; width=(rows[:,2]-rows[:,1]+1)/np.sqrt(1+s_**2)
t0=np.percentile(width,25)
print('single-line normal thickness t0 (px):',round(t0,2),' columns usable:',len(rows),file=sys.stderr)
tv=t0*np.sqrt(1+s_**2)
solid_res=rows[:,2]-(tv-1)/2.0-rows[:,4]
dash_res=rows[:,1]+(tv-1)/2.0-rows[:,4]
dots=np.array(dots)
# filter stray dots: keep those within 40 px of a smooth curve through dots
o=np.argsort(dots[:,0]); dots=dots[o]
D=np.hypot(dots[:,0][:,None]-dots[:,0][None,:],dots[:,1][:,None]-dots[:,1][None,:]); np.fill_diagonal(D,1e9)
keep=np.sort(D,1)[:,1]<60   # second-nearest dot within 60 px: part of the dotted chain
sp=UnivariateSpline(dots[keep,0],dots[keep,1],s=keep.sum()*4)
keep|=np.abs(dots[:,1]-sp(dots[:,0]))<14   # isolated dots that still lie on the chain's smooth curve
keep|=(dots[:,0]<dots[keep,0].min())&(np.abs(dots[:,1]-ref(dots[:,0]))<20)  # near the centreline, dotted runs beside the main line
print('dots',len(dots),'kept',keep.sum(),'dropped',dots[~keep].round(0).tolist(),file=sys.stderr)
dots=dots[keep]
import csv
w=csv.writer(sys.stdout)
w.writerow(['curve','x_px','y_px','y_over_b','dU_over_U0'])
for i in range(len(rows)):
    x=rows[i,0]
    w.writerow(['solid',int(x),round(rows[i,4]+solid_res[i],1),round(float(fx(x)),4),round(float(fy(rows[i,4]+solid_res[i])),4)])
    w.writerow(['dashtop',int(x),round(rows[i,4]+dash_res[i],1),round(float(fx(x)),4),round(float(fy(rows[i,4]+dash_res[i])),4)])
    w.writerow(['ref',int(x),round(rows[i,4],1),round(float(fx(x)),4),round(float(fy(rows[i,4])),4)])
for x,y in dots: w.writerow(['dot',round(x,1),round(y,1),round(float(fx(x)),4),round(float(fy(y)),4)])
for cy,cx in cs: w.writerow(['circle',round(cx,1),round(cy,1),round(float(fx(cx)),4),round(float(fy(cy)),4)])
