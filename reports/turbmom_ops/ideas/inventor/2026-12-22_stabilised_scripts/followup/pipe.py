import numpy as np,csv,contextlib,io
R='/home/user/transition-research'; S='/tmp/claude-0/s/755704392552/scratchpad/inventor_stabilised'
ns={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(S+'/dpipe.py').read(),ns)
import subprocess
txt=subprocess.check_output(['git','-C',R,'show','c73cc039:data/rotating_pipe_ashton2019/shear.csv']).decode()
rows=list(csv.DictReader(io.StringIO(txt)))
def sim(reb,q,N,r):
    p=sorted((float(x['r_R']),float(x['value_over_Ub2'])) for x in rows if int(x['Re_b'])==reb and x['quantity']==q and float(x['N'])==N)
    a=np.array(p); return np.interp(r,a[:,0],a[:,1])
orig=ns['load']
def get(Re,N):
    ns['load']=lambda R_,n_:orig(R_,N); c=ns['case'](Re,float(N)); ns['load']=orig; return c
g1,g1s,g5=3.4,1.8,.4
med=lambda q:float(np.median(q))
for Re,areb in ((180,5300),(500,19000),(1140,None),(2000,None)):
    base=None
    for N in ['0','0.25','0.5','1','2','4']:
        c=get(Re,N); i=np.where((c['y']>=.3)&(c['y']<=.7))[0]
        tau=(c['k']/c['eps'])[i]; rz=c['rz'][i]; rr=c['rr'][i]; U=-c['dU'][i]; Om=(c['Va']/c['r'])[i]
        P=c['P'][i]; As=(g1+g1s*P/c['eps'][i])/2
        A0=med(U*rr*tau/rz); Ntau=med(2*Om*tau)
        base=base or A0
        line=f"{Re:5d} N={N:4s} A_prod={A0:5.1f} extra={A0-base:5.1f} Ntau={Ntau:5.1f} Ceff0/Ceff={A0/base:.2f} pred(1+Ntau/A_base)={1+Ntau/base:.2f}"
        if areb and N in ('0.5','1'):
            st=np.abs(sim(areb,'uw',float(N),c['y'][i])/sim(areb,'uv',float(N),c['y'][i]))
            Ap=med((U*rr+2*Om*st*rz)*tau/rz); Am=med((U*rr-2*Om*st*rz)*tau/rz)
            kp=med(1-As*st/(2*Om*tau)); km=med(1+As*st/(2*Om*tau))
            # non-slow model part of the tz pressure-strain over the exact source
            line+=f" | |s_t|={med(st):.2f} A_rz {Am:.1f}..{Ap:.1f}  tz source cancelled by non-slow part {kp:.2f}..{km:.2f}  |s_t| from rate-N damping {med(2*Om*tau/(As+2*Om*tau)):.2f}"
        print(line)
