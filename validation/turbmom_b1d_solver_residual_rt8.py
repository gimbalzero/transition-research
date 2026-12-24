"""The four states flagged by turbmom_b1d_solver_residual.py (rough_trans case 8, SST, 3200 intervals; off-row): on each
grid, five further undamped Newton steps from the accepted state, printing per step the step's size relative to local
values, the largest unscaled residual before it, and the case's velocity measure (bulk u+).  Diagnostic only."""
import sys, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'src'), str(ROOT / 'tools')]
import numpy as np
from scipy.sparse.linalg import splu
from turbmom import b1d
import turbmom_b1d_solver_residual as R
np.seterr(all="ignore")
case=json.load(open(ROOT / 'reports/turbmom_ops/b1d/solver_sweep_cases.json'))['flows']['rough_trans'][8]
print(case)
run=b1d.CaseRun(case,"sst",1.0,1e-7)
for n in (200,400,800,1600,3200):
    out=run.level(n)
    for name,sol in (("main",run.sol),("smooth",run.smooth)):
        P=sol.prob; F={k:v.copy() for k,v in sol.F.items()}; g=dict(sol.g)
        hist=[]
        for it in range(5):
            res=P.residual(F,g); J,cons=P.jacobian(F,g,res,list(range(P.nv)))
            d=splu((-J).tocsc()).solve(np.r_[res.ravel(),cons])
            rel=max(np.max(np.abs(d[v:P.n*P.nv:P.nv])/ (np.abs(F[nm])+1e-6*np.abs(F[nm]).max()+1e-30)) for v,nm in enumerate(P.names))
            hist.append((f"{rel:.1e}", f"{np.abs(res).max():.1e}", f"{b1d.velocity_measure(case, b1d.Solution(P,F,g,True,0,1e-7)):.10g}"))
            for v,nm in enumerate(P.names): F[nm]=F[nm]+d[v:P.n*P.nv:P.nv]
        print(n,name,run.ok,"(newton, max|R|, u measure):",hist,flush=True)
