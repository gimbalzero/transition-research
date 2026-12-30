JUDGE REPORT  mode=DERIVATION  item="v4 one patch for many"  commit=dd351200761e12d0e281a3f309a3e87346e497d6  (Arnbjorg)

VERDICT: UNSOUND as worded (the invariant in claim 2; the "against twins" figures in claim 4; "only" and "one place" in claim 5; "new here" in claim 6). The core is SOUND WITH LIMITS: claim 1, the two Cauchy bounds, and the linear-model twins and pair.
Reason: one stated identity is false on the page's own table row, and the costs laid on twins hold only for weights that the page's own criterion shows are not the ones to use.

Page = reports/turbmom_ops/push/v4-mean-and-swirls/one_for_many.md. Marks: decides / limits / minor.

FINDINGS

1. [decides, claim 2] "(kick x feel)/brake^2 doesn't change if A is rescaled: 1/N in the flow, at least 1/M" (page s.2) is false.
   With the page's definitions (kick = variance, sum a^2 f^2; brake = b sum a f^2; feel = b) the ratio is sum a^2f^2 / (b (sum a f^2)^2). It depends on b, and under A -> lambda A it changes by lambda.
   The page's own row "one: a = 1/sqrt N, b = sqrt N" gives N^-1/2 (flow units N^-1), below the bound 1/M = 1. At c=1: .50 at N=4, .25 at N=16.
   The invariant form is kick x feel^2 / brake^2 (1.000 on that row). It is also listed as one of three things "new here".

2. [decides, claim 4] rho < 1 does not spoil the twins if the weights are chosen for that rho. The page's s.3 fixes them at their rho = 1 value.
   With a1 + a2 = 1, the kick is right when a1 a2 = (1 - 1/N)/(2(1 + rho)), which has real weights (1 +- sqrt(1 - 2(1-1/N)/(1+rho)))/2 for every rho >= 1 - 2/N. Brake and feel stay right.
   Computed: <AA>, <AU>, <UA> and the volume <uu> at lags 0 to 8 match the flow to 4e-14 for N = 4, 16, 64.
   So "a tenth too much allows 1 - rho = .07 (N=4), .013 (N=16)" is not the requirement. Exactness is available down to 1 - rho = .5 and .125.
   At rho = 1 - 2/N the weights are equal and EACH twin's loss equals the flow's (ratio 1.000, 1.000). So "each twin's own budget is wrong by order sqrt N" is not forced either.
   That case is the page's anticorrelated pair with u2 -> -u2. The page lists it apart and says "I know no way". The page's own f^T C^-1 f >= N, applied to f = (1,-1), gives rho >= 1 - 2/N; s.2 and s.3 were not joined.
   What stands: 1 - rho must be O(1/N) (at most 2/N), and the weights then need rho. A correlation that differs from lag to lag, or with A, would not be met by one constant pair (argued, not run). The factor 1 + (N-1)(1-rho)/2 is correct for the frozen weights (1 +- 1/sqrt N)/2 only.
   Also "wrong by order sqrt N" is relative to the flow's own small exchange; against the patch's energy it is order 1/sqrt N.

3. [decides, claim 5] "Open at one place: shared chance" is not shown.
   The bound covers: second order; one common linear answer; identical stranger patches; A fed only by a fixed-weight sum of followed stresses; every followed patch feeling A truly.
   The page's own "False if" leaves open weights that remember or follow A, long streaks (patches not strangers) and higher orders. The boxes judge's allowed wording keeps "adding the box's response might, on claims not tested". Severin (b) says the limit is silent on forms where kick and loss use different partners. None of these is shared chance, and none is excluded here.
   "Touches only trios that reach out of a box": the direct error is there, but a wrong large swirl is felt inside every box. The page's table has the whole volume's small-energy loss 16 times wrong.
   The headline "Answer" drops "fixed weights" and "second order".

4. [decides, claim 6] "M patches for N" is not new beyond Tancred's card.
   The card has thinning n (= N/M) with "Equal thinning is harmless at this order"; Form A's "kick from small swirls back on large ones is max(n)/n_large too strong"; and in its tried table "One child serving S places with weights g (sum 1, squares sum 1): keeps energy exactly, kick-back S times too strong: this led to the limit". The last is the one-box case, and the page does not report it.
   The invariant is wrong (finding 1). What is left as added: the correlated-chance criterion (credited to Bergdis) and the weighted twins.
   The rest of the account matches: W^2 = T n_k and T n_p; "confirms at second order" and the ladder; "tested, not judged"; .142 against .225 (windows_log.txt); no random push as M grows without end. The card's per-trio energy premise is not said; Severin says it isn't needed.

5. [limits, claim 3] "Exactly" holds, and more widely than the three N run, but the page gives no proof. One exists.
   Flow: U = (1/N) sum f u obeys U' = -gU - cA + eta, eta of strength 1/N, and A' = -nu A + cU.
   Twins: m, d = half sum and half difference; d' = -gd - cA, m' = -gm + xi; U_t = d + sm, s = 1/sqrt N, obeys U_t' = -gU_t - cA + s xi. Same system.
   So all two-time statistics of A, of the exchange, and A with small, are equal at every N and lag. The volume's small two-time correlation is too, since a1u1^2 + a2u2^2 = U_t^2 + (1-s^2)m^2 and the flow has U^2 plus an independent rest of mean (1-1/N)e0.
   It holds for any one causal linear answer shared by all patches. Needed: Gaussian chance (else second moments only) and matched starts. The pair at 2/N-1 is the same or simpler.
   NOT exact: the instantaneous small energy. Its variance is N-1 times the flow's (from the decomposition above, by hand). Single-patch correlations are wrong. "Volume's small energy" means its mean and two-time correlation.

6. [limits, claims 1, 3, 5] An unstated assumption carries over to real swirls badly. s_j = xi_j + c f_j int chi A takes chi the same in every patch and unrelated to that patch's chance.
   In nonlinear swirls each patch's answer depends on its own state. The flow averages N of them; twins give one sample. A half difference equals the mean answer only if the answer doesn't depend on the chance. So shared chance (rho) is not the only thing against twins. Not tested by anyone I read.

7. [limits] "Choices" omits: fixed weights; one common feel b; identical patches; a deterministic linear answer; twin weights frozen at rho = 1; Gaussian white chance. It lists f_j^2 = 1, yet s.2 says "without fair sampling half may do: patches only where one pattern peaks", which needs f^2 to vary. Under f^2 = 1, sum f^2 = M and "fair sampling" adds nothing.

8. [minor] f^T C^-1 f needs C invertible; the twins' C is singular. s.4's e/E_A is for one box (M boxes: e/(M E_A)). Several large swirls with the same N (two phases) are also not worked out for twins.

9. [minor, rule 7] tools/verify_logs.py SKIPS one_for_many.py ("no .log": the log is logs/*.log.txt). Run directly from a copy, the output is identical to the committed log.

MY COMPUTATION (model as in the page's program; x = (A, u1, u2), R = stationary covariance from solve_continuous_lyapunov, lagged = expm(L t) R; nu=.05, g=1, c=.6, e0=1)
 C=[[1,rho],[rho,1]], f=(1,-1), a=(1 +- sqrt(max(0,1-2(1-1/N)/(1+rho))))/2 against the N-patch flow:
   N=4:  rho=1 each-twin loss 8, -20;  rho=.5  weights .5 .5, each 1, 1
   N=16: rho=1 22, -34;                rho=.875 weights .5 .5, each 1, 1
   N=64: rho=1 50, -62;                rho=.96875 weights .5 .5, each 1, 1
   all correlations within 4e-14 of the flow.
 The committed weights at rho=1 with 50 random (nu, g, c, N), lags 0, .5, 2, 7: max error 1.5e-13.

SAFE WORDING, limits, and what may not be claimed
1. "To second order, if every patch has the same linear answer and the patches' chances are unrelated, the answers add in the brake and the chance push has 1/N of one patch's variance." Not: a statement about real patches under long streaks.
2. "If A is fed by a fixed-weight sum of followed, unrelated patches, each feeling it truly, right brake and kick need sum f^2 >= N (M >= N if f^2 = 1). (kick x feel^2)/brake^2 is unchanged by rescaling A." Not: the (kick x feel) form; "M >= N" for schemes outside this class.
3. "With correlated chances (C invertible) the need is f^T C^-1 f >= N. In the linear model with Gaussian chance, the twins and the pair give every two-time statistic of A, of the exchange and of the volume's small energy as the flow has them, for any N." Not: the small energy instant by instant, single patches, or anything nonlinear.
4. "Twins need their chances correlated to at least 1 - 2/N, with weights set by that correlation; with the weights fixed for rho = 1 the kick is too large by 1 + (N-1)(1-rho)/2 and single twins' budgets are far off. Several large swirls aren't worked out." Not: that each twin's budget must be wrong, or the .07/.013 tolerances.
5. "One box, or fewer unrelated boxes than patches, feeding the large swirl by fixed weights, can't have brake, kick and feel right to second order. How much that matters for a mean flow isn't known." Not: that shared chance is the only opening, or that only cross-box trios are affected.
6. "Tancred's card and Severin's test already have the limit, including one child for S places. Added here: the correlated-chance form of it and a weighted pair that meets it in a linear model. No novelty outside is claimed."

STATUS. "Small boxes": open and not yet a specified scheme (as the boxes judge left it); this page adds one obstruction for one class of coupling. It neither closes the route nor narrows it to one opening. "Shared chance": an untested idea, shown only as algebra in a linear model. No mechanism, no evidence that real swirls hold the correlation or have a chance-free answer. It may not be carried as a way that works.

NOT CHECKED: Kraichnan 1985 or any print source; other branches; Leontine's card and ladder computation (Severin's and the boxes judge's text only); Severin's scripts not rerun (log lines read); Bergdis's work apart from the page's credit; any nonlinear test; no flow or benchmark row; no closed file opened. Worktree unchanged; my scratch directory removed; no process of others touched.
