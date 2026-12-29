JUDGE REPORT  mode=DERIVATION  item=v10 gas of swirls, section 5j  commit=9fad2241e17afbc5ef3cf41f3d04a65e632788a4
Judge: Alfdis

VERDICT: UNSOUND (as a whole section). The expansion and statement 7 hold with limits; the sizes need a missing condition; one bullet is worded too widely; "What this opens" does not follow.

One sentence: the algebra is right, but the step from "meetings are a small share in a crowd assumed sparse" to "the sparse law has no meetings and no missing small number" is not derived.

PER ITEM
  A expansion and cross term          sound with limits
  B statement 7                       sound with limits (checked on a small system)
  C sizes and ratio f                 sound with limits (one condition missing, and it changes a stated order)
  D bullets                           1 sound with limits; 2 unsound as worded (sound if narrowed); 3 sound with limits
  E "What this opens"                 unsound
  F choices                           list incomplete

FINDINGS (most serious first). Line numbers are push/v10-gas-of-swirls/page.md unless said.

1. [decides, E] :123. "So the sparse law isn't about meetings at all ... That has no missing small number." Neither follows.
   a. Sparseness is the small number. Lines 112-118 give the ratio f and say "the share isn't fixed by anything on this page". E then assumes a sparse crowd. Nothing shows a flow is sparse.
   b. The ratio is a fixed-time, small-n scaling. Nothing shows it holds uniformly in time. A meeting rare per turnover can still set a population over many turnovers, which bullet 3 (:122) itself says for gases. In a molecular gas the collisions are rare and are nevertheless the law.
   c. With no meetings, a law of one swirl and its offspring is linear in the number: the flux n M1 is proportional to n, and the law itself does not fix n. In a wall flow the momentum balance could fix n, if S is the marginal one. Then f is an output, which may be of order one, against the assumption. In imposed homogeneous shear nothing named fixes it.
   d. "Leaves, on average, just one behind" is critical branching. With independent lines and nonzero scatter every line dies out (textbook, not re-derived here), and a finite population does too.
   e. Offspring are born where the parent is. They are neighbours, not Poisson strangers, so a small global f does not make their meetings rare. Which of their actions is "self" and which "meeting" depends on the cut.
   f. Obstacles named: the border and F<3 are right. F<3 also applies if the independent objects are whole families, since statement 1 takes any shapes. The blackboard relatives (theory_book/README.md section 3, bursts and growth without source) are fairly named. Not named: (b)-(e), and that a marginal mean shear is a relative of the closed line "edge of stability" (same table, D78, D83). It is a relative, not the same statement.
   Safest wording: "At a fixed time and small n, the leading flux of swirls started as strangers is the one-swirl flux. Guess, not derived: a sparse population could be kept up by single swirls replacing themselves. It is not shown that such a population exists, stays sparse, or has a number fixed without meetings."
   "Hint" can carry only that guess. It cannot carry "So" or "no missing small number".

2. [decides, D2] :121. "for the instant flux of weak swirls after a start as strangers" is too wide. Statement 7 covers the meeting part (n^2/2)B only. The one-swirl part of the same flux is larger by 1/f and needs one swirl's own higher averages, so it depends on shapes. The instant flux of weak swirls does not know pair averages only. "For all fixed times" means: fix t, then take the strength to zero; it is not uniform in t.
   Safest wording: "At each fixed time, the lowest-order meeting part of the flux of weak swirls started as strangers is fixed by the starting pair averages, the shear and the viscosity."
   The second half of the bullet (not version 2's equation; nothing on long times) is sound.

3. [limits, C] :118. "a swirl's action on itself, beside its flux from the shear alone, is of order e^2" needs the one-swirl third moment to give nothing, e.g. kinds that are equally likely with u and -u (Hill's vortex in random directions is). Zero mean alone does not give this. The term <u1 v2 + u2 v1> is then of relative order e. In my small system with zero-mean, not sign-symmetric kinds it is nonzero (+0.0054) while the meeting part at that order is zero. For such kinds meetings beside self-action go as f e, not f. Also absent from 5j's reason (:117): the third-order term, which is why it is harmless for meetings (it is one-swirl only).
   "Meetings f e^2" and "ratio f" are scalings with unknown shape factors, at fixed S t, with B finite and the self-action not cancelling.
   Safest wording: "For sign-symmetric kinds, at fixed S t, meetings beside self-action scale as the filled share, with a coefficient not computed."

4. [limits, D1] :120. "can't decide anything" is too strong. At small f the share is C f. C is not computed and could be large. A small-n statement does not say the share is small at any given f. What holds: "without C and the crowding of a real flow, a share at a chosen crowding decides nothing about real flow". Also 5i (:108) asks for meetings "beside the two alone", which includes the shear-alone flux; against the whole flux the share goes as f e^2. 5j answers the ratio to self-action.

5. [limits, D/stop line] :119-122. 5j says nothing explicit on the brief's stop line. My ruling: statement 7 neither meets it nor clears it. Every closure that is exact to that order gives the same term, so it cannot say whether the encounter law is or is not version 2 under another name (the page's own lab book, "Are swirls a gas of strangers?", What it taught, says this of first-order agreement). Whether version 2's closure in its current form reproduces this order with shear I did not check. The other leg, "a time or a size has to be put in" (brief.md; 5e adds "a distance or a size"), stays open: the crowding is fixed by nothing, and E's sparse law would need it small.

6. [limits, A] :112-115. The expansion is the cluster expansion of a functional of a Poisson set; it is correct formally: n M1 + (n^2/2) B with B the two-swirl cumulant. M1 and M are integrals over the observation place as well, and r is the separation at the start. Conditions not stated:
   - Cross term. In a shear-periodic box, if each swirl has no box-mean momentum at the start it has none later (du0/dt = -S v0, v0 = 0), so it vanishes exactly, for each pair, but swirls meet their copies and the limit of a large box is assumed. In unbounded space it is <I_u I_v>, I = integral of one swirl's velocity, which converges only conditionally (u ~ r^-3). It needs a stated order of integration and mean I = 0 at time t, not only at the start (a sphere with kinds invariant under a half turn about the span axis is enough).
   - "Zero mean" must mean that the one-swirl mean field integrates to zero; in a non-uniform flow, that n times it, integrated over places, is zero at every point.
   - Convergence of the integral over r, existence of the exact solution, and validity of the expansion at fixed t are assumed. I did not prove B converges.
   Safest wording: "In a periodic box, or in unbounded space with a stated order of integration, and at fixed t, the formal expansion at small n is ...".

7. [limits, B] :117. Statement 7 is right: the n^2 part of the fourth moment of a zero-mean Poisson field is the three products of pair averages, the linear propagator is fixed, and the disconnected pairing <u2><v2> drops in homogeneous flow. Small system (4 modes, non-normal linear part with damping, energy-keeping quadratic part):
     sign-symmetric kinds, e^4 coefficient:  B/2 = +2.909366, Gaussian = +2.909366
     zero mean, not symmetric:               B/2 = -12.126556, Gaussian = -12.126556
     mean not zero (control):                B/2 = -9.984, Gaussian = -12.207, and an e^3 meeting term 1.35 appears
     full nonlinear B/2/e^4 at e = 0.05, 0.025: 3.022, 2.938 -> 2.909 (error goes as e^2)
     exact Poisson sum, (<F> - n M1)/(n^2/2) at n = 0.2, 0.05, 0.0125: 0.02301, 0.02575, 0.02651 -> B = 0.02677
   The test checks the algebra and the need for zero mean. It has no places, so it says nothing on the spatial integrals of finding 6.
   Conditions: zero mean (above); "lowest order" = fourth order in the strength at fixed S t and fixed viscosity; any fixed time, not uniform; shear and viscosity allowed because they are linear; inhomogeneous flow needs zero mean at every point, the mean subtracted on both sides and the walls' condition on each piece (5j's set-up is uniform shear and claims no more). From fifth order on, meetings need one swirl's higher moments.

8. [minor, D3] :122. True of a molecular gas; for swirls it is an analogy, and "so the flux" is assumed. "In a gas of molecules" is what it may say.

9. [limits, F / rule 11] :125. The list was not extended for 5j. Not listed: unbounded uniform shear without walls or forcing; zero mean, and in what sense; sign symmetry (used silently, finding 3); the order of limits (fix time, then weak, then few), which decides the answer; the order of integration for the cross term; "beside self-action" as the measure, not beside the whole flux; flux at one time, not its history or the population; the self/meeting split made by the cut at the start; and in E, "leaves one behind" as what settles the shear, and sparseness itself. Nothing forces any of the E ones.

10. [minor] 5j has no script and Jorunn's own working is not in the repository apart from this write-up. It is labelled unjudged, and the lab book entry HINT.

WHAT THE RESULT MAY CLAIM
- Formally, at small n and fixed t, under the conditions of finding 6: -<uv> = n M1 + (n^2/2) B + O(n^3), and the plain cross term drops.
- The lowest-order meeting part equals the first nonlinear correction of a Gaussian field with the same starting pair averages (zero-mean Poisson start).
- For sign-symmetric kinds, meetings beside self-action scale as the filled share.
- A meeting test at a chosen crowding would not by itself say anything about real flow.

WHAT IT MAY NOT CLAIM
- That the instant flux of weak swirls depends on pair averages only.
- That meetings are small in any flow, or at long times.
- That a sparse law has no meetings, or has no missing small number.
- That the brief's stop line is met, or cleared.
- That the expansion holds in unbounded space without a stated order of integration.

NOT CHECKED
- Convergence of B and of the small-n expansion; long-time behaviour.
- The literature (Dubin, Woodcock & Marusic); sections 4, 5a-5h beyond what 5j leans on; round 1.
- No committed script belongs to 5j, so tools/verify_logs.py was not run.
- Sealed, scores, exam and CLOSED files were not opened.

MY COMPUTATION (python3, under a minute, one process; no committed data used)
```
import numpy as np, itertools
rng=np.random.default_rng(1)
N=4
L=np.array([[-.2,-1,0,0],[0,-.2,0,0],[0,0,-.3,-1],[0,0,0,-.3]])   # non-normal "shear" plus viscosity
T=rng.normal(size=(N,N,N)); T=(T+T.transpose(0,2,1))/2
# energy-keeping quadratic term
Q=(2*T - T.transpose(1,0,2) - T.transpose(2,1,0)); Q=(Q+Q.transpose(0,2,1))/2*0.4
assert abs(np.einsum('ijk,i,j,k',Q,*(3*[rng.normal(size=N)])))<1e-10
q=lambda a,b: np.einsum('ijk,...j,...k->...i',Q,a,b)
def rk(f,y,t=1.5,n=150):
    h=t/n
    for _ in range(n):
        k1=f(y);k2=f(y+h/2*k1);k3=f(y+h/2*k2);k4=f(y+h*k3); y=y+h/6*(k1+2*k2+2*k3+k4)
    return y
def terms(u0):            # u0 (m,N): F2,F3,F4 of F=u_0 u_1
    u0=np.atleast_2d(u0)
    def f(y):
        a,b,c=y[0],y[1],y[2]
        return np.stack([a@L.T, b@L.T+q(a,a), c@L.T+2*q(a,b)])
    a,b,c=rk(f,np.stack([u0,0*u0,0*u0]))
    x,z=0,1
    return (a[:,x]*a[:,z], a[:,x]*b[:,z]+b[:,x]*a[:,z], b[:,x]*b[:,z]+a[:,x]*c[:,z]+c[:,x]*a[:,z])
def full(u0): 
    u=rk(lambda y:y@L.T+q(y,y),np.atleast_2d(u0)); return u[:,0]*u[:,1]
def gauss(cov,fun):
    x,w=np.polynomial.hermite_e.hermegauss(4); w=w/w.sum()
    idx=list(itertools.product(range(4),repeat=N))
    X=np.array([[x[i] for i in I] for I in idx]); W=np.array([np.prod([w[i] for i in I]) for I in idx])
    return W@fun(X@np.linalg.cholesky(cov).T)
def meet(kinds,p,fun):
    m=len(p); pairs=np.array([kinds[i]+kinds[j] for i in range(m) for j in range(m)])
    ww=np.outer(p,p).ravel(); one=p@fun(kinds)
    return ww@fun(pairs)-2*one+fun(0*kinds[:1])[0], one
def run(name,kinds,p):
    cov=(p[:,None]*kinds).T@kinds
    print(name,'mean of kinds',np.round(np.abs(p@kinds).max(),12))
    for k,lab in enumerate(['F2','F3','F4']):
        fun=lambda u,k=k: terms(u)[k]
        B,one=meet(kinds,p,fun)
        print(f'  {lab}: one-swirl {one:+.6f}  B/2 {B/2:+.6f}  Gaussian(cov) {gauss(cov,fun):+.6f}')
    return cov
h=rng.normal(size=(5,N))*.7
sym=np.vstack([h,-h]); ps=np.ones(10)/10
run('sign-symmetric kinds',sym,ps)
z=rng.normal(size=(5,N))*.7; z-=z.mean(0); p5=np.ones(5)/5
cov=run('zero mean, not sign-symmetric',z,p5)
run('mean NOT zero',z+0.5,p5)
print('full nonlinear: B/2/e^4 vs Gaussian F4 (sym)')
G=gauss((ps[:,None]*sym).T@sym,lambda u:terms(u)[2])
for e in [.2,.1,.05,.025]:
    B,one=meet(e*sym,ps,full); print('  e',e,'B/2/e^4',B/2/e**4,'Gauss',G)
# exact Poisson expectation, symmetric pair of kinds: share of meetings in total
k2=np.vstack([h[0],-h[0],h[1],-h[1]]); p4=np.ones(4)/4
from math import exp,factorial
def pois(lam,e,fun,K=5):
    r=[range(K+1)]*4; C=list(itertools.product(*r))
    U=np.array([np.array(c)@(e*k2) for c in C]); W=np.array([np.prod([exp(-lam/4)*(lam/4)**n/factorial(n) for n in c]) for c in C])
    return W@fun(U)
e=.2
B,one=meet(e*k2,p4,full)
G4=gauss(np.eye(N)*0+(p4[:,None]*k2).T@k2+1e-12*np.eye(N),lambda u:terms(u)[2])
print('exact Poisson: (<F>-n M1)/(n^2/2) vs B')
for lam in [.2,.05,.0125]:
    print('  n',lam,(pois(lam,e,full)-lam*one)/(lam**2/2),'B',B)
```
