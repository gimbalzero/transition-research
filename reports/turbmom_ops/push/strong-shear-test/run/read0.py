"""tau0: first crossing, straight line between ages .05 apart (condition 7): half the trace of the exact S=0 answer (paths) reaches 1/e. Prints tau0 and its bar by redrawing pairs."""
import glob; from base import *
def load(nm,key='path'): fs=sorted(glob.glob(f"{os.environ.get('OUT',HERE+'/draws')}/{nm}/b*.npz")); return (np.load(fs[0])[key] if key=='meta' else np.concatenate([np.load(f)[key] for f in fs])),np.load(fs[0])['t']
def cross(h,t): i=np.argmax(h<np.exp(-1)); return t[i-1]+(t[i]-t[i-1])*(h[i-1]-np.exp(-1))/(h[i-1]-h[i])
if __name__=="__main__":
    g,t=load('S0'); h=np.trace(g.real.mean(1),axis1=2,axis2=3)/2; rng=np.random.default_rng(0); b=[cross(h[rng.integers(0,len(h),len(h))].mean(0),t) for _ in range(2000)]
    print("pairs",len(h),"half trace",dict(zip(np.round(t,2).tolist(),np.round(h.mean(0),4).tolist()))); x=cross(h.mean(0),t); open(HERE+"/tau0.txt","w").write("%.4f\n"%x); print("S for S tau0 = 8: %.4f"%(8/round(x,4))); print("tau0 = %.4f, 95%% %.4f to %.4f"%(cross(h.mean(0),t),*np.percentile(b,[2.5,97.5])))
