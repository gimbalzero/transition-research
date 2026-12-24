# SSG/LRR-omega, second code: the one 25600 solve that depends on round-off (diagnosis and proposal)

Mixing layer r = 0.3 (published constants, a case of the script's own list), first start, 12800 -> 25600 cells.
Run here on the AVX-512 machine, one thread, from a rebuilt 12800 state.

## The two logs (GitHub against the committed one)
With `tools/verify_logs.py`'s comparison, no table line differs. The only real differences follow from that solve:
committed "grid 25600 FAILED to iterate, residual 1.0e+00" and status "(grid solve failed)", against GitHub
"cells 12800 -> 25600: relative change of S -4.174e-04; observed order 0.77", its state line and tight check, and then
"two starts on the same discrete problem" on 25600 (GitHub) or 12800 cells (here). The committed "final S of the two
starts ... 4.2e-04 (cells 12800 and 25600)" compares different grids; it is not a difference between the starts.

## Diagnosis
| solve from | Newton (dt0 1e6) | dt0 1.0 | dt0 0.02 |
|---|---|---|---|
| the transferred state | fails, 60 steps | fails, 89 steps | fails, 144 steps |
| the same times 1 + 1e-13 N(0,1), seed 1 | fails | fails | converges, 34 steps |
| the same, seed 2 | fails | fails | converges, 34 steps |
| the same, seed 3 (run later) | fails | fails, 166 steps | converges, 34 steps |
| the same, seed 4 (run later) | fails | fails, 102 steps | converges, 34 steps |
| the transferred state unchanged, emulated AVX2 (run later) | fails | fails, 148 steps | converges, 34 steps |

All five converged solves: change of S -4.174e-04 (GitHub's figure), largest scaled residual 2.1e-9 (seed 3), tighter solve passes
(S moves at most 1.6e-15), positive everywhere; seeds 1 and 2 differ by at most 1.9e-10 at any node.
The AVX2 run started from the same 12800 state, which was built on AVX-512.
In the old committed log, start 2 also converged on 25600, with the same change of S, from a 12800 state within 2.7e-10
of start 1's.  Its "final S of the two starts ... 4.2e-04" compares 12800 with 25600 cells: it is not a difference
between the starts.

- The stopping test is not below round-off and the converged 25600 state exists.
- The transferred state has scaled residual 1.0. The large updates sit at the two turbulent fronts (where they sit, not a proven cause) (eta about -0.054 and
  +0.036), where ln R falls from about -11 to -35 over about ten cells; steps change ln R by 2 to 20 (clipped at 1), and
  a failing path drives the pseudo-time step below 1e-10. Which way the path goes is decided by the last digits.
- Not shown: how often a perturbed start succeeds (no success rate is claimed).

## Proposal (for a judge; as ruled and built, see `../judge/rsm_free_second_retry.md` and the note beside the script)
Items 3 and 4 and the note's two corrections are in the script and note of this branch (coordinator's word); items 1 and 2
wait for the ruling. The script was not rerun in full, so the committed `.log` is still the old script's.
1. **Retry, grid solves only.** If all three stages fail from the transferred state, repeat them from that state times
   1 + 1e-13 N(0,1), fixed seeds 1, 2, 3; "FAILED to iterate" only if all fail. Same equations, stopping test, tight
   check, grids and pair limit. A machine on which the first ladder converges does exactly what it does now.
2. **A line on every machine**, from a declared list (mixing layer, start 1, 25600): "whether this solve converges from
   the transferred state is decided by round-off; the result is from the first of the fixed starts that converges".
   Whether a retry was taken is written to the values JSON, not to the log.
3. **No wall times** in the printed lines.
4. **Node tables** reduced to: the largest scaled residual per equation and the number of nodes above 1e-6 (the solver's
   own residual test) per equation. The full tables are not results.
5. Run time: about 25 min more where the first ladder fails (pool used 159 of 340 min).

## What rests on the failure
No status. The mixing layer is "unconverged" on both machines (S changes 4.2e-4 on the 25600 pair, limit 2e-4), so
"free shear: not run, solver not verified" stands. `validation/turbmom_b1d_rsm_free_second_note.md` said "start 1
failed to iterate on 25600" and gave the observed order as "0.05 to 0.81" (the log also has -0.11, 6400 -> 12800);
both are corrected here.

## Scripts used (run from an empty directory, with validation/, src/ and tools/ on sys.path)

`to12800.py`:
```python
import sys,pickle,numpy as np
sys.path[:0]=['validation','src','tools']
import turbmom_b1d_rsm_free_second as m
name='mixing_r03'; m.check_frozen(name); c=m.PUBLISHED
pb,x=m.run_start(name,1,400,c)
(level,pb,x),st=m.levels_and_domain(name,1,pb,x,c,400)
hist,st=m.grid_sequence(name,level,pb,x,c,1,nmax=12800)
n,S,pbn,xn=hist[-1]
pickle.dump({'level':level,'dom':pbn.dom,'amb':(pbn.k_e,pbn.w_e),'x':xn,'S':S,'n':n},open('s12800.pkl','wb'))
print('saved',n,level)
```

`at25600.py`:
```python
import sys,pickle,time,numpy as np
sys.path[:0]=['validation','src','tools']
import turbmom_b1d_rsm_free_second as m
name='mixing_r03'; m.check_frozen(name); c=m.PUBLISHED
s=pickle.load(open('s12800.pkl','rb'))
pb0=m.Problem(name,s['n'],s['dom'],s['amb'],c)
_,w,nut,_=m.quantities(pb0,s['x'])
pb=m.Problem(name,25600,s['dom'],m.ambient_for(s['level'],w,nut),c)
x=m.transfer(pb0,s['x'],pb)
if len(sys.argv)>1: x=x*(1+1e-13*np.random.default_rng(int(sys.argv[1])).standard_normal(x.size))
print('start residual',pb.scaled_residual(x).max(),flush=True)
for dt0,maxit in ((1e6,60),(1.0,600),(0.02,3000)):
    t=time.time()
    xn,ok,it,res=m.solve(pb,x.copy(),dt0=dt0,maxit=maxit)
    print(f'STAGE dt0={dt0} ok={ok} it={it} res={res:.2e} {time.time()-t:.0f}s',flush=True)
    pickle.dump({'x':xn,'dom':pb.dom,'amb':(pb.k_e,pb.w_e),'ok':ok},open(f'stage_{sys.argv[1] if len(sys.argv)>1 else 0}_{dt0:g}.pkl','wb'))
    if ok: break
```

`after.py`:
```python
import sys,pickle,numpy as np
sys.path[:0]=['validation','src','tools']
import turbmom_b1d_rsm_free_second as m
name='mixing_r03'; c=m.PUBLISHED
s=pickle.load(open('s12800.pkl','rb'))
res={}
for k in (1,2):
    d=pickle.load(open(f'stage_{k}_0.02.pkl','rb'))
    pb=m.Problem(name,25600,d['dom'],d['amb'],c)
    x,pb,ok=m.converge_ambient(name,25600,pb.dom,s['level'],d['x'],pb,c,f'seed {k}')
    S=m.quantities(pb,x)[0]; res[k]=x
    print(f"seed {k}: ambient sweep ok={ok}; change of S {S/s['S']-1:+.3e}; positive {m.positive(pb,x)}")
    m.state_line(pb,x,f'seed {k}')
    m.tight_check(pb,x,k)
print('largest node difference between the two',np.max(np.abs(res[1]-res[2])[:-1]))
# where the failed solve sits: rate R/M of the log variables at the start of the solve
pb0=m.Problem(name,s['n'],s['dom'],s['amb'],c)
_,w,nut,_=m.quantities(pb0,s['x'])
pb=m.Problem(name,25600,s['dom'],m.ambient_for(s['level'],w,nut),c)
x=m.transfer(pb0,s['x'],pb)
R=pb.residual(x); M=pb.mass(x)
M=np.asarray(M.diagonal() if hasattr(M,'diagonal') and np.ndim(M)==2 else M)
rate=np.where(M!=0,np.abs(R)/np.where(M==0,1,np.abs(M)),0)
for i in np.argsort(rate)[::-1][:5]:
    print('node',i//7,'var',m.NAMES[i%7],'eta',round(float(pb.eta[min(i//7,pb.n)]),4),'rate',f'{rate[i]:.1e}','ln value',round(float(x[i]),2))
Y=x[:(pb.n+1)*7].reshape(-1,7)
for node in (8420,8428,8433,15481,15669):
    print(node,'ln R11,R22,R33,omega',np.round(Y[node-2:node+3,2],2),np.round(Y[node-2:node+3,4],2))
```
