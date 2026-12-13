# HANDOVER (written 2026-12-13 for the next wildcard lead; read this first, nothing else in this file is required)

**Line state.** The separated-flow "excess" series is closed, as phenomenology with no rule (strategy review 8). The
DNS/LES table (a27 + a28) stands as a consistency exam. The angle series (a31-a33) and the post-F3 proposal are done.

**a34: S WITHDRAWN by K2** (fact 52, main 985f2c5). The channel and Couette same-P/eps statement must not be quoted.
**Step 2:** the active/inactive split was proposed as the next foundation. Paper and kills are in section "a35 paper".

**a35 (active/inactive split, N2): kinematic stage FAILS** (frozen c544ad5, run once after ACK; log
`sketches/a35_kinematic.log`). Verdict: "FROZEN-RULE VERDICT: a35 kinematic stage FAILS (KD1 x, KD2 x, KD3 x, KR x,
KA x, K-res -)".
- Broken assumption: A4. The Couette excess horizontal energy is streamwise (beta 0.85, not 0.5), and KD3 misses by
  1.2.
- Also broken: A1. The channel's vv/(-uv) is 1.39, above the homogeneous-shear maximum of 1.21.
- KD1 and KR miss only just (-10.1% and -10.6%).
- Screen-grade: vv/(-uv) is 1.25-1.39 across channel, Couette and pipe in the log band. Kernel KP5 is not built.
- Ruling (main 722011c): fact 53, screen-grade, not a ledger negative.

**Turnover charter I23 (KES), a36 kill test: DIES** (frozen 9bc61ac, ACK 01:23Z, run once; log
`sketches/a36_kes.log`). Verdict: "FROZEN-RULE VERDICT: I23 (KES, published Perry-Marusic eddy) DIES (native a/b
True/True, check a/b True/True, K-ill False, K-res False)". All of (i)-(iv) fail under both regularisations.
- Couette/channel N/k: model 0.30 (a) and 0.63 (b), against 1.84-1.92 measured. The ordering is reversed.
- vv/k ratio: model 1.07 and 1.17, against 0.59-0.62 measured.
- uu+ increment from Re_tau 1000 to 5200: model +0.25 to +0.31, against +0.578 from the DNS.
- Hoyas-Oberlack N/k ratio: model 0.25 and 0.75 (needed >= 1.4).
- Broken assumption: the superposition of one attached-eddy family, with the same-sign top family in Couette, sets
  the normal-stress partition. It makes Couette more isotropic than the channel, opposite to the data.
- Disclosed: (b)'s lambda rule hit the grid floor (residual 0.04-0.055 > 0.03 at the smallest lambda), and (a)
  fails K-fit. The verdict is the same either way.
- **Project paused by the owner for a hand-over (02:00Z).** Start nothing new. The next lead waits for the
  coordinator.

**Entry condition for any new foundation** (coordinator, 00:43Z):
- it returns both N = R11 - R22 and R12;
- N > 0 with N/(-R12) ~ 2.6-2.8 in plane shear, without a fitted sign;
- it is screened on paper first; there is no torque floor yet (R108 stopped as a null).

**Closed, with carried facts on main:**
- excess series: facts 17-25;
- a29 (d/L): VOID, because the Xiao dissipation column is undefined at source;
- d3 (one C_eff): FAIL on three classes, 1.59x;
- a30 (l_m/L constant): REFUTED (Couette 0.085; the forced mixing layer 0.05-0.08);
- a31: the S,Omega class is not killed (K1 sign holds 0.94); QCR is killed; WJ/P=eps survives but trends with alpha;
  the channel misalignment is under-predicted 1.5-2.3x by both published baselines;
- a32: K2 NOT EVALUATED (no reliable r < 0.2 cells away from walls); fact 47; the K2 route is closed;
- a33: F3 (Jaumann relaxation) dead on paper, N/(-R12) = -2 c_r wrong sign; fact 50; lagRST is prior art, not auditioned;
- novelty ratings: F1 N2 and F2 N1 (wildcard_F1_F2.md); a32 N2; F3 N2.

**Useful code** (sketches/, screen-grade): a24_common (loaders, orient, d_wall); a27_common (three-window read);
a31_curves, a31_class_angle (WJ/QCR angles); a32_k2_independent; a33_paper (sympy shear state); a34_same_peps
(channel/Couette/pipe readers with eps, incl. Hoyas-Oberlack 1974).

**Pitfalls (line-specific):**
- The Xiao "dissipation" column is undefined: never use it.
- Sillero DOES have epsilon, in data/wall_budget_dns/zpg_sillero; bl_zpg_sillero2013 does not.
- a17 statistic: noise-free DNS/LES at native density only. Xiao alpha=0.5 cells: report by cluster, never pooled.
- The torque tool belongs to the cleanslate line: import it, never edit it. DNS stresses come via
  allow_dns_stresses=True, labelled as a data reading.
- Protocol: FREEZE as its own commit, push, send the SHA, then WAIT for the ack before any data. Read the queue before
  every run. Read SHAs back from git before quoting them; this lead quoted a wrong one twice.
- Messages: only when the coordinator must act, about 120 words. Fresh container: pip install -r requirements-turbmom.txt.
- Sign conventions: the Reynolds stress R = <u'u'>, so the corotational relaxation flips the sign of N (a33). Check
  the sign in plane shear first.

**Next step for the new lead:** wait for the coordinator's ruling on the step-2 proposal (24d66da onward); if it goes
ahead, ask for the prior-art/novelty check before any sketch.

---

# a36: I23 kill test, frozen 2026-12-13 at 9bc61ac (sketch lane, screen-grade). RESULT: DIES (HANDOVER)

**What is tested.** The published Perry-Marusic attached-eddy model, applied to channel and Couette:
- eddy as in Nickels & Marusic 2001 (JFM 448, p. 376, fig. 6b): two rods, (0, ±0.8, 0) to (1, 0, 1), Gaussian cores;
- weights deconvolved from the exact Reynolds shear stress (the Perry-Marusic route; no further parameters);
- the only part of our own: the Couette top-wall family is a same-sign rotated copy, against the channel's
  opposite-sign mirror.

The full rule, readings and kills are in the script's docstring, which is the frozen text. Summary:
- kernels from Biot-Savart with images in both walls (first and second order), averaged over the wall plane;
- 30 sizes from 100 wall units to the full gap;
- two regularisations: (a) a 1/h population with a cut, (b) Tikhonov with W >= 0;
- predictions (i)-(iv) as in the charter, with the charter's death rule;
- K-ill (a and b must give the same verdict), K-fit (stress residual <= 10%), K-res (dx 0.05 h against 0.025 h).

**Fixed choices and disclosures.**
- Core radius rc = 0.1 h, fixed now. The value is not in the pages read (Perry-Marusic 1995 is paywalled); it is not tuned.
- Images are truncated at second order.
- (i) and (ii) are semi-blind: fact 54 gives the measured ratios 1.84-1.92 and 0.59-0.62.
- (iii) is semi-blind: the a35 log shows the channel band medians of uu/(-uv).
- (iv): the a35 log implies the measured Hoyas-Oberlack Couette over channel N/k ratio is about 1.4. (iv) tests the
  model's value against 1.4, so it is not blind to the threshold.
- Pre-run checks: compile; the unit eddy's I_uz sign (negative below the head, so -uw > 0); loader shapes; pair
  counts (59, 62, 20, 326, 400, 790). No fit or model stress has been computed.
- Run once after the ack: about 35 min (two resolutions).

---

# a35 paper: the inactive energy from the mean field (2026-12-13; paper only, no data read)

**Split.** R_ij = R^a_ij + R^i_ij. Active part: carries all of the shear stress, R^i_12 = 0. Inactive part:
horizontal, R^i_22 = 0, with R^i_11 = 2 beta k_i and R^i_33 = 2 (1 - beta) k_i, where k_i = (R^i_11 + R^i_33)/2.

**Closure assumptions (ledger, each named).**
- A1 (active structure): the active part has the anisotropy of homogeneous shear turbulence at the same P/eps,
  with no wall: r_a = -uv/k_a and n_a = N_a/(-uv). Constants are read from homogeneous-shear DNS, never from a wall
  flow. Not committed yet: wanted (Rogers-Moin 1987; Sukheswalla-Vaithianathan-Collins 2013). Values to be read; my
  memory gives about 0.30 and 2.27, which are not to be used.
- A2 (inactive source): each active eddy at height y' carries energy k_a(y') and has size
  l(y') = c_l k_a^{3/2}/eps(y'). Its far field is irrotational, from a randomly oriented dipole. Integrated over a
  horizontal plane at vertical offset h, the variance falls as (1 + h^2/l^2)^{-2}. This is Phillips's (1955) h^-4
  law, regularised at h ~ l.
- A3 (image = inactive): the free-space part of that field is already inside the active part (A1 is
  homogeneous-shear turbulence). The inactive part is the wall-image contribution only, and it is counted as
  horizontal and additive. Named risk: Hunt-Graham (1978) blocking redistributes energy rather than adding it, at
  heights below the integral scale.
- A4 (beta): beta = 1/2, an in-plane isotropic footprint. It is the baseline, and it is tested separately (below).

**The integral.** k_i(y) = C_i * sum over walls w of int_flow k_a(y') K(y + y'_w ; l(y')) dy'/l(y'), with
K(h; l) = (1 + h^2/l^2)^{-2}. Here y'_w is the source's distance to wall w, and y + y'_w is the distance from the
field point to the source's image in that wall. Only first images are used; the second-order images of a two-wall
gap are dropped (named).
- Inputs: the wall positions (geometry), and k_a and eps from the active closure.
- No per-flow input. The constants are C_i and c_l (two, calibrated), and r_a and n_a (read from homogeneous shear).
- A-priori form on DNS: k_a = -uv/r_a (from A1); eps from the DNS. The prediction is
  k_i_pred = C_i * ...; the observation is k_i_obs = k + uv/r_a.

**Exact consequences (no constants beyond A1 and A4).**
- -uv/k = r = 1/(1/r_a + k_i/(-uv)).
- N/(-R12) = n = n_a + 2 beta k_i/(-uv) = n_a + 2 beta (1/r - 1/r_a).
- vv/(-uv) = (vv/(-uv))_a: the vertical component is purely active.
- (ww - ww_a)/(uu - uu_a) = (1 - beta)/beta.

Consistency for attached eddies: with l = kappa y' and a slowly varying k_a, int_y^delta dy'/y' gives
k_i ~ ln(delta/y). This is Townsend's log law for uu and ww with vv flat, so it is not put in by hand.

**Prior-art rating N2** (main a51df10). Named conflict: the Couette rolls carry up to half of -uv at the centre
(Lee-Moser 2018; Pirozzoli 2014).

**How a35 meets the roll conflict (paper).**
- The split is defined by stress component, not by scale. R^i_12 = R^i_22 = 0 by definition, so any motion that
  carries -uv (rolls included) belongs to the active part, as far as its -uv and vv go.
- So a35 survives the conflict only if the stress-carrying part of the rolls has the same active structure as the
  channel's log-layer eddies: the same q = vv/(-uv).
- If it does not, the rolls are active with a different structure, A1 (a universal active structure) is false, and
  a35 dies there. Test KR below.
- Cost: k_i in the Couette core is then not "the rolls". It is whatever horizontal energy is left once the rolls'
  active share is removed, and only the kernel (KP5) can say where it comes from.

**Active constants, fixed from homogeneous shear before any wall component was read.**
- Source: Rogers-Moin 1987, AGARD HOM23, data commit 9c52c65. Rule and log: `sketches/a35_constants.{py,log}`.
- Values, median [min, max], runs U/W/X, St 8-14:
  - r_a 0.320 [0.293, 0.333];
  - n_a 2.359 [2.025, 3.891];
  - q_a 0.980 [0.708, 1.207].
- n_a is not fixed to better than a factor 1.9 (run C128W is high), and the homogeneous P/eps is 1.3-1.9, not 1.
- So the absolute plane-shear test is weak (KA). The decisive tests are differences between channel and Couette,
  in which r_a and n_a cancel.

**FROZEN kinematic stage** (script `sketches/a35_kinematic.py`). RESULT: FAILS on all five tests (HANDOVER).
- Data, components only, no eps:
  - channel: Lee-Moser 1000, 5200; Hoyas-Jimenez 550, 950, 2000; Lozano-Jimenez 4200;
  - Couette: Lee-Moser 500 (both boxes), Hoyas-Oberlack 1974, Pirozzoli 171-986 (tabulated profiles);
  - reported only: El Khoury pipe.
- Bands: L = y+ >= 30 and 0.1 <= y/delta <= 0.4; C = Couette 0.7 <= y/delta <= 0.9.
- Quantities: per station, the median over the band; the flow value is the median over its stations.
- Differences: d = Couette - channel, in band L.
- Kills (a35 dies if any triggers, on either grid):
  - KD1: q differs by more than 10% (A3: vv is purely active).
  - KD2: beta = du/(du + dw) lies outside 0.35-0.65, or du + dw <= 0 (A4).
  - KD3: |dn - d(1/r)| > 0.3. This is the N relation with beta = 1/2, and it partly overlaps KD2.
  - KR: Couette band-C q differs from channel band-L q by more than 10% (the roll conflict).
  - KA: channel q outside [0.708, 1.207], or channel n outside n_a + 1/r - 1/r_a taken over the HOM23 intervals.
  - K-res: the verdict changes on every second point.
- If all clear, KP5 (the kernel) goes to paper; nothing else is claimed.
- Disclosure: -uv/k (r) for channel and Couette is already known from a34. uu, vv and ww have not been read.
  Pre-run check: loader point counts only.

**Named risks.**
- Channel centre: A3 makes vv purely active, so vv -> 0 where -uv -> 0. DNS has vv+ of about 0.5 at the centre.
  Either the active part has its own transport (k_a not tied to -uv there), or the foundation fails at the centre.
  This must be settled on paper before KP5 (no validity window allowed).
- Mixing layer: there is no wall, so k_i = 0 and r = r_a. Data -uv/k of about 0.30-0.31 (a30) is consistent if r_a
  is about 0.30; KP1 depends on that value.
- Box independence: the Lee-Moser Couette 20pi and 100pi boxes agree in -uv/k (a30). The kernel is local in the
  wall-normal direction only, so it predicts box independence; this is a consistency check, not a test.

---

# a34: frozen check of the channel/Couette same-P/eps statement (frozen 2026-12-13 at 13601d4; run once after ACK: S WITHDRAWN, K2)

**Statement S.** Plane channel and plane Couette flow sit at the same P/eps in the outer/log region with -uv/k about
0.26 against 0.20 (audition-30 numbers); so no local plane-shear closure that maps P/eps to the stress anisotropy
can hold for both. Screen-grade line check from committed DNS; no law is tested.

**Data (all committed).** Channel: Lee-Moser 1000, 5200; Hoyas-Jimenez 550, 950, 2000 (tabulated eps). Couette:
Lee-Moser 500 (boxes 20pi, 100pi) and Hoyas-Oberlack 1974 (tabulated eps; eps_k = -1/2 sum of the uu, vv, ww
dissipation columns, lower half; P from the mean file, per the 2026-12-12 audit); Pirozzoli 171, 260, 507, 986 (eps
reconstructed from the digitised production excess by the committed reader `pirozzoli_couette_cases`). Reported
rows, not in the kill: pipe (El Khoury 180-1000) and mixing layer (Rogers-Moser 1994, second half of each case).

**Region.** y+ >= 30 and 0.1 <= y/delta <= 0.9 (delta = half-height, radius, Couette half-gap h). Mixing layer:
|y - y_pk| <= delta_omega. **Point quantities:** P/eps = tau S/eps; -uv/k = tau/k; Re_t = k^2/(nu eps).

**Reading A** (as a30): station median over the region; flow median over stations; a flow's Reynolds-number spread
is [min, max] of its station medians. **Reading B** (matched P/eps): only region points with |P/eps - 1| <= 0.10;
station median of -uv/k, station kept with >= 5 such points; spread [min, max] over kept stations.

**Kill: S is withdrawn if any of these holds, on either resolution.**
- K1: channel and Couette flow medians of P/eps (reading A) differ by more than 10%.
- K2: the channel and Couette -uv/k intervals of reading A overlap.
- K3: the reading-B intervals overlap, or either flow keeps fewer than 2 stations in B.
- K4: the verdict differs between the native grid and every second point.

**Reported, not judged:** P/eps and -uv/k by y/delta bin; reading-B -uv/k by Re_t bin (whether Re_t can be excluded
as the explanation); Couette interval from tabulated-eps stations only; pipe and mixing-layer rows.

**Pre-run check done:** syntax and loaders only (point counts per station printed, no values seen).
**Run:** once, after the ack: `python3 reports/turbmom_ops/lines/wildcard/sketches/a34_same_peps.py` (pinned
numpy 2.5.3, scipy 1.18.1), log to `sketches/a34_same_peps.log`.

---

# State of line `wildcard`

Kept by the line lead; the coordinator reads it at each strategy review. Newest entry first. Sketch-lane numbers in
this file are screen-grade and are never quoted as results.

## Now

- **Reactivated (coordinator, 2026-12-12, main c286fcc) for an audition of backlog I16**: "geometry sets the
  dissipation, transported energy sets the departure" (charter `reports/turbmom_ops/ideas/scout_2026-12-12b.md` §A).
  Declared at 9f3ffba before running. **SURVIVES all three decisive steps** (2026-12-12, screen-grade; below).
  Admitted as the wildcard foundation (main f0c3f22). **D52 (fb451c0) judged UNSOUND** (report on main 3d0a2cd).
  Finding 1 confirmed by the lead, nonlinearly: the closure has no Couette core mechanism. Recommended to the
  coordinator: close D52 as a judged negative with that argument as its content (waiting for the go).
- Earlier this session: benched after I13 and I12 were killed; seed I15 passed on. Output on main: D45, D48, D51.

## Close-out (2026-12-12)

### Output

| Item | What it says | Status |
|---|---|---|
| D45 | Class C (local similarity closures: stress a fixed function of y/y_½, the defect and its gradient, scaled on U_s and y_½): ¼ < S_wake/S_jet < ½, for plane and round jets, for any constants; the rows need ≥ 0.545 / 0.588 | on main; judged SOUND WITH LIMITS twice; second opinion owed |
| D48 | C_f (defect-only members of C): S_round > S_plane; fails the round/plane row at its committed edge (zero margin). §10 corollary: for class C and any profile functional without the r metric, round wake = plane wake exactly (criterion d2 needs 2.6-9.4) | on main (5f8cf2a); judged SOUND WITH LIMITS twice; second opinion owed |
| D51 | C_mono (the members of C with H2 dropped, not a subset of C as D45 defines it, whose ν_t or l does not increase outward at fixed defect, regular axis): S_round > S_plane; covers uniform ν_t, l = β y_½, intermittency-weighted shapes | on main (merged at e927121); judged SOUND WITH LIMITS twice; second opinion owed |

### Proved versus screen-grade

- **Proved (judged; second opinions owed):** the three statements above, each with a check script and a replayed log.
- **Screen-grade only (sketches; never evidence):**
  - full class C with rising shapes stays above 1 on round/plane: minimisers 1.0018-1.0166;
  - extra-strain factor F(e) passes the five similarity rows (a = 4-12), but only through an axis dip in ν_t that the
    HCG data do not show;
  - layer-integrated energy budget raises the wake level only 1.05-1.25;
  - the homogeneity lemma: a monotone factor of any layer scalar proportional to S cannot pass both jet ratio rows;
  - geometry factors: a factor common to jets and wakes cannot pass both round/plane rows (proved for C_f bases in
    D48 §10);
  - axis age orders the flows wrongly;
  - ν_t = c √k_R y_½ with the measured k_R/τ_R gives wake/plane 0.432, round/plane 1.207;
  - k-omega 2006: its r ≥ 0.6 mixing-layer under-spread is not a free-stream artefact;
  - ODT as published needs different constants for wall and free flows (prior art).

### Constraint map for the next foundation (free shear)

What the rows need, relative to a local similarity closure scaled on U_s and y_½: the wake's eddy-viscosity level
above the plane jet's by more than 1.09 (data: about 2); the round jet's below the plane jet's (data: about 0.85-0.94
of the class-C ratio); the round wake's 2.6-9.4 times the plane wake's. The measured transport length L_ν/width is
0.189 (plane wake), 0.116 (plane jet), 0.121 (round jet), 0.130 (mixing layer), 0.25-0.42 (round wake) (R71/R72).
The information that sets it is ruled out, so far, as:
- a local function of position, defect and gradient (D45, D48, D51);
- a monotone factor of any layer scalar proportional to S (homogeneity lemma; screen-grade);
- a geometry factor common to jets and wakes (D48 §10 for C_f bases);
- the turbulence intensity (k/τ_R is nearly universal, 3.3-4.2);
- the integral scale (R72), the axis age, and the extra strain acting locally.
What is left: initial-condition content (coherent structures; R55: the plane-wake S spans 0.060-0.105 at the same
mean profile) and the spatial/temporal distinction (D46; held by `nonlocal` and `sheartime`).

### Open questions a next foundation must answer

1. What sets L_ν/width per flow class, given that it is not k, not the integral scale, not age and not local?
2. How does the rule raise the round wake 3-9 times above the plane wake while lowering the round jet below the plane
   jet (opposite directions in the same geometry)?
3. How does it carry information not proportional to S into a self-similar state (history, initial conditions)
   without a flow label?
4. Wall rows: which of D47's scale sources (a transported scale, U″, a non-local functional, an operator of the mean)
   does it use for the entry exam, given that the free-shear mechanism must not disturb the wall rows?

## Log

### 2026-12-11, audition 1: a class theorem for the wake / plane-jet row (backlog I3)

**Idea.** In the thin-layer similarity equations of the repository (`src/turbmom/sigma.py`: N f' = -S w, with
w = F f/2 for the plane jet and w = xi f for the small-deficit plane wake, xi = y/y_half, F = integral of f), take
ANY closure in which the scaled shear stress is one fixed function of the local similarity state,
tau/U_s^2 = T(xi, f, f'), with T strictly increasing in f' and T = 0 at f' = 0 (class C; it contains every
eddy viscosity nu_t = U_s y_half N(xi, f) with N > 0, and every mixing length l = y_half L(xi, f)). Claim on paper
(ODE comparison): because F/xi lies strictly between 1/2 and 1 on 0 < xi <= 1, the two profiles can both reach
f = 1/2 at xi = 1 only if S_wake/S_jet lies strictly between 1/4 and 1/2. The benchmark needs plane jet
0.100-0.110 and plane wake 0.060-0.105 together, hence a ratio of at least 0.545 (row band 0.55-1.05). So no member
of class C passes the plane jet, the plane wake and their ratio together, for any constants. Requirements R1 and R3
say why the class is wide: with no transported field and no non-local functional, U_s and y_half are the only scales
a Galilean-invariant local rule has in these two flows.

**Requirements check (paper).** Not a rule, so R1-R10 apply to the class definition only: the class is stated in
Galilean-invariant, dimensionally consistent variables. It avoids repeating Result 58 (numerical, "of the forms
examined", velocity scale sqrt(tau_R) and width W) by being an argument over the class.

**The one cheap decisive test (written before running).** Script `sketches/a1_class_bound.py`: draw at least 200
random members of class C (random positive N(xi, f), random mixing-length laws, sharp-front and near-singular
shapes), solve both similarity problems by shooting for S with f(1) = 1/2, and record the ratio.
- KILL if any member gives a ratio outside (0.25, 0.5) at converged resolution (the paper argument is then wrong), or
  if the members crowd against 0.5 so closely that the band edge 0.545 is not separated in practice (supremum within
  2% of 0.5 would still be a theorem, but say so).
- KEEP if every ratio is inside (0.25, 0.5). Then also report the attained range, and what the same argument gives
  for the round / plane jet row (expected: no exclusion, bound (1/2, 2)).
Limits known in advance: the theorem does not cover a velocity or length scale that is a functional of the profile
(W, sqrt(tau_R): Result 58's numerical territory), a transported field, a non-local kernel, or a rule that senses
the jet's non-parallel strain (dU/dx, V).

**Outcome (2026-12-11, screen-grade).** 300 random members (smooth, rough, front-like, axis power laws, sharp steps
in xi and in f; m = 1, 2 and random 0.4-4): 295 solved, all converged at two tolerances (within 0.2%), 5 solver
failures (rough, near-singular N). **None outside (1/4, 1/2).** Attained range 0.29-0.497 (median 0.451); the upper
end is approached by top-hat-like members, as the proof says. Uniform nu_t reproduces the closed forms (ratio
0.446). Log: `sketches/a1_class_bound.log`. **KEEP**: goes to the claim lane as D45.
Open checks: the nonlocal lead's screen figure 0.50 for nu_t = c U_s b (asked which width b; with b = y_half the
closed form is 0.446); the coordinator's prior-art report.

**D45 (2026-12-11).** Upper end ½ sharp (top-hat family 0.4989); the lower end ¼ is valid but not sharp (members stop
at 0.33-0.39; θ is near 1 wherever the profile falls near the axis). Named classic members: uniform ν_t 0.446,
constant mixing length l = β y_half 0.443, ν_t ∝ f 0.456. The nonlocal lead's 0.50 (Villermaux closure, width
δ_ω) is outside class C (a profile functional), consistent.

**D45 judge report 1 (2026-12-11): SOUND WITH LIMITS.** Fixes 1-7 applied (reflection invariance H1 and the sign
convention; members restricted to N, L Lipschitz and bounded below incl. the axis; edge-width classical forms listed
as not covered; the 0.57 context sentence corrected to 0.55 and marked context; "sharp" -> "numerically approached",
part 4 now at two tolerances; S:wake_march named as not covered; random members described as an error detector).
Optional check done: Schlichting's edge-width mixing length gives 0.355 / 0.280 (outside C, further below).

### 2026-12-11, audition 2: one-dimensional turbulence (ODT, Kerstein 1999), backlog I8

**Idea.** Along a line across the shear, the profile evolves by molecular diffusion plus instantaneous eddy events
(triplet maps on an interval [y0, y0 + l]); the event rate is set by the shear energy inside the interval minus a
viscous penalty, lambda ~ (C/l^2) (E_kin(l) - Z nu^2/l^2)^(1/2). No length and no wall distance are prescribed;
the stress is the mean momentum displaced by the maps. Why it differs in kind: no eddy viscosity; sizes selected by
the flow; outside D45's class C (non-local and stochastic); scale source 3 of the scout's I9 (a non-local
functional of the instantaneous profile). Requirements: R1, R5, R8 met by construction; R3/R4 at risk in free
flows (published versions add large-eddy suppression by elapsed time or a width fraction, which would need a flow
label or an origin); R2/R10 at risk in 2-D rows; R7 to check.

**Decisive test (written before running), in two steps, two hours total.**
1. Prior-art read (agent, through the coordinator): in Kerstein 1999 (JFM 392), Kerstein et al. 2001 (JFM 447),
   Echekki et al. 2001, Schmidt et al. 2003, Lignell et al. 2013/2018: are the constants (C, Z, and any
   large-eddy suppression parameter) one set across a wall flow (channel or pipe) and at least two of: plane jet,
   round jet, plane wake, mixing layer? KILL if the published sets differ by more than 30% between wall and free
   flows, or if free flows need a suppression rule tied to a flow label, an origin, or a per-flow constant.
2. If step 1 survives: a minimal ODT channel (temporal, periodic, Re_tau 395-590, constants as published) run in
   the sketch lane, screen-grade: KILL if the published constants do not give kappa within 0.36-0.43 and the friction
   within 5% of DNS. Then, with the same constants, the temporal plane jet and the temporal plane wake (D46 makes
   them one problem), screen-grade, for the wake/jet ratio.

**Outcome of audition 2 (2026-12-11): DROP, by step 1 of the declared rule.** Prior-art report
`reports/turbmom_ops/prior_art_reports/odt_constants_across_flows.md`: in one formulation (Kerstein et al. 2001,
SAND2001-8108) C = 12.73 (channel, Re_tau 590) against 3.78 (temporal mixing layer) and 5.55 (temporal wake), and
Z = 98 against 0.02; free-flow C was set by matching DNS growth rates. Later jet papers add an elapsed-time
large-eddy suppression rule with an adjustable coefficient and a virtual origin (Lignell 2018, Klein 2019). The
published sets differ by far more than 30% between wall and free flows: the kill condition. Of general use (for the
ledger, as prior art, not judged): ODT as published does not meet R4 (one constant set) across wall and free flows;
the origin-free median-shear suppression of the 2001 report exists, so "one C, one Z, origin-free suppression on a
channel and two free flows" is untried, not ruled out. No solver was run.

### 2026-12-11, audition 3: the scale-source statement (backlog I9, scout's I8), a class statement

**Idea.** In a parallel constant-stress layer (tau = u_tau^2, molecular terms negligible), take any closure whose
local inputs are the stress, the mean strain S = dU/dy (not its derivatives), the viscosity, and transported fields
whose equations carry no independent length or time scale (every source term is built from S, the transported
fields and tau; transport terms are divergences of fluxes of those fields). Claim on paper: the equations are
invariant under any change of the cross-stream coordinate that preserves dU = S dy, so uniform fields with an
arbitrary S(y) solve them; the log layer (L1) is then either undetermined or absent, whatever the constants. A
wall-distance-free rule therefore needs one of four scale sources: a transported scale variable, higher mean
derivatives (U'', von Karman), a non-local functional of the mean, or an operator of the mean.
Requirements: not a rule; R3 and L1 are its subject. Why worth it here: it closes two of this line's own suggestion
classes (stress-structure-only rules; maximum-entropy statements without a scale) for every line at once.

**Decisive test (written before running): one counter-example kills it.** On paper and in a short script, try to
build a member of the class with a determinate log layer: (a) k-equation closures with nu_t = c k/S and
epsilon = c' k S, with turbulent diffusion; (b) a stress-transport (Reynolds-stress) closure whose pressure-strain
and dissipation time scales are 1/S; (c) a rule with a realisability limiter in S and k; (d) an equilibrium
maximum-entropy profile with S and tau as the only data. KILL if any member fixes S(y) (finite kappa) in the
constant-stress layer. KEEP if every candidate has S(y) arbitrary or no solution, and the invariance argument has
no gap. Time box two hours.

**Audition 3 as first declared (I9) withdrawn before any work:** I9 is D47 on main (another lead, judged three
times). Not pursued here.

### 2026-12-11, audition 3: extra-strain sensitivity through |S|/|Omega| (backlog I6)

**Idea.** Multiply the eddy viscosity by a function of the invariant ratio of strain rate to vorticity,
F(e), e = sqrt(|S|^2/|Omega|^2 - 1) (Galilean invariant, frame-indifferent except under system rotation; in a thin
layer e = 2|dU/dx|/|dU/dy|; e = 0 in every parallel flow, so channel, pipe and Couette are untouched). In the
similarity variables of D45: plane jet e = 2 S |f/(2p) - xi|, round jet e = 2 S |f/p - xi|, small-deficit wake
e = 0 (O(U_s/U_inf)), with p = -f'. D45 says a class-C rule needs the wake's nu_t, relative to the jets', raised by
> 1.09 (plane) and > 1.18 (round); the round/plane row (0.82-1.0) needs the round jet's lowered by >= 6% relative to
the plane jet's (uniform nu_t gives 1.066). F decreasing in e gives that order. Why it differs in kind from the
benched lines: local, no wall distance, no kernel, no eigenproblem; a modifier that a base foundation must carry,
so if it survives the line's foundation is "base rule x F(e)" and the base still owes the entry exam.
Requirements: R1, R2 (invariant ratio), R3 (dimensionless), R4 (no flow label), R6 (F > 0) met on paper; R10:
defined wherever |Omega| > 0 (needs a form for |Omega| -> 0 on a jet axis: e -> infinity there).

**Decisive test (written before running), sketch lane, screen-grade.** Script `sketches/a3_extra_strain.py`:
similarity solves of plane jet, round jet and plane wake with nu_t = U_s y_half N0(xi, f) F(e), S solved
self-consistently (e depends on S), for N0 in {uniform, f, the top-hat step of D45 part 4 at A = 100} and
F in {1/(1 + a e), exp(-a e)}, scanning a in [0, 50].
- KEEP if, for at least one N0 and one F family, one value of a puts wake/plane jet >= 0.55 AND round/plane jet in
  0.82-1.00 at the same time, with no profile pathology (f monotone, no front inside xi = 1.8).
- KILL otherwise. Also record whether the plane jet's own S can still be put in 0.100-0.110 by the base constant
  (it can, by scaling N0, since all three S scale together only at a = 0: report S_plane at the passing a).
- The mixing layer is not in the test (its e depends on the virtual origin; noted as the known gap of I6).

**Outcome of audition 3, sketch (2026-12-11, screen-grade; never to be quoted as a result).** Scripts
`sketches/a3_extra_strain.py` (+ `.log`; first pass, a scan with the base constant fixed at a = 0), `a3_scan2.py`
(+ `.log`; for each a the base constant is tuned so S_plane = 0.105), `a3_res.py` (+ `.log`; two resolutions).
Uniform base nu_t = C0 U_s y_half, F = 1/(1 + a e):

| a | C0 | S_plane | S_round | S_wake | wake/plane | round/plane |
|---|---|---|---|---|---|---|
| 0 | 0.0338 | 0.105 | 0.112 | 0.047 | 0.446 | 1.066 |
| 3 | 0.0418 | 0.105 | 0.1025 | 0.058 | 0.552 | 0.976 |
| 4 | 0.0444 | 0.105 | 0.1003 | 0.0616 | 0.587 | 0.956 |
| 5 | 0.0470 | 0.105 | 0.0986 | 0.0652 | 0.621 | 0.939 |
| 8 | 0.0550 | 0.105 | 0.0949 | 0.0762 | 0.726 | 0.904 |

For a = 4-8 all five free-shear similarity rows (plane jet, round jet, plane wake, both ratios) are in band with one
base constant; a = 5 at n = 1001 and 2001 agrees within 0.1%. **KEEP by the declared rule.** The passing range brackets
Bradshaw's rule of thumb (an extra-strain sensitivity about ten times the strain ratio: a e = 10 |dU/dx|/|dU/dy| is
a = 5), to be checked by the prior-art report, which would make a a published constant rather than a fitted one.
The earlier "rescaled base" lines in `a3_extra_strain.log` are wrong (a stale constant in the script); ignore them.
The exp(-a e) family crashed in the first pass (solver bracket) and was not tested.

Caveats (each is a door the line must check before a derivation):
1. Not tested: the mixing layers (e depends on the position relative to the virtual origin) and the wall jet; the
   marched wake. These are the free-shear rows D44 says fail.
2. The axis: e -> infinity where dU/dy -> 0, so nu_t -> 0 on a jet axis (a sqrt(xi) cusp in the profile); R10 and
   the published data (nu_t finite on the axis) both object. A form of F bounded below, or e built so it stays finite,
   changes the numbers.
3. A modifier, not a foundation: it vanishes in parallel flows, so the wall rows depend on the base. The base used
   here (C0 U_s y_half) is defined only in free layers. A foundation that carries F(e) to every row must supply a base
   defined everywhere without wall distance, and still owes the entry exam.
4. The base shape (uniform N0) was the only one scanned in the second pass.

**Audition 3, mixing layer (2026-12-11, screen-grade).** `sketches/a3_mix.py` (+ `.log`): spatial mixing layer in
eta = y/x (dividing streamline at eta = 0, as `sigma.mixing_layer_kl`), e = 2|eta| exactly for U = U(y/x); base
nu_t uniform, set per r to S = 0.085 at a = 0, then a switched on with the base fixed. S(a = 5)/S(0) = 0.84 (r = 0),
0.96 (r = 0.6), 0.99 (r = 0.9); a = 8: 0.78, 0.93, 0.99. So F(e) does not push the mixing layers out of their band
by itself (from mid-band all stay inside 0.06-0.11); whether they land in band depends on the base, whose mapping
between jets and mixing layers this sketch does not fix (that is caveat 3 again). The e of the mixing layer depends
on where the layer sits relative to the splitter (the thin-layer equations leave the lateral position open); the
eta = 0 dividing-streamline convention was used. Wall jet: not tested (needs a base defined at the wall).

**Where audition 3 stands.** The free-shear ingredient survives every sketch test it was given. Before a derivation:
(i) the prior-art report (is a = 5 Bradshaw's published constant? has |S|/|Omega| been used this way?); (ii) a base
defined on every row without wall distance; (iii) the axis. Candidate bases to examine on paper next: any rule
whose nu_t is set by a flow-wide velocity difference and width would fall into D45's functional class with F(e)
supplying the wake/jet separation; a wall-distance-free base for the wall rows is the line's real problem and is
what the charter's "foundation" must be.

**I6 prior-art report (2026-12-11, `prior_art_reports/extra_strain_sensitivity.md`, via the coordinator).**
- a = 5 is NOT a published constant: Bradshaw 1973 could not be opened; "alpha of order 10" is secondhand and for
  curvature strains; Bradshaw's form is linear (1 + alpha e), not 1/(1 + a e). Count a as one fitted constant
  (with the base constant, two in free shear).
- Published dU/dx jet corrections use centreline quantities (Launder et al., McGuirk & Rodi, Morse); Pope 1978
  called them "action at a distance". Pope's C_eps3 vortex-stretching term fixes the round jet but is zero in 2-D,
  so it cannot separate the wake from the plane jet; reported to worsen the radial jet (Rubel 1985). Hellsten's
  Ri = (W/S)(W/S - 1) is a function of the same ratio as e.
- Not found: a local strain/vorticity-ratio factor on nu_t fitted with one function to round jet, plane jet and wake
  together.
- To do in the sketch lane: the radial jet (lateral divergence) with the same a, as a check where Pope's fix fails.

**Next for the line (paper first, not yet started).** The base. F(e) is an ingredient; the foundation must give a
nu_t defined on every row without wall distance, reduce to something like U_s y_half in free layers, and pass the
entry exam. Until a base is chosen, nothing from audition 3 goes to the claim lane.

### 2026-12-11, audition 3 continued: axis-bounded F (declared before running)

**Form.** e_hat = e / sqrt(1 + e^2) = sqrt(|S|^2 - |Omega|^2)/|S| in [0, 1): no new constant; e_hat -> 1 where
dU/dy -> 0 (jet axis), so F = 1/(1 + a e_hat) >= 1/(1 + a) and nu_t stays finite on the axis; e_hat ~ e for small e.
**Test (same as the first, screen-grade):** uniform base, for each a tune the base constant so S_plane = 0.105; KEEP
if some a puts plane jet, round jet, wake and both ratios in band together with monotone profiles; also re-run the
mixing-layer reduction (e_hat = 2|eta|/sqrt(1 + 4 eta^2)) and report it. KILL the bounded form otherwise (the
unbounded one then survives only with the axis cusp, which R10 and the data reject: that would end audition 3).
**Wall jet: deferred, with reason.** It needs a base defined at the wall; the only one available is Result 61's,
which would test a patch of the benched incumbent, and the committed wall-jet numbers are machine-sensitive at
present (coordinator, 2026-12-11). It is tested once the line has its own base.
**Radial jet:** after this, if cheap.

**Outcome, axis-bounded form (screen-grade).** `sketches/a3_bounded.py` (+ `.log`): F = 1/(1 + a e_hat) puts all five
rows in band for a = 4-12 (a = 6: round 0.0979, wake 0.0687, ratios 0.654 / 0.932), a = 16 overshoots the wake/plane
row (1.015 is in band, the wake's 0.1066 is not). `a3_bounded_profiles.py`: monotone to 1.8 y_half, two resolutions
agree; nu_t on the axis = 1/(1 + a) of the base. Mixing layer (`a3_mix_bounded.py`): S(a)/S(0) = 0.86 (r 0), 0.96
(r 0.6), 0.99 (r 0.9) at a = 4-8.

**Post hoc data check, NOT declared before running (`sketches/a3_hcg_shape.py`, + `.log`).** Measured round-jet
nu_t (HCG 1994 LDA fits, committed) against the uniform-base model shape, e from the measured profile with S = 0.094:

| xi | data nu_t/nu_t(1) | model a = 4 | a = 6 | a = 12 |
|---|---|---|---|---|
| 0.2 | 0.960 | 0.403 | 0.320 | 0.211 |
| 0.5 | 0.989 | 0.671 | 0.587 | 0.446 |
| 1.0 | 1.000 | 1 | 1 | 1 |
| 1.6 | 0.705 | 0.633 | 0.546 | 0.405 |

**Decision: DROP audition 3 (reason stated as post hoc, not as the declared kill).** The rows need the wake's
nu_t/(U_s y_half) about twice the jets' (the data agree: plane-jet R_T about 31, wake 13.5-18.5, Pope via the
prior-art report), and the measured jet nu_t is flat across the core. A local factor of e = 2|dU/dx|/|dU/dy|
reaches the rows only by suppressing nu_t near the axis about threefold, because e grows without bound as
dU/dy -> 0; the data show no such dip (within 4% at xi 0.2-1.0). Any monotone F of local e has this property; an F
flat in e over the jet would be a near-step at e = 0, i.e. a jet/wake switch (R4). A different base shape could
cancel F inside the jet only by being shaped against F, which leaves the wake/jet level difference to the base.
**Of general use (for the ledger, screen-grade evidence):** the wake/jet difference is a flow-wide level of
nu_t/(U_s y_half), not a local response to the extra strain; whatever supplies it (history of the turbulence, a
flow-wide functional) must act uniformly across the layer.

Auditions so far: 1 class bound (D45, judged), 2 ODT dropped (prior art), 3 extra strain dropped (data). Three left
before the slot returns to the backlog.

### 2026-12-12, paper screens (no audition spent; each killed on paper, numbers screen-grade)

Question for all three: what supplies the wake's uniform, layer-wide nu_t/(U_s y_half) level, about twice the jets'?
1. **Layer-integrated energy budget** (d/dx of the layer's k flux = integrated production - dissipation, nu_t =
   c sqrt(k_layer) y_half, eps = c_D k^1.5/y_half): wake/jet level 1.05-1.25 depending on the assumed k shape
   (g = f^2, f, sqrt f); needed 1.7-2.3. Too weak; the round jet swings 0.95-1.46 with the shape. Dropped.
2. **Layer-weighted extra strain** ebar = int e P / int P (finite on the axis, zero in parallel flows): ebar plane
   0.132, round 0.125 (full axisymmetric invariant with S_rr, S_tt from continuity; 0.115 with dU/dx only), so a
   factor F(ebar) lowers the plane jet more than the round jet: round/plane 1.08-1.10 for every strength. Dropped.
   Side finding: audition 3 used e = 2|dU/dx|/|dU/dr| for the round jet; the full invariant
   sqrt(2(S_xx^2 + S_rr^2 + S_tt^2))/|dU/dr| is lower near the axis (0.306 vs 0.352 at xi 0.3) and higher at
   xi = 1 (0.068 vs 0.029). Audition 3's round-jet numbers are therefore approximate; its drop reason (an axis dip
   that the data do not show) is unaffected, since the plane jet alone shows it.
3. **Lagrangian age on the axis** in local mean-flow time units: temporal flows and the wake 1/(2S) (6.3 at
   S 0.08), plane jet 2/(3S) (6.4), round jet 1/(2S) (5.3). Order wake ~ plane > round; the rows need wake >> plane
   > round. Dropped.

### 2026-12-12, audition 4: the round/plane jet anomaly as a theorem for class C

**Idea.** D45's own numbers: every class-C member gave S_round/S_plane > 1 (random members 1.014-1.142; the top-hat
family tends to 1 from above, 0.4989/0.4981 = 1.0016; uniform nu_t 1.066). Conjecture: for every member of class C
(D45 section 4, same hypotheses), S_round > S_plane. Measured: round/plane 0.82-1.0 (row), round 0.086-0.102 against
plane 0.100-0.110. If true, class C fails the round/plane row by itself, independently of the wake band, and the
classical "round-jet/plane-jet anomaly" (Pope 1978) is explained for all local similarity closures at once.
Requirements: not a rule (as D45).

**Decisive test (written before running), sketch lane.** Script `sketches/a4_round_plane.py`:
(a) the 60 seeded members of D45 plus 300 new random members, and (b) a direct minimisation of S_round/S_plane over
eddy-viscosity shapes N(xi) (piecewise-linear in log N, 12 nodes on [0, 2.5]) and over N(f) (12 nodes on [1/2, 1]),
and over mixing-length powers m in {1, 2}, from several starts (Nelder-Mead), two tolerances at the minimum.
- KILL if any converged member gives S_round/S_plane <= 1 (the conjecture is false; report the member).
- KEEP if the minimum stays above 1; then attempt the proof (a comparison argument on the disc mean vs the line
  mean) before writing a derivation entry. If the infimum is 1 approached only by top-hats, say so: the bound
  touches the row's upper edge (1.0), so the contradiction with the row is by the open inequality only, and the
  margin against the measured jets comes from the bands (round <= 0.102 vs plane >= 0.100 allows 1.02).

**Audition 4, results so far (2026-12-12, screen-grade).** No member of class C found with S_round/S_plane <= 1:
- minimisation over N(xi) (9 nodes; m = 1, three seeds: 1.00594, 1.00594, 1.01660; m = 2: 1.01055 twice) and over
  N(f) (m = 1: 1.00382; m = 2: 1.00525, 1.00422); minima sit on extreme on/off shapes, i.e. the top-hat limit
  (logs `sketches/a4_min_*.log`);
- a designed counter-example (`a4_designed.py`: f-threshold collapse at different positions in the two jets, then
  a second drop in the window where the round jet's moving average exceeds the plane jet's): best 1.0027;
- random members and the joint N(xi, f) search still running.
**Proof found for the defect-only subclass** (stress a function of f and the gradient, no explicit xi: uniform nu_t,
any nu_t(f), constant mixing length l = beta y_half). Independent variable q = 1 - f; X(q) the position; Q = F/2
(plane) or G/X (round), so that the stress argument is S f Q in both. Plane: X' = 1/Phi(f, S f Q), Q' = X' f/2,
cooperative in (X, -Q). Round: same X', Q' = X'(f - theta_r/2) < X' f/2 because theta_r > f. If S_r <= S_plane the
round jet is a strict supersolution of the plane system, so X_round(q) > X_plane(q) up to f = 1/2 (Kamke), against
both reaching 1/2 at xi = 1. Hence S_round > S_plane. With explicit xi dependence the plane system's -Q equation
depends on X with no sign, and the argument fails; there the result is numerical only.
Numerical check of the ordering (`a4_ordering.py`, + `.log`): six defect-only members, X_round - X_plane >= 0 at
every f at the plane jet's S; S_round/S_plane 1.020-1.066.
Consequence if it survives the judge: every defect-only local similarity closure fails the round/plane row
(0.82-1.0), independently of the wake band; the classical round-jet/plane-jet anomaly is a theorem for that
subclass. Margin: the bound is the row's edge (1.0), so the statement is "fails the row", and the individual jet
rows can still both pass (round 0.101 with plane 0.1005 is allowed by the bands).

**D48 (2026-12-12).** The theorem for the defect-only subclass C_f, proved by a scalar comparison in R = S Q along
q = 1 - f (the Kamke version in (X, -Q) failed at the axis when S_r < S_p; replaced). Check script
`validation/turbmom_d48_round_plane.py` (+ `.log`). Every committed round/plane value classified in SEEN (none from a
member of C_f is <= 1). Full class C: numerical only (minimisers 1.0028-1.0166; designed member 1.0027).

### 2026-12-12, paper observations while D48 is judged (no audition spent)

1. **Round wake = plane wake for every class-C closure.** The small-deficit round wake integrates to g = S eta f
   with S = (U_inf/U_s) dr_half/dx, the plane wake's equation (R62 notes it; tests/test_scorecard.py checks it bit
   for bit). So every member of D45's class C, and every closure that is a fixed functional of the similarity
   profile computed without the axisymmetric metric, gives round/plane wake = 1 exactly; public band 2.6-9.4 (R62).
   Proposed to the coordinator as a corollary to D48; asked whether a line may use the round wake (a held-out
   check, public band, not in the vault).
2. **A geometry factor shared by jets and wakes cannot pass both round/plane rows.** Round/plane jet needs the
   round flow's nu_t level at about 0.8-0.94 of the class-C value (uniform nu_t gives 1.066 against 0.82-1.0);
   round/plane wake needs 2.6-9.4. A rule whose round/plane difference enters only through a factor of the
   geometry (metric-weighted widths, a hydraulic radius b/2 vs b, a dimension-dependent constant) applies the same
   factor to the jet and the wake of the same geometry, so it fails one of the two rows. Example dropped on paper:
   a length from the turbulent region's hydraulic radius (b for a plane layer, b/2 for a round one) lowers the round
   jet in the right direction and the round wake in the wrong one. The round/plane distinction must interact with
   the jet/wake distinction (advection of the flow's own momentum, or history).

3. **Layer scalars proportional to S cannot pass both jet ratio rows with a monotone factor** (paper, screen-grade
   numbers). Candidate: the production-weighted mean-shear decay rate seen by fluid particles,
   Lambda_bar = <(D ln|dU/dy|/Dt)/|dU/dy|> (Galilean invariant; distinguishes spatial from temporal evolution, D46):
   plane -0.112, round -0.094, wake -0.153 at S 0.105 / 0.095 / 0.08. The order is right for both rows to first
   order. But in similarity every such scalar is S times a shape constant (Lambda_hat: plane 1.067, round 0.989,
   wake 1.913), so a factor phi(Lambda_bar) on a class-C base feeds back: S_i = K_i phi(S_i Lambda_hat_i). With
   z = S Lambda_hat, each flow solves psi(z) = phi(z)/z = 1/(K_i Lambda_hat_i): plane 0.3017, round 0.3051, wake 0.3772.
   The rows need z_round <= 0.927 z_plane and z_wake >= 0.986 z_plane, while psi_round and psi_wake both exceed
   psi_plane: a monotone psi moves both the same way, so one row fails. Both pass only if psi has a local minimum
   at the plane jet's state (a tuned, non-monotone phi with multiple roots). The same homogeneity argument covers the
   layer-weighted extra strain (paper screen 2) and any power-law factor (exponent 1/(1 - n) amplifies the class-C
   base for n < 1 and inverts it for n > 1). Dropped. **General lesson:** a flow-wide modifier that is itself
   proportional to the spreading rate cannot fix the jet ratios monotonically; the modifier must carry information
   not proportional to S (history, initial conditions, or a shape functional whose ratio between flows is not
   fixed by similarity).

### 2026-12-12, D48 extension in progress (sketch lane, declared before running)

**Claim to test.** The q-parametrised system (X, R) with X' = G(q, X, R) = 1/Phi(X, f, f R), R' = (S f/2) G (plane) is
cooperative in (X, -R) exactly when G is non-increasing in X, i.e. Phi(xi, f, s) non-decreasing in xi: at fixed
defect and stress the eddy viscosity (or mixing length) does not increase outward. For such members a first-violation
argument closes at every crossing type (R crossing: R_r' < S_p f/2 G(X_r) <= S_p f/2 G(X_p) = R_p'; X crossing: X_r' >= X_p'
with strictness from R), leaving only the ordering near the axis, which leading-order asymptotics give for members
regular at the axis. **Test:** `sketches/a4_monotone.py`, 80 random members with N(xi, f) non-increasing in xi
(sharp steps, power fall-off, two plateaus, arbitrary f-dependence), m = 1, 2. KILL the extension if any gives
S_round/S_plane <= 1. The minimisers' extreme shapes (huge-tiny-huge in xi) are non-monotone and outside it.
**Outcome (screen-grade):** 80 of 80 solved, S_round/S_plane 1.014-1.124, none <= 1 (`sketches/a4_monotone.log`).
KEEP. The extension "C_mono: members of class C with Phi non-decreasing in xi (nu_t or l non-increasing outward at
fixed defect), regular at the axis" is a candidate D48 addendum or its own entry, after the current re-check.
Proof outline above; still to write: the axis ordering for regular members (leading order in S, next order in
theta_r < theta_p when S_r = S_p) and Lipschitz conditions away from the axis.

### 2026-12-12, audition 5: history through a transported scale, and what breaks k-omega's mixing layers

**Why.** The line's negatives say a memoryless rule cannot pass the jet/wake rows; the information must not be
proportional to S (history). The committed unified scorecard shows a transported scale already does it: k-omega 2006
(wall-distance-free) passes plane jet 0.1069, round jet 0.0913, wake/plane 1.03, round/plane 0.85 (plane wake 0.1103,
just out, unconverged), but fails all three mixing layers (0.134 / 0.046 / 0.044 at r = 0 / 0.6 / 0.9, a factor 3
across r against one band 0.06-0.11) and the wall jet. Result 74's k-W closure does the opposite (jets 0.175 / 0.233,
round/plane 1.33; round/plane wake 1.70 with no input). Hypothesis H5: k-omega's mixing-layer spread across r is
free-stream sensitivity (its free stream here: k_inf = 1e-8 U^2, nu_t,inf = 1e-3 nu), not a failure of the
transported-scale mechanism. If so, a transported scale with a free-stream-independent edge treatment is a candidate
foundation for the line (D47 source 1; wall-distance-free, so the entry exam is reachable).

**Decisive test (written before running), screen-grade, committed solvers only (`sigma.march`, closure komega,
the scorecard's mixing-layer set-up).** Scan the free-stream levels k_inf/U^2 in {1e-8, 1e-6, 1e-4} and
nu_t,inf/nu in {1e-3, 1e0, 1e2} for the three mixing layers.
- KILL H5 if the spread across r (max S / min S over r = 0, 0.6, 0.9) stays above 1.8 (the band's own ratio
  0.11/0.06) for every free-stream setting: then the r-dependence is not a free-stream artefact, and the
  transported-scale route inherits it.
- KEEP if some setting brings the spread below 1.8; then check the same setting on the plane jet, round jet and wake
  before anything else, and ask for a prior-art check (Kok 2000 TNT; Wilcox 2006/2008 on free-stream sensitivity;
  Menter's SST) before a second sketch.

**C_mono ordering check (2026-12-12, screen-grade, `sketches/a4_mono_ordering.py` + `.log`).** At the plane jet's S,
five members with N(xi, f) non-increasing in xi (1/(1 + 2 xi); exp(-xi^2) f; a tenfold step down at xi 0.5;
l ~ 1 - 0.5 xi; (1 + xi)^-3 exp(2 f)): R_round < R_plane and X_round > X_plane along q to f = 0.45, X_round(1/2)
1.012-1.023, S_round/S_plane 1.041-1.062. The proof's ordering holds on every member tested. The extension stays
parked (coordinator, 2026-12-12: a third negative on the same row; weigh against a positive mechanism).

**Outcome of audition 5 (2026-12-12, screen-grade; `sketches/a5_fs_scan.py`, logs `a5_fs_base.log`, `a5_fs_k*.log`).**
k-omega 2006 mixing layers (scorecard set-up, fast mode n 401, dx 0.02), S at r = 0 / 0.6 / 0.9:

| k_inf/U^2 | nu_t,inf/nu | r = 0 | r = 0.6 | r = 0.9 | spread |
|---|---|---|---|---|---|
| 1e-8 | 1e-3 (scorecard) | 0.144 | 0.046 | 0.043 | 3.33 |
| 1e-8 | 1e0 / 1e2 | 0.487 / 0.654 | 0.067 / 0.071 | 0.055 / 0.070 | 8.9 / 9.4 |
| 1e-6 | 1e-3 / 1e0 / 1e2 | 0.133 / 0.183 / 0.487 | 0.046 / 0.045 / 0.066 | 0.044 / 0.043 / 0.055 | 3.0 / 4.3 / 8.9 |
| 1e-4 | 1e-3 / 1e0 / 1e2 | 0.046 / 0.129 / 0.173 | 0.047 / 0.046 / 0.045 | 0.044 / 0.044 / 0.043 | 1.06 / 2.95 / 4.0 |

By the letter of the declared rule one setting keeps H5 (k_inf 1e-4 U^2, nu_t,inf 1e-3 nu: spread 1.06), but there
all three layers are below the band (0.044-0.047), and k_inf is absolute, so at r = 0.9 (Delta U = 0.1) it is
1e-2 Delta U^2: a turbulent free stream comparable to the layer's own, not the quiet stream of the rows.
Across the grid: r = 0.6 and 0.9 stay at 0.043-0.071, nearly insensitive to the free stream and mostly below the
band; r = 0 swings 0.045-0.654. Under any quiet free stream r = 0 is too fast (0.13-0.14) and r >= 0.6 too slow
(0.044). **Decision: DROP (stated beyond the letter of the rule).** Free-stream sensitivity explains the r = 0 value
only; the under-spreading at r >= 0.6 is the model's own, so the transported-scale route via k-omega 2006 inherits
the mixing-layer failure. The r = 0 runs end in 0-3 s with the larger free streams; those values are possibly
march artefacts and are not used for the decision (r >= 0.6 decides it).
Of general use (fact about a committed reference model, screen-grade): k-omega 2006's mixing-layer misses at
r = 0.6 and 0.9 (0.044 against 0.06-0.11) are not a free-stream artefact (insensitive across k_inf 1e-8..1e-4 U^2
and nu_t,inf 1e-3..1e2 nu); its r = 0 value is free-stream sensitive.

### 2026-12-12, choosing audition 6: paper screens (no audition spent)

1. **No a-priori omega test:** the committed temporal mixing-layer and wake DNS directories hold normal stresses but
   no epsilon budgets; the planned diagnosis of k-omega's r >= 0.6 failure cannot be done on committed data.
2. **"Intensity times half-width", nu_t = c sqrt(k_R) y_half, dies on paper.** With the measured k_R/tau_R (R58 log:
   plane jet 3.61, round jet 4.16, plane wake 3.32, mixing layer 3.50) and tau_R = gamma S U_s^2 (gamma = peak g/S:
   plane 0.218, round 0.201, wake 0.515), uniform shapes give S = K^2 c^2 rho gamma, so the predicted ratios use no
   measured S: wake/plane 0.432, round/plane 1.207 (bands 0.55-1.05, 0.82-1.0). Reason: k/tau_R is nearly
   universal, so sqrt(k_R) is sqrt(tau_R) in disguise (Result 56/58's scale).
3. **What is left (constraint map, screen-grade synthesis).** A positive free-shear mechanism must supply a transport
   length L_nu/width larger in wakes than jets (R71/R72: plane wake 0.189, plane jet 0.116, round jet 0.121, mixing
   layer 0.130, round wake 0.25-0.42) that is not proportional to S (homogeneity lemma), not a geometry factor
   (round/plane remark), not the axis age, not sqrt(k) (tracks tau), not the integral scale (R72), and not a local
   similarity closure (D45, D48, D51). The remaining candidates are initial-condition content (coherent structures;
   R55: plane-wake S 0.060-0.105 at the same mean profile) and the spatial/temporal distinction, which other lines
   hold (sheartime I11; nonlocal D46/D50).

### 2026-12-12, new foundation I13, audition 1 (declared before running; waits for the prior-art report)

**Rule (sketch form).** At a point, along the wall-normal line through fluid only (1-D rows) or the measured profile
line (step), let l₊ and l₋ be the distances in the two directions at which the total variation of U,
∫|dU/dy′| dy′, first reaches c√k(y). A wall ends the line (U = 0 there; if the variation to the wall is below
c√k, l = distance to the wall on that side); in the channel and Couette the line continues through the centre into
the other half. L_nu = ν_t/√k = C l. Two combination rules, **both declared as separate variants**: (G) geometric
mean l = √(l₊ l₋); (M) minimum l = min(l₊, l₋) (BL89's original). k = ½(u′² + v′² + w′²); for the step, w′² is not
measured and is set to (u′² + v′²)/2, so k = ¾(u′² + v′²).

**Step 1 (decisive), a priori on committed DNS, no solver.** Data: channel Hoyas & Jiménez Re_τ 2000
(`data/channel_dns/hoyas_jimenez_Re2000.prof`), pipe Re_τ 2000 (`data/pipe_dns/Pipe_profiles_Retau2000.dat`), Couette
Re_τ about 2000 (`data/couette_dns/Cou2000.16pi.avg.txt`). Measured L_nu = (−uv/(dU/dy))/√k. For each variant, fit
(c, C) by least squares in log L_nu on the channel, y/h 0.1-0.6. With no refit, compute max |L_pred/L_data − 1| over
(i) channel y/h 0.6-0.9, (ii) pipe y/R 0.1-0.9 (from the wall), (iii) Couette core y/h 0.3-0.7.
**KILL** if, for both variants, any of (i)-(ii) exceeds 10% or (iii) exceeds 15%.

**Step 2 (decisive), D&S step** (`data/backstep_driver1985_profiles/profiles_alpha0.csv`), with the step-1 (c, C)
of each surviving variant. Model mixing length l_m = √(ν_t/|∂U/∂y|) = √(C √k l/|∂U/∂y|), from measured U and k.
**KILL** if l_m/(κ y) at y/H 0.15 (κ = 0.41) is not above 1.5 at every station x/H 6.5-10 (measured ≥ 2.2, ledger
#43), or if the separated-layer l_m,pk/b_uv at x/H 1-4 (b_uv the half-stress width of #46) falls outside 0.08-0.2 at
any station (measured 0.112-0.160).

**Step 3 (report only).** Free-shear L_exc/b from R64's shapes against R71's L_nu/b.

**Amendment after the prior-art report (`prior_art_reports/parcel_excursion_length_I13.md`, main 5491622), before
any run.** (a) Operational BL89 codes cap the length near the ground with the surface distance; step 1 tests whether
U = 0 alone suffices, unchanged. (b) Rodier 2017's power average of l_up and l_down is bracketed by G and M; no third
variant. (c) A-priori expectation, not used for thresholds: c about 0.75-0.8 (Heisel et al. 2020's momentum-zone
jump 1.7 u_τ over 0.75 z with √k ≈ 2.2 u_τ, the prior-art agent's arithmetic). (d) Relatives: Prandtl's extended
mixing length (Hutchinson 2021) adds a U″ term to a prescribed length (here the span is solved from c√k); Egolf's
difference-quotient model uses velocity differences over a prescribed span (here the span is the unknown, set by
k); the von Kármán length is local in U′/U″ (here the length is a finite-span level set, saturating at walls and
free streams).
**Border with `nonlocal` (D47 source 3):** l is an implicit level-set functional of U (the span is the unknown),
not a linear kernel on the strain; the sketch keeps it that way. Everything is screen-grade.

**Outcome of I13 audition 1 (2026-12-12, screen-grade; `sketches/i13_step1.py` + `.log`, information-only
`i13_step1_c075.py` + `.log`). KILLED at step 1, both variants.** Fit on the channel Re_τ 2000, y/h 0.1-0.6:
G c = 0.056, C = 4.46 (rms log residual 0.019); M c = 0.257, C = 1.04 (0.014). Without refit, max |L_pred/L_data − 1|:

| Check (tolerance) | G | M |
|---|---|---|
| channel y/h 0.6-0.9 (10%) | 1.42 | 0.64 |
| pipe Re_τ 2000, y/R 0.1-0.9 (10%) | 1.32 | 0.78 |
| Couette core y/h 0.3-0.7 (15%) | 0.34 | 0.27 |

Information only, c fixed at the a-priori 0.75 and C refit: the outer overshoot remains (channel y/h 0.7-0.9 +37 to
+48%; pipe y/R 0.9 +55 to +71%); M holds the Couette core within −7 to +16%. Cause (structural): toward a centreline
U flattens, so the distance over which U changes by c√k grows without bound, while the measured L_nu saturates near
0.1h; the excursion length needs the outer cap the charter hoped to avoid (BL89 codes cap it with the surface
distance, prior art (a)). Step 2 not run (the declared order: step 1 decides first). Of general use (screen-grade):
a velocity-difference level-set length with k-limited span overshoots the outer L_nu of channel and pipe by 40-140%
for every c, with either combination rule.

### 2026-12-12, I12 audition: operator-defined wall distance (declared before running)

**Definition (mine; may differ from D49's).** At one streamwise station take the measured mean U(y) between the
two walls and form the α = 0 linear operator with molecular viscosity only (meanop's equations: u, v, w, p ~
exp(iβz), lift-up by U′), on the full wall-to-wall domain (no symmetry assumed; a sketch-file generalisation of
`meanop.streak_modes` with the two walls at the measured positions). **Floor branch:** for a horizon T and
wavenumber β, the gain is the optimal ratio of the response energy **inside the floor region** (from the floor up
to 1.0H above it) at time T to the initial energy over the whole domain. β*(T) is the grid maximum refined by a
parabola in (ln β, ln G) (meanop's rule); y_c(T) is the peak height of the response envelope above the floor
(meanop.envelope's rule, applied to the floor region). Horizon rule: T U_ref/H on a geometric grid 0.3-300
(31 points); d_op at height y is λ_z/4.7 = 2π/(4.7 β*) at the T where y_c(T) = y, interpolated in ln T; if y_c(T)
is not monotone through y, the first crossing is used and the non-monotonicity is reported. Units H, U_ref,
Re_H = 36,000 (TMR).
**Profile completion (declared):** the measured U from y = 0.1H above each wall inward (D&S data reach 0.1H above
the floor and 8.2H; the roof at 9H); below 0.1H above each wall, Spalding's composite law with u_τ/U_ref = √(|Cf|/2)
from `cf_table3.csv` (interpolated in x; the upstream Cf for the roof), blended linearly to the first measured point
over 0.05-0.1H. The upstream reference station x/H = −4 has its floor at y_H = 1.

**Measured length.** l = √(−uv)/|∂U/∂y| at 0.15H above the floor (central difference of the measured U, linear
interpolation to the height; the left- and right-sided slopes are reported as the estimator spread).

**Decisive test.** A_op(x) = [l/(κ d_op)](x, 0.15H) / [l/(κ d_op)](x/H = −4, 0.15H), κ = 0.41, at x/H = 6.5, 7, 8, 10.
With the plain wall distance the same ratio is about 2.7 (ledger #43: ≥ 2.2 against 0.82-0.83 upstream).
- **KILL** if A_op lies outside [0.67, 1.5] at any of the four stations (the operator distance does not remove the
  recovery-region anomaly).
- **KILL** if the floor branch is not unique: more than one local maximum of G over β at the T where y_c = 0.15H, at
  any station (reported as a finding).
- **KILL (instrument)** if A_op is not converged: change > 2% between N 160 and 240, keep 200 and 300 modes, β grid
  ratio ×1.25 and ×1.12, T grid 31 and 46 points; or not robust: change > 10% when the near-wall completion is
  replaced by a linear profile below the first measured point (the quantity would then depend on unmeasured data).
- **Couette core (coordinator's request):** with meanop's symmetric operator at Re_τ about 550 (where D49's λ_z/y_c
  is converged: channel `hoyas_jimenez_Re550.prof`, Couette `couette_dns/coue507.dat`), d_op(Couette)/d_op(channel)
  at y/h 0.3 and 0.5. **KILL** if below 1.2 at either height (measured l_m ratio 1.3-1.9; screen sketch S7 suggests
  1.10-1.19). Same convergence requirement.
Reported, not decisive: d_op in the separated shear layer at x/H 1-4 (whether it is defined at all with reversed
flow below), and d_op/y across the log region at x/H = −4 (should be near 1 if 4.7 is right there).

**Outcome of the I12 audition (2026-12-12, screen-grade; `sketches/i12_dop.py`, `i12_couette.py`; logs
`i12_trial.log`, `i12_base.log`, `i12_linear.log`, `i12_cou_a.log`). KILLED on every declared count.**

| x/H | d_op(0.15H)/y | l/(κy) measured | l/(κ d_op) | A_op (band 0.67-1.5) | plain-distance ratio | local maxima in β |
|---|---|---|---|---|---|---|
| −4 (reference) | 1.049 | 0.83 | 0.79 | 1 | 1 | 1 |
| 6.5 | undefined (y_c never reaches 0.15H) | 3.08 | – | – | 3.70 | – |
| 7 | 0.322 | 4.27 | 13.2 | 16.7 | 5.12 | 2 |
| 8 | 0.289 | 3.47 | 12.0 | 15.1 | 4.16 | 2 |
| 10 | 0.468 | 2.41 | 5.1 | 6.5 | 2.89 | 2 |

(The measured l/(κy) here uses the central slope at 0.15H; the one-sided estimators span 0.14-1.51 H at x/H 7, as
ledger #43 warns.) The operator distance **shrinks** near the floor after reattachment (d_op/y 0.29-0.47, the
opposite of the needed ~2.7), so the anomaly grows instead of vanishing; the floor branch is **not unique** (two
local maxima of G over β at every recovery station); the instrument is **not robust** to the unmeasured near-wall
profile (linear completion: d_op at x/H 8 moves −38%, and the upstream value becomes undefined). Upstream it works
(d_op/y = 1.05 at x/H −4: the 4.7 calibration holds in the attached layer). **Couette core** (meanop symmetric
operator, N 100, Re_τ 547 / 509): d_op(Couette)/d_op(channel) = 1.119 at y/h 0.3 and 1.084 at 0.5, below the declared
1.2 (measured l_m ratio 1.3-1.9), consistent with the dropped stability sketch S7 (1.10-1.19). **Convergence:** the
fine-setting run (N 160, 300 modes, β ×1.12, 46 horizons) died with the container and was not repeated; the margins
(A_op 4-11 times outside the band; Couette 7-10% below the threshold) exceed the drifts D49 reports (≤ 5% at Re_τ
2004, ≤ 1.3% at 546) by a wide factor, so the verdict does not rest on resolution. Of general use (screen-grade): the
α = 0 molecular optimal-streak scale of the measured mean shortens near the wall after reattachment (the strong
near-floor shear of the recovering layer sets small streaks), the opposite of the measured length.

### 2026-12-12, I16 audition (declared before running; waits for the prior-art report)

**Premise tested a priori.** The dissipation length L_a := τ^{3/2}/ε (τ = −uv, the measured shear stress; ε the
true or budget-residual dissipation of k) is geometric and wall-owned, L_a = κ_a d D min(τ̂, 1) with τ̂ = τ/τ_w at
the wall foot. The solved P/ε (the claim-lane question) is not tested here: this audition only tests whether L_a is
geometric where the charter says it is.

**How it differs (to be stated to a judge).**
- *From Result 61 / the incumbent:* R61 prescribes the mixing length (algebraic, in effect P = ε). Here the
  dissipation length is prescribed and l_m = L_a ε/P is an output of a transported τ, so L7 and L9 can appear without
  a geometric trigger. It is still a wall-distance construction: the line's own charter excluded "an algebraic length
  from wall distance". The coordinator assigned it knowing this; the difference in kind is that the length carrying
  the wall distance is the dissipation length, not the mixing length.
- *From the stress-lag screens (R14/15/41/48/50, the 2026-12-11 screen):* those lag the stress toward R61's mixing
  length (p = 0.639) along streamlines, with advection only. Here the equilibrium is set on the dissipation length
  with p = 1 on τ̂, and cross-stream turbulent transport is an essential term. Whether that changes the stress-lag
  failures (APG x = 600; free-shear S) is not tested by this audition.
- *From D38 A16 / ledger #16:* A16 uses the algebraic proxy (1 − g)^{−p} for ε/P, which is singular on the step
  (g ≈ 0.8-1.0). Here ε/P comes from transport, not from a proxy.
- *From I15:* the cap min(τ̂, 1) stays.
- *R10 at the lip* is a known open risk (charter): near the lip L_a = κ d_lip is about 7-14 times too long; not tested.

**Step 1 (decisive): D&S α = 6° (`data/backstep_driver1985_profiles/profiles_alpha6.csv`, x_r = 8.3H).** At x/H 9.1,
10, 12, 14 (the stations present nearest these; listed in the log), y/H 0.15 and 0.2: L_a/(κy) and P/ε, with ε the
residual of the 2-D k budget, ε = P − U ∂k/∂x − V ∂k/∂y − ∂T_x/∂x − ∂T_y/∂y (viscous diffusion neglected; checked
small) and P = −uu ∂U/∂x − uv (∂U/∂y + ∂V/∂x) − vv ∂V/∂y. Four declared estimator variants, each reported:
(i) w′² = v′² / ½(u′² + v′²) / u′² (in k and in the triple flux); (ii) v′w′² = ½ or 1 × v′u′²; (iii) pressure transport
0 or −40% of the turbulent transport; (iv) central or forward x-differences. **KILL** if L_a/(κy) lies outside
[0.6, 1.7] at 2 or more of the 4 stations at y/H 0.15, or if P/ε > 0.6 at y/H 0.15 at 2 or more stations, for the
central variant (w′² = ½(u′² + v′²), factor ½, pressure 0, central differences); the other variants are the reported
spread, and a verdict that flips across variants is reported as such.
**Step 2 (decisive): Hoyas-Oberlack Couette Re_τ 2000 (`data/couette_budget_hoyas2024`, ε_k = ½ sum of the uu, vv,
ww dissipations; τ from `data/couette_dns/Cou2000.16pi.avg.txt`).** τ^{3/2}/(ε κ d) at y/h 0.3-0.95 (d the distance
to the nearer wall; τ̂ = 1 in Couette); **KILL** if more than 2 of the points (every 0.05 in y/h, 14 points) fall
outside [0.85, 1.2].
**Step 3 (decisive): channel Hoyas-Jiménez Re_τ 550, 950, 2000 (`.kbal` dissipation; τ from `.prof`).**
L_a/(κ y τ̂) with τ̂ = τ/τ_w = −uv⁺ in wall units, at η 0.1-0.7 (every 0.05); **KILL** if any point falls outside
[0.92, 1.15]. (Thresholds as in the charter; not loosened.)
**Report only:** pipe and ZPG layer, if budgets are committed.

**Outcome of the I16 audition (2026-12-12, screen-grade; `sketches/i16_steps23.py` + `.log`, `i16_step1.py` + `.log`).
SURVIVES (KEEP).** Prior-art report read before running (`prior_art_reports/dissipation_length_transport_I16.md`,
main 8a23090); the test was run as committed.

- **Step 3, channel (Hoyas & Jiménez, true ε):** L_a/(κ y τ̂) at η 0.1-0.7 is 0.981-1.114 (Re_τ 547), 1.022-1.082
  (934), 1.041-1.055 (2004); none outside [0.92, 1.15]. Pass.
- **Step 2, Couette (Hoyas & Oberlack Re_τ 1975, true ε):** τ^{3/2}/(ε κ d) at y/h 0.30-0.95 is 1.071-1.078 at 0.3-0.45,
  falling to 0.839 at 0.95; one of 14 points outside [0.85, 1.2] (allowed: 2). Pass. The whole Couette core excess of
  l/y is then ε/P, as the charter says.
- **Step 1, D&S α = 6° (ε from the 2-D k-budget residual; central variant decides, 24 variants reported):**

| x/H | y/H | L_a/(κy) central (24-variant range) | P/ε central (range) | τ̂ |
|---|---|---|---|---|
| 9.1 | 0.15 | 0.88 (0.70-1.08) | 0.22 (0.21-0.34) | 31 |
| 10 | 0.15 | 0.68 (0.63-0.84) | 0.22 (0.20-0.29) | 13 |
| 12 | 0.15 | 0.76 (0.75-0.95) | 0.35 (0.35-0.50) | 5.7 |
| 14 | 0.15 | 0.15 (0.13-0.23) | −0.12 (−0.18 to −0.10) | 1.3 |
| 9.1 / 10 / 12 / 14 | 0.2 | 0.96 / 0.75 / 0.55 / 0.49 | 0.52 / 0.47 / 0.39 / 0.29 | |

  At y/H 0.15: 1 station outside [0.6, 1.7] (x/H 14), 0 with P/ε > 0.6. Pass; no verdict flips across the 24
  variants. The excess after reattachment is a production deficit (P/ε 0.2-0.35) at a wall-sized dissipation length
  (L_a/(κy) 0.7-0.9). τ̂ = 6-40 confirms the floor is on the min(τ̂, 1) = 1 branch.

**Risks to carry into the claim lane (screen-grade; not tested here):**
1. *Downstream adverse point* (the charter's): at x/H 14 L_a/(κy) is 0.15-0.49 with P ≈ 0 or negative; the rule
   would make l too long there unless the solved P/ε comes out high.
2. *The stress-energy link* (prior art (b), Michelassi, Durbin & Mansour 1996): in the step recovery v2f had P, ε and
   advection right and still too low ν_t, because τ/k was wrong. Transporting τ directly may sidestep it; this a-priori
   test cannot show it.
3. *R10 at the lip* (charter): L_a = κ d_lip is 7-14 times too long near the lip; a free-shear branch for L_a is needed.
4. *How it differs from Yap's correction* (prior art (a)): Yap adds a source to the ε equation only where the
   transported length exceeds κd after reattachment (a one-sided cap). Here the dissipation length is set two-sided
   and everywhere (L_a = κ_a d D min(τ̂, 1)), with no length equation, and the mixing length is free to exceed κd
   through ε/P; Yap's cap would remove exactly the excess the data show.
5. Still a wall-distance construction (charter exclusion noted in the declaration; the coordinator assigned it).

### 2026-12-12, D52 (claim lane, paper first)

Key design finding while deriving (recorded in D52 E6): a transported τ, or k with a structural τ = a k, gives no
energy flux in plane Couette (τ constant), so the Couette mechanism needs k transported independently of τ. The
first candidate link, ν_t = C √k L_a, fails a priori in the step recovery (C_eff 0.40-0.56 in channel and Couette,
0.91-1.61 in the recovery: ν_t 2-3 times too low, the Michelassi-Durbin-Mansour failure; `sketches/i16_link.*`,
screen-grade, declared in D52 SEEN). The link adopted, τ/k = a √(P/ε), is the local equilibrium of the uv budget with
Rotta + IP (D52 E2; a = 0.30 from textbook constants, 0.25 measured in the log layer); it predicts τ/k 0.20 in the
Couette core (measured 0.20) and 0.12-0.15 in the recovery (measured 0.14-0.15), and it removes the channel-centre
singularity (S ∝ (1 − η)^{3/2}). Two new calibrated constants (a, σ_k). Frozen criterion: Couette friction at
Re_τ 507, 986, 1975 within ±3% with constants fixed on the channel only, and above the equilibrium limit.

**D52 judge report 1: UNSOUND (2026-12-12).** The decisive finding (1): with τ = τ_w, k = τ_w/a is an exact core
solution; the departure is driven only by the near-wall layer. Lead's answer (paper): with k = (τ_w/a) u, s = ln y,
L_a = κy and the link ν_t = a²k²L_a/τ^{3/2} (= C_μ k²/ε), the Couette k equation reduces exactly to the autonomous
d/ds(u² u_s) = μ (1 − u⁻²), μ = σ_k a/κ²; u = 1 is a saddle, departures decay as (y_w/y)^m, m = √(2aσ_k)/κ = 1.4-2.9 for
the ledger #1 range σ_eff 0.65-2.8 (a = 0.25). The centre departure is about δ_w (y_w⁺/Re_τ)^m, 0.4-2% of the wall
layer's at Re_τ 500; the measured core (P/ε 0.65, u ≈ 1.24) needs m < ~0.3, i.e. σ_k < ~0.03. Generic for closures
with ε/k ~ √τ/L_a and diffusivity ~ √τ L_a/σ in a constant-stress layer (both scale as 1/y²). The Couette core import
must be non-gradient (large-scale rolls), as ledger #1's σ_eff > 1 already suggests. Other judge findings (link is
constant-C_μ k-ε = MDM/v2f with frozen v²/k; Wolfshtein two-layer omitted; E5 false: ν_t diverges at the centreline;
R5/R7 untreated; R10 unmet; Re_τ 1975 seen and passed by the incumbent; entry exam ambiguous) accepted.

**D52 revision 1: judged-negative entry (2026-12-12, coordinator's "go").** D52 rewritten as NEGATIVE, paper only, for
judge report 2. Prediction withdrawn. Contents: exact vs closure table (only E1 exact); link named ν_t = C_μ k²/ε
(C_μ = a²), MDM 1996 and Wolfshtein/two-layer addressed; E5 corrected (ν_t ∝ (1 − η)^{−1/2}); wall limit stated, not
repaired; R10 not met, scoped to wall flows. The autonomous reduction is checked by sympy (residual 0, check script
part 7). Size bound corrected against my earlier note above: from the committed budgets (centre P/ε 0.631 at Re_τ
500, 0.456 at 1975, so δ_c 0.26 and 0.48), with an order-1 wall departure and both walls, σ_k ≲ 0.18-0.27 (Re_τ 500)
and ≲ 0.04-0.05 (Re_τ 1975); ledger #1 gives 1.4-2.8 and 0.3-1.2. "σ_k < ~0.03" above assumed m < 0.3 and is
superseded. Re_τ trend: core P/ε falls 0.631 → 0.456 while the inherited departure decays as Re_τ^{−m}; the drag
deficit in the scorecard shrinks in percentage with Re_τ for every model (log lines 55-58), so the entry does not
claim the drag deficit grows. Non-gradient transport (rolls) is labelled a hypothesis. Wolfshtein 1969 and Chen &
Patel 1988 need register entries (coordinator).

**D52 revision 2 (2026-12-12, after judge report 2 UNSOUND and the HO data audit, main 9ce003e).** The negative is
now a nonlinear, σ_k-free statement. The first integral p²/2 − μF(u) = const (F = u³/3 − u) and F′ = u² − 1 > 0
together give: in a symmetric core with P < ε at the centre, u ≥ u_c everywhere. So the closure's core P/ε is
largest at the centre for any σ_k, a or δ_w. The measured profile has the opposite shape in all four sources (LM
100π and 20π at Re_τ 500; HO at 1975 with mean-file and with budget production): δ is within ±0.06 at y/h 0.2-0.3
and +0.15 to +0.48 at the centre. The departure is generated in the outer half of the gap.

Changes from revision 1:
- The σ_k "bounds" are withdrawn as bounds. The nonlinear one- and two-wall values are kept for the record and
  reproduce the judge's figures, with a shooting check.
- The Re_τ trend claim is dropped.
- §6 is restricted: exact statements need G > 0, a single root of H and the restoring sign; linear statements need
  only the linearisation.
- The R56 attribution is fixed (the column was Result 56, not a second k-ω column), and so is the line number of
  the ww budget file's header.

Recorded as a fragility of the I16 audition (from the audit): step 2 passed 1/14 outside with no conversion, which
is correct. If the dissipation were 7.3% higher, the step would be killed, which is within the audit's hypothesis
H1. A d37-style conversion gives 3 points outside. The audition pass is therefore not robust evidence, though D52
revision 2 no longer uses it.

**D52 judge report 3: SOUND WITH LIMITS (main 3aa9c05); revision 3 = text fixes (2026-12-12).** The lemma holds, but
the lesson changes. Read directly, the measured k already has the lemma's shape: k⁺ falls toward the centre (LM
5.14 → 4.35, HO 5.48 → 4.42). What the data contradict is the link A3: (τ/k)/√(P/ε) rises by about 50% (0.191 →
0.288 LM, 0.172 → 0.262 HO). A1 drifts by 10-26%. That is the MDM pattern. So A1-A4 jointly are refuted, and
gradient diffusion is not singled out. The roll-transport pointer is withdrawn. Check script part 11 reproduces the
judge's numbers. Other fixes: §6 gains condition 5 (P/ε decreasing in u) and transported-ε closures among the
exclusions; the data claim is narrowed to the committed budgets; the word "bound" is gone from the script output.

**I16 foundation: CLOSED.** It reopens only if I have a different link that passes the measured shape of τ/k against
P/ε a priori (screen-grade, declared here first). The fact to carry: in the Couette core τ/k is not a local function
of P/ε. At fixed P/ε ≈ 1 (y/h 0.2-0.5) τ/k ≈ 0.19-0.21, while at the centre (P/ε 0.6-0.76) it is 0.23. A local link
τ/k = f(P/ε) fitted on equilibrium layers gives a√(P/ε) ≈ 0.15-0.17 there. I have no candidate link at present.

### 2026-12-12, audition 8 (sketch lane, declared before running): the stress-structure link τ = ⟨vv⟩ g(η)

Motivation (looked at while choosing; SEEN, screen-grade): in the Lee-Moser Re_τ 500 Couette core (100π) τ/⟨vv⟩ is
0.79-0.86 from y/h 0.1 to the centre, while τ/k drifts 0.175→0.229 and η = Sk/ε 5.2→2.8. Paper note: since
P/ε = (τ/k)η, τ/k rises while η falls in the Couette core but falls with η toward the channel centre, so **no local
link τ/k = f(η) (equivalently f(P/ε)) fits both flows**. The idea: the stress is set by the wall-normal energy, not
the total energy, τ = ⟨vv⟩ g(η), with g saturating (g → c_v for η ≳ 2.5, g → 0 as η → 0 at a symmetry line). This
moves the non-local question to what sets ⟨vv⟩/k (pressure redistribution, wall blocking), which a later foundation
would have to answer (v² transport is v2f's; MDM 1996 applies and must be checked by prior art).

Test (one script, `sketches/a8_tau_vv.py`, committed data only): τ/⟨vv⟩ and η on
(i) channel Hoyas-Jiménez Re_τ 550 and 2000, y/h 0.1-0.9 (ε from `.kbal`);
(ii) Couette Lee-Moser 500 (100π and 20π) and Hoyas-Oberlack 2000 (mean file; budget ε, with the audit caveat),
y/h 0.1-1.0;
(iii) backstep Driver-Seegmiller 6°, τ/⟨vv⟩ only (no ε), at y = 0.15-0.6 H above the floor for x/H ≥ 6 and in
the shear layer for x/H < 6.
**Kill** if either: (a) in the regions with η > 2.5 (channel log/outer, Couette core), τ/⟨vv⟩ varies by more than
±15% about one value across channel and Couette; or (b) the step recovery's τ/⟨vv⟩ at 0.15-0.6 H differs from that
value by more than ±25% at more than a third of the points. Screen-grade; not evidence.

**Audition 8: KILLED on both conditions (screen-grade; `sketches/a8_tau_vv.py` + `.log`).**
- (a) Where η > 2.5, τ/⟨vv⟩ runs from 0.52 to 0.86 across channel and Couette, a half-range of 25% (kill threshold
  15%). The Couette core is flat: 0.79-0.86 in LM 500, 0.72-0.76 in HO 2000. But the channel drifts down with y even
  at η > 2.5: 0.83 → 0.52 at Re_τ 550 and 0.74 → 0.52 at 2000.
- (b) The step recovery (x/H ≥ 6, 0.15-0.6 H) gives τ/⟨vv⟩ 0.06-0.52. All 48/48 points are more than 25% from the
  common value, and the separated shear layer gives 0.52-0.68.

Fact to carry (screen-grade): in the channel outer layer (y/h 0.1-0.6) τ/k is nearly constant (0.24-0.29) while
τ/⟨vv⟩ drifts. In the Couette core the reverse holds: τ/⟨vv⟩ is flat while τ/k drifts. So neither k nor ⟨vv⟩ fixes τ
through a local structural constant in both flows. Together with the D52 fact (τ/k is not a function of P/ε), and
the paper note that τ/k ≠ f(η) across the two flows, no single-energy local link of the forms τ/k = f(η) or
τ/⟨vv⟩ = const holds across channel and Couette.

### 2026-12-12, candidate foundation F2 (paper check only; prior art requested from the coordinator)

**Signed superposition of eddy families.** The flow is split into families, each a region of one sign of mean
vorticity ω = −∂U/∂y. Each family carries stress of its own sign and energy; families spread beyond their source
region and overlap. The total τ is the signed sum and k is the unsigned sum. Structural analogy:
- **Opposite-signed pairs** (τ → 0 at the symmetry line while k stays finite): channel, pipe, plane and round jet,
  wake.
- **A single family:** Couette, mixing layer.
- **Two families meeting at U_max:** the wall jet, with the inner wall layer and the outer shear layer. Overlap gives
  τ ≠ 0 where S = 0, which is the measured offset of τ = 0 from U_max (counter-gradient zone, R6/L6) with no extra
  ingredient.

Requirements, on paper:
- **R1-R3:** pass if each family is defined by the sign of a vorticity invariant (in 2-D the mean ω_z; in 3-D,
  needs work) and the family's scales come from the flow.
- **R4:** pass if the split is by vorticity sign, not by flow label. Risk: one family in Couette makes Couette ≈ a
  single mixing layer of stress, and the Couette τ/k rise must then come from the inactive part of k.
- **R5:** pass if inherited from a transported or limited family energy.
- **R6:** the counter-gradient case is stated, as above.
- **R7:** needs the near-wall family form.
- **R8:** the momentum integral is unaffected if τ enters the mean momentum equation only.
- **R9:** pass.
- **R10:** defined wherever ω has a sign structure, including separation (shear layer plus reversed-flow wall
  layer). This is the main open point. The family extents need a rule, either transported or by an integral over
  the source region, and the nonlocal line's foundation (a non-local strain integral) must not be what this
  becomes. The difference I intend: a family is a signed population with its own energy, not a kernel average of the
  strain.

Ledger: it avoids a local algebraic shape law and wall ownership, since sources are vorticity regions, not walls. It
is close to Townsend's attached eddies, which is why prior art was requested.

The first cheap decisive test, to be declared before running: the wall jet offset, and τ/k in the channel against
Couette from a two-family overlap with one overlap shape.

**F2 paper check, continued (2026-12-12): how it differs from the incumbent and from D42/D43, and R10.**

*Result 61 (zero-stress split).* R61 partitions the flow at τ = 0 into owning regions. Each region has its own
length, the regions do not overlap, and the stress is ν_t S with ν_t = l²|S|. So τ = 0 wherever S = 0, and the
stress sign is the sign of S. F2 differs in four ways:
1. It splits at the sign change of ω (S = 0), not of τ.
2. Families overlap and their stresses add with sign, so τ is a sum, not ν_t S.
3. Energy adds without sign, so τ/k varies by itself where families overlap: it falls toward a channel or jet
   centreline, and in a single-family flow it stays near its family value.
4. τ ≠ 0 where S = 0, as in the wall jet's measured offset.

*The D7 principle.* D7 is one length for the duct core and free shear; it contains no superposition. F2 shares
nothing with it beyond the free-shear/duct analogy.

*D42/D43 (wall ownership).* Their negative is that every ownership form that is R61 on parallel rows gives the floor
the near-floor fluid after reattachment, where the measured length is above κy. In F2 nothing is owned by a wall.
The separated shear layer and the reversed-flow floor layer have opposite ω and form two families. After
reattachment the new floor layer has the same ω sign as the shear layer above it. That family's energy and length
reach the floor by transport, so l > κy near the floor is allowed, not excluded. Whether F2 then just reduces to
"transported k with a long length" in the recovery is open. The signed sum only bites where the signs differ.

*R10, honestly.* There are two candidate family definitions:
- (A) Connected regions of one ω sign. This is local and frame-free in 2-D. On its own it makes the post-reattachment
  shear layer and the floor layer one family, and it needs a rule for how far each family's stress reaches into the
  other sign's region (the overlap). That reach is the open constitutive question.
- (B) Families tagged by origin and advected. This needs a production-assignment rule and is closer to a transported
  multi-scale model.

The prior-art report should decide which of these is new. 3-D (ω is a vector) is not addressed: R2 is open for any
flow without a single dominant vorticity component.

*The incumbent's exclusion.* F2 contains no algebraic length from wall distance, unless the overlap reach is written
as one. The constitutive rule for the reach must not be "distance to the sign change", which would be R61's d_o
again.

**F2: DROPPED on paper (2026-12-12), after the prior-art report (main 49a3438).** The stress side is Bradshaw's
interaction hypothesis (Bradshaw, Dean & McEligot 1973; Morel & Torda 1974). The untried content is the unsigned k
sum and Couette treated as a same-sign two-family case. That content fails a paper test on committed data:
- **Setup.** Let each family carry a fixed structure ratio τ_f/k_f = a, with τ = Σ s_f a k_f and k = Σ k_f.
- **Channel.** The two opposite-signed families give τ/k = a(k₁ − k₂)/(k₁ + k₂) ≤ a, and k₂ = (k − τ/a)/2 ≥ 0
  needs a ≥ max τ/k. The channel gives 0.291 (Re_τ 550, y/h 0.4) and 0.256 (Re_τ 2000)
  (`sketches/a8_tau_vv.log`, screen-grade).
- **Couette.** The same-sign families give τ/k = a exactly, everywhere. Measured τ/k is 0.175-0.229 (LM 500) and
  0.177-0.228 (HO 2000), drifting by 30% and below the channel's lower limit on a.
- **Conclusion.** F2 with a constant family ratio is refuted by channel and Couette together. Rescuing it needs
  inactive (stress-free, unsigned) energy: at least 21% of k at the Couette centre and 40% at y/h 0.1, but about 0
  at the channel's y/h 0.3-0.4. That energy would be a new constitutive function, Townsend's active/inactive split,
  with no rule on offer. The interaction failures in the literature (Dean & Bradshaw 1976, the jet-axis
  interaction) add to this.
- **Status.** This is not a judged negative, and it is too small to go to the ledger. It is recorded here.

Auditions so far, counted for the charter's six-audition rule:
- ODT (dropped)
- extra strain (dropped)
- k-ω free stream (dropped)
- I13 (killed)
- I12 (killed)
- I16 (survived the audition, then judged negative as D52)
- A8 (killed)
- F2 (dropped on paper)

Not counting I16, that is seven ideas with no survivor since the class-statement foundation closed. I recommend
asking the scout for new charters, seeded with the three carried facts:
1. τ/k is not a function of P/ε in the Couette core;
2. no single-energy local link fits channel and Couette;
3. a signed superposition with a constant structure ratio fails channel and Couette together.

### 2026-12-12, audition 9 = I17 (assigned by the coordinator): transported stress with elliptic relaxation

Charter: `reports/turbmom_ops/ideas/scout_2026-12-12c.md`, Charter A (main e755ec7). The order is as follows.
- Step 0: the prior-art read (an EB-RSM or Durbin-RSM result on the hump or hill). It was requested from the
  prior-art agent and is pending.
- Step 1: then the scout's kill test, run exactly as declared. The script is `sketches/a9_i17_ellrelax.py`,
  committed before it is run.
- The audition is judged on τ/k, not on Π_uv, because of anomaly 2 (the uv budget is near-degenerate).

Kill test as declared by the scout (copied):
- **Model.** Measured k, ε, ⟨vv⟩, S and T_uv (turbulent plus pressure transport) are the inputs. The equations are
  0 = −⟨vv⟩S + k f − ε uv/k + T_uv and L²f″ − f = −[Π^h + ε uv/k]/k, with Π^h = −C1(ε/k)uv − C2 P_uv,
  L = C_L max(k^{3/2}/ε, C_η(ν³/ε)^{1/4}) and C_η = 80.
- **Boundary conditions.** f is the measured value at y⁺ = 50. At the centre, f′ = 0 (Couette) or f = 0 (channel).
- **Fit.** (C1, C2, C_L) on HJ 2000 τ/k at y/h 0.1-0.7.
- **Kill** if any of the following:
  - (a) HJ 550 or HJ 950 misses τ/k by more than 10% at more than 2 of y/h 0.2-0.6;
  - (b) either LM Couette box misses τ/k by more than 15% at 3 or more of y/h 0.2, 0.3, …, 0.9, 0.97;
  - (c) the predicted Couette rise of τ/k from y/h 0.3 to 0.97 is below half the measured +0.034;
  - (d) the best-fit C_L is below 0.05.
- **My implementation choices (declared before running):**
  - Eliminating uv turns the system into the linear BVP L²f″ − C1 f = −[(1 − C1)(P_uv + T_uv) − C2 P_uv]/k, solved
    by finite differences on a uniform y⁺ grid from y⁺ 50 to the centre.
  - The fit is least squares on the relative τ/k error at y/h 0.10, 0.15, …, 0.70, by Nelder-Mead from 5 starts.
  - The LM files stop at y/δ 0.9937, so the profiles are extended to y/h 1 by symmetry (last value held).
  - The HO uv file is not used. The audit marks its T-diff column broken, and it is report-only in the charter.

**Helmholtz-kernel question (for the gate).** The operator L²∇² − 1 acting on f is a screened-Poisson (Helmholtz)
kernel, so f is a kernel average of the local source. On that point the 2026-12-12 discard of non-local fluidity
applies in form. The difference in kind, as I intend it:
- The kernel acts on the redistribution term inside a transported stress equation, not on the mean strain to give
  τ. τ stays the solution of its own transport equation, with exact production and advection.
- The kernel's length is k^{3/2}/ε from transported fields, not a fluidity length.
- The physical content is the pressure Poisson equation with a wall image: the impermeability condition on the
  pressure, not a smoothing hypothesis.

If the judge rules that the discard covers any Helmholtz operator on any term, I17 falls under it. This is to be
stated at the gate. The non-local fluidity discard's own text has to be read before the gate; it has not been read
yet.
Read since: the discard is `ideas/scout_2026-12-12.md` line 120. Non-local fluidity was dropped because "the local
part is a1(Sl/√k); the non-local part is a Helmholtz kernel (`nonlocal`)", i.e. because it duplicates the `nonlocal`
line's object, a kernel on the strain that gives the transport coefficient. I17's kernel gives the pressure
redistribution f_ij inside a transported stress equation; τ is not a kernel average of anything. That is the
distinction to put to the gate. Whether it differs enough is the coordinator's and the judge's call.

**I17 step 0 result (prior-art agent, 2026-12-12; its report is summarised here, with sources).** The coordinator
can store it verbatim. Sources and what was read:
- **Hump.** Thiele & Jakirlić (2007), ERCOFTAC Bulletin 75 (12th SIG15 workshop), pp. 1-5 read. Manceau's
  elliptic-blending second-moment closure (EB-SMC, Manceau 2005, presumably standard constants) puts the baseline
  hump at separation x/c ≈ 0.67 and reattachment ≈ 1.30. The experiment gives 0.67 and 1.11.
  - The predicted bubble is ≈ 0.63c against 0.44c measured, i.e. above the charter's 0.55c threshold.
  - The suction case also reattaches too late (≈ 1.13 against 0.94).
  - All values were read from a low-resolution figure, ±0.02 at best.
  - The report attributes the long bubble to low shear stress in the separated shear layer, "almost independent of
    the modelling level adopted".
- **Hill.** No published EB-RSM or Durbin-RSM reattachment value was found. The 10th workshop report on HAL was
  blocked to the agent.
- **Manceau, Wang & Laurence 2001.** Abstract only: the assumptions are broadly consistent; the correlation is
  anisotropic, against the model's isotropic kernel.
- **Parneix, Laurence & Durbin 1996 (CTR).** Abstract only: the elliptic-relaxation SMC under-predicts the step
  backflow.
- **Couette.** No published plane-Couette result was found for an elliptic-relaxation RSM or for v2f, at moderate
  confidence.

**Consequence, per the coordinator's order: the separated-family half of I17's claim is CLOSED.** A published
EB-RSM, with presumably standard constants, gives a hump bubble above 0.55c. The figure reading should be checked
against the workshop cross-plots before this enters the ledger. The audition goes on for the wall family (Couette)
only.

Papers to register (for the coordinator): Thiele & Jakirlić 2007; Johansson & Davidson 2006 (ERCOFTAC Bull. 69);
Manceau, Wang & Laurence 2001 (JFM 438, 307); Parneix, Laurence & Durbin 1996 (CTR, NTRS 19970014655); Wegt, Maduta
& Jakirlić 2022 (ECCOMAS abstract); Woodruff (NTRS 20140003898); Stoellinger, Heinz & Saha 2015 (NNFM 130);
Borello & Orlandi 2011 (FTC). The full register lines are in my report to the coordinator.

**Audition 9 (I17) kill test: KILLED on (a), (b) and (c); (d) passes.** Screen-grade; `sketches/a9_i17_ellrelax.py`
(committed at 25f2984 before running) + `.log`.
- **Fit (HJ 2000, y/h 0.1-0.7).** C1 = 6.0 (on the script's declared bound), C2 = −0.13, C_L = 0.075. The fitted
  τ/k is within 4% across y/h 0.1-0.6 and 5% low at 0.7. Four of five starts converge to the same point.
- **(a) Channel.** HJ 550 misses by more than 10% at 5 of 5 points (−11 to −20%). HJ 950 passes (−1 to −7%).
- **(b) Couette, LM 500.** Both boxes miss by more than 15% at 7 of 9 points. The prediction is right at y/h 0.2-0.3
  (−2 to −3%) and then falls to 0.09-0.10 at the centre, against a measured 0.23.
- **(c) Rise toward the centre.** The predicted change in τ/k from y/h 0.3 to 0.97 is −0.090 (100π) and −0.094 (20π),
  against a measured +0.034. The model trends the wrong way.
- **(d) C_L.** C_L = 0.075 ≥ 0.05, so the fit does not reduce to the local link.

Post-hoc diagnostic (`sketches/a9_i17_posthoc.py` + `.log`, run after the verdict, not part of the test). Other
constants do not change the sign of the trend:
- C1 above the bound (10 and 20) still falls in the Couette core.
- Textbook constants (C1 1.8, C2 0.6, C_L 0.1-0.4; Durbin's C1 1.22) give negative τ in the Couette core and wrong
  channel values. This is the near-degeneracy of anomaly 2: uv = (k/ε)(P_uv + k f + T_uv), so small errors in f
  become large errors in τ.

Reading: with measured k, ε, ⟨vv⟩, S and T_uv as inputs, the elliptic relaxation of the uv redistribution makes τ/k
fall toward the Couette centre, not rise. The screened-Poisson average of the source does not carry the same-sign
shear "adding up" that the charter proposed. The fact to carry, screen-grade and within this test's frozen-input
form: an elliptic relaxation of the Durbin 1993 form on the uv redistribution, with LRR-IP homogeneous part, does not
give the Couette-core rise of τ/k.

**I17 status:**
- The separated-family half is closed by prior art (step 0).
- The wall-family half is killed by the declared test.
- I17 is therefore dropped.

Audition count since the class-statement foundation closed: 9 ideas, of which only I16 passed an audition (then
D52, a judged negative).
Shared fact received after the I17 drop (HUNT `discriminator/hunt_hump_wall_length.md`, main c28d347):
- The SA stress deficit at the hump peak is not caused by a wall cap: l/(κd) is 0.16-0.71 there.
- The near-wall excess over κd in the lower flank and after reattachment is shared with the step.

This is consistent with step 0's outcome. A stress-transport model on the hump has to win through stress
production in the curved separating layer, and the EB-SMC result shows that it did not. The I17 drop stands.

## BENCHED (2026-12-12, coordinator; main 3fa1c7b)

**Return condition** (the coordinator's): a charter whose a-priori test reproduces both the rise of τ/k across the
Couette core (+0.034 from y/h 0.3 to 0.97, LM 500) and the channel τ/k with one constant set; or a charter aimed at
a separated row and tested against committed hump or step profiles.

**For a successor: state at bench time.**
- **Delivered to main.** D45, D48 and D51 (class statements; second opinions still owed), and D52 (judged negative,
  revision 3, SOUND WITH LIMITS; I16 closed).
- **Carried facts** (screen-grade unless a judged entry is cited):
  1. In the Couette core, τ/k is not a function of P/ε (D52 §5.4, judged). The link drifts by about 50% and A1 by
     10-26%.
  2. No single-energy local link fits channel and Couette together:
     - τ/k = f(Sk/ε) fails, since P/ε = (τ/k)η moves the opposite way in the two flows;
     - τ/⟨vv⟩ constant fails (audition 8);
     - in the channel outer layer τ/k is flat while τ/⟨vv⟩ drifts, and the Couette core shows the reverse.
  3. A signed superposition with a constant family structure ratio fails channel and Couette together (F2).
  4. With measured inputs, Durbin-1993 elliptic relaxation of the uv redistribution (LRR-IP homogeneous part) makes
     τ/k fall toward the Couette centre, not rise (I17). The uv budget is near-degenerate there (anomaly 2), so
     closures of this type amplify errors.
  5. The HO 2000 Couette budgets are internally inconsistent in the core (audit, main 9ce003e). The LM 500 budgets
     are the reliable Couette ε data.
- **Unverified and must be checked before any ledger use:** the Thiele & Jakirlić (2007, ERCOFTAC Bull. 75, Fig. 5)
  figure readings for Manceau's EB-SMC on the hump (separation ≈ 0.67, reattachment ≈ 1.30 against 1.11; suction
  ≈ 1.13 against 0.94; ±0.02 at best, with EB-SMC and LES sharing a symbol). Check them against the SIG15 workshop
  cross-plots.
- **Open, not pursued:**
  - Townsend's active/inactive energy split as the missing second ingredient behind facts 2 and 3. It needs a rule
    for the inactive energy: at least 21-40% of k in the Couette core and about 0 in the channel log layer.
  - Charter B (I18, coherent motions resolved), which needs a 3-D solver.
- **Sketches.** All are in `sketches/` with logs and are screen-grade: a1-a5, cmono, i12, i13, i16, a8, a9.

## REACTIVATED (2026-12-12 ~17:00 UTC, coordinator): audition 10 = I20, sketch lane, time box 2 h

The claim (charter C2, `ideas/scout_2026-12-12d.md`, main 46ae0a8): the separated-layer stress is not a function of
the local layer state; hump and step differ at matched local state and line up better by age x_s/θ0.

**Decisive test (declared before computing; the scout's kill rule, made operational).** Script
`sketches/a10_i20_separated.py`, committed before it is run.

*Data.*
- Hump: `data/hump_greenblatt2006_2dpiv` (regions 1-3), columns at x/c 0.70-1.10 every 0.025 (region seams
  avoided), wall distance d from `Coords_backend.dat` / the floor.
- Step: `data/backstep_driver1985_profiles` α = 0 and α = 6°, stations 1 ≤ x/H ≤ 6 (before reattachment), y < 3 H.
- Mehta r = 0.5 (`data/mixing_layer_mehta1991`): reported as the plane-layer reference, not part of the kill
  rule.

*Per column.*
- ΔU = U_max − U_min.
- Stress peak at k_pk = argmax(−uv).
- Widths: δ_ω = ΔU / max(∂U/∂y), with 1-2-1 smoothing, above the U_min point; b_uv = the width where −uv > ½ peak;
  θ_ml = ∫(U − U_min)(U_max − U)/ΔU² dy, taken from U_min up to U_max.
- Measures: s1 = −uv_pk/ΔU²; s2 = ν_t/(ΔU δ) with ν_t = −uv_pk / (smoothed ∂U/∂y at k_pk), for each width δ.
- Local groups:
  - g1 = d_pk/δ, the wall distance of the peak over the width;
  - g2 = λ = ΔU/(U_max + U_min);
  - g3 = (δ/ΔU²) dp/ds, with dp/ds = ½ dC_p/dx from the wall C_p (hump `noflow_cp.exp.dat` in c; step
    `cp_table2.csv` in H), in units of the reference velocity of each data set;
  - g4 = δ/R, with 1/R = dφ/dx and φ = atan(V/U) at the stress peak, differenced between neighbouring columns
    (step: stations; hump: ±0.025c).
- Age: a = x_s/θ0. Hump: x_s = x − 0.665c, θ0 = 0.003c (range 0.002-0.004). Step: x_s = x, θ0 from
  `pitot_theta_ue.csv` at the step lip. (The scout used 0.15 H for α = 0; the script prints what it uses.)

*Matching.*
- For each group g and each width, take the overlap of the hump and step g-ranges.
- Interpolate the step measure against g, using the step points sorted by g and the α = 0 and α = 6 sets pooled,
  at each hump point inside the overlap.
- Hump/step ratio for that (group, width, measure) = the median over the matched hump points. It needs at least 3
  matched points; otherwise the entry is "no overlap" and is reported, not scored.
- Primary joint match, as in the scout's anomaly 1: hump and step points with |ln((d_pk/δ)_h/(d_pk/δ)_s)| ≤ 0.25
  and |λ_h − λ_s| ≤ 0.2. The ratio is the median over all such pairs, per width and measure.

*Verdict (scout's rule).*
- **DIES** if either:
  - the primary joint-match ratio of s1 or s2 is below 1.4 for any width;
  - any single group g1-g4 collapses both flows, i.e. every matched hump/step ratio for that group lies in
    [0.8, 1.2] for s1 under at least one width. That group is then reported as the seed of a local rule.
- **SURVIVES** if the joint ratio is ≥ 1.4 for every width and both measures, and the age collapse is better than
  every local group. Age collapse is |median ln(hump/step ratio matched in a)|, and it must be smaller than the same
  statistic for each of g1-g4 under each width, for s1.
- Otherwise (no death and no survival): INCONCLUSIVE, reported as such.

*Weak points, stated in advance:*
- two experiments;
- PIV uv error up to 20%;
- hump θ0 uncertain by about 2x;
- hump slot or cavity not excluded;
- hump region 1 reaches only about 0.074c above the wall (U_max may be truncated at x/c ≤ 0.73);
- the step α = 6 (diverging roof) has its own pressure gradient.

Process note: before this commit, the script was executed once with all output discarded (an unintended smoke run; exit 0, no numbers seen). The committed script is the one run for the verdict.

**Audition 10 (I20) verdict, by the declared rule: SURVIVES (screen-grade).** `sketches/a10_i20_separated.py`
(committed at b13ace6) + `.log`; post-hoc sensitivity in `a10_i20_posthoc.py` + `.log`.
- **Joint match** (d_pk/δ within ±25%, λ within ±0.2). The hump/step median ratio is:

  | width | s1 = −uv_pk/ΔU² | s2 = ν_t/(ΔU δ) |
  |---|---|---|
  | δ_ω | 2.35 | 2.52 |
  | b_uv | 2.18 | 1.46 |
  | θ_ml | 2.36 | 2.93 |

  All are ≥ 1.4, with 15-38 pairs per entry and pair ranges down to 0.95-1.15.
- **Single groups** (s1). No group collapses both flows within ±20%. The |median ln ratio| is:

  | group | value |
  |---|---|
  | g1 = d_pk/δ | 0.81-1.09 |
  | g2 = λ | 0.67 |
  | g3 = (δ/ΔU²) dp/ds | 0.40-0.51 (only 6-8 matched points) |
  | g4 = δ/R | 0.49-0.60 |
  | age x_s/θ0 | 0.26 (median ratio 1.30, only 4 matched points) |

  Age is the best of the five but is not a collapse.

**Weak points (stated with the result):**
- There are two experiments.
- PIV uv error is up to 20%. If the hump uv were 20% high, the b_uv/s2 joint ratio would drop to 1.22, below 1.4;
  that is the one fragile reading. The other readings stay ≥ 2.1.
- Hump θ0 is uncertain by about 2x. Over θ0 0.002-0.004c, the age match has only 2-6 points and median 1.19-1.30, so
  the age "collapse" is weak and thin.
- The step b_uv is quantised by the 0.1 H profile spacing.
- The hump curvature g4 comes from noisy V differences.
- The hump slot or cavity is not excluded. Region 1 reaches only 0.074c above the wall, so U_max at x/c ≤ 0.73 may
  be truncated.
- The step α = 6 has its own pressure gradient. Its dp/dx is small, about 0.02, against 0.1-1.2 on the hump; that is
  why g3 overlaps at so few points.

**Reading.** At matched wall proximity and velocity ratio, the hump's separated layer carries about 2-2.5 times the
stress of the step's, by every width and both measures. No single local group, whether pressure gradient, curvature,
proximity or λ, brings the two flows within ±20%. The local layer state does not fix the stress. Age since
separation (x_s/θ0) narrows the gap to about 1.2-1.3x but does not close it, and its overlap is thin. So a
history (transported) quantity is indicated but not identified. The largest residual local candidate is the
pressure gradient (g3, ratio 1.5-1.7). It is the only group that differs systematically between the two flows: the
hump layer separates and develops under a strong adverse gradient, and the step layer under almost none.

**Proposed derivation entry (claim lane, class statement), for the coordinator to reserve.** "D-next: no closure
whose separated-shear-layer stress is a function only of local mean-flow invariants, wall distance and same-station
layer quantities (ΔU, δ by any of the three widths, λ, d_pk/δ, (δ/ΔU²) dp/ds, δ/R) can match the committed hump
and step profiles together within the PIV error."
- **Exact content.** A matching argument: if s = F(local groups) for one F, then equal arguments give equal s.
- **The data part.** The committed script and log, made machine-checkable (R11). It is an assumption test on two
  experiments, not a proof.
- **Scope.**
  - The class is functions of the listed groups only.
  - A function of several groups jointly needs joint matches. The script matches only (d_pk/δ, λ) jointly, and the
    pressure-gradient group is thinly matched. The entry must either match (d_pk/δ, λ, dp/ds) jointly or scope the
    claim to the groups matched.
  - The b_uv/s2 reading must carry the uv-error caveat.
- **Judge risks.**
  - Two experiments, and PIV-against-LDV systematic differences.
  - θ0.
  - The slot.
  - Whether "local" should include the wall-normal pressure gradient (curvature) at the stress peak rather than the
    wall C_p.

### D53 (reserved 2026-12-12): the I20 class statement, claim lane. Choices declared before the check script runs

The check script is `validation/turbmom_d53_separated_local.py`, with paths relative to the script file. The choices:
1. **Matching is exact and joint, by interpolation, not by bins.** The step points (α = 0 and 6 pooled) are
   triangulated in the plane (g1 = d_pk/δ, g2 = λ). Each step measure is linearly interpolated (Delaunay) to every
   hump point inside the step hull, and the ratio is taken there. This replaces audition 10's ±25% / ±0.2 bins, and
   it assumes F is continuous and sampled well enough by the step (assumption A-D3). A 3-group joint match in
   (g1, g2, g3) is attempted the same way in 3-D. With too few points (< 3 inside the hull), the claim is scoped to
   (g1, g2) and g3 is named as the open residual. Single groups g3 and g4 are reported separately as in audition 10.
2. **Claim threshold, at the error edge.** The statement is that no F of the class reproduces both flows within
   ±20%, the same tolerance as the collapse criterion. The hump uv may be up to 20% high, so a matched ratio counts
   against the class only if ratio/1.2 > 1.2, i.e. raw ratio > 1.44. The claim is made per (width, measure) reading
   on the median of the matched ratios. Every reading is reported. Readings that fail 1.44 are excluded from the
   claim and named, not dropped silently. No measure is dropped in advance.
3. **Exact part, by machine.** Sympy shows that every group and measure is invariant under the separate rescalings
   of each experiment (U → aU, lengths → bL, p → a²p, uv → a²uv), so the two data sets can be compared without
   shared reference scales. The matching argument (F(g_h) = F(g_s) when g_h = g_s, so the ratio is 1 up to data
   error) is stated as logic, not computed.
D53 written (`reports/turbmom_derivations.md`), with check script `validation/turbmom_d53_separated_local.py` (+ log;
committed at dc6098f before its first run; verify_logs OK). The claim is scoped to (d_pk/δ, λ) jointly, with 5 of
6 readings above 1.44 raw. b_uv/s2 (1.39) is excluded, and g3 jointly is the open residual (0-2 hull points).

### 2026-12-12, audition 11 = I19 (two-band energy), sketch lane, time box 3 h; declared before any code is run

**Paper check: does D52's lemma extend?** No, and it gives no kill without a run. In a constant-stress layer
(τ = τ_w), with gradient diffusion and ν_t = C k²/ε_P (or C k_P²/ε_P), write k_i = k_i(s), ε_i = e_i(s)/y with
s = ln y. Every term of the four equations then scales as 1/y (k equations) or 1/y² (ε equations):
- P = τ²/ν_t = τ² e_P/(C k² y);
- the diffusion terms are d/dy(ν_t dk/dy) = y⁻¹ d/ds(C k² e_P⁻¹ k_s) / … (same power);
- so the core system is autonomous in s, as in D52.

There are two differences.
- **(i) No monotonicity lemma.** The system has order 8, not 2, and D52's monotonicity used a 1-D first integral. A
  multi-field autonomous system can approach its fixed point non-monotonically.
- **(ii) The centre now forces a departure.** ε is transported, so the Couette centre symmetry needs ε′ = 0 at
  y = h. The equilibrium log solution has ε ∝ 1/y, i.e. ε′ ≠ 0, so it does not satisfy the centre condition, and
  the core must depart from equilibrium near the centre. In D52, ε = τ^{3/2}/(κd) was prescribed with d the
  distance to the nearest wall, so the centre kink was built in and no centre condition acted on ε.

So the core of this model can have a departure of its own, driven by the centre, and D52 §6 already excluded
transported-ε closures. Whether that departure raises τ/k toward the centre is not settled on paper, so a run is
needed.

**Implementation (sketch, `sketches/a11_i19_twoband.py`).**
- **Model (a): Kim & Chen 1987, as published** (NASA CR-179222), taken from the prior-art report (main 1514b55; the
  agent read the scanned pages).
  - Fields k_P, k_T, ε_P, ε_T, with P = ν_t S².
  - Equations: k_P: P − ε_P; k_T: ε_P − ε_T; ε_P: (0.21 P² + 1.24 P ε_P − 1.84 ε_P²)/k_P;
    ε_T: (0.29 ε_P² + 1.28 ε_P ε_T − 1.66 ε_T²)/k_T.
  - Diffusion: ν_t/σ with σ_k 0.75 and σ_ε 1.15. ν_t = 0.09 k²/ε_P, with k = k_P + k_T.
  - Why this model: it is the one model with a complete published constant set for wall flows (wall functions,
    channel tested) and the best published step result (6.3 H). HLS has flow-dependent coefficient functions and
    free-shear correction terms; Chen 1985 is close to it; Duncan 1993 is free-shear only.
  - Risk: I have not read the equations from the source myself. They are as reproduced in the prior-art report.
- **Model (b): the same equations and constants with ν_t = 0.09 k_P²/ε_P** (the untried variant).
- **Wall treatment (Kim & Chen use standard wall functions; it is applied identically in both flows and lives in
  the 1-D driver, not in the closure).**
  - The domain starts at y⁺ = 50.
  - ε_P = ε_T = u_τ³/(κ y) there, with κ 0.41.
  - The k fluxes are zero there, the standard wall-function condition.
  - U(y_w) = u_τ(ln(E y⁺)/κ) with E = 9.0.
  - This uses y, in the driver's wall function, as the published model does. The closure object itself has fields
    only.
- **Flows.**
  - Couette at Re_τ 500: τ = τ_w, half gap, symmetric centre (all fields with zero gradient).
  - Channel at Re_τ 550: τ = τ_w(1 − y/h), symmetric centre.
  - Steady state is reached by pseudo-time marching. Two grids (n and 2n), and the verdict uses the fine grid if
    the two agree within 2%.
- **Measured references.**
  - Couette τ/k rises by +0.034 from y/h 0.3 to 0.97 (LM 100π).
  - Channel C_f = 2/U_b², with U_b from the HJ 550 profile.

**Kill rule (the coordinator's, per variant).** The variant dies if either:
- its Couette-core τ/k (k = k_P + k_T for both variants, so it compares with measured k) changes by ≤ +0.010 from
  y/h 0.3 to 0.97;
- its channel C_f misses the DNS value by more than 5%.

A variant survives only if neither holds. All numbers are screen-grade.

**Audition 11 (I19) verdict, by the declared rule: both variants DIE (screen-grade).** The script is
`sketches/a11_i19_twoband.py`, committed before the run at 45a72aa, with a vectorised banded solve and an explicit
2% grid check added at d71a623, also before the run. The log is `.log`. Both grids (161 and 321 points) agree to 4
digits.

| Variant | Couette τ/k, y/h 0.3 → 0.97 | Rise (measured +0.034) | Channel C_f (Re_τ 550) |
|---|---|---|---|
| (a) Kim & Chen 1987 as published, ν_t = 0.09 k²/ε_P | 0.306 → 0.303 | −0.003 | −7.6% |
| (b) ν_t = 0.09 k_P²/ε_P | 0.249 → 0.246 | −0.002 | −10.4% |

- Both fail both conditions.
- k_P/k is 0.81 at y/h 0.5 in the Couette core.

Reading:
- **Couette core.** With standard wall functions, the core stays at its log-layer equilibrium (τ/k ≈ √C_μ in (a)).
  The paper argument shows that the transported ε_P, ε_T are pushed off equilibrium by the centre condition, but in
  this model that push changes τ/k by less than 0.003. The two bands relax together, and the k_P/k partition is
  nearly uniform across the core. So the "imported large eddies oriented by the local shear" mechanism does not
  appear with these equations and constants.
- **Channel C_f.** The miss may partly come from my wall-function implementation; it is the same in both flows.
  But the rise condition kills both variants on its own, whatever the wall treatment.

Caveats:
- The equations are as reproduced in the prior-art report, not read by me from the source.
- One published model only.
- Wall functions at y⁺ = 50, not wall-integrated.
- Screen-grade.

**I19 is dropped**, by the declared rule. The fact to carry (screen-grade): a published two-band model (Kim & Chen
1987), and its k_P-only ν_t variant, keep the Couette core at τ/k equilibrium within 0.003, so the split spectrum
alone does not produce the core rise.

### D53 revision 1: data-step choices, declared before the revised check script runs (after judge report 1, main 431f1a4)

Dating, stated plainly: all the numbers of audition 10 (593dcde), of D53 r0 (02d2f27) and of the judge's report have
been seen. Every threshold below is set after seeing them.

1. **Threshold.** "One F reproduces both flows within ±20%" means F lies between the flows, within a factor of 1.2
   of each, so the true ratio can be up to 1.2² = 1.44.
   - The data errors are multiplicative: hump PIV uv up to +20% (×1.2), and step LDV uv up to −10% (÷0.9; a ±10%
     band is used elsewhere for the LDV; the README's 2-2.6% sampling error is a lower bound).
   - So a measured s-ratio excludes F only if raw > 1.44 × 1.2 / 0.9 = **1.92**. The same factor applies to s1 and
     s2, since ν_t = −uv/∂U∂y carries the same uv error.
   - **Mixing-length measure** m = l_m/δ with l_m = √(−uv_pk)/(∂U/∂y)_pk. uv enters as a square root, so the error
     factor is √(1.2/0.9) = 1.155 and the exclusion needs raw > 1.44 × 1.155 = **1.66**.
   - The interpolation error (A-D3) is not budgeted. It is reported, by leave-one-out on the step points in the
     (g1, g2) plane, and named as unbudgeted.
2. **Joint curvature.** A (g1, g2, g4) Delaunay match is added (part 3b), scored like (g1, g2) with the same
   threshold, and needs ≥ 3 matched points. If it is not scored, curvature jointly is named as an open residual
   beside the pressure gradient.
3. **Single groups.** Scored at the same thresholds as an exclusion (median ratio > 1.92 for s1). The [0.8, 1.2]
   "collapse" test is dropped as an exclusion. g3 and g4 singly are expected not to exclude; that is reported.
4. **Where the evidence sits.** For every joint reading, the x/c (hump) and the matched ratio of each point are
   printed, together with the count of independent samples, taking columns closer than one δ_ω as one sample.
5. **Class membership.** The members are pruned to rules whose output is s1, s2 or l_m/δ as a function of (g1, g2)
   for δ ∈ {δ_ω, b_uv, θ_ml}. The mixing-length measure is computed (item 1). Rules corrected by g3 or g4, other
   widths, and other local groups (Re, extra strain rates) are not covered.
D53 revision 1 written (scope narrowed; thresholds 1.92/1.66; joint curvature tested; l_m/b_uv NOT excluded, median 0.97 = a surviving local seed; evidence for δ_ω/θ_ml at the hump reattachment end only).
D53 revision 2 (text fixes after judge report 2, SOUND WITH LIMITS); m added to the sympy invariance check.

### 2026-12-12, audition 12 (sketch lane, time box 2 h): is l_m = b_uv · F(d_pk/b_uv, λ) one local rule across step, hump and hill? Declared before any code

Script: `sketches/a12_lm_buv.py`, committed before its verdict run. Screen-grade.

*One definition everywhere* (same code for every flow):
- **Column quantities.** ΔU = U_max − U_min over the column. The peak is k_pk = argmax(−uv).
- **b_uv.** The distance between the two **interpolated** crossings of −uv = ½ peak, searching outward from the peak
  along the contiguous region where −uv > 0. The crossing is linear interpolation between neighbouring points.
- **Mixing length.** l_m = √(−uv_pk)/(∂U/∂y)_pk, with 1-2-1 smoothing of ∂U/∂y. The measure is m_b = l_m/b_uv.
- **Groups.** g1 = d_pk/b_uv (d is the distance from the peak to the wall below); g2 = λ = ΔU/(U_max + U_min).

*Flows.*
- Step: Driver & Seegmiller, α = 0 and 6°, x/H 1-6.
- Hump, reading A: Greenblatt 2006 2-D PIV, x/c 0.70-1.10 every 0.025.
- Hump, reading B: Uzun & Malik 2017 WRLES (`data/hump_uzun2017_wrles`), x/c 0.70-1.10 every 0.02.
- Hill: Krank et al. 2018 DNS (`data/periodic_hill_krank2018`), Re_H 10595, stations inside the bubble (x/H 0.5, 1,
  2, 3, 4). The column runs from the bottom wall up to the U_max point, so the top-wall layer is excluded.

*Matching.* Pairwise, in (g1, g2), by Delaunay linear interpolation on the reference flow's points (each axis
scaled by the reference's std), evaluated at the other flow's points inside the reference hull. The reference is
the flow with more points. The pairs are: hill–step, hill–hump(A), hill–hump(B), hump(A)–step and hump(B)–step. A
pair is scored if it has ≥ 3 matched points.

*Kill rule.* The rule l_m = b_uv · F(g1, g2) **dies** if any scored pair's median matched ratio lies outside
[1/1.66, 1.66] = [0.60, 1.66]. The 1.66 is D53's m threshold: F within ×1.2 of each flow, hump uv ×1.2, step uv
÷0.9. It is applied to every pair, which is lenient for the DNS and LES pairs. It **survives** if every scored pair
is inside and at least one pair involving the hill is scored. Otherwise the result is INCONCLUSIVE.

*Reported, not in the rule:*
- per-point ratios and x locations;
- the same with δ_ω in place of b_uv, as a control that should fail;
- the number of independent samples (columns closer than one δ_ω count as one).

**Audition 12 verdict, by the declared rule: SURVIVES (screen-grade, with thin margins).** The script is
`sketches/a12_lm_buv.py` (committed at 4a9ace9 before the run) with its `.log`.

Rule width b_uv, matched medians:

| Pair | n | Median |
|---|---|---|
| hill/step | 4 | 1.42 |
| hill/hump PIV | 3 | 1.13 |
| hill/hump WRLES | 2 | not scored |
| step/hump PIV | 6 | 0.75 (hump/step 1.33) |
| step/hump WRLES | 3 | 0.68 (hump/step 1.47) |

All scored pairs are inside [0.60, 1.66].

The control with δ_ω dies: hill/step 1.93 and step/WRLES 0.60. That is consistent with D53.

Reading:
- l_m/b_uv lies in 0.10-0.18 on the step, 0.13-0.25 on the hump (PIV), 0.14-0.20 on the hump (WRLES) and 0.16-0.20
  on the hill.
- The step is the low outlier by about 1.3-1.5x. The rule passes only because the threshold allows ×1.44 true
  spread plus the data error.
- The WRLES confirms the PIV's level for this measure. The hump/step ratio is 1.47 (WRLES) against 1.33 (PIV), so
  the PIV is not biased high here.
- The pairs with a DNS or LES member are judged at the lenient 1.66. A strict threshold for hill/step (DNS against
  LDV: 1.44 × √(1/0.9) = 1.52) would still pass at 1.42.
- Matched counts are small (3-6).

Caveats:
- One definition (interpolated b_uv) in all flows.
- b_uv has no unique 2-D definition (D39), so a rule l_m = b_uv · F is a layer-scaled algebraic length. It meets
  R11's problem before any claim: it would need a field definition of the half-stress width.

The fact to carry (screen-grade): across step, hump and hill, l_m/b_uv at matched (d_pk/b_uv, λ) varies by at most
about 1.5x. That is far less than −uv/ΔU², ν_t/(ΔU δ) or l_m/δ_ω, which vary by 2-3x.

### Audition 12b: F fixed first, then a prediction (the coordinator's additions (a) and (b)), declared before running

Order of events: audition 12 ran (a9cabf6) before the coordinator's additions arrived. In it, F was not fixed on one
flow, and the hill at Re_H 10595 has been seen. So 12b uses a flow that has **not** been looked at: the hill at Re_H
5600, from the same files (no Re 5600 number has been computed or seen).
- **F's arguments:** g1 = d_pk/b_uv and g2 = λ, with b_uv from interpolated half-level crossings, as in a12.
- **F is fixed** as the Delaunay-linear surface (axes scaled by the pooled std) through the pooled points of the
  step (D&S α = 0 and 6) and the hump PIV (reading A). No constant is fitted; F is the measured surface.
- **Prediction:** m_b = l_m/b_uv at the Re_H 5600 hill stations x/H 0.5, 1, 2, 3, 4 that fall inside the F hull.
- **Kill:** the rule dies if the median of measured/predicted at the Re 5600 hill lies outside [0.60, 1.66], the
  same threshold as a12. It is INCONCLUSIVE with fewer than 3 points inside the hull.
- **Reported, not in the rule:**
  - the leave-one-out error of F on its own points (|predicted/measured − 1| per point, median and maximum);
  - the same prediction for the hump WRLES and the Re 10595 hill, both already seen.

**Audition 12b verdict, by the declared rule: SURVIVES (screen-grade).** The script is
`sketches/a12b_lm_buv_predict.py` (committed at 1f490c6 before the run) with its `.log`.
- **F:** the measured l_m/b_uv surface through 31 step and hump-PIV points. Its own leave-one-out error is median
  14%, maximum 50% (n 23).
- **Prediction for the unseen hill at Re_H 5600:** measured/predicted = 1.02, 1.63, 0.99, 1.17, 0.92 at x/H 0.5, 1,
  2, 3, 4. The median is **1.02** (n 5).
- **Seen, reported only:** WRLES median 1.19 (n 21, range 0.73-1.31); hill Re 10595 median 1.11 (n 5).

Caveats:
- Re 5600 is the same geometry as Re 10595, which was seen in a12, so it is a weakly independent prediction (an
  unseen Reynolds number, not an unseen flow).
- The x/H 1 point misses by 1.6x, inside the error but not small.
- The scatter of the prediction is within F's own leave-one-out error.
- The R11 caveat stands: b_uv has no field definition.

### 2026-12-12, paper step: field-defined lengths that reduce to b_uv (coordinator's step 1)

Here τ_s = −a_ij S_ij/|S| is the stress projected on the strain, a frame-invariant scalar that equals −uv in a thin
shear layer, and ' is the derivative normal to the layer (in 2-D, ∇ or ∇²).

| Candidate | In a Gaussian-like shear layer | Log layer | Channel centre | Plane/round jet axis | Paper verdict |
|---|---|---|---|---|---|
| (A) stress-gradient length \|τ_s\|/\|∇τ_s\| | → ∞ at the stress peak (τ′ = 0) | ∞ (τ const) | 0 ← (1−η)h | 0 (τ = 0) | **drop**: singular exactly at the peak, where it is needed |
| (A′) stress-curvature length √(\|τ_s\|/\|∇²τ_s\|) | = σ ∝ b_uv at the peak, but ∞ on the two inflection lines of τ inside every layer | ∞ | ∞ (τ″ = 0) | ∞/0 | **drop**: R10. It is singular on curves inside every layer, so it is not defined pointwise |
| (B) log-curvature length L_lc = (−∇² ln\|τ_s\|)^(−1/2) | = σ = b_uv/2.355 **everywhere in the layer** for a Gaussian τ (−(ln τ)″ = 1/σ²) | ∞ (τ const) | h(1−η) → 0 at the centre | → distance to the axis (τ ∝ r near the axis) | **survives as a component only** (below) |
| (C) shear-rate curvature length √(S/\|∇²S\|) or (−∇² ln S)^(−1/2) | ∝ δ_ω (the S width) | ∞ | S → 0 | 0 | **drop**: it reduces to δ_ω, which D53 excludes |
| (D) energy log-curvature (−∇² ln k)^(−1/2) | ∝ the k width, which is wider than b_uv and not shown proportional to it | ∞ | undefined (k has a minimum, so (ln k)″ > 0) | finite (k > 0) | **drop** for now: undefined at the channel centre, and not b_uv |
| (E) von Kármán length κ\|S\|/\|∇S\| (SAS/I7) | ∞ at the inflection (S′ = 0), which is the stress peak | κy | ∞ | ∞ | **drop**: singular at the peak. It is also another line's ground (I7) |

**(B) against the requirements.**
- R1 and R3: met.
- R2: met with τ_s (invariant); not met with −uv.
- R5 and R8: met.
- R6: L ≥ 0, met where defined.
- R7: τ ~ y³ gives −(ln τ)″ = 3/y², so L = y/√3 near a wall. That is finite and proportional to wall distance with no
  d in the rule.
- **R4 and R10 fail on their own:**
  - L_lc is undefined where ln|τ_s| is convex: exponential or algebraic tails, and the log layer, where it is ∞.
  - It vanishes at the channel centre and on the jet axis.
  - So (B) must be combined with a second length, either min(L_lc, ·) or a harmonic sum. With κd that is the
    incumbent's ground (ruled out as a foundation). With a transported k^{3/2}/ε, it becomes a transported model
    with a shape cap.
- R11: a pointwise field quantity, computable in `rans2d` from second derivatives of a field. It is noisy but
  defined.
- **Conclusion:** (B) is the only candidate that reproduces b_uv inside the layer with no layer search. It is not a
  complete rule. It is a separated-layer and free-shear component that needs a companion length.

**Round/plane (D45/D48/D51).** These classes are stress closures T(ξ, f, −f′) that are local in the similarity
variable: the defect and its gradient. A length from −∇² ln|τ_s| depends on the solution's own stress curvature,
which turns the similarity problem into a higher-order ODE for τ. So it is **outside** classes C, C_f and C_mono,
and the round-faster-than-plane theorems do not apply to it. Near the axis L_lc ≈ r: in the round jet, ln τ ~ ln r
with ∇² of the axisymmetric form, which differs from the plane case's ln y. So the ordering could differ, but it is
not predicted on paper. Only a solve would tell, and none is run here.

**Declared test (coordinator's step 2), before running.** Script `sketches/a13_Llc.py`, committed before its run.
- **L_lc at the stress peak** of every column (step α 0 and 6, x/H 1-6; hump PIV; hump WRLES; hill Re_H 10595,
  stations 2-6) is computed as follows: fit ln(−uv) by least squares with a quadratic in y over the contiguous
  points where −uv > ½ peak, and set L_lc = (−2c₂)^(−1/2). This equals −(ln τ)″ smoothed over the core. Columns
  with fewer than 4 points in the core, or with c₂ ≥ 0, are reported and skipped.
- **The measure** is m_L = l_m/L_lc, with l_m as in a12. Groups: d_pk/L_lc and λ.
- **Rule** (as in a12): pairwise Delaunay matching. The rule dies if any scored pair's median lies outside
  [0.60, 1.66]. It survives if every scored pair is inside and a hill pair is scored.
- **Reported:** L_lc/b_uv per flow (median and range), and the leave-one-out error of the step+hump-PIV surface.

Process note (audition 13): the first run (6ff194b) lost the pairwise verdict section to a script-assembly bug. It printed only L_lc/b_uv, the per-column values and the leave-one-out error, and no pair medians. The fix restores the pair loop unchanged from a12, and it was committed before the verdict run. The per-column l_m/L_lc values had been seen.

**Audition 13 (the log-curvature length L_lc) verdict, by the declared rule: DIES (screen-grade).** The script is
`sketches/a13_Llc.py`, fixed at 0e26327 before the verdict run, with its `.log`.
- **Pair medians:** hill/step **1.76** (n 4, outside 1.66); hill/hump PIV 1.10; hill/WRLES 1.22; step/hump PIV
  0.71; step/WRLES 0.66.
- **Reference:** the a12 b_uv rule survives again in the same run, with identical numbers.
- **L_lc/b_uv per flow:** hump PIV 0.450 (0.41-0.48); WRLES 0.435 (0.42-0.47); hill 0.424 (0.42-0.44); step 0.448
  (0.38-0.59). A Gaussian gives 1/2.355 = 0.425.
  - So the field length tracks b_uv with a nearly constant ratio in the hump and hill, which is the point of the
    candidate.
  - On the step the ratio scatters, because the step core has only 3-10 LDV points (two α = 0 and 6 columns at x/H 1
    have under 4 and are skipped).
- The leave-one-out error of the step + hump-PIV surface is median 20%, maximum 82%, against 14%/50% with b_uv.

Reading, not a rescue: the second-derivative estimate on the coarse step profiles adds about 20-30% of scatter. That
is enough to move hill/step from 1.42 (b_uv) to 1.76 (L_lc). The verdict stands by the rule, and no re-run with
another estimator is planned unless the coordinator asks for one. Paper result (unchanged by the data): L_lc is the
only candidate field length that reduces to b_uv inside a layer, and it needs a companion length (log layer, channel
centre, jet axis).

### Audition 14 (declared before running): the L_lc test with the resolved step DNS in place of the D&S LDV

The data are Le, Moin & Kim 1997 (`data/backstep_le_moin_kim1997`, committed at 8b57eb6/46daf92). Only x/h 4 and 6
lie inside the separated layer (x_R ≈ 6.28 h). Those two columns are the "step" flow; the other flows are unchanged
from audition 13 (hump PIV, WRLES, hill Re_H 10595). The interval [0.60, 1.66] and the ≥ 3 matched-point rule are
unchanged, and L_lc and b_uv are computed by the same code as a13.

Stated in advance:
- A death here closes L_lc as a b_uv surrogate. A survival only reopens it as a component, since it still fails R4
  and R10 alone.
- With two step columns, no pair that includes the step can reach 3 matched points (the step side has 2). So the
  declared rule is expected to return **INCONCLUSIVE** by construction. I am running it anyway, because the rule,
  not my expectation, decides.
- The step columns' L_lc/b_uv and l_m/L_lc are reported against the D&S values, as a resolution check outside the
  rule.

Script: `sketches/a14_Llc_lmk.py`. It reuses a13's functions with the step loader swapped, and is committed before
its verdict run.

**Audition 14 result.** Script `sketches/a14_Llc_lmk.py` (committed at 60c34f0 before the run) with its `.log`.
- **By the letter of the declared code, the verdict prints SURVIVES**, because the hill–hump pairs (1.10 and 1.22,
  unchanged from a13) are scored and inside the interval.
- **But no pair with the step was scored.** step–hill had 0 matched points and step–hump 1 each, as stated in
  advance. The step question, which is the whole point of a14, is therefore **INCONCLUSIVE**. I report it as
  INCONCLUSIVE, not as a survival: it does not reopen L_lc.
- **Resolution check, outside the rule:**
  - The resolved DNS step layer gives L_lc/b_uv = 0.430 (x/h 4) and 0.435 (x/h 6), from 86 and 81 core points.
    That matches the hump (0.435-0.450), the hill (0.424) and the Gaussian value (0.425).
  - The D&S LDV gave 0.38-0.59.
  - So the D&S scatter disappears with resolved data, which supports the resolution hypothesis. It is still a
    hypothesis: two points, a different Re (5100) and a different inflow.
  - The single unscored step ratios of l_m/L_lc are 0.68 (against the hump PIV) and 0.84 (against the WRLES).

### Paper only: the companion problem for L_lc (coordinator's request)

Requirements: (i) reduce to a known scoring form on parallel wall flows; (ii) use L_lc only as a cap or source in
free or separated layers, with no switch and no wall distance; (iii) not ruled out, and not I19 prior art.

1. **Cap form, l = min(l_t, c L_lc) with l_t = √k/ω or k^{3/2}/ε. (i) fails.** In channel and pipe flow the shear
   stress is linear: τ = τ_w(1 − y/h), so −(ln τ)″ = 1/(h − y)² and L_lc = h − y is finite and → 0 at the centre.
   The cap acts in the whole channel core and forces ν_t → 0 at the centreline, so the model does not reduce to its
   base form on the channel and pipe rows. This holds for any monotone use of L_lc. It acts like a distance to the
   τ = 0 line, which is R61's zero-stress ownership in field form (D42/D43 ground).
2. **Use the stress curvature itself, not ln|τ|.** Let L_c = √(τ_s/(−∇²τ_s)), defined where ∇²τ_s < 0 and ∞
   otherwise. Then L_lc² · (1 + 1/Π) = L_c², with Π = −ττ″/τ′², the "peakedness" of τ. In a Gaussian layer core
   L_c = L_lc = σ. Built on the **total** shear stress τ_tot,s = −(a_ij − 2νS_ij)S_ij/|S|, which is exactly linear
   in channel and pipe flow and constant in Couette flow, ∇²τ_tot = 0 on every parallel wall flow, so L_c = ∞
   there. As a **cap** this meets (i) exactly and (ii). But a cap can only lower the length, and D53 and the hump
   data say that local rules give the separated hump layer too little stress (SA gives about half). **A cap is the
   wrong direction.** It also cannot be turned into a floor smoothly, because L_c jumps from finite to ∞ at the edge
   of its domain.
3. **Source form (the candidate that meets (i)-(iii) on paper).** Let g = max(0, −∇²τ_tot,s/τ_tot,s) (units 1/L²;
   zero on every parallel wall flow, in log layers and on the jet axis, where τ is linear). Add to the ω equation of
   a wall-distance-free k-ω base
       S_ω = −C_s ω · (l_t² g) · (c² − l_t² g)₊,  with l_t = √k/ω.
   It vanishes where g = 0 and only raises l_t toward c·L_c = c/√g in shear-layer cores, where the stress is locally
   concave. It is continuous in its local arguments: a ramp, not a switch.
   - (i): the model reduces **exactly** to the base k-ω on channel, pipe and Couette, because τ_tot is linear or
     constant there. It does not reduce exactly on the BL rows: the ZPG and APG outer layers have concave τ, so the
     term acts there. That is a risk to L3 and L4.
   - (ii): there is no wall distance in the closure. The only use of wall distance is the k-ω ω wall boundary
     condition at the first cell, which is a boundary condition, not a closure term; that must be stated. There is
     no switch.
   - (iii): it is not a local algebraic shape law, not wall ownership and not a stress lag. It is not I19's two-band
     energy. Prior art is **unknown**: a stress-curvature source in a length or ω equation needs a prior-art check
     before any derivation. It is related in spirit to SAS/von Kármán-length sources (I7 ground), but built on the
     stress, not the velocity.
   - Constants: c ≈ 0.3-0.46 from a12/a13 (l_m/L_lc), and C_s new, so two new constants.
   - The risks:
     - g comes from second derivatives of the solution's own stress, so it is implicit and noisy;
     - it acts in BL outer layers;
     - it says nothing yet on why the step and the hump differ at matched local state (D53). It is a local source,
       although the stress it raises is then transported.
   - Round/plane: the model is outside classes C, C_f and C_mono (it is transported), so D45/D48/D51 do not decide
     it.

**Verdict on paper:**
- (1), the cap with L_lc, is killed by (i) on the channel and pipe.
- (2), the cap with L_c, meets (i) and (ii) but works in the wrong direction.
- (3), the source, meets (i) on parallel wall flows and meets (ii). For (iii) it needs a prior-art check, and it
  risks the BL rows.

Nothing is run. If the coordinator wants (3) pursued, the next steps are a prior-art request, then a sketch with a
declared kill test: the hump separated-layer stress level in a 2-D solve against SA, with the BL rows unchanged
within 2%.

### Companion (3), paper only (coordinator's (a)-(c)); nothing is run until the prior-art report arrives

**(a) Exact form.**
- R_ij = ⟨u_i u_j⟩, S_ij = ½(∂_jU_i + ∂_iU_j), |S| = (2 S_ij S_ij)^{1/2}.
- The total shear stress resolved on the strain is τ_s = −(R_ij − 2ν S_ij) S_ij/|S|.
  - In a thin layer (S₁₂ = U′/2) this is τ_s = (−uv + νU′)·sgn(U′): the total shear-stress magnitude in the sense of
    the strain.
  - Equivalently, τ_s|S| = −R_ij S_ij + 2νS_ijS_ij, the total mean-energy drain (turbulence production plus viscous
    dissipation of the mean flow).
- g = max(0, −∇²τ_s)/τ_s where τ_s > 0, and g = 0 where τ_s ≤ 0 (counter-gradient zones).
- ∇² is the scalar Laplacian of the scalar field τ_s in physical coordinates: ∂_xx + ∂_yy in plane flow, and
  ∂_xx + r⁻¹∂_r(r∂_r) in axisymmetric flow.
- **Invariance.** τ_s is built from R_ij and S_ij, so it is Galilean and rotation invariant. Its Laplacian is a
  scalar, so it is invariant too. It is not invariant in rotating frames, which is not required.
- **Where τ_s changes sign or touches 0:**
  - Channel or pipe centre, and the jet axis: τ_s = |τ_xy| is V-shaped (convex kink), so ∇²τ_s ≥ 0 and g = 0.
  - Edge tails: convex, so g = 0.
  - Wall jet: τ_xy changes sign away from S = 0, so there is a band where τ_s < 0, and there g = 0. At the
    crossing where τ_s → 0⁺ with linear τ_xy, g is 0/0.
- **Open issue, not hidden.** A regularisation is needed there. The candidate is a k floor in the denominator,
  g = max(0, −∇²τ_s)/max(τ_s, ε_τ k). It is a closure choice, and its value is not fixed.
- Parallel wall flows (channel and pipe: τ linear or |linear|; Couette: τ constant) give ∇²τ_s = 0 away from the
  centre kink, so g = 0. That reduction is exact.

**(b) What the source does, on paper.** S_ω = −C_s ω (l_t² g)(c² − l_t² g)₊ drives l_t up toward c·L_c, with
L_c = g^{−1/2}. Its strength scales with l_t² g = (l_t/L_c)², so it is weak where l_t ≪ L_c.
- **ZPG boundary layer.**
  - The momentum equation at the wall gives τ_tot ≈ τ_w − O(y³), so τ″ ~ −y. g is small near the wall and grows
    outward. The outer τ is concave up to about the half-height and convex in the edge tail.
  - With a cubic model τ/τ_w = 1 − 3η² + 2η³, L_c ≈ 0.41-0.57 δ over η 0.05-0.3, so c·L_c ≈ 0.12-0.26 δ for
    c 0.3-0.46. The measured outer l is 0.074-0.086 δ₉₉ (L3).
  - **So the source would raise the ZPG outer length above the measured value unless the strength factor keeps it
    small: this is the main paper risk.**
  - In the log layer, l_t = κy ≪ L_c, so the drive is (κy/L_c)² ≈ 0.01: weak.
- **APG boundary layer.** The stress peak moves off the wall and the profile is concave around it, so g is large
  and L_c is about the width of the peak. The source raises l there. L4 asks for a 15-25% *shorter* outer length at
  β 2-3, so this is again a risk in the wrong direction unless c·L_c ≤ l_m there.
- **Plane mixing layer.** τ is near-Gaussian, so L_c = σ = b_uv/2.355 in the core, and the source drives
  l → c σ ≈ (0.13-0.20) b_uv for c 0.3-0.46. That is consistent with the separated-layer data by construction
  (a12/a13).
- **Plane jet.** Each half-layer has a concave stress peak, where the source acts. The axis is a convex kink with
  g = 0, inactive.
- **Round jet.** ∇²τ_s = τ″ + τ′/r.
  - Near the axis τ ∝ r gives ∇²τ = a/r > 0, so g = 0: the same as the plane jet, inactive.
  - At the peak τ′ = 0, the same as plane.
  - Inner flank (τ′ > 0): the τ′/r term makes ∇²τ less negative, so g is smaller and L_c longer, but l_t/L_c is
    smaller, so the drive is weaker.
  - Outer flank (τ′ < 0): g is larger and L_c shorter, so c·L_c is lower and l is raised less.
  - **Hypothesis on the direction:** the round jet gets a weaker or lower raise on its outer flank than the plane
    jet, so it spreads relatively slower. That is the right direction for round/plane, since base models make the
    round jet too fast. It is not shown; only a solve can say.
  - The model is outside classes C, C_f and C_mono, so D45/D48/D51 do not decide it.

**(c) The smallest decisive test, a priori, with no new solver feature (declared here; not run until the prior art
arrives and the coordinator says go).** Script `sketches/a15_concavity_apriori.py`, to be committed before its run.
- On committed fields, using thin-layer derivatives (∂_yy only, noted as an approximation), compute
  L_c = √(τ_tot/(−τ_tot″)) where τ_tot″ < 0, and the measured l_m = √(−uv)/|U′|.
- **c is fixed on one flow only:** c = median(l_m/L_c) at the stress peak of the hill DNS stations x/H 0.5-4
  (Re_H 10595).
- **K1 (wall flows must not be raised).** In the ZPG BL DNS (`data/bl_zpg_sillero2013`, the Re_θ 4000-6000
  profiles) over η = y/δ₉₉ 0.1-0.6, the source raises l wherever c·L_c > l_m. It **dies** if c·L_c > 1.2 l_m over
  more than a third of that band.
- **K2 (APG).** The same test on the Bobke 2017 APG DNS (`data/apg_bl_dns`, b1n/b2n/m13n/m16n/m18n), η 0.1-0.6, at
  the last station of each case. It **dies** if c·L_c > 1.2 l_m over more than a third of the band in three or more
  of the five cases.
- **K3 (separated layers must be reachable).** At the stress peak of the hump WRLES (x/c 0.70-1.10), the step DNS
  (x/h 4, 6) and the hill Re_H 5600, the target must reach the measured length. It **dies** if
  c·L_c < l_m/1.2 at more than a third of the points.
- It **survives** only if K1, K2 and K3 all pass.
- Channel and Couette are not tested: g = 0 there exactly (a), so the source is inactive by construction. A channel
  DNS check of |τ_tot″| ≈ 0 is reported as a sanity check.
- Screen-grade.

**a15 details, fixed before the script runs (after the coordinator's go):**
- **Regularisation:** L_c = √(max(τ_tot, ε_τ k)/(−τ_tot″)) where τ_tot″ < 0, and ∞ (inactive) otherwise. Primary
  value **ε_τ = 0.01**; also reported at 0.001 and 0.1.
- **Wall-layer derivatives** (ZPG, APG):
  - τ_tot = −uv + ∂U/∂y in wall units, interpolated onto 600 uniform points in η = y/δ₉₉ over [0, 1.2];
  - τ″ from a Savitzky-Golay filter (cubic, window 0.1 δ₉₉, i.e. 51 points);
  - l_m = √(−uv)/|∂U/∂y| from the raw data, interpolated to the same η.
- **Separated-layer peaks** (K3, and the hill that fixes c): at the stress peak τ′ = 0, so −τ″/τ = −(ln τ)″, i.e.
  L_c = L_lc. It is computed by a13's code (quadratic fit of ln(−uv) over the half-level core), and viscous stress is
  neglected there.
- **K1 pooling:** the five Sillero profiles (Re_θ 4000, 4500, 5000, 5500, 6000) are pooled over η 0.1-0.6. K1 dies
  if more than ⅓ of the pooled points have c·L_c > 1.2 l_m; per-profile fractions are also reported.
- **K2:** Bobke b1n, b2n, m13n, m16n, m18n, last station (`idx[-1]`), η 0.1-0.6. K2 dies if 3 or more cases exceed
  ⅓.
- **K3:** hump WRLES x/c 0.70-1.10 (a12 columns), step DNS x/h 4 and 6, hill Re_H 5600 x/H 0.5-4. K3 dies if
  c·L_lc < l_m/1.2 at more than ⅓ of the pooled points.

**Audition 15 (a priori, the stress-concavity source) verdict, by the declared rule: DIES (screen-grade).** The
script is `sketches/a15_concavity_apriori.py` (committed at 8a9173e before the run) with its `.log`. The result is
identical at ε_τ = 0.01, 0.001 and 0.1: the regularisation does not enter in the bands tested, apart from one
b2n median.

c = 0.460, fixed on the hill Re_H 10595 peaks.

| Test | Result | Detail |
|---|---|---|
| K1, ZPG BL | **DIES** | τ_tot is concave over 91-100% of η 0.1-0.6, and c·L_c exceeds 1.2 l_m at 100% of the points. The median c·L_c/l_m is 4.0-5.1, so the source would raise the outer length by about 4-5x. That decides it, not marginally |
| K2, APG BL | **DIES** | 5 of 5 cases, with median c·L_c/l_m 1.7-2.4. **Caveat:** the declared "last station" (`idx[-1]`) has β = −1.23 to +0.15, not the cases' nominal APG β. So K2 did not sample the strong-APG region it was meant for. It dies anyway, and K1 decides alone |
| K3, separated peaks | **passes** | c·L_lc/l_m is 1.25 (WRLES, n 21, 1.00-1.52), 1.45 (step DNS, n 2) and 1.11 (hill 5600, n 5). No point is below 0.83. The target length can reach the measured value in every separated layer |

Reading: a source that drives the length toward c·√(τ/(−τ″)) does the right thing in separated and free shear
layers, but the ZPG boundary layer's total stress is concave over its whole outer region. There L_c is 4-5 times
the measured mixing length divided by c, so any source of this form that is strong enough to matter in the
separated layer would wreck the ZPG outer layer (L3) unless its strength factor (l_t/L_c)² suppresses it. That
factor is about (l_m/(c⁻¹·4.5 l_m))² ≈ 0.01 at equilibrium, but the source would grow as l rises. **Companion (3)
is dropped.**

The fact to carry (screen-grade): concavity of the stress profile does not distinguish a separated or free shear
layer from the outer part of an attached boundary layer. Both are concave. What differs is c·L_c/l_m: about 1.1-1.5
in separated layers and about 4-5 in the ZPG outer layer.

### Audition 16 = I22's gate test (scout 2026-12-12e, Charter 2), declared before any code; data only, screen-grade

**Gate invariant.** I = −l² ∂_yy|Ω|/|Ω| (thin-layer form: |Ω| = |∂U/∂y| and ∇² ≈ ∂_yy; an approximation, stated).
The gate is "on" where I > 0, i.e. where |Ω| has an interior maximum.
- **How l is formed, identically in every flow.** ε is not available for the hump WRLES, the hill, the Sillero ZPG
  or the Bobke APG, so ω is taken as the value that makes the k-ω eddy viscosity match the measured one:
  ν_t = k/ω = |uv|/|S|. That gives ω = k|S|/|uv| and **l = √k/ω = |uv|/(√k |S|)**, with k = ½(uu + vv + ww) and
  S = ∂U/∂y.
- **Derivatives.** Each column is interpolated onto 600 uniform points in η = y/δ, with δ = h (channel, Couette
  half-gap), δ₉₉ (boundary layers) or δ_ω (separated columns, from a12's column code). ∂U/∂y and ∂_yy|Ω| come from
  Savitzky-Golay filters, cubic, window 0.1δ.
- **Regions.**
  - Wall rows: y⁺ ≥ 30 and η ≤ 1.0. Channel and Couette use η ≤ 1 of the half-height.
  - Separated columns: |y − y_pk| ≤ δ_ω around the stress peak.
  - The column value is the maximum of I over its region.

**Rows.**
- **Wall:**
  - channel HJ 550 and 2000;
  - Couette LM 500 100π;
  - ZPG: `bl_dns` (Schlatter) Re_θ 2000 and 3030, and `bl_zpg_sillero2013` Re_θ 4000 and 6000;
  - APG: Bobke b1n, b2n, m13n, m16n, m18n, at two stations each, chosen by β in advance: (i) the station of maximum
    β, and (ii) the second-half station whose β is closest to the second-half median. The β values are 1.12/0.89,
    2.18/1.92, 1.62/0.97, 2.80/1.99 and 4.53/3.36;
  - `apg_kitsios2017`: all stations, if the files read cleanly.
- **Separated:**
  - hump WRLES fresh layer, x/c 0.70-0.85 every 0.01;
  - step DNS (Le, Moin & Kim) x/h 4 and 6;
  - hill DNS at Re_H 5600 and 10595, x/H 0.5-4.

**Kill rule (from the charter, made numerical).**
- (G1) It dies if any wall row's maximum I (outside y⁺ 30) is ≥ I_h,min, the smallest column-maximum I among the
  fresh hump columns. The gate threshold must sit between the two.
- (G2) It dies if the step's median column-maximum I is ≥ the hump's median column-maximum I.
- It survives only if neither holds.

**Reported, not scored.**
- The hill values.
- (G3) For APG points with I > 0 (y⁺ ≥ 30, η 0.1-0.9): the median of (l_m/δ₉₉)_APG / (l_m/δ₉₉)_ZPG at the same η.
  l_m = √(−uv)/|U′|, and the ZPG reference is Sillero Re_θ 4000. Above 1, a stress raise by the gate would hurt L4.
  Below 1, it would help.

Script: `sketches/a16_gate_I.py`, committed before its run. If it dies, I22 closes unbuilt.

**Audition 16 (I22 gate) verdict, by the declared rule: DIES on G1 and G2 (screen-grade).** The script is
`sketches/a16_gate_I.py` (committed at d375038 before the run) with its `.log`.

**G2 is decisive and robust.** The resolved step DNS has a median column-maximum I of 1.82 (x/h 4 and 6: 1.24 and
2.39), against 0.53 in the hump WRLES fresh layer. The hill gives 3.83 (Re_H 5600) and 2.33 (Re_H 10595). The gate
fires harder on the step and the hill than on the hump, so it cannot explain the hump/step stress gap.

**G1 kills too, but on a weak threshold.**
- The first hump columns (x/c 0.70-0.73) have I = 0.06-0.08, so I_h,min = 0.06.
- Rows that reach it: channel HJ 550 (0.12) and HJ 2000 (3.13, at η = 1.00); ZPG Schlatter 3030 and Sillero 4000
  and 6000 (0.07-0.14, all at η 0.10); Bobke m18n (0.07).
- The channel-centre value is an artefact of l = |uv|/(√k|S|) as S → 0.
- Reading, not a rescue: from x/c 0.74 the hump has I ≥ 0.35, which no wall row reaches except that channel-centre
  artefact. So G1 rests on the earliest hump columns. G2 decides anyway.

**G3 (reported, not scored).** Where the gate is on in the Bobke APG cases, the measured l_m/δ₉₉ is 0.83-0.94 times
the ZPG value at the same η. A stress raise by the gate there would push the wrong way for L4.

**I22 is closed unbuilt.** The fact to carry (screen-grade): an interior maximum of |Ω|, measured by I with a
data-matched √k/ω length, is stronger in the step and hill separated layers than in the hump's fresh layer, so it
does not order the hump/step gap. Where it fires in APG layers, the measured length is already below the ZPG value.

### Synthesis, paper only: what D53 and auditions 10-16 jointly require of a field quantity X with l_m ≈ c·X

**Facts used** (all screen-grade except D53, which is judged):
- **F1 (D53).** At matched (d_pk/δ, λ) the separated-layer stress, ν_t and l_m/δ_ω differ between hump and step by
  2-2.5x.
- **F2 (a12, a12b).** l_m/b_uv is not excluded across step, hump PIV, hump WRLES and hill. It varies by at most
  about 1.5x, and its median is 1.02 on the unseen hill at Re 5600.
- **Corollary of F1 and F2.** The hump/step gap sits in b_uv/δ_ω, the width of the *stress* profile relative to the
  width of the *velocity* profile. From the a12 log: b_uv/δ_ω is 0.49-0.71 on the step (D&S) and 0.66-1.0 on the
  hump.
- **F3 (a13, a14).** L_lc = (−∇² ln|τ|)^{−1/2} at the stress peak is b_uv/2.355 within 3% wherever the stress
  profile is resolved: hump PIV and WRLES, hill, step DNS.
- **F4 (a15).** In the ZPG and APG outer layers the total stress is concave over 91-100% of η 0.1-0.6, and
  √(τ/|τ″|) there is 4-5x (ZPG) or 1.7-2.4x (APG) larger than l_m/c, with c = 0.46 from the hill.
- **F5 (a16).** An interior maximum of |Ω| is stronger in the step and the hill than in the hump. It does not order
  the gap.

**Required properties of X:**
- **(P1)** In separated or free layers X ∝ b_uv, which by F1 means it is built from the *stress* field, not from
  the velocity field alone. Any X from U and its derivatives alone gives δ_ω-type widths, and D53 excludes those.
- **(P2)** In ZPG and APG outer layers, c·X ≲ 1.2 l_m, the inert side.
- **(P3)** On parallel wall flows, X is inert exactly (no switch, no wall distance).
- **(P4)** With l_m = c·X, the rule is equivalent to the relation G ≡ l_m/X = c. At the stress peak, with
  X = √(τ/|τ″|), that is |τ″| = c²(∂U/∂y)².

**(i) Pointwise functions of U, τ and their derivatives up to second order: not provably empty. It reduces to a
finite, testable class statement.** In a thin layer at high Re the arguments are τ, τ′, τ″, U′ and U″: five
quantities with two dimensions (velocity, length). By Buckingham, any pointwise rule l_m = X·F(·) of order ≤ 2 is
G = F(Π₁, Π₂, Π₃), with three independent dimensionless groups, for example:
- Π₁ = ττ″/τ′² (peakedness);
- Π₂ = τ′²/(τU′²);
- Π₃ = τU″/(τ′U′).

At a stress peak (τ′ = 0) the set collapses to two quantities, G = |τ″|/U′² and J = τU″²/U′⁴, so the rule is
G = F(J). P1 and P2 are incompatible **only if** some ZPG or APG outer points and some separated-layer points share
(Π₁, Π₂, Π₃) while needing different G. F4 shows the needed G differs by about 20x (G_sep ≈ c² ≈ 0.21 against G_ZPG
≈ (c/4.5)² ≈ 0.01). Whether the Π values overlap has not been computed.

**What a proof (derivation entry) would need:**
- (a) **Exact part:** the Buckingham reduction above, including the viscous group τ/(νU′) as a fourth group, or
  declared negligible above y⁺ 30. This can be machine-checked by enumerating monomials in sympy.
- (b) **Data part:** a D53-style joint match in (Π₁, Π₂, Π₃) between ZPG/APG outer points (Sillero, Bobke,
  Kitsios) and separated-layer points (hill DNS, hump WRLES, step DNS), using resolved DNS or LES only. Second
  derivatives on LDV or PIV are not usable (a13).
- (c) **Error budget** for the Savitzky-Golay second and first derivatives, from window forks.
- (d) **Threshold:** "F within ×1.2 of each" gives a G ratio above 1.44, with no PIV error once DNS/LES only are used.

If the Π-space overlaps with the G ratio ≫ 1.44, class (i) is empty, up to the matched region. If the Π-space does
not overlap, a local rule G = F(Π) exists in principle, and the test has found its seed.

**(ii) A transported scalar X (or a transported l): not incompatible, but sharply constrained.**
- **Equilibrium.** If X's sources and sinks are pointwise functions in class (i), then wherever advection and
  diffusion are small against them X sits at its local equilibrium X_eq, which is itself a class-(i) function.
  ZPG and APG outer layers are close to local equilibrium (slow streamwise development) and parallel wall flows are
  exactly at equilibrium. So **P2 and P3 bind X_eq**: X_eq must be inert there.
- **Non-equilibrium.** **P1 must then be met out of equilibrium:** in a fresh separated layer X must differ from
  X_eq because of what it carried from upstream. That agrees with D53's weak age ordering (age gives 1.19-1.30)
  and with I19's failure: two bands relaxing together stayed at equilibrium in the Couette core.
- **The requirement**, then, is a transported X whose equilibrium is inert in attached outer layers and whose
  non-equilibrium excess in a fresh separated layer scales with b_uv.
- **Testable a priori without a solver:** compute X_eq from the candidate's source/sink balance on the separated
  data and check that it is *not* ≈ b_uv/c. Otherwise the transport adds nothing and the rule falls back to (i). The
  nonlocal lead's I21 (transport along the measured path with a swept inherited time scale) is this test for one
  family.

**Summary.**
- (i) is a finite class, G = F(Π₁, Π₂, Π₃). Whether it is empty is one D53-style data test away. That would merit a
  derivation entry, with the Buckingham reduction machine-checked and a match on resolved DNS/LES.
- (ii) is open, but only for transported quantities whose separated-layer values are carried non-equilibrium
  values, not local ones.

### Audition 17: is class (i) empty? Declared before any code (sketch lane, screen-grade)

**Groups.** In a thin layer, high Re, above y⁺ 30, the quantities are τ (total shear stress), τ′, τ″, U′ and U″,
with dimensions L²T⁻², LT⁻², T⁻², T⁻¹ and L⁻¹T⁻¹.
- The script enumerates the null space of the dimension matrix with sympy. It must have rank 3.
- I use a bounded, length-level basis built with l_m = √τ/|U′|:
  - inputs a = l_m τ′/τ and b = l_m U″/U′;
  - output s = l_m² τ″/τ (signed).
  These are equivalent to Π₁ = s/a², Π₂ = a² and Π₃ = b/a. The script checks the span with sympy.
- The rule l_m = X·F of class (i) is s = F(a, b). At a stress peak (a = 0) it reduces to s = F(b): the primary,
  one-dimensional reading.
- Comparisons use the length-level output g = √|s| = l_m/√(τ/|τ″|), so ×1.2 on l_m is ×1.2 on g, and only concave
  points (s < 0) are used. The share of convex points is reported.
- **Viscous group** ν_t/ν = τ/(ν|U′|): dropped above y⁺ 30. Its median per flow is reported (it should be ≥ 10).

**Data (resolved only).**
- ZPG: Sillero Re_θ 4000, 5000 and 6000.
- APG, Bobke: for each of b1n, b2n, m13n, m16n and m18n, the max-β station plus 5 stations evenly spaced over the
  second half of `idx`, with β printed.
- APG, Kitsios: all 6 stations.
- Separated:
  - hill DNS Re_H 5600 and 10595, x/H 0.5-4;
  - hump WRLES, x/c 0.66-1.10 every 0.02;
  - step DNS, x/h 4 and 6.

**Derivative scheme.** Each column is put on 600 uniform points in η = y/δ, with δ = δ₉₉ for wall rows and δ_ω for
separated columns. τ′, τ″, U′ and U″ come from cubic Savitzky-Golay filters with a window of **0.1δ (primary)**;
the forks are **0.05δ and 0.2δ**.

**Point sets.**
- Wall rows: y⁺ ≥ 30 and η 0.1-0.9. A wall-row stress peak counts as interior when its maximum lies in that band.
- Separated: |y − y_pk| ≤ δ_ω.
- Stress-peak values come from the same smoothed fields at argmax τ.

**Matching.**
- (P) Primary, at peaks. For each separated flow, interpolate the reference g(b) linearly through the wall-row
  interior peaks (APG peaks; ZPG has none), and match the separated peaks inside the reference b-range.
- (F) Full. Do a 2-D Delaunay match in (a, b), with axes scaled by the reference std, of separated points into the
  hull of the pooled wall-row concave points (ZPG + APG).
- A flow pair is scored with **≥ 3 matched peaks for (P)** and **≥ 10 matched points for (F)**. The statistic is the
  median ratio g_sep/g_wall_interp. The leave-one-out interpolation error of the reference is reported.

**Outcomes, written out.**
- **EMPTY on these data:** OVERLAP (scored) with a median ratio outside [1/1.44, 1.44] for every scored separated
  flow, in reading (P) and confirmed by (F). No pointwise order-≤2 rule l_m = X·F serves both kinds of flow in the
  matched region.
- **NOT EXCLUDED:** OVERLAP with a ratio inside [1/1.44, 1.44] for any scored flow.
- **SEPARATES:** NO OVERLAP (nothing scored). Π-space separates attached outer layers from separated layers. I then
  report where each cloud lies (the candidate F's domain), without fitting anything.
- Mixed results are reported as such.

**Reported, not scored:** the hump and step peak positions (b, g) relative to each other, given D53.

Script: `sketches/a17_class_i.py`, committed before its run.

**Audition 17 verdict, by the declared rule: class (i) is NOT EXCLUDED on these data. Three window choices give
consistent readings. Screen-grade.** The script is `sketches/a17_class_i.py` (committed at 8b290d1 before the run)
with its `.log`.

The exact part holds. Sympy gives a dimension matrix of rank 2 and a null space of dimension 3, and (a, b, s) is a
basis of it. The viscous group ν_t/ν has medians 49-830 (wall 73, step DNS 49), so it is negligible as declared.

Median g_sep/g_wall (bracket [0.69, 1.44]):

| Flow | (P) peaks, w = 0.1 / 0.05 / 0.2 | (F) full (a, b) match, w = 0.1 / 0.05 / 0.2 |
|---|---|---|
| hill 5600 | 1.71 / 1.70 / 1.64 (n 3-4) | 1.63 / 1.74 / 1.88 |
| hill 10595 | 1.95 / 1.98 / 2.29 (n 3-5) | 1.77 / 1.92 / 1.94 |
| hump WRLES | 1.96 / **1.24** / 1.65 (n 6-15) | **1.44 / 1.42** / 1.50 |
| step DNS | not scored (1 match) | **1.09 / 1.12 / 1.13** (n 81-126) |

- The wall reference is 36-37 APG/ZPG rows with interior concave peaks: g ≈ 0.19-0.40 at b ≈ 0. The separated peaks
  are g ≈ 0.35-0.64.
- The leave-one-out error of the wall surface is median 11-24% (90th percentile 34-91%).

**Reading.**
- **The resolved step DNS layer sits on the attached-layer surface** (ratio about 1.1 in every window). A local
  order-≤2 rule s = F(a, b) fixed on ZPG and APG outer layers reproduces the step's separated layer.
- **The hill is off it by 1.6-2.3x** in every reading and window.
- **The hump is marginal:** 1.24-1.96 at the peaks depending on the window, and 1.42-1.50 in the full match.
- So class (i) is not empty as a whole, but it cannot serve the hill (and probably the hump) together with
  attached layers.
- That is D53's hump/step split seen in Π-space: the step behaves like an attached outer layer, while the hill and
  hump carry 1.6-2x more length than their local (a, b) state implies.

**Candidate seed, reported without fitting:** the attached-layer surface g_wall(a, b) itself, i.e. l_m ≈ g_wall ·
√(τ/|τ″|). It would predict the step and under-predict the hill and hump layers by about 1.6-2x. That is the same
deficit the established models show.

Not a derivation entry. The outcome is neither "empty" nor a clean "separates". A decisive class statement would
need the hill alone: (P) and (F) are both outside the bracket in every window, with small peak counts (n 3-5).

### Paper only: refutable ordering hypotheses for the hill and hump excess over the attached-layer surface (a17)

**The fact to explain.** At matched local Π-state (a, b), the step's separated layer sits on the attached-layer
surface (about 1.1x), while the hill (1.6-2.3x) and the hump (about 1.4-2x) carry more length. Three flows cannot
discriminate any single-parameter ordering, so each hypothesis below names what a **held-back fourth flow** must
show.

| # | Non-local quantity (what a transported field would carry) | {hill, hump} vs {step} | Prediction for a 4th flow that refutes it |
|---|---|---|---|
| H1 | **Upstream acceleration history**: the maximum acceleration parameter K = (ν/U_e²)dU_e/dx before separation, or the resulting depressed state (low Re_θ and low a₁ = \|uv\|/k at separation) | Hill and hump separate just after strong favourable pressure gradients over a convex crest (hump K up to 5e-6, scout 2026-12-12e). The step separates from a ZPG layer (Re_θ 667 DNS; D&S) | **Refuted if** a pressure-induced separation from a ZPG-type inflow (no upstream acceleration) also shows the excess. The curved backward-facing step (smooth ramp, ZPG inflow) should then sit on the attached surface, like the step |
| H2 | **Separation type**: a smooth surface with a free, pressure-induced separation point, against a fixed geometric edge | Hill and hump: smooth, pressure-induced. Step: a sharp edge | **Refuted if** the curved step (smooth, pressure-induced, ZPG inflow) sits on the attached surface (H2 predicts excess), or if a sharp-edge flow shows excess. H1 and H2 make opposite predictions on the curved step, so **that one flow separates them** |
| H3 | **Layer age** x_s/θ₀ (D53: age narrows the hump/step gap to 1.19-1.30, n 2-6) | Hill and hump layers are older in θ₀ units at matched stations; θ₀ on the hump is uncertain by about 2x | **Refuted if** a flow at matched age, inside one flow's own streamwise development (e.g. hill stations x/H 0.5 against 2), shows an excess that does not grow with age. It can be tested on the hill DNS alone: does g/g_wall rise monotonically with x_s/θ₀? (From the a17 peaks it is non-monotone: Re 10595 gives 0.50, 0.49, 0.43, 0.36, 0.51 at x/H 0.5-4, a weak hint against H3.) |
| H4 | **State at separation**: shape factor H and k/\|uv\| of the separating layer | Step inflow H ≈ 1.52 (DNS stat-inf, x/h −3). Hill crest H and k/\|uv\| are computable from the DNS station at x/H 0.05. Hump: PIV region 1 is partial and the WRLES column at x/c 0.65 is usable. **Not yet computed** | **Refuted if** a strong-APG attached layer near incipient separation (Kitsios β = 39, Bobke m18n; high H, k/\|uv\| raised) shows no excess. These layers are in the a17 reference set and lie on the attached surface by construction, so H4 in the form "high H at separation gives excess" is **already strained by committed data**. A sharper form would need the separated layer *downstream* of such a state |
| H5 | **Bubble geometry**: bubble height over length, or the shear-layer curvature imposed by the bubble | The hill bubble is long and thin (0.2-4.5 H); the hump bubble is about 0.45c long and thin; the step bubble is about 6.3h long with height h | **Refuted if** a flow with a step-like bubble aspect (height/length about 1/6) but smooth separation shows the excess, or a thin bubble from an edge does not. The curved step's bubble aspect is between the two |

**Fourth flows: availability.**
- **Committed:**
  - Kitsios β = 1 and β = 39, and Bobke (attached, strong APG). These test H4 only and already strain it.
  - Hill at the second Re, and the hill's own stations (H3, within one flow).
  - The NACA 4412 is committed as **surface C_p only** (`data/naca4412_coles_wadcock1979`), so it is unusable for
    stresses. TMR case 2DN44 lists Coles & Wadcock flying-hot-wire profiles with Reynolds stresses. Whether they are
    posted is unverified, and the data are "somewhat weak" per TMR (tunnel and normalisation issues).
- **Not committed, decisive:** the **curved backward-facing step**. Its LES (Bentaleb, Lardeau & Leschziner 2012)
  has a smooth ramp, pressure-induced separation and a ZPG-type inflow. **It separates H1 from H2 in one case.** Its
  availability (TMR or ERCOFTAC) is unverified, and fetching it would be a data-infrastructure step.
- The NACA 4412 trailing-edge separation (leading-edge acceleration, then a long APG, then smooth separation) is
  predicted by H1 and H2 alike to show the excess. It is confirmatory, not discriminating.

**Proposal (for the coordinator).**
- Hold back the curved backward-facing step as the fourth case.
- Write the H1 and H2 predictions on its a17 reading, g_sep/g_wall at matched (a, b), *before* obtaining it:
  - H1: ≤ 1.3 (on the attached surface, like the step);
  - H2: ≥ 1.5 (like the hill and hump).
- H3 can be tested now on the hill's own stations, data only, with the rule declared first. H4 is already strained
  by the APG reference set.
- Nothing has been run for this entry.

### FROZEN before any curved-step data is seen: the H1/H2 test on the curved backward-facing step (fourth flow)

Written before any search for, or look at, curved-step data. The station list is not known.

- **Reading, applied unchanged:**
  - the functions `fields`, `sep_set`, `load` (the attached-layer reference: Sillero, Bobke, Kitsios exactly as in
    a17) and the matching code of `sketches/a17_class_i.py` at 8b290d1;
  - windows 0.1 (primary), 0.05 and 0.2;
  - the curved step added as one more separated flow.
- **Stations, by rule.** Every posted profile station whose x lies strictly between the mean separation and
  reattachment points. These points are the zero crossings of the posted wall C_f, or, if no C_f is posted, the
  values stated by the data source. Each column runs from the wall up to the U_max point; separated-column handling
  is as in `sep_set`. ν = 1/Re in the data's own normalisation, as stated by the source.
- **Decision statistic.** The (F) full-match median of g_sep/g_wall at window 0.1, with ≥ 10 matched points. If (F)
  is unscored and (P) is scored (≥ 3 matched peaks), the (P) median at window 0.1 is used instead. Windows 0.05 and
  0.2 are reported, not decisive.
- **Predictions:**
  - H1 (upstream acceleration history): g_sep/g_wall ≤ 1.3, on the attached surface like the step.
  - H2 (smooth, pressure-induced separation): ≥ 1.5, like the hill and hump.
  - 1.3-1.5 is **undecided**.
- **Precondition, checked on the data before the reading is run (step 2).** H1 and H2 separate only if the inflow
  upstream of separation is ZPG-like without strong acceleration. K = (ν/U_e²) dU_e/dx is computed from the posted
  data upstream of separation.
  - If max K > 1e-6 over the last 5 step heights (or chord equivalent) before separation, the test is recorded as
    **non-discriminating**, whatever the ratio.
  - If no U_e(x) can be formed, the test is recorded as **unverified inflow**.
- **What refutes both:**
  - (a) A strong within-bubble split: the median over the upstream half of the stations is ≤ 1.3 and over the
    downstream half ≥ 1.5, or the reverse. Neither a carried inflow state (H1) nor separation type (H2) predicts
    such a split.
  - (b) A ratio below 1/1.3 ≈ 0.77, i.e. *less* length than attached layers. Both hypotheses predict ≥ about 1.
- **If the posted data lack uv**, or lack the mean-velocity resolution for second derivatives (fewer than 20 points
  across ±δ_ω at the stress peak), the test is not run, and I say so and stop.

**Curved step, step 2 done** (data at 2969312). Recorded **before** the frozen reading is run:
- **Precondition result.** Max K over the last 5 H before separation is **6.9e-6** (at the ramp shoulder,
  x/H 0.01), which is above 1e-6. **By the frozen rule the test is NON-DISCRIMINATING, whatever the ratio.** The
  curved step's inflow is not ZPG-like at separation: like the hump crest, it accelerates strongly over a convex
  shoulder. So H1 and H2 both predict the excess here.
- **Station adaptation.** TMR posts a field, not profile stations. The stations are therefore the committed
  `columns.csv` columns (every 0.1 H) strictly between the τ_w zero crossings, 0.812 < x/H < 4.348. That is 35
  columns, x/H 0.9-4.3, decided now and before the run.
- ν = 1/13700. Everything else is unchanged from cbbe050.

The reading is run once anyway, as the coordinator ordered. Its ratio is reported as information, not as a
decision. One reading of it is logically informative even though the test cannot separate H1 from H2: a ratio
≤ 1.3 would go against H1 (acceleration present, yet no excess) as well as H2.

**Audition 18 (frozen H1/H2 reading on the curved step), one run.** The script is
`sketches/a18_curvedstep_frozen.py` (committed at 2580b25 before the run) with its `.log`.
- **By the frozen rule: NON-DISCRIMINATING.** The precondition failed (inflow K up to 6.9e-6 at the ramp
  shoulder), as recorded before the run.
- **Ratio, reported as information:**
  - (F) median 1.50 at window 0.1 (n 1355), which sits exactly on the H2 edge; 1.53 at 0.05 and 1.60 at 0.2.
  - (P) 1.49, 1.26 and 1.55 (n 16, 33 and 8).
  - Within the bubble, the upstream half is 1.67 (1.65, 1.90) and the downstream half 1.34 (1.33, 1.28). That is
    not a split by the frozen definition (no half ≤ 1.3 with the other ≥ 1.5 at window 0.1).
  - The ratio is not below 0.77.
- **Reading.** The curved step carries the excess, like the hill and hump, and it also separates after a strong
  convex-shoulder acceleration. That is consistent with H1 and H2 alike, so it discriminates nothing.
- **What it does add.** All three flows that separate after strong acceleration over a smooth convex surface (hill,
  hump, curved step) carry the excess. The one sharp-edge flow from a ZPG layer (step DNS) does not.
- **A weak hint against H3 (age):** the excess is larger in the upstream half of the bubble (1.67) than in the
  downstream half (1.34).
- **To separate H1 from H2,** a fourth flow is still needed: either smooth, pressure-induced separation with no
  upstream acceleration (e.g. a long, slowly diverging diffuser), or a sharp edge preceded by strong acceleration.

### Audition 19: H3 (layer age) on the hill's own stations. Declared before any code; screen-grade

- **Reading.** a17's (F) full match unchanged (functions, attached reference, window 0.1 primary; 0.05 and 0.2
  reported). The per-station statistic is the median of g_sep/g_wall over that station's matched points (≥ 10
  matched).
- **Stations.** Hill DNS Re_H 5600 and 10595, x/H 0.5, 1, 2, 3, 4 (stations 2-6).
- **Age.** a = (x − x_sep)/θ₀, with x_sep from each file header (0.17 H at 5600, 0.20 H at 10595). θ₀ is the
  momentum thickness of station 1 (x/H 0.05, crest), computed from the profile between the wall and the U_max point.
- **H3 prediction.** The excess grows with age.
- **Kill rule.** H3 dies if, at window 0.1:
  - (a) the Spearman rank correlation between age and the station statistic, pooled over both Re (10 points), is
    ≤ 0; or
  - (b) at both Re, the youngest station's statistic is ≥ the oldest station's.
  H3 survives only if neither holds.
- **Reported, not scored:** the same statistic against age for the hump WRLES (θ₀ = 0.003c; x_sep 0.665) and the
  curved step (θ₀ = θ at x/H 0.812 from the wall file), at their a18/a17 columns.

Script: `sketches/a19_hill_age.py`, committed before its run.

**Audition 19 (H3, age) verdict, by the declared rule: H3 DIES on (a) and (b) (screen-grade).** The script is
`sketches/a19_hill_age.py` (committed at 0443052 before the run) with its `.log`.
- **At window 0.1:**
  - Hill 5600 (θ₀ = 0.082 H) at ages 4, 10, 22, 35 and 47 gives 1.97, 2.10, 1.52, 1.54 and 1.65.
  - Hill 10595 (θ₀ = 0.0093 H) at ages 32, 86, 195, 303 and 411 gives 2.22, 2.08, 1.59, 1.73 and 1.75.
  - Spearman ρ = −0.19. At both Re the youngest station is ≥ the oldest.
- **The forks agree:** ρ = −0.43 (window 0.05) and −0.22 (window 0.2), and youngest ≥ oldest in both.
- **What the excess tracks.** The two Re differ by about 9x in θ₀ and in age, yet their excess matches station for
  station in x/H. So the excess follows position in the bubble, not age in θ₀ units. It is largest just after
  separation (x/H 0.5-1) and falls by x/H 2.
- **Reported, not scored:**
  - The curved step rises from 1.26 at age 1 to 1.6-1.7 at ages 6-22, then falls to 1.2-1.4 by age 43.
  - The hump WRLES stays at about 1.4-1.6 over ages 32-118.
  - Neither grows with age.

**Carried (screen-grade):**
- The excess over the attached-layer surface is largest early in the separated layer and decays downstream.
- It is not ordered by age in θ₀ units.
- It is shared by every smooth separation after a convex-shoulder acceleration (hill, hump, curved step) and absent
  from the sharp-edge ZPG step.
- H3 is dropped. H1 against H2 still needs a fourth flow (a smooth separation without upstream acceleration, or a
  sharp edge after acceleration).

### FROZEN before any flat-plate-bubble data is seen: the discriminating H1/H2 test (fifth case)

Written before any search for, or look at, the candidate data sets (Coleman, Rumsey & Spalart 2018; Na & Moin
1998; Wu, Meneveau & Mittal 2020). Nothing about their stations, fields or inflow is known to me beyond the
coordinator's description.

- **Reading, applied unchanged:** exactly the curved-step freeze (cbbe050) and the a18 code path.
  - The a17 functions `fields`, `sep_set` and `load`, the attached-layer reference (Sillero, Bobke, Kitsios) and the
    matching code are taken from `sketches/a17_class_i.py` at 8b290d1.
  - Windows: 0.1 primary; 0.05 and 0.2 reported.
- **Data choice, if more than one set qualifies:** the first in the order Coleman, Rumsey & Spalart 2018, then
  Na & Moin 1998, then Wu, Meneveau & Mittal 2020, that has mean U and uv at the needed resolution. Fixed now.
  - If the qualifying set has cases with and without suction, the base (no-control) case is used.
  - If it has several bubble sizes, the largest (strongest) separation is used.
- **Stations, by rule.**
  - Every posted profile station strictly between the mean separation and reattachment points, both taken from the
    zero crossings of the posted wall C_f or τ_w, else from the source's stated values.
  - If a field is posted instead of stations: vertical columns at a uniform spacing of 1/20 of the bubble length
    (separation to reattachment), strictly inside the bubble.
  - Each column runs from the wall up to the U_max point, handled as in `sep_set`.
  - ν = 1/Re in the data's own normalisation, as stated by the source.
- **Decision statistic.** The (F) median of g_sep/g_wall at window 0.1 with ≥ 10 matched points, falling back to
  (P) only if (F) is unscored.
- **Predictions:**
  - H1 (upstream acceleration history): ≤ 1.3.
  - H2 (smooth, pressure-induced separation): ≥ 1.5.
  - 1.3-1.5 is undecided.
- **Refuters of both:**
  - (a) A within-bubble split: the median over the upstream half of the stations ≤ 1.3 and over the downstream half
    ≥ 1.5, or the reverse.
  - (b) A statistic < 0.77.
- **Precondition (checked on the data before the run).** K = (ν/U_e²) dU_e/dx upstream of separation, with U_e from
  the posted edge or top-boundary velocity, or from C_p via U_e = √(1 − C_p). The reference length is the inflow
  δ₉₉ if posted, else the source's reference length.
  - If max K > 1e-6 over the last 5 reference lengths before separation, the result is **non-discriminating**,
    whatever the ratio.
  - Note, from the coordinator's description and not from the data: a transpiration-driven bubble may impose a
    favourable gradient before the adverse one. The precondition decides.
- **Stop conditions:**
  - no uv;
  - fewer than 20 points across ±δ_ω at the stress peak;
  - no lawful access.
  In any of these cases I say so and stop.

**Flat-plate bubble, step 2 done** (data at 4dded6f). Recorded **before** the frozen reading is run:
- **Data set.** Coleman, Rumsey & Spalart 2018 is the first in the frozen order and qualifies: it has uv, and
  191-204 points across ±δ_ω.
- **Case: C.** "The largest separation" is taken as the longest bubble: C is 1.838 Y long (−1.439 to 0.399), A is
  1.27 and B is 1.42. Case A has the strongest suction but a shorter bubble. C is also TMR's main case. Cases A and
  B are not run.
- **Precondition: PASSES.** Max K upstream of separation is 1.7e-7, and K is negative (decelerating) over the last
  5 inflow δ₉₉.₅. The inflow is ZPG-like with no acceleration, so **this test discriminates H1 from H2.**
- **Stations** (a field is posted, so the frozen 1/20 rule applies): x = −1.439 + k·0.0919, k = 1…19, each mapped
  to the nearest committed column (0.05 Y grid, so within 0.025 Y). Separation is taken at the first C_f zero
  crossing and reattachment at the last; the brief re-attachment at −1.20 is ignored.
- ν = 1/80000. The column runs from the wall to the U_max point.
- Script: `sketches/a20_bubble_frozen.py` (the a18 code path), committed before its single run.

**Audition 20 (frozen H1/H2 reading on the flat-plate bubble, Coleman et al. Case C), one run.** The script is
`sketches/a20_bubble_frozen.py` (committed at 7daeb8c before the run) with its `.log`.
- **Decision statistic** (F, window 0.1): **0.68** (n 5528). Upstream and downstream halves are both 0.68 to 0.68,
  so there is no split.
- **Forks:** (F) 0.74 at window 0.05 and 0.63 at window 0.2. (P) 0.85, 0.93 and 0.78 (n 14-19), reported only.
- **By the frozen rule:** 0.68 < 0.77, so **refuter (b) holds: both H1 and H2 are refuted as frozen.**
  - H2 (smooth, pressure-induced separation gives the excess) is clearly refuted: there is no excess at all.
  - H1 predicted "on the attached surface" (≤ 1.3, i.e. about 1). The bubble instead carries *less* length than
    attached layers at matched (a, b), by about 30%. H1 holds in the weak sense (no excess without acceleration) but
    not in the frozen, full sense. The script's printed label "H1 SUPPORTED" is superseded by refuter (b), which the
    frozen rule lists separately. That is recorded here, not edited in the log.

**Combined reading of the five separated flows** (screen-grade):

| Flow | Separation | Upstream acceleration | Ratio |
|---|---|---|---|
| hill | smooth | strong convex-crest acceleration | 1.6-2.3 |
| hump | smooth | strong convex-crest acceleration | about 1.4-2 |
| curved step | smooth | strong convex-shoulder acceleration (K 6.9e-6) | 1.50 |
| step DNS | sharp edge | none (ZPG inflow) | about 1.1 |
| flat-plate bubble | smooth | none (decelerating, K ≤ 1.7e-7) | **0.68** |

- **The excess appears in exactly the three flows with strong upstream acceleration**, and is absent in the two
  without. Smoothness of separation does not order it (the bubble is smooth and has no excess).
- This is H1's direction. But H1 as frozen predicted the no-acceleration flows would sit *on* the attached
  surface, and the bubble sits 30% *below* it.
- So the ordering variable that survives is upstream acceleration history. The attached-layer surface is not the
  zero point: the bubble's 0.68 shows that a second effect pushes a ZPG-fed separated layer below the attached
  layers. Possible readings are the low Re (Re_θ about 1100) or the very thick layer (δ_ω about 0.5-0.6 Y against a
  domain height of 1, so top-boundary proximity). Neither is tested.

**Next discriminating case** (not run): a sharp edge after strong acceleration. H1 predicts the excess; the
separation-type alternative is already refuted. A held-back sixth flow would test H1 directly.

### Paper: what strong upstream acceleration leaves in the separating layer, and whether a field could carry it

The five flows' (F) statistics at window 0.1 (a17/a18/a20) are, fixed now for ordering: bubble 0.68 < step DNS
1.09 < hump WRLES 1.44 < curved step 1.50 < hill 1.70 (the mean of Re 5600 at 1.63 and Re 10595 at 1.77). Hump and
curved step are close (0.06 apart).

**Confounds, kept in view.** The three excess flows share strong acceleration, convex wall curvature at separation
and a smooth wall. The bubble's 0.68 shows the attached-layer surface is not the zero point.

| Candidate left by acceleration | Mechanism by which it would raise l_m above the local surface | Carried by a reference transported closure? |
|---|---|---|
| a₁ = \|uv\|/k (stress per energy) | Strong FPG starves production, and stress relaxes faster than k. At sudden separation the shear jumps while the large eddies inherited from upstream are "fresh" and efficient. The prediction is high a₁ just after separation, with a stress raise per unit k | **It is the same quantity I21 killed.** Without ε, the k-ω time ratio S/ω = S·ν_t/k = \|uv\|/k = a₁. An inherited S·T is exactly I21's T₀·S₀, which SA, k-ε and k-ω cannot carry to the needed level (the hump needs 1.7-5x the step's). **Not new** |
| Anisotropy vv/uu at the stress peak | Acceleration damps vv relative to uu (the wall-normal component is suppressed). After separation the shear layer has to rebuild vv, and pressure redistribution of an anisotropic inheritance is out of equilibrium. Which way this moves l_m is not settled on paper | Not by SA, k-ε or k-ω (isotropic ν_t). Carried by RSMs (I17/EB-RSM, whose hump bubble is too long, step 0). Partly new |
| Thinness of the stress-carrying layer, b_uv/δ_ω, at the first separated station | After a thin, accelerated boundary layer separates, the stress sits in a narrow sub-layer of a wider velocity layer. That is D53's location of the gap | Not carried by any reference model. **Circularity risk:** b_uv/δ_ω enters the measured excess itself (F2/D53), so it is only usable *upstream* of the stations being scored |
| Shape factor H and Re_θ at separation | A thin, full (low-H) layer separating suddenly, against a thick, already-decelerated (high-H) layer | Integral quantities. Not a field property; they need a layer definition (R11 problem) |
| Upstream K_max (the acceleration itself) | It is the cause, not the carried state | Not a field state. A transported closure would need a field that remembers K, i.e. one of the rows above |

Conclusion on paper: of the field-carryable candidates, a₁ is I21's dead quantity in another form; anisotropy is
partly new (RSM ground) and its direction is unsettled; stress-layer thinness is new but circular unless taken
upstream.

### Audition 21 (declared before any computation): which upstream-state group orders the five ratios?

- **Target ordering (fixed above):** bubble < step DNS < hump < curved step < hill.
- **Station rule (one station per flow):** the first posted profile or committed column strictly downstream of
  mean separation:
  - hill Re 10595: station x/H 0.5;
  - hump WRLES: column x/c 0.66;
  - curved step: column x/H 0.9;
  - step DNS: x/h 4 (the first station posted, far from separation; a declared weakness);
  - bubble: column x/Y −1.40.
- **Three candidate groups**, each evaluated at the stress peak (argmax −uv) of that column:
  - **G1** = vv/uu, the anisotropy;
  - **G2** = a₁ = \|uv\|/k (reported, but **expected dead by I21's result**; it is kept as a control);
  - **G3** = upstream K_max = max of (ν/U_e²)dU_e/dx over the whole posted upstream region before separation,
    with U_e = √(1 − C_p) from each flow's posted wall C_p:
    - hill Re 10595: over x/H 4.6-9 and 0-0.195 (the windward side and crest, periodic);
    - hump: Uzun C_p over x/c ≤ 0.659;
    - curved step: x/H ≤ 0.812;
    - bubble: Ũ_e over x ≤ −1.439;
    - step DNS: no upstream C_p is posted, so K = 0 by the source's ZPG inflow (declared).
- **Score.** A group "orders" the flows if its values are strictly monotone (increasing or decreasing) along the
  target ordering. **Chance level:** a random variable orders five points monotonically with probability
  2/120 ≈ 1.7%, so three candidates give about 5%. A hit **generates a hypothesis; it confirms nothing.**
- Also reported: Spearman ρ for each group.

Script: `sketches/a21_upstream_order.py`, committed before its run.

**Audition 21 result, by the declared rule: NO group orders all five (screen-grade).** The script is
`sketches/a21_upstream_order.py` (committed at ca8eb74 before the run) with its `.log`.

| Flow | Excess | G1 vv/uu | G2 a₁ | G3 K_max upstream |
|---|---|---|---|---|
| bubble | 0.68 | 0.342 | 0.186 | 1.7e-7 |
| step DNS | 1.09 | 0.477 | 0.366 | 0 (declared) |
| hump | 1.44 | 0.255 | 0.554 | 6.5e-6 |
| curved step | 1.50 | 0.060 | 0.367 | 6.9e-6 |
| hill | 1.70 | 0.457 | 0.376 | 1.1e-4 |

- Spearman ρ: G1 −0.20, G2 +0.70, G3 +0.90.
- **G3 fails only at the bottom pair.** The bubble (1.7e-7) and the step (0) are both below the 1e-6
  "no-acceleration" level used in the freezes, and their order among themselves is noise or definitional. The three
  accelerated flows are ordered by K_max (6.5e-6 < 6.9e-6 < 1.1e-4) in the same order as their excess (1.44 < 1.50
  < 1.70).
- This is a hypothesis-generating near-hit, not a hit.
- G1 is not monotone. G2 (I21's quantity) correlates but does not order the flows.

### FROZEN (sixth case), pushed and waiting for the coordinator's go before any further data is read

**Case: Coleman, Rumsey & Spalart Cases A and B, the bubble columns.**
- Their *fields* have never been downloaded or read.
- I have seen only their committed surface files, used for C_f zero crossings and Re_θ: A at −0.849..0.423 and B at
  −1.198..0.217, both at Re 40000 (half of C's), with inflow Re_θ 601 and 576.
- Their K has not been computed.

**Reading.** Exactly a20 (the a18/a17 code path), windows 0.1 primary, 0.05 and 0.2. Stations at 1/20 of each
bubble's length between its first and last C_f zero crossings, mapped to columns extracted the same way as Case C
(0.05 grid). ν = 1/40000.

**Precondition (computed after the go, before the run).** Max K over each case's last 5 inflow δ₉₉.₅ before
separation must be ≤ 1e-6. If it is not, that case is non-discriminating for the K hypothesis.

**Predictions.**
- **(K-hyp)** "Excess needs strong upstream acceleration": the statistic is ≤ 1.3 for A and for B. **Refuted** if
  either is ≥ 1.5. 1.3-1.5 is undecided.
- **(Offset)** "ZPG-fed bubbles sit below the attached surface", the second effect seen in C: A < 0.9 and B < 0.9.
  **Refuted** if either is ≥ 1.0.
- **(Re/top boundary, reported only)** A and B are at half C's Re. If they fall below C's 0.68, the low-Re reading of
  the offset gains weight; if they sit at or above it, it loses. This is not scored.

**What refutes both K-hyp and Offset at once:** a statistic ≥ 1.5 in either case.

**Stop conditions:** no uv, fewer than 20 points across ±δ_ω, or no lawful access.

**Sixth case, step 2 done** (data at 3240041 [corrected from a mistyped SHA], fetched after the coordinator's go). Recorded **before** the run:
- **Precondition: PASSES for both cases.** Max K upstream of separation is 6.9e-8 (A) and 4.6e-8 (B), and K is
  negative over the last 5 δ₉₉.₅.
- **Stations:** x = x_sep + k·L/20 for k = 1…19, mapped to the nearest committed column (0.05 Y grid).
  - A: x_sep −0.849, L 1.272.
  - B: x_sep −1.198, L 1.415.
- ν = 1/40000. Separated-layer resolution: 147-171 points across ±δ_ω.
- Script: `sketches/a22_coleman_AB_frozen.py`, the a20 code path with only the case, the stations and ν changed.
  Committed before its single run.

**Audition 22 (sixth case, Coleman A and B, frozen at 58e295b), one run.** The script is
`sketches/a22_coleman_AB_frozen.py` (committed at c456b88 before the run) with its `.log`.
- **A:** statistic **0.75** (F, window 0.1, n 4740). Forks 0.77 and 0.72; (P) 0.82, 0.82 and 0.86. Upstream and
  downstream halves 0.73 and 0.75.
- **B:** statistic **0.70** (n 6005). Forks 0.70 and 0.68; (P) 0.66, 0.64 and 0.73.

**By the frozen rule:**
- **K-hyp ("the excess needs strong upstream acceleration") survives:** both cases are ≤ 1.3, and neither is
  ≥ 1.5.
- **Offset ("ZPG-fed bubbles sit below the attached surface") survives:** both are < 0.9.
- **Reported only:** neither falls below Case C's 0.68 (A 0.75, B 0.70 at half C's Re), so **the low-Re reading of
  the offset gains no weight.** Three ZPG-fed bubbles at two Re and two pressure-gradient strengths all sit at
  0.68-0.75.

**Carried (screen-grade):**
- Separated layers fed by a ZPG or decelerating inflow carry 0.68-0.75 of the attached-surface length (three
  Coleman cases) or about 1.1 (the sharp-edge step DNS).
- Separated layers after strong convex acceleration carry 1.44-1.70 (hump, curved step, hill).
- The ordering variable consistent with all eight cases is upstream acceleration history.
- **Untested:** a sharp edge after strong acceleration (the positive side of K) and convex curvature without
  acceleration (the curvature confound).

### FROZEN (seventh test): dose-response in K_max within one family of parameterized periodic hills

Written before any search for, or look at, the candidate (Xiao, Wu, Laizet & Duan 2020, Comput. Fluids 200,
104431; parameterized-hill DNS). I have not opened any page or file of it.

- **Reading, unchanged:** the a17 functions, attached reference and matching, with the a20 statistic (the (F) median
  of g_sep/g_wall at window 0.1, ≥ 10 matched points; (P) as fallback; windows 0.05 and 0.2 reported).
- **Cases:** every posted geometry that separates. A geometry separates if its bottom-wall C_f (or τ_w) has a mean
  negative region, with separation at the first downward zero crossing after the crest and reattachment at the next
  upward crossing. Geometries without a crossing are listed as non-separating and are not scored. If several
  Reynolds numbers are posted, the one shared by the most geometries is used.
- **Stations:** posted profile stations strictly inside each bubble. If a field is posted, columns at 1/20 of the
  bubble length (k = 1…19), extracted with the same column rule as the Coleman data. Each column runs from the wall
  to the U_max point. ν = 1/Re in the data's own normalisation.
- **K_max**, as in audition 21: the maximum of (ν/U_e²)dU_e/dx over the bottom wall, from the previous
  reattachment (going backward around the period) to separation.
  - U_e = √(1 − C_p) from the posted wall C_p.
  - If no wall C_p is posted, U_e(x) is the column maximum of U at each available x.
- **Predictions:**
  - **(Dose-response)** The Spearman ρ between K_max and the statistic across separating cases is ≥ +0.8, with at
    least 4 separating cases. **Refuted if ρ ≤ +0.3.** 0.3-0.8 is undecided.
  - **(Level)** Every case with K_max > 1e-6 has a statistic ≥ 1.3. **Refuted if any such case is ≤ 1.1.**
- **Minimum spread:** if max/min of K_max over the separating cases is < 2, the dose-response test is
  **non-discriminating**. The level test is still scored.
- **Fewer than 4 separating cases:** dose-response is not scored. The level test is still scored.
- **Curvature reading (reported, not scored):** the wall curvature at separation (1/R from the posted geometry, or
  by finite differences of the wall line) times θ at separation, where θ is computed from the column nearest x_sep
  between the wall and the U_max point. It is reported per case alongside K_max and the statistic, with the Spearman
  ρ of the statistic against it.
- **Stop:** no uv, fewer than 20 points across ±δ_ω, or no lawful access. In that case I report and propose the
  next-best family actually posted on TMR or ERCOFTAC.

**Seventh test, step 2 done** (data at bbd63c4, fetched after the coordinator's go). Recorded **before** the scoring
run (`sketches/a23_precondition.py` + `.log`; no g statistic is computed there).

Adaptations of the frozen rule to this data set, made before the scoring run and disclosed:
- **Separation detection.** The immersed-boundary first fluid cell is unreliable (reversed flow at the crest in
  some cases), so u_near is taken at y_wall + 0.02 H (vertical).
- **Flickers.** Sign flickers shorter than 0.05 H are merged; without this the frozen "next upward crossing" gives
  0.02 H "bubbles".
- **α = 0.5.** The frozen "first downward crossing after the crest" selects the small crest bubble (L ≈ 0.55-0.68 H)
  in 8 of the 9 α = 0.5 cases, and the main bubble in one (alph05-10071-2024, where the flow is already reversed at
  the crest). This follows from the rule as written. It is a known inhomogeneity.
- **Stations:** the committed columns k = 1…19 at 1/20 of the bubble length.

**Preconditions.**
- **All 29 cases separate.**
- K_max ranges 1.9e-7 to 2.3e-4, a **spread of 1174x** (≥ 2 required), so the dose-response test is
  discriminating.
- 27 cases have K_max > 1e-6, so the level test applies to them.
- ν = 1/5600. U_e is the column maximum of U, since no wall C_p is posted.

**Scoring script:** `sketches/a23_param_hills_frozen.py`. It is the a20 statistic per case (a17 functions,
reference and windows), Spearman ρ(K_max, statistic) over separating cases, the level test, and curvature × θ
reported. Committed before its single run.

**Audition 23 (seventh test, 29 parameterized hills, frozen at 47893b2), one run.** The script is
`sketches/a23_param_hills_frozen.py` (committed at b5733e8 before the run) with its `.log`.

**By the frozen rule:**
- **Dose-response is REFUTED:** Spearman ρ(K_max, statistic) = **−0.25** over 29 cases (≤ +0.3). The forks give
  −0.30 (window 0.05) and +0.14 (window 0.2).
- **Level is SUPPORTED:** all 27 cases with K_max > 1e-6 have a statistic ≥ 1.3 (range 1.41-2.19). None is ≤ 1.1.
- Reported: ρ(curvature × θ at separation, statistic) = +0.14 (+0.10, +0.13); no ordering.

**Reading:**
- Every hill in the family carries the excess, at 1.4-2.2. Its size is not graded by the magnitude of K_max over a
  1174x range, and not by shoulder curvature × θ.
- The two cases with K_max < 1e-6 (alph05-4071-4048 and -3036, 1.9e-7 and 7.2e-7) also carry it (2.03, 2.19).
  **Caveat:** for them U_e is the column maximum of U, the declared fallback since no wall C_p is posted. On short,
  tall α = 0.5 domains that maximum may sit in the core rather than at the layer edge, so these two K values are the
  least trustworthy in the set.
- The highest values, 2.0-2.2, are the α = 0.5 crest bubbles: short, young bubbles just after separation. That is
  consistent with a19 (the excess is largest just after separation).
- Combined with a20 and a22: the excess behaves like an **on/off property of hill-type, accelerated, smooth-crest
  separations** (present at about 1.4-2.2 in all 32 such cases), not like a dose-response in the acceleration
  parameter. The flat-plate bubbles (no acceleration, 0.68-0.75) and the sharp-edge step (about 1.1) lack it.
- A carried field that "remembers" K would need to saturate. A threshold-like quantity is still consistent with all
  cases; a graded K-memory is not.

## H6 (wall blocking): eighth test, frozen before any free-shear value is opened

The coordinator proposed this as a rival, not a favourite (message of 2026-12-12 18:04Z). **H6:** the a17 "excess" is
the release of wall blocking. It is a continuous function of d_wall/δ_ω at the stress peak, and it saturates at the
free-shear value once the wall is far. Before this freeze nothing was opened except directory listings, README
headers and line counts. No free-shear value has been read by this line.

**Instrument (unchanged).** The a17 functions `fields`, `sep_set`, `load`, the attached reference surface (Sillero
ZPG, Bobke and Kitsios APG), the windows 0.1 (primary), 0.05 and 0.2, and ν per dataset. The per-flow statistic is the
a20/a23 rule: the (F) median of g_sep/g_wall over pooled concave matched points if there are at least 10, else the (P)
median if at least 3 peaks match, else **unscorable**.

### Part 1: blind, wall-free flows

**Data, chosen by rule from the repository listing.** The rule: no solid boundary inside the profile, and mean U
and uv tabulated at the same y points for the same station.
- **Tier A** (tabulated by the authors, DNS or measured tables):
  1. Rogers & Moser 1994 temporal mixing layer DNS, AGARD SHL05 cases 1-3 (`data/free_shear_r85/rogers_moser1994_shl05/case*/uvw.N`).
  2. Mehta 1991 plane mixing layers, AGARD SHL02 C01-C05 (`data/mixing_layer_mehta1991`), five velocity ratios.
  3. Weygandt & Mehta 1989 flat-plate far wake (`data/plane_wake_weygandt_mehta1989/stations_*.dat`).
  4. Delville SHL04 mixing layer (`data/free_shear_r85/delville_shl04`) and Oster SHL03 (`data/free_shear_r85/oster1982_shl03`),
     only if a U column exists at the same y as uv. This is decided from headers; otherwise excluded, reported.
  5. Hussein, Capp & George 1994 round jet, LDA curve fits (`data/round_jet_hcg1994/profiles_lda.csv`). This is
     axisymmetric, so it is reported separately, and it refutes only together with a plane flow.
- **Tier B** (hand-digitised from figures; second derivatives of such curves are dominated by reading noise):
  van Reeuwijk & Holzner 2014 / Cimarelli 2021 temporal jets (`data/plane_jet_temporal`), Stanley et al. 2002
  (`data/plane_jet_spatial_stanley2002`), and Er et al. 2023 (`data/plane_jet_temporal_er2023`), each only if U and uv
  are both present.
- **Excluded by the rule** (no uv profile, or no U at the uv points):
  - Moser, Rogers & Ewing 1998 wake (only normal-stress and coherent-energy figures are committed);
  - Wygnanski et al. 1986 (a table of peaks);
  - Johansson 2003 round wake (u' only);
  - plane_jet_coflow (no stress profiles).
  No new data are fetched for this test.

**Profile segment.**
- Mixing layers: the monotone U segment between argmin U and argmax U.
- Wakes and jets: the half-profile from the centreline (the U extremum) outward on the +y side, which is the primary
  reading. The −y side is reported as a fork.

**Stations.**
- SHL05: the later half of each case's profile times (closest to self-similarity) is primary; all times are reported.
- Mehta: all five similarity files.
- Weygandt & Mehta: the downstream half of the stations is primary; all are reported.
- Others: all stations.
- **Data precondition** (counted before any statistic is computed and applied to every station alike): a station
  with fewer than 8 raw points within ±δ_ω of the stress peak is unscorable.

**Predictions.**
- **H6:** every scorable Tier-A plane flow reads ≥ 1.4 at window 0.1.
- **Refutation of H6:** any scorable Tier-A plane flow reads ≤ 1.1 at window 0.1.
- **Tier B** counts towards refutation only if all three windows read ≤ 1.1.
- **Between 1.1 and 1.4:** neither supported nor refuted.
- **No Tier-A flow scorable** (its (a, b) points fall outside the attached hull): INCONCLUSIVE, said plainly. This is
  not support.

### Part 2: semi-blind, labelled as such

The 37 separated cases have been seen, but not this variable, except as the coordinator's qualitative ordering. They
are:
- Krank hill 5600 and 10595;
- the hump WRLES;
- the LMK step;
- the Bentaleb curved step;
- Coleman A, B and C;
- the 29 Xiao hills.

The coordinator's "35" counts the 29 Xiao hills plus six of the others; I use all 37 and report both pools.

- **Stations:** the same columns each earlier audition scored (a17, a18, a20, a22, a23).
- **Per-station statistic:** the (F) median over that station's concave matched points if there are at least 5,
  else the station's (P) ratio if its peak matches, else the station is dropped.
- **d_wall** is the distance from the stress peak y_pk (argmax of −uv in `sep_set`) to the nearest wall bounding the
  profile.
  - The lower wall is the profile's first point y[0].
  - The hills' upper wall is the channel top, where the reader gives it.
  - Precondition, reported before scoring: |y[0] − local wall| < 0.01 δ_ω for every reader.
- **δ_ω** is the `sep_set` vorticity thickness of that station.

**Predictions.**
- **H6:** the pooled Spearman ρ(d_wall/δ_ω, statistic) is ≥ +0.6, and the median over 5 equal-count bins of
  d_wall/δ_ω is non-decreasing (a tolerance of 0.05 is allowed for ties).
- **Refutation:** ρ ≤ +0.2.
- **Within-case** (Krank hills and the Xiao hills with at least 5 scored stations): H6 predicts a positive per-case
  ρ(d_wall/δ_ω, statistic) in at least 2/3 of them. It is refuted if a majority have ρ ≤ 0.

### Part 3: rivals and what separates them

- **R1, crest geometry:** bubble depth (hence d_wall/δ_ω) correlates with crest geometry, and the geometry, not the
  wall distance, sets the excess. Two things separate it from H6:
  1. Wall-free flows have no crest, so R1 gives no reason for an excess. R1 expects them near the attached level
     (≤ 1.1), while H6 expects ≥ 1.4.
  2. The within-case trend holds crest geometry fixed, since it is constant within a case. A positive within-case ρ
     is H6's, and no within-case trend is R1's.
- **R2, the weak H1 (an acceleration history is needed):** free-shear flows have none, so R2 also expects ≤ 1.1. It
  is separated from H6 by Part 1.
- **R3, artefact:** free-shear points lie off the attached (a, b) hull and only (P) matches. This is covered by the
  unscorable and INCONCLUSIVE outcome.
- **R4, "detached shear per se":** any shear layer not attached to a wall carries the excess, with no continuous
  dependence on distance. It agrees with H6 in Part 1. Part 2 separates them: a step or on/off pattern in
  d_wall/δ_ω, with the bubbles below the surface for a reason other than wall distance, would give a high pooled ρ but
  flat within-case trends. So **H6 needs both** Part 1 support **and** the within-case trend; Part 1 with flat
  within-case trends reads as R4.

**If H6 dies, that will be said plainly.** The on/off variable is then still open.

Script: `sketches/a24_h6_wallblock.py`, to be committed before its single run, after the coordinator's go.

**H6 preconditions and disclosed adaptations.** These were recorded after the coordinator's GO (18:07Z) and before
the scoring script's single run. The loaders are in `sketches/a24_common.py`. The preconditions come from
`sketches/a24_precondition.py`, with its `.log`. No g_sep/g_wall value had been computed when they were recorded.

**Exclusions by the frozen rule, decided from file headers:**
- Weygandt & Mehta 1989: the committed files are peak-value tables, not profiles.
- Delville SHL04: no U column.
- Oster SHL03: U and u'v' are separate AGARD-digitised curves at different y.
- Stanley 2002: no U.
- Er 2023: no profiles.

**Remaining flows:**
- **Tier A plane:** RM94 SHL05 cases 1-3 (13, 9 and 13 profiles; the primary set is the later half, 7, 5 and 7) and
  Mehta C01-C05 (8 stations each).
- **Round jet:** HCG.
- **Tier B:** vRH14 (panels b and c on their common y grid) and Cimarelli 2021 fig. 4.
  - For Cimarelli the shear stress is the cross-stream flux column `phi13`.
  - Its ν = 1 (Kolmogorov units).

**ν:**
- SHL05: 1/800 (Re on the initial θ and ΔU).
- Data without their own Reynolds number in their units: 1e-9, which stands for "viscous stress negligible".

**Conventions:** uv is sign-fixed so that −uv > 0 at the |uv| peak (production positive), and y is mirrored so that U
increases with y. Both are needed because SHL05 labels its column "(negative) Reynolds stress".

**−y forks:** the HCG, vRH and Cimarelli files hold only one side, so the −y fork does not exist for them.

**Data rule:** every primary station of every remaining flow has ≥ 8 raw points within ±δ_ω (minimum 9; Mehta C05
at x = 144 cm).

**Part 2 wall check:**
- It passes everywhere the reader gives a wall, except the **curved step**, where |y[0] − wall| reaches
  **0.05 δ_ω**, so it fails the 0.01 check. The primary uses y[0], as frozen. The fork uses the reader's wall.
- For information: the Xiao columns have |U[0]|/U_max up to 0.10 at y[0] = y_wall, from the immersed-boundary first
  cell. This does not change d_wall.
- The upper wall is detected (U_top ≈ 0) for the Krank and Xiao hills only.

**Count:** 37 cases and 678 stations. The coordinator's "35" could not be reconstructed, so the leave-one-case-out
range of ρ is reported instead of a second pool.

**Script:** `sketches/a24_h6_wallblock.py`, committed before its single run.

**Audition 24 (eighth test, H6 wall blocking, frozen at 0dc586c), one run.** The script is
`sketches/a24_h6_wallblock.py`, committed at 5db2e8d before the run, with its `.log`.

**By the frozen rule (window 0.1):**
- **Part 1: H6 is REFUTED.** All 8 Tier-A plane flows are scorable. Mehta SHL02 C05 (r = 0.9) reads **1.05**, which
  is ≤ 1.1. The others:

  | Flow | Statistic |
  |---|---|
  | RM94 SHL05 case 1 | 1.56 |
  | RM94 SHL05 case 2 | 1.46 |
  | RM94 SHL05 case 3 | 2.24 |
  | Mehta C01 (r = 0.5) | 1.72 |
  | Mehta C02 | 1.65 |
  | Mehta C03 | 1.28 |
  | Mehta C04 | 1.35 |

  Reported separately:
  - The HCG round jet reads 1.69.
  - Tier B: vRH14 2.41 and Cimarelli21 2.04. Neither is ≤ 1.1 in all three windows.
- **Part 2, semi-blind: H6 is supported as frozen.**
  - The pooled ρ(d_wall/δ_ω, statistic) is **+0.64** over 676 stations in 37 cases. The reader-wall fork gives +0.64,
    and leave-one-case-out gives +0.62 to +0.67.
  - The bin medians are monotone: 1.47, 1.67, 1.73, 1.90, 2.08.
  - Within-case, ρ is positive in **26 of 31** hills (median +0.29).
  - Forks: window 0.05 gives ρ +0.67 and 25/31; window 0.2 gives ρ +0.57 and 25/31.

**Reading:**
- **H6 as frozen is dead.** One Tier-A plane flow sits at the attached level. The frozen rule wins, and this is not
  re-litigated here.
- **The refuting flow is the least stable reading in the set.**
  - Across the window forks Mehta C05 reads 0.00, 1.05 and 1.69. The Mehta measured profiles as a group swing
    0.00-1.21 at window 0.05 against 1.42-1.90 at window 0.2.
  - The DNS mixing layers move 1.40-2.80 across the forks and never fall below 1.40.
  - At the primary window the Mehta statistic falls monotonically with the velocity ratio: 1.72, 1.65, 1.28, 1.35 and
    1.05 for r = 0.5 to 0.9. Mehta's own title points at the splitter-plate wake, whose influence grows as r → 1.
  - These are post-hoc observations. They do not change the verdict.
- **What the test did establish, with all three windows agreeing:**
  - **Wall-free flows with no acceleration history carry the excess.** All three DNS mixing layers read ≥ 1.40, the
    round jet 1.69-1.93, and both digitised jets ≥ 1.02 (≥ 2.0 in two of three windows).
  - This contradicts **R2, the weak H1**, which needs acceleration and predicted ≤ 1.1. R2 is dead for the DNS flows.
  - It also contradicts **R1, crest geometry**, which predicted no excess without a crest.
  - Within-case trends are positive in about 80% of the hills, where crest geometry is fixed. That is a second
    strike against R1.
- **Re-framing that the data now force:** the a17 "excess" is the **free-shear default**. What needs explaining is
  its *suppression* in the attached layers that define the reference surface, and in the flat-plate bubbles
  (0.68-0.75, d_wall/δ_ω ≈ 0.5-0.64).
  - The ordering with d_wall/δ_ω is strong, pooled and within-case.
  - The frozen saturating form fails on one measured flow.
  - R4 ("detached shear per se") is not separated from a wall-distance variable: Part 1 is mostly high, and the
    within-case trends are positive.
- **The open question is narrower:** is a wall-free layer that reads at the attached level (Mehta C05) physical, from
  the splitter-plate wake at r = 0.9, or measurement noise? A decisive next test needs wall-free DNS with uv profiles
  that are not in the repository yet (the Moser, Rogers & Ewing wake profiles; a spatial or temporal plane jet or wake
  DNS with tabulated U and uv). Its reliability rule (window stability) must be frozen before it is read.

**Point drawn from the a24 log, beyond the frozen verdict (no new run).** At the same median d_wall/δ_ω (0.64), the
curved step reads 1.45 and Coleman C reads 0.68. The pooled ρ +0.64 is carried mainly by the 549 Xiao stations. So
d_wall/δ_ω **cannot be the only variable**: two separated layers at equal wall proximity differ by 2x. Whatever turns
the excess off in the flat-plate bubbles is something besides wall distance.

**Sketch a25 (declared before the run; screen-grade).** Question: does the strength of the reverse flow separate
Coleman A/B/C from the curved step at matched wall proximity?
- **Measures:** λ = ΔU/(U_max + U_min) and the reverse-flow fraction r_b = −U_min/U_max, read per station from the
  `sep_set` columns. These are not Galilean-invariant in free shear, so this is a wall-flow screen only.
- **Station set:** stations with d_wall/δ_ω in [0.5, 0.8] from the a24 Part 2 set: Coleman A/B/C, the curved step,
  the step DNS and the Xiao hills.
- **Decisive test:** if the inter-quartile ranges of r_b for the Coleman stations and the curved-step stations
  overlap, reverse-flow strength is **killed** as the second variable. If they are disjoint, it survives the screen,
  and the Xiao and step stations are then checked for whether r_b orders the statistic (Spearman, reported).

**Sketch a25 result (screen-grade, one run, `sketches/a25_reverse_flow.py`, with `.log`).**

By the declared rule, reverse-flow strength **survives the screen**. At d_wall/δ_ω between 0.5 and 0.8:
- the Coleman r_b IQR is 0.001-0.007 (statistic 0.69), against 0.032-0.075 for the curved step (statistic 1.38). They
  are disjoint;
- the Coleman bubbles have essentially no reverse flow.

The reported extras do not support it as *the* variable:
- the step DNS has an r_b (0.05-0.13) like the hills' but reads 1.06;
- within the Xiao matched stations, ρ(r_b, statistic) is **−0.46**;
- over all 264 matched stations it is +0.29.

Against the a24 free-shear readings, the same group in λ form fails outright (not a separate run):
- a jet into still fluid has λ = 1 exactly, like the Coleman bubbles (λ = 1.00-1.01), yet the jets read 1.7-2.4 and
  Coleman reads 0.7;
- λ and r_b are frame-dependent in free shear in any case.

**Reading:** "no reverse flow" marks the Coleman bubbles, but it does not order the excess, so it is a marker, not the
variable.

**Where this leaves the line (synthesis, paper-level, no new run).** The a17 excess is present, at about 1.4-2.4, in
every *freshly produced* free shear layer in the data:
- the DNS mixing layers and the jets;
- the shear layer shed at a smooth-crest separation.

It is absent or reversed in three places:
1. Attached layers. They are the reference by construction.
2. The flat-plate bubbles, where the stress-carrying layer is the upstream boundary layer lifted off a shallow,
   nearly stagnant bubble.
3. The sharp-edge step at about 1.1. Its shear layer at the scored stations, x/h 6-7, is near reattachment.

**Candidate organising idea (H7, not yet a hypothesis on paper):** the excess marks turbulence *produced in an
inflectional free shear layer*, as against turbulence *inherited from or bounded by a wall layer*.
- An R11-compatible carrier would be a transported "origin" or production-history scalar, not a wall distance.
- Known tension: a19 found the excess largest just after separation. If the earliest layer still carried mostly
  inherited turbulence, H7 would predict the opposite. H7 survives only if the a17 window at the stress peak sees the
  thin new layer from the start.
- This needs a derivation entry before any test, and is not yet one.

## Ninth test (frozen; blind): does the free-shear default persist in a free shear layer that shares a wall? (plane wall jet)

**Why.** The a24 reframing says the excess is the free-shear default and that wall layers suppress it (the H7 draft is
in `drafts/H7_draft.md`; it is not a hypothesis yet). A plane wall jet has an outer free shear layer and an inner wall
layer in one profile, with no separation and no reverse flow.

**Rival R5:** "the excess needs separation or reversed flow". It predicts the outer layer near the attached level.

**Data, chosen by rule.** `data/wall_jet_ercoftac` (Karlsson, Eriksson & Persson 1998, ERCOFTAC C055, LDV in water),
tables 1-9 at x/b = 0, 5, 10, 20, 40, 70, 100, 150 and 200, with columns Y (mm), U, V, std and uv, and ν = 1.041e-6
m²/s. Nothing but the README header and file list has been opened by this line.
- **Primary stations:** x/b 40-200 (5 stations).
- **Reported:** x/b 20, and the near-nozzle stations 0-10.
- Gupta 2020 has no profiles, so it is excluded.

**Instrument.** The a24 code path, unchanged: the a17 functions, the reference surface, the windows (0.1 primary) and
the per-flow statistic (the (F) median if there are at least 10 matched points, else the (P) median with at least 3).
Each station is split at argmax U:
- **Outer layer:** from y_m outward. It is oriented by `a24_common.orient(kind="jet")`, which takes the half-profile
  from the U maximum, mirrors y so that U increases, and sign-fixes uv.
- **Inner layer:** from the wall to y_m. It is used as the wall cases were, truncated at argmax U with raw uv.
- **Data rule:** at least 8 raw points within ±δ_ω of the layer's stress peak.

**Predictions (window 0.1, primary stations pooled per layer):**
- **Outer layer:** the free-shear default predicts **≥ 1.4**. It is **refuted if ≤ 1.1**, which would support R5.
  1.1-1.4 is undecided.
- **Inner layer (secondary, lower confidence):** a wall layer, predicted **≤ 1.2**. Refuted if ≥ 1.4.
- If a layer is unscorable, that part is INCONCLUSIVE.

**Not discriminated here:** H6-continuous (d_wall/δ_ω) and H7 both predict a high outer layer. This test is about R5
and the free-shear default, not H6 against H7.

Script: `sketches/a26_walljet.py`, to be committed before its single run, after the coordinator's acknowledgement.

**Audition 26 (ninth test, plane wall jet, frozen at 8510473, GO 18:14Z), one scored run.** The script
`sketches/a26_walljet.py` was committed at 38dd381 before the run.
- **Disclosure:** the first invocation crashed while loading, before any statistic was computed. Table 1 (x/b = 0)
  has no uv column.
- **Loader fix** (a77590c): stations without uv are skipped. The log is `.log`.

**By the frozen rule (window 0.1, primary x/b 40-200):**
- **The outer layer reads 1.05, which is ≤ 1.1. The free-shear default is REFUTED on this test, and R5 ("the excess
  needs separation or reversed flow") is favoured.**
  - It is scored on 3 of the 5 primary stations: x/b 40, 100 and 200 (95 matched points).
  - x/b 70 and 150 fail the data rule with 0 points. Their tables contain duplicated y rows (2 and 1), so the
    `np.gradient` in the δ_ω step returns NaN. This is a handling defect of the shared code, recorded here, not
    re-run.
- **The inner layer is INCONCLUSIVE.** No station has 8 raw points within ±δ_ω of the inner stress peak.
- **Forks:**
  - Outer layer: 0.27 (window 0.05), 1.53 (window 0.2).
  - x/b 20: 0.45, 1.26 and 1.26.
  - x/b 10: 0.33, 1.19 and 1.36.

**Reading:**
1. The frozen verdict stands: on this flow the outer free-shear layer does not show the excess at the primary window.
2. **Both refuting readings in the line (Mehta C05 in a24, this wall jet) come from measured profiles, and both are
   window-unstable.** This one swings 0.27-1.53 across the forks. Every DNS or analytic-fit reading has stayed within
   about ±25% across the forks: the RM94 DNS 1.40-2.80 and HCG 1.69-1.93.
   - The statistic uses τ″, a second derivative of measured uv.
   - The instrument is plausibly not usable on measured profiles at this density, without a reliability rule frozen in
     advance.
   - That is an observation about the instrument, not a rescue. The verdicts stand as frozen.
3. Consequence for the line: the statement "the excess is the free-shear default" now rests on DNS and analytic-fit
   data only. Those are the RM94 mixing layers and the round-jet fits, plus the digitised jets, which are tier B.
   - It is contradicted at the primary window by the two measured flows read.
   - **Before any further measured-data test, a reliability rule must be frozen.** For example: a flow counts only if
     its three window readings agree within a factor of 1.3. Under that rule both refuting readings would have been
     classed as unreliable, along with Mehta C03-C05, and all three DNS mixing layers would have passed. That is said
     here *after* seeing them, so any such rule is not blind for these data.

**Diagnostic d1 (for H7 point (c); declared before the run; it is not evidence for any law).** The ledger assumption
it tests, H7-A1: the separated layer reads like free shear when the turbulence it **inherits** at separation is weak
against what it **produces** afterwards.

**Quantity:** Q_in = max(−uv) over the profile at separation, divided by the median over the scored stations of
max(−uv). Both are in the flow's own normalisation, so Q_in is scale-free.

Inherited stations:

| Flow | Inherited station |
|---|---|
| Krank hill | station 1 (x/H 0.05; separation ≈ 0.2) |
| Hump | column 0.66 (separation 0.665) |
| Curved step | column 0.80 (separation 0.812) |
| Coleman A, B, C | the column nearest x_sep |
| Xiao | column k = 0 (at x_sep) |
| LMK step | x/h = −3, the only upstream profile (3h before the edge; disclosed) |

The scored stations are those of a24 Part 2.

- **What H7 needs:** Q_in clearly lower in the smooth-crest flows (excess) than in the step and the Coleman bubbles
  (no excess).
- **What kills H7-A1 on paper:** the step's Q_in inside the range of the smooth-crest flows, or Coleman's below it.

**d1 result** (`sketches/d1_inherited.py`, with `.log`; diagnostic):

| Flow | Q_in |
|---|---|
| Krank hill 5600 / 10595 | 0.38 / 0.35 |
| Hump | 0.69 |
| Curved step | 0.29 |
| Xiao | 0.38-1.11 (median 0.62) |
| Coleman A / B / C | 1.26 / 0.99 / 0.97 |
| Step | **0.21** |

**H7-A1 FAILS as an answer to (c).**
- The step has the *lowest* inherited-to-produced ratio of all flows: its new layer dominates its inherited turbulence
  more than any hill's does. Yet it reads 1.1.
- The Xiao range (up to 1.11) overlaps Coleman (about 1) while reading 1.4-2.2.
- The inherited fraction marks Coleman but orders nothing else.
- Caveat: the step's inherited profile is at x/h = −3, not at the edge.

**Diagnostic d2 (declared before the run).** Is the step anomalous at all, or only scored late?
- The step's two scored stations are at x/L_R ≈ 0.64 and 0.96, near reattachment. The a24 within-case trend says the
  statistic falls toward reattachment.
- **Reading:** the per-station statistic (a24 Part 2 rule, window 0.1) of the Krank hills and the Xiao hills at
  x/L_bubble ≥ 0.6, against the step's 1.06.
- **If** the hills' late stations have a median ≤ 1.25, the step is **not anomalous**: it was scored only where hills
  also read low, and point (c) dissolves into station placement. **If** that median is ≥ 1.4, the step is anomalous
  and (c) stands unanswered.

**d2 result** (`sketches/d2_late_stations.py`, with `.log`; diagnostic).
- The hills' stations at x/L ≥ 0.6 have a per-station median of **1.79** (IQR 1.62-1.98, n 232). This sample is
  essentially all Xiao.
- Stations at x/L < 0.6: median 1.90.
- **The step is anomalous.** Its 1.06 is not explained by late placement. Hills at the same bubble fraction read about
  1.8.
- Caveat: the Krank reattachment from "last C_f < 0" (7.3, 7.2) catches the windward secondary bubble. It does not
  change the late sample, which is all Xiao.

**H7 outcome (paper): H7 does not survive points (b) and (c).**
- **(c):**
  - The step sheds a layer that is *more* production-dominated than any hill's (d1: Q_in 0.21).
  - It is scored at bubble fractions where hills read 1.8 (d2).
  - So no inherited-against-produced quantity separates it, and station placement does not either.
  - The step-against-hill difference is **unexplained by anything tested**.
- **(b):** the only answer H7 had depended on H7-A1 (fresh production dominating early), which d1 refutes as an
  ordering. So (b) is unanswered too.
- **(a):** moot.

**The anomaly as it now stands.** Both sides separate a boundary layer, and both separated layers are dominated by new
production:
- the sharp-edge step at Re_h 5100 reads about 1.1 over 2 stations;
- the smooth-crest flows read 1.4-2.4, and so do the wall-free DNS mixing layers.

**Differences not yet examined, listed without ranking:**
1. A fixed separation point (sharp edge) against a moving, pressure-driven separation. The layer is born thin with a
   near-wall origin in the step, and APG-thickened in the hills.
2. The step's very low inflow Re_θ (about 670) and its spanwise-periodic small domain.
3. Only 2 step stations, at x/h 4 and 6. The curved step, rounded but with step-like geometry, reads 1.45.

None is a hypothesis yet.

## Instrument check (frozen before any computation; coordinator request 18:16Z). No new flows.

**Environment.** `.venv` has numpy 2.5.5, but `requirements-turbmom.txt` pins numpy==2.5.3. The system interpreter
has exactly the pinned versions: numpy 2.5.3, scipy 1.18.1. So the committed logs (system interpreter) *are* on the
pinned versions, and the `.venv` is the one that drifts. This is reported to the coordinator. The instrument check runs
on the pinned versions (system interpreter) with `OMP_NUM_THREADS=1`.

### Reliability rule (R-rel)

A per-flow reading counts only if:
- it is finite at all three windows (0.05, 0.1, 0.2); and
- max/min over the three windows is **≤ 1.3**.

The value carried is the window-0.1 reading, as before.

### Synthetic read-back (validates or rejects R-rel)

**Truth profiles:**
- **S1, analytic temporal mixing layer:** U = ½ erf(η) and −uv = A exp(−η²). This is the exact self-similar
  momentum balance, ∂U/∂t = −∂uv/∂y with δ ∝ t.
- **S2:** the RM94 SHL05 case-1 last profile (uvw.13).

The truth is the a24 per-flow statistic read on the dense, noise-free profile: 2000 points for S1, the native grid for
S2.

**Degraded reads.**
- Resample to N points evenly spaced over ±2 δ_ω about the stress peak, with N ∈ {15, 25, 40}.
- Add Gaussian noise: to uv, σ_uv ∈ {0, 3%, 6%} of the peak; to U, σ_U = 0.5% of ΔU.
- 20 realisations per setting. The seeds are fixed (0..19).
- Each realisation is read at the three windows by the unchanged a24 code. The data rule (≥ 8 points) applies.

**Validation criteria for R-rel**, pooled over all noisy settings (σ_uv > 0):
- **(V1):** among reads that pass R-rel, |reading(0.1)/truth − 1| ≤ 0.25 in at least 90%.
- **(V2):** among reads with |reading/truth − 1| > 0.25, R-rel rejects at least 70%.

The two criteria are judged separately.

**Outcomes:**
- **V1 and V2 hold:** R-rel is adopted.
- **V1 fails:** R-rel is not a sufficient filter. Readings on noisy or measured data are declared **unusable**, and only
  noise-free readings (DNS, LES and analytic fits) count.
- **V1 holds and V2 fails:** R-rel is adopted, and it is reported as conservative in the wrong direction (it lets
  through less than it should not).

### Re-tabulation (no new data)

Every existing per-flow reading in carried facts 17-23 is recomputed by one script at the three windows, with station
and point counts, and marked pass or fail under R-rel:
- a17: hill 5600 and 10595, hump WRLES, step DNS (2 stations);
- a18: curved step;
- a20 and a22: Coleman C, A and B;
- a23: the 29 Xiao hills;
- a24: the 8 Tier-A flows, the round jet and the 2 Tier-B jets;
- a26: wall-jet outer.

**Data class:** DNS/LES/fit or measured. Any difference from a logged value is reported.

**Conclusions re-examined under R-rel:**
1. the excess in smooth-crest separations;
2. flat-plate bubbles below the surface;
3. the step at about 1.1;
4. the H6 refutation (Mehta C05);
5. free-shear flows carry the excess;
6. the wall-jet refutation;
7. a23 level and dose-response.

For each: survives, falls, or becomes "no reliable reading".

**Scripts:**
- `sketches/a27_synthetic_readback.py`;
- `sketches/a27_retabulate.py`.

Both are committed before their single runs, after the coordinator's acknowledgement.

**Audition 27 (instrument check, frozen at db38adc, GO 18:19Z).** The scripts were committed at 07adcb2 and 9f1ddcb
before their single runs. 9f1ddcb added the coordinator's V1/V2 split and the version headers before any run.
Interpreter: python 3.13.18, numpy 2.5.3, scipy 1.18.1 (the pin).

**Synthetic read-back** (`a27_synthetic_readback.log`).
- **By the frozen rule: V1 FAILS.** None of the 240 noisy reads passes R-rel, so V1 is undefined, and undefined is
  not ≥ 0.9. V2 holds at 1.00. **Outcome as frozen: readings on noisy or measured data are UNUSABLE; only noise-free
  readings count (DNS, LES, analytic fits).**
- **Split by data class (coordinator addition):**

  | Setting | Reads | Pass R-rel | Off by > 25% |
  |---|---|---|---|
  | Measured-like: N 15-25, uv noise 3-6% | 160 | 0 | 155 |
  | DNS-like: N 40, uv noise 0 (U noise 0.5% still on) | 40 | 1 | 22 |

  **R-rel can certify neither class from resampled profiles.**
- **The finding that matters: sparse sampling biases the statistic LOW, with or without noise.**
  - Noise-free N = 15 reads 0.53-0.65 against truths of 1.29 and 1.51; N = 25 reads about 0.72; N = 40 reads about
    1.0-1.1.
  - Adding noise *raises* the N = 40 reading: 1.14-1.57.
  - The cause is plausibly the linear interpolation of sparse points onto the 600-point grid, which flattens U″ and
    τ″ between the nodes.
  - **So a low reading on sparse data is what the artefact produces.** Both measured refutations (Mehta C05 1.05 and
    the wall jet 1.05) are artefact-compatible.
- **Dense truths:**
  - S1 (analytic) forks 1.40 / 1.29 / 1.41, max/min 1.09.
  - S2 (RM94 uvw.13, DNS) forks 2.17 / 1.51 / 1.35, max/min 1.60. That **fails R-rel even noise-free and dense**: the
    free-shear DNS reading is window-sensitive in its *value*.

**Re-tabulation** (`a27_retabulate.log`, window 0.1, with forks and R-rel).

| Flow | Class | Reading (forks) | R-rel |
|---|---|---|---|
| Hills 5600 / 10595 | DNS | 1.63 / 1.77 | PASS |
| Hump WRLES | LES | 1.46 | PASS |
| Curved step | LES | 1.50 | PASS |
| **Step DNS** | DNS | **1.04 (1.08, 1.08)**; 2 stations, 212 points | **PASS** |
| Coleman A / B / C | DNS | 0.75 / 0.70 / 0.68 | PASS |
| Xiao | DNS | 1.41-2.19 | PASS 28/29 (alph15-10929-2024 fails at 1.36) |
| RM94 case 2 | DNS | 1.46 | PASS |
| RM94 cases 1 / 3 | DNS | 1.56 (1.96, 1.40) / 2.24 (2.80, 1.87) | fail; every fork ≥ 1.40 |
| HCG round-jet fit | fit | 1.69 | PASS |
| Cimarelli | digitised | 2.04 | PASS, but does not count under the V1 outcome |
| vRH14 | digitised | | fail |
| Mehta C01-C05 | measured | max/min 1.4-3774 | fail, all five |
| Wall-jet outer | measured | max/min 5.7 | fail |

Differences from logged values:
- Step 1.04 here against a17's 1.09.
- Hump 1.46 against 1.44.

Both come from a24_common's truncation at argmax U, which a17 did not apply. Every other value matches its log.

**Which conclusions survive (noise-free readings only, as frozen):**
1. **Smooth-crest separations carry the excess: SURVIVES.** Hills, hump, curved step and 28/29 Xiao all pass at
   1.41-2.19.
2. **Flat-plate bubbles sit below the attached surface: SURVIVES.** 0.68-0.75, all pass.
3. **Step at about 1.1: SURVIVES as a reliable reading** (1.04-1.08). It is still 2 stations of one DNS. **The step
   anomaly is real for this DNS.**
4. **H6 refutation by Mehta C05: FALLS.** There is no reliable reading. The verdict stays as recorded, but its
   evidence is void. H6 as a *single* wall-distance variable is still dead on reliable data: curved step 1.50 against
   Coleman C 0.68 at equal d_wall/δ_ω, and both pass.
5. **Free-shear flows carry the excess: SURVIVES qualitatively, not in value.**
   - Reliable: RM94 case 2 at 1.46 and the HCG fit at 1.69.
   - RM94 cases 1 and 3 fail R-rel, but all their forks are ≥ 1.40.
   - "≥ 1.4" holds for every DNS and fit fork. The magnitude is window-dependent.
6. **Wall-jet refutation of the free-shear default: FALLS.** No reliable reading, and it is artefact-compatible.
7. **a23:** the level result **SURVIVES** (28/29 pass, all ≥ 1.41). The dose-response refutation stands, on the same
   noise-free readings.

**Net:** the DNS/LES-only picture is what survives:

| Separation class | Reading |
|---|---|
| Free shear and smooth-crest separations | about 1.4-2.2 |
| Sharp-edge step | about 1.05 |
| Flat-plate bubbles | about 0.7 |
| Attached layers | 1 by construction |

No variable tested orders this:
- K_max, age, d_wall/δ_ω alone, reverse flow and inherited fraction all failed;
- the instrument cannot read measured data.

## Common-density control (frozen before any computation; coordinator request 18:45Z)

**Question.** Is the DNS/LES contrast an artefact of different sampling density? The contrast is bubbles about 0.7,
the step about 1.05, and crest separations 1.4-2.2. The a27 read-back showed a low bias from sparse sampling even
without noise.

**Cases:**
- Coleman A, B and C (bubbles);
- step DNS;
- Krank hills 5600 and 10595, hump WRLES and curved step (crest separations);
- RM94 case 2 (free shear, reported only).

The stations are those of a24/a27 (RM94 case 2: its primary stations).

**Native density.** For every station, the raw points within ±δ_ω of the stress peak, counted with the a24
`raw_points_in_window`. The tabulation reports min, median and max per case.

**Common density.**
- **N_c** = the smallest per-case median of in-window points over the 8 cases, which is the sparsest case's density.
  It is also run at **N_c/2**, rounded down.
- **Subsampling:** each station is re-gridded to evenly spaced y with spacing h = 2δ_ω/N_c over its whole segment, so
  that ±δ_ω holds about N_c points. U and uv are linearly interpolated from the native profile.
- The re-gridded station is read by the unchanged a27 path: the three windows, the per-flow statistic, the data rule
  (≥ 8 points) and R-rel.

**Pass rule, declared now, at N_c:**
- **The contrast survives** if all of these hold:
  - each Coleman case reads ≤ 0.9;
  - the step reads ≤ 1.2;
  - each crest separation (both hills, the hump and the curved step) reads ≥ 1.3;
  - every one of these 8 readings passes R-rel.
- **Otherwise the ordering is a sampling artefact,** with the failing items named.
- **N_c/2:** reported with the same rule, as a stress test. Stations that fail the data rule there are reported as
  unscorable.
- **RM94 case 2:** reported with its R-rel status, with no threshold.

**Script:** `sketches/a28_common_density.py`, committed before its single run, after the coordinator's
acknowledgement.

## Next foundation for `wildcard`: one page, paper only (coordinator request 18:46Z)

**Which requirement kills each of the six variables tried for the excess on/off.** The lesson is that most should have
been rejected on paper, before any data.

| Variable | Requirement (requirements.md) | Data verdict |
|---|---|---|
| K_max = (ν/U_e²) dU_e/dx (a23) | **R1/R10**: needs an edge velocity U_e, which is undefined in enclosed and free flows; **R4**: "upstream of separation" is a flow label | dose-response refuted |
| Age x_s/θ0 (a19) | **R4/R10**: needs a separation point and an upstream θ0, which are labels, undefined without separation | dead (H3) |
| d_wall/δ_ω (H6, a24) | **R10**: ambiguous with two walls, and δ_ω needs a profile extremum pair; **L8**: no wall-distance form in the separated layer | dead as a single variable (curved step 1.50 against Coleman 0.68 at equal value) |
| Reverse-flow fraction r_b and λ (a25) | **R1**: built from the velocity itself, not its differences, so frame-dependent | does not order |
| Inherited fraction Q_in (d1) | **R4**: needs the separation station; non-local by label | does not order |
| Acceleration history and crest geometry (H1, R1-rival; a20, a24) | **R4**: a geometry or history label | contradicted by the wall-free DNS |

**What kind of object has not been tried.** Every candidate was a *scalar read off the mean profile or the geometry at
a labelled station*. None was a *field* defined everywhere by an operator acting on turbulence quantities.
Requirements R1, R2, R4, R10 and R11 together point to exactly that class:
- an elliptic or integral field with wall boundary conditions;
- whose length scale comes from the turbulence (for example L = k^{3/2}/ε), not from the mean profile.

The prior candidates read the mean profile; this class does not. The obvious member is an elliptic blocking field:
- **Equation:** L² ∇²φ − φ = −1 in the fluid, with φ = 0 at walls.
- **Behaviour:** φ → 1 where the wall is many L away.
- This is Durbin's elliptic relaxation, as a scalar.

**Checked against requirements on paper:**
- **R1, R2:** pass; a scalar Helmholtz problem.
- **R3:** L comes from k and ε.
- **R4:** no label; the only input is the wall boundary condition.
- **R7:** φ ~ y/L near a wall, so it can deliver the y³ stress falloff with the right coupling.
- **R10:** defined in enclosed flows, free flows, corners and reversed flow.
- **R11:** one elliptic solve per iteration in 1-D and 2-D from the same operator.
- **Avoids** the judged negatives "walls as the only limiter on a carried length" (Results 53, 54, 62): φ does not
  limit a length, it gates the free-shear default.
- **Risk, named:** if L is taken from a transported k-ε pair, carried fact 16 (transported time-scale history dead by
  declared rule) presses on it. The proposal must say φ carries *geometry seen through the turbulence scale*, not
  history.

**Why it is not already dead.** H6 died because d_wall/δ_ω is the same for the curved step and Coleman C (0.64), yet
they read 1.50 and 0.68. φ measures wall distance in units of the **turbulence** length L, not δ_ω.
- In the Coleman bubble, the stress-carrying turbulence is the lifted, thick upstream boundary layer, with a large L.
- In the curved-step layer, the new turbulence is thin, with a small L.
- So d/L could differ between them by a large factor where d/δ_ω does not.

**First decisive test (to be frozen, not run).** Compute d_wall/L, with L = k^{3/2}/ε at the stress peak, on the
committed DNS that carry k and ε (or dissipation).
- Xiao and Krank carry it. Whether Coleman and the curved step do must be checked from the READMEs first.
- If d/L does **not** separate Coleman C from the curved step by at least 2x at matched d/δ_ω, φ is dead on paper's
  first contact, as H6 was.

**Recommendation for the series:** close the excess series as phenomenology. Keep the common-density-checked DNS/LES
table as a standing consistency exam. Open this elliptic-field foundation only through the claim lane:
1. a charter;
2. the prior-art check (Durbin 1991, 1993; Manceau and Hanjalić's elliptic blending);
3. the d/L test, frozen first.

**Audition 28 (common-density control, frozen at 404a8d2, GO 18:46Z), one run.** Script committed at 6fc7c47; log
`a28_common_density.log`; pinned interpreter.

**Native in-window points per station** (min / median / max):

| Case | Points |
|---|---|
| Coleman A | 127 / 153 / 154 |
| Coleman B | 162 / 165 / 166 |
| Coleman C | 186 / 200 / 201 |
| Step | 145 / 146 (2 stations) |
| Hill 5600 | 49 / 103 / 123 |
| Hill 10595 | 92 / 203 / 229 |
| Hump | 17 / 68 / 117 |
| Curved step | 26 / 85 / 90 |
| RM94 case 2 | 155 / 169 / 181 |

**By the frozen rule: the contrast SURVIVES** at N_c = 68 (the hump's median) and also at N_c/2 = 34. All 8 readings
pass R-rel.

| Case | At N_c = 68 | At N_c/2 = 34 |
|---|---|---|
| Coleman A/B/C | 0.74 / 0.70 / 0.67 | 0.67-0.74 |
| Step | 1.04 | 1.09 |
| Hills | 1.64 / 1.81 | 1.68 / 1.74 |
| Hump | 1.44 | 1.45 |
| Curved step | 1.51 | 1.51 |

The window-0.05 fork drops at 34 points, but R-rel still passes everywhere.

**Reported, outside the rule:** RM94 case 2 falls to **1.35** at 68 points and **1.21** at 34, from 1.46 native. Its
window-0.05 fork stays the highest. The free-shear DNS value is density-sensitive below about 70 points across ±δ_ω,
while the wall-bounded DNS/LES cases are not. So conclusion 5 ("free shear carries the excess") should be held
qualitatively, and only at native DNS density.

**Net:**
- The DNS/LES contrast of bubbles 0.7, step 1.05 and crest separations 1.4-1.8 is **free of the sampling bias**
  within this range of density.
- The measured data that failed a27 had about 8-50 points in the window, so they sit below this range. That is
  consistent with the a27 low bias.

## Sketch audition 29: d/L (elliptic-blocking first contact), frozen before any computation

The prior art is on main (8878f35): `elliptic_blocking_field.md`. It identifies the field as the Manceau-Hanjalić
elliptic-blending α. Nobody has evaluated α or d/L on DNS to separate crest separations from flat-plate bubbles. This
audition is screen-grade.

**(1) Where k and ε come from; exclusions by rule.** A case is included only if both k and ε are tabulated.
- **Xiao (29 hills):** k = (uu + vv + ww)/2 and ε = |dissipation| from the committed columns. These are the same
  stations as a23/a24.
- **LMK step:** k = (urms² + vrms² + wrms²)/2. ε is minus the "Viscous Dissipation term" (column 6) of the k budget
  `rskk-nnn.dat` at x/h = 4 and 6.
- **Coleman A, B and C:** k from uu, vv and ww. ε = ν⟨ω′_j ω′_j⟩, from the tabulated vorticity variance.
  - This is the standard identity: ε minus ν⟨ω′ω′⟩ is a viscous-diffusion term of the Reynolds stress that is
    negligible away from the viscous sublayer.
  - It is declared here before any value is computed, and nothing is fitted.
  - **Disclosure:** it is an identity-based ε, not a tabulated ε. If the coordinator rejects it, the test is not
    executable, because Coleman is half of every contrast.
- **Excluded by rule** (no ε anywhere in the committed or source files):
  - the **curved step** (its source holds velocity and stress only);
  - the **Krank hills**;
  - the **hump WRLES** (its source file holds velocity and stress only).
- **Consequence:** the decisive pair "Coleman C against curved step" from the one-page proposal **cannot be
  evaluated**. It is replaced, below, by Coleman against the Xiao stations at matched d/δ_ω. The H6 counterexample
  holds there too: in a25 the Xiao stations read 1.70 where the bubbles read 0.69, at d/δ_ω between 0.5 and 0.8.

**(2) Quantities at each station's stress peak** (`sep_set` peak; a24 Part 2 stations):
- **L** = k^{3/2}/ε, with C_L = 1, since a constant cancels in every ratio below. The Kolmogorov bound (ν³/ε)^{1/4}
  is reported, not applied.
- **d** = d_wall (the a24 rule).
- **Reported:** d/L, L/δ_ω, the a24 per-station statistic, and a **1-D column α**. The column α solves
  α − L(y)² α″ = 1 with α(0) = 0 and α′(top) = 0, with L(y) = k^{3/2}/ε along the column, read at the peak.
- This is a 1-D approximation. The 2-D solve is not done in this sketch, and the column α is reported, not decisive.

**(3) Frozen rules.** Both must hold, or the field is **dead on first contact**.
- **S1 (separation):** take stations with d/δ_ω in [0.5, 0.8].
  - Requirement: median d/L over the Xiao stations ≥ **2×** the median d/L over the pooled Coleman stations, and in
    that direction (Xiao larger).
- **S2 (ordering):** over all scored stations, the per-class medians of d/L must order as
  **Coleman < step < Xiao**, the same order as the statistic.
- **Reported, not decisive:**
  - the pooled Spearman ρ(d/L, statistic) over all stations;
  - the same ρ within the Xiao stations;
  - the same over column α.

**(4) The rival, "relabelling".**
- At equal d/δ_ω, d/L = (d/δ_ω)/(L/δ_ω). So any S1 separation **is** a difference in L/δ_ω between the classes.
- If L/δ_ω were the same in both classes, d/L would separate nothing, as H6 did not.
- What the test asks, therefore, is whether the turbulence length decouples from the shear-layer thickness, with the
  bubbles' turbulence large and the crest layers' small against δ_ω.
- The median L/δ_ω per class is reported, so a pass can be read as exactly that and nothing more.
- A pass does not show that α is the operative variable. It shows only that a d/L-type field is not dead on first
  contact.

**Script:** `sketches/a29_d_over_L.py`, committed before its single run, after the coordinator's acknowledgement.

**Sketch audition 29 result (frozen at 31705ea, GO 18:55Z; one run).**
- **Script:** `sketches/a29_d_over_L.py`, committed at 61dbbea. The log statements were added at 609545e before the
  run.
- **Log:** `.log`, on the pinned interpreter.
- **Coordinator's control:** no case with a tabulated ε also tabulates vorticity variance, so the ε/ν⟨ω′ω′⟩ check is
  not possible. This is stated in the log.
- **Change from the proposal:** the pair is Coleman against Xiao (not the curved step). This is labelled in the log.

**By the frozen rule: the d/L-type field is DEAD on first contact.** S1 and S2 both FAIL, in the *opposite* direction
from the one declared.
- At matched d/δ_ω between 0.5 and 0.8, median d/L is **0.47 for Xiao against 1.07 for Coleman**, a ratio of 0.44
  where ≥ 2 was required.
- The class medians of d/L order as Coleman 1.05 > step 0.83 > Xiao 0.56. This is the exact reverse of the required
  order.
- Pooled ρ(d/L, statistic) is +0.01; within Xiao it is +0.23; ρ(1-D α, statistic) is +0.15.
- The 1-D column α at the peak: Coleman 0.92, step 0.68, Xiao 0.52. The bubbles are the *least* blocked by this
  measure.

**Relabelling check, as frozen:** L/δ_ω at the peak is Coleman **0.58**, step **0.73** and Xiao **1.57** (1.46 at
matched d/δ_ω).
- The turbulence length does decouple from δ_ω between the classes, but in the direction opposite to the bubble
  story.
- The bubbles' turbulence is *small* against their shear thickness, and the crest layers' is *large*.
- My paper premise was "lifted thick BL, so large L". It was wrong.

**Post-hoc observation (not evidence, not a hypothesis yet):**
- Across the three classes, L/δ_ω orders exactly with the statistic: (0.58, 0.70), (0.73, 1.06), (1.57, 1.86).
- **Circularity warning:** the statistic is g = l_m/ℓ_τ, a mixing length against the stress-profile width. L/δ_ω is a
  turbulence length against the shear-layer width. Both measure eddy size against layer width, so this ordering may
  be the same quantity read twice.
- Within the stations it orders weakly (pooled ρ of d/L +0.01).
- It is recorded only so that it is not lost. Any use needs a paper argument that it is not a restatement of the
  statistic.

## Diagnostic d3: one C in −uv = C (k²/ε) dU/dy across classes? (frozen before any computation; coordinator 18:58Z)

**Assumption tested:** "the stress-strain relation −uv = C k²/ε · dU/dy holds with one C across attached layers,
bubbles, step and crest separations." This is a diagnostic. It is not evidence for a law.

**Data, with k and ε both tabulated:**
- **Attached:** Kitsios 2017 β = 1 and β = 39, the 6 stations that are part of the a17 reference. ε is the
  pseudo-dissipation from the committed `.eps` files (the sign flipped to positive).
  - **Sillero ZPG and Bobke APG carry no ε**, so they are excluded. The attached class is therefore APG only.
  - The points used are the a17 `wall_set` region: y⁺ ≥ 30 and 0.1 ≤ y/δ99 ≤ 0.9.
- **Coleman A-C:** ε = ν⟨ω′ω′⟩, the identity accepted at 18:55Z.
- **Step:** the LMK k-budget dissipation.
- **Xiao:** the tabulated dissipation.
- Stations as in a29.

**Window for separated stations:** raw native points within ±δ_ω of the stress peak, the same region as the statistic.

**Point quantities**, with signs taken in the sense of the strain:
- C_eff = (−uv)·ε/(k²·|U′|);
- P/ε = (−uv)|U′|/ε;
- l_m/L = (√(−uv)/|U′|)/(k^{3/2}/ε).

Only points with −uv > 0, k > 0, ε > 0 and |U′| > 0 are used. The station value is the median over its points.

**Rule:**
- **The assumption HOLDS if** the class medians of C_eff (attached, Coleman, step, Xiao) agree within a factor of
  1.3 (max/min ≤ 1.3), **and** within each class the ratio p75/p25 of the station values is ≤ 2 (for the step, with
  2 stations, max/min).
- **It FAILS otherwise.**

**Reported:**
- the class medians of P/ε and l_m/L;
- the group C_eff·(P/ε), with its class max/min compared with that of C_eff, to say which group is more constant;
- the per-class IQRs.

**Script:** `sketches/d3_ceff.py`, committed before its single run, after the coordinator's acknowledgement.

**d3 result (frozen at f1c1b1e, GO 18:59Z; one run).**
- **Script:** `sketches/d3_ceff.py`, committed at fb29a65. The log labels were added at 7e39d83 before the run.
- **Log:** `.log`, on the pinned interpreter.
- **Label:** the attached class is APG-only (Kitsios), and the regions differ between the attached class and the
  others.

**By the frozen rule: the assumption FAILS.**
- The class medians of C_eff span **1.58x**, against ≤ 1.3 required:

  | Class | C_eff |
  |---|---|
  | Coleman | 0.054 |
  | Attached (Kitsios) | 0.066 |
  | Xiao | 0.077 |
  | Step | 0.086 |

- The within-class spreads all pass (1.00-1.34).
- P/ε: Coleman 0.58, attached 1.05, Xiao 0.96, step 1.47.
- C_eff·(P/ε) is *less* constant (3.86x). **C_eff alone is the more constant group.**

**Reading:**
- C_eff does not track the statistic. The step has the *largest* C (0.086) and reads 1.06, while Xiao reads 1.86 with
  C 0.077.
- The class-level failure is driven mainly by the bubbles' low C (0.054) at low P/ε (0.58).

**Reported, post-hoc, not evidence:** l_m/L is almost constant across all four classes: 0.129, 0.132, 0.146 and
0.150, a spread of **1.16x**.
- So the mixing length follows k^{3/2}/ε with one constant, about 0.14, in attached layers, bubbles, the step and the
  crest separations alike.
- If that holds, the a17 excess (g = l_m/ℓ_τ) does **not** come from l_m against the turbulence length. It must come
  from the **stress-profile curvature scale ℓ_τ** against L: how sharply the stress peaks, relative to the eddy size.
- That places the excess in the *shape of the stress profile*, a nonlocal (transport-shaped) property. It does not
  place it in the constitutive relation or in the scale field alone.
- This is a pointer for the nonlocal line, not a claim. It needs its own frozen test, with the l_m/L constancy
  declared in advance. It is screen-grade here, on mixed regions.

## Thirtieth audition: l_m/L ≈ 0.14 as a constitutive statement (frozen before any value is opened; coordinator 19:01Z)

**Statement under test:** −uv = (c·L·U′)² with L = k^{3/2}/ε. Equivalently l_m/L = c, which is the same as
C_eff = c²·(S k/ε).
- **Post-hoc origin:** d3 gave 0.129-0.150 on the Kitsios, Coleman, step and Xiao data. The prediction band is set
  from those numbers.
- **What it would give:** if it holds, it replaces the stress relation only. k and ε would still need their own
  equations. Carried fact 16 (transported time-scale history) stands untouched.
- **What it would not give:** it says nothing about how k and ε are predicted.

**Exact identity (paper):** l_m/L = (−uv/k)^{3/2}/(P/ε). This follows from P = (−uv)U′.
- So a constant l_m/L is the same as a fixed product of the structure parameter and ε/P.
- **Rival (a), the equilibrium identity:** where P = ε and −uv/k ≈ 0.3, l_m/L = 0.3^{3/2} ≈ 0.164, trivially.
- Constancy is non-trivial only where P/ε is far from 1 *and* −uv/k compensates. P/ε and −uv/k are reported per
  class, with the hard regions (the channel centre and the mixing-layer edge) separately.

**Correction to d3, disclosed.** d3 stated that "Sillero and Bobke carry no ε". That is wrong for Sillero:
`data/wall_budget_dns/zpg_sillero` holds the Sillero 4000 and 6500 component budgets.
- The d3 verdict stands as frozen, on the data it used.
- The ZPG attached class enters this test as a blind class.

**Blind classes, chosen by rule: k and ε tabulated from the same run and station, and not read by d3.** Only file lists
and headers have been opened.
1. **Channel:**
   - Lee & Moser Re_τ 1000 and 5200 (`wall_budget_dns/channel_lee_moser`, RSTE_k dissipation);
   - Hoyas & Jiménez Re_τ 550, 950 and 2000 (`channel_dns/*.bal.kbal`).
   - Re_τ 180 has no k budget and is excluded.
2. **Pipe:** El Khoury Re_τ 180, 360, 550 and 1000 (`wall_budget_dns/pipe_el_khoury`). ε is half the trace of
   D_RR, D_TT and D_ZZ.
3. **Couette:** Lee & Moser 2018 Re_τ 500, both boxes (`couette_dns_lee_moser2018`, RSTE_k).
4. **ZPG boundary layer:**
   - Schlatter & Örlü (`wall_budget_dns/zpg` k budgets, with the matching `bl_dns` velocity profiles at the same
     Re_θ);
   - Sillero Re_θ 4000 and 6500 (`wall_budget_dns/zpg_sillero` component budgets and `.prof`).
5. **Mixing layer:** Rogers & Moser SHL05 cases 1-3, the later-half profiles (the ε column of `uvw.N`).

**Excluded by rule:**
- open channel (ε only as scalar peak values);
- Pirozzoli pipe (ε reconstructed from a published balance ratio, not tabulated);
- Pirozzoli Couette (excess only);
- Hoyas 2024 Couette (its README records non-closing vv and ww budgets);
- Rkein APG and Eitel-Amor (no ε in the committed files);
- curved and rotating channels (extra-strain flows, not among the requested classes);
- every jet and wake (no committed budgets);
- Kitsios (read by d3).

**Regions:**
- **Wall flows:** y⁺ ≥ 30 and 0.1 ≤ y/δ ≤ 0.9 (δ = h, R or δ99), for the class value. The channel and pipe centre,
  y/δ > 0.9, is reported separately.
- **Mixing layer:** ±δ_ω about the stress peak for the class value. The edges are reported separately.
- **Rival (b), window selection:** l_m/L is also reported by decile of y/δ, or of (y − y_pk)/δ_ω for the mixing
  layer, across the whole layer.

**Point quantities:** l_m = √(−uv)/|U′|, using the Reynolds shear stress only; L = k^{3/2}/ε. The station value is
the median over the region, and the class value is the median over its stations.

**Prediction:**
- **Pass:** every class median of l_m/L lies within **0.12-0.16**.
- **Refuted:** any class median outside **0.10-0.18**, **or** any within-class p75/p25 of station values above
  **1.5**. Where a class has fewer than 4 stations, max/min is used.
- **Otherwise:** undecided.

**Script:** `sketches/a30_lm_over_L.py`, committed before its single run, after the coordinator's acknowledgement.

**Audition 30 result (frozen at 27c3f55, GO 19:02Z; one run).**
- **Script:** `sketches/a30_lm_over_L.py`, committed at 5525ff9. The coordinator's labels and off-equilibrium
  reporting were added at 90db7e0 before the run.
- **Log:** `.log`, on the pinned interpreter.

**By the frozen rule: REFUTED.** Two items fail:
- **Couette** is outside 0.10-0.18, at **0.085** (both boxes 0.084 and 0.086; −uv/k 0.20; P/ε 0.98).
- The **mixing-layer** within-class spread is **1.96** (> 1.5).

| Class | l_m/L | Spread | P/ε | −uv/k |
|---|---|---|---|---|
| Channel | 0.140 | 1.08 | 0.96 | 0.26 |
| Pipe | 0.171 | 1.16 | 0.88 | 0.27 |
| ZPG BL | 0.139 | 1.09 | 1.07 | 0.28 |
| Mixing layer | 0.140 | 1.96 | 1.25 | 0.31 |

**Coordinator label (i), the off-equilibrium points** (|P/ε − 1| > 0.3), as the fraction of points and l_m/L on those
points:

| Class | Fraction | l_m/L |
|---|---|---|
| Channel | 0.21 | 0.194 |
| Pipe | 0.18 | 0.219 |
| Couette | 0.07 | 0.160 |
| ZPG | 0.00 | 0.231 (n 3) |
| Mixing layer | 0.74 | 0.132 |

**Reading:**
- **The wall classes sit near 0.14 only where P ≈ ε,** which is the equilibrium identity, rival (a).
  - Off equilibrium, l_m/L rises to 0.19-0.23 in the channel and pipe outer layer.
  - The deciles climb from 0.13 to 0.4-0.5 at the centre.
- **Couette breaks it even at equilibrium** (P/ε 0.98). Its structure parameter −uv/k is 0.20, against 0.26-0.28 in
  the other wall flows. So (−uv/k)^{3/2} sets the value, as the exact identity says.
- **The mixing layer splits by forcing:**
  - cases 1 and 2 (unforced and weakly forced) read 0.13-0.17;
  - case 3 (strongly forced) reads **0.05-0.08**, with −uv/k as low as 0.11-0.21.
- So l_m/L is not one constant. It tracks (−uv/k)^{3/2}/(P/ε), as it must by the identity, and both factors vary
  between flows. The near-constancy across the d3 classes was the four classes happening to share both factors.

**Consequence:**
- The pointer offered in d3 to the nonlocal line ("l_m follows k^{3/2}/ε with one constant") is **withdrawn**.
- The constitutive question reduces to the structure parameter −uv/k and to P/ε, which are already standard objects.
- The excess series closes with no surviving constitutive candidate from this line.

## Next-foundation proposals (eighth strategy review, 20:47Z): two candidates, half a page each. Not frozen; for the novelty rating.

**Constraints taken as given:**
- The rule must return both N = R11 − R22 and R12 in 2-D.
- It is screened on the torque score (carried fact 37) before any solve.
- Facts 31-33: normal-stress torque is about 0.7 of the shear term in reversed flow, and thin-layer rows do not test
  it.
- Facts 38-42: k-based lengths drift about 10% per e-fold of Re_τ, and one κ holds to 5-10%.
- From this line (a27-a30, d3): no k^{3/2}/ε length and no profile-station scalar.

Both candidates below therefore use **mean-field-only** inputs. That is also what the torque-score `ctx` supplies.

### F1. A quadratic constitutive relation with a field-defined von Kármán length

**Rule.** R = (2/3)k_* I − 2 l²|S| S + c_N l² (SΩ − ΩS). The scalar l comes from the mean field alone, as a
von Kármán-type length l = κ |S|/|∇|S||, with a wall-asymptotic factor to meet R7.
- In 2-D this gives R12 = −l²|S| (U_y + V_x) and **N = c_N · l² · (rotation-strain commutator)₁₁₋₂₂**.
- In simple shear this reduces to N/(−R12) = c_N: a single constant for the normal-stress difference.
- N enters T only through the commutator. The trace k_* does not enter T in 2-D, so no k equation is needed for the
  torque.

**Requirements.**
- **R1-R3 hold:** only mean gradients and the second derivative of |S|.
- **R4:** no label.
- **R10:** defined everywhere except where ∇|S| = 0. There l must be regularised (for example capped by the distance
  to the nearest |S| maximum), and that cap is the named risk.
- **R11:** one tensor expression.
- **Avoids:** walls as the only limiter, and k-based lengths.

**Prior-art exposure (for the rating, not a self-rating):** SAS / von Kármán length (Menter-Egorov) and quadratic
nonlinear eddy viscosity (Speziale; Craft-Launder-Suga).

**Cheapest decisive test.**
1. **Paper and data check, first:** in the channel outer layer and in the Xiao shear layer, is the DNS N/(−R12) one
   number within a factor of 1.3? Committed DNS only. If not, a single c_N is dead before the torque score.
2. **Then the torque score** on the 29 Xiao cases, with c_N fixed from the channel and the T- and N-grades as the
   tool defines them.
   - The tool's ctx has first derivatives only. ∇|S| needs U_yy along each column, and its x-part is not available.
   - A declared screen-grade approximation (y-part only) would be stated at the freeze.

### F2. A self-consistent equilibrium algebraic stress (EARSM anisotropy) with a mean-field time scale

**Rule.** Take the anisotropy from the explicit algebraic stress solution (Wallin-Johansson form), as a function of
the normalised strain and rotation Sτ and Ωτ.
- The time scale τ is not taken from k and ε. It is fixed by the **equilibrium closure condition P = ε**, solved
  pointwise, which makes the anisotropy a function of the rotation-to-strain ratio |Ω|/|S| alone.
- The magnitude comes from a field length, for example the F1 length, or the trace from a wall-free constraint.
- **Result:** N/R12 varies with |Ω|/|S|. Reversed-flow regions, where the strain and rotation balance differs from
  simple shear, get a different N/R12 from the attached layer **without a switch**.

**Requirements.**
- **R1-R4 hold**, and R11 holds: the anisotropy is an algebraic tensor function.
- **R6:** realisability is inherited from the EARSM form.
- **R7:** needs the same wall factor as F1.
- **Named risk:** P = ε is exactly the equilibrium assumption that a30 found fails off-equilibrium (channel centre,
  mixing-layer edge). F2 predicts N/R12 correctly only where P ≈ ε.
- Facts 31-33 put the decisive torque where it may not hold: reversed flow, where the normal-stress torque is about
  0.7 of the shear term.

**Prior-art exposure:** Wallin-Johansson 2000 and Gatski-Speziale 1993. Their self-consistent (P/ε-coupled) forms
already exist, so the novelty would be only the mean-field-only time scale.

**Cheapest decisive test.** An a-priori check of the anisotropy *shape* alone, with no magnitude.
- On the 29 Xiao cases, compare N_DNS/R12_DNS against the F2 prediction from |Ω|/|S| of the DNS mean field, cell by
  cell, in the `shear` and `recirc` regions of the torque tool. This uses its region definitions, but its code is not
  edited.
- If the predicted N/R12 is not within a factor of 1.5 in the recirc cells, F2 is dead before any magnitude is
  chosen.
- Only then the full torque score.

**Order and cost.** F2's shape test takes about an hour and is the most discriminating, because it tests the
normal-stress part where facts 31-33 say it matters. F1's N/R12 check takes about half an hour. Both need the novelty
rating first.

### Paper point (coordinator 20:49Z): what F1 and F2 predict for the stress-strain principal-axis angle

**Setting.** A 2-D mean flow. In-plane strain S = [[s, t], [t, −s]], with s = U_x and t = (U_y + V_x)/2. Rotation
Ω = [[0, w], [−w, 0]], with w = (U_y − V_x)/2. Magnitudes |S| = 2√(s² + t²) and |Ω| = 2|w|. In-plane stress deviator
a = (N/2, R12).

**Class lemma (exact algebra).** In 2-D every symmetric traceless in-plane tensor built from S and Ω lies in
span{S, [S, Ω]}.
- Cayley-Hamilton gives S², Ω² ∝ I.
- SΩS is antisymmetric.
- Higher products reduce to these.
- Computed directly: SΩ − ΩS = 2w·[[−t, s], [s, t]]. This is S rotated by 90° in the 2θ (deviator) plane, so it is
  orthogonal to S.

So any such closure has a = α(inv)·(−S) + γ(inv)·[S, Ω], and the misalignment Δ between the stress principal axes
and those of −S obeys

    tan 2Δ = (γ/α) · |Ω| · (sign of w),   with α, γ functions of the invariants |S|², |Ω|² only.

**Consequence for the whole class:**
- Δ is **odd in w**: the stress axes always lead or lag in the sense of the mean rotation.
- Δ is **zero** where w = 0, in pure strain, for example at a stagnation or reattachment point.
- N/R12 follows from Δ and the strain-axis angle: N/(2R12) = cot 2θ_R, with θ_R = θ_S + Δ, and tan 2θ_S = t/s.

**F1** (α = l²|S|, γ = c_N l²): **tan 2Δ = (c_N/2)·|Ω|/|S|.**
- The angle is linear in the rotation-to-strain ratio, with one constant.
- In simple shear (|Ω| = |S|), N/(−R12) = c_N and tan 2Δ = c_N/2. So c_N is fixed by the channel outer layer.
- Strong rotation (|Ω| ≫ |S|) drives Δ → 45°.

**F2** (Wallin-Johansson anisotropy, β1 S* + β4 [S*, Ω*]; the β3 term (Ω*² − II/3) is in-plane isotropic in 2-D, so
it does not enter N or R12): **tan 2Δ = |Ω*|/N_WJ.**
- β4/β1 = 1/N_WJ, where N_WJ(II_S*, II_Ω*) is the root of the Wallin-Johansson cubic.
- With τ fixed pointwise by P = ε, that is −β1 II_S* = 1, both |S*| and |Ω*| become functions of |Ω|/|S|. So
  **tan 2Δ = G_WJ(|Ω|/|S|)**, a fixed function with **no free constant** beyond C1.
- Unlike F1, G_WJ saturates at large |Ω|/|S|, because N_WJ grows with |Ω*|.
- The curve G_WJ will be computed symbolically and committed at the freeze, before any DNS cell is read.

**What DNS would have to show to kill each.** These are to be measured cell by cell on the torque tool's `shear` and
`recirc` regions of the 29 Xiao hills; nothing has been measured yet.
- **Kills the whole S,Ω class (F1 and F2 together):**
  - in a clear majority of cells with reliable stresses, sign(Δ_DNS) ≠ sign(w); or
  - a misalignment |Δ_DNS| ≳ 15° where |Ω|/|S| < 0.2.
- **Kills F1:** tan 2Δ_DNS/(|Ω|/|S|) is not one constant. Concretely, its recirc-cell median differs from the
  channel-fixed c_N/2 by more than 1.5x, or it varies by more than 1.5x between the shear and recirc regions.
- **Kills F2:** the recirc-cell median of tan 2Δ_DNS lies outside 1/1.5 to 1.5 times G_WJ(|Ω|/|S|) at those cells'
  ratios, or the DNS shows no saturation where G_WJ requires it.

These thresholds are proposals for the freeze, not frozen.

**Disclosure (data fact from the coordinator, 20:55Z):** the Xiao "dissipation" column is **undefined at source**.
a29 (d/L) and d3 (C_eff) used it for the Xiao class.
- **a29:** its verdict rested on Xiao against Coleman, so it is **VOID**, not reversed. The d/L idea is untested, not
  dead.
- **d3:** its Xiao class (C_eff 0.077, l_m/L 0.150) is void. The attached (Kitsios), Coleman and step numbers stand. Without
  Xiao, the d3 class-median spread is 0.054-0.086 (1.59x), still a FAIL, but it now rests on three classes.
- **a30:** did not use Xiao, so it is unaffected.

## Audition 31: the class-level test of S,Ω algebraic closures (frozen before any DNS cell is read)

**Ratings** (on main, `prior_art_reports/wildcard_F1_F2.md`): F1 is N2 (QCR form) and F2 is N1 (classical). Not
found: an a-priori test of the stress-strain axis angle against |Ω|/|S| on separated-flow DNS. Only the class-level
test is released.

**The test.** In 2-D every closure built from S and Ω alone has the stress deviator in span{S, [S, Ω]} (the lemma
above). So tan 2Δ = (γ/α)|Ω|·sign(w), with γ/α a function of |S|² and |Ω|² only.

**Baselines,** computed before any data, in `sketches/a31_curves.py` and `.log`:
- **F2** (WJ 2000, C1 = 1.8, τ fixed by P = ε):
  - tan 2Δ = G_WJ(r) with r = |Ω|/|S|;
  - values 0.064 / 0.129 / 0.339 / 0.598 / 0.836 / 1.206 / 3.54 at r = 0.1 / 0.2 / 0.5 / 0.8 / 1.0 / 1.2 / 1.5;
  - **F2 has no P = ε state for r ≥ r_max = 1.559**, so it is undefined there;
  - in simple shear, N/(−R12) = 1.67.
- **QCR** (Spalart 2000, c_cr1 = 0.3):
  - tan 2Δ = 0.084 / 0.166 / 0.380 / 0.530 / 0.600 / 0.652 / 0.706 / 0.759 / 0.805 / 0.832 at r = 0.1 … 5;
  - it saturates;
  - in simple shear, N/(−R12) = 1.20, as published.
- **Correction to the paper point:** F2 does not saturate. It diverges toward r_max and is undefined beyond it.
  Saturation is QCR's.

**Cells.** The torque tool's cells and regions (`torque_score.cells`, unchanged and imported):
- the DNS stresses are read via `prepare(..., allow_dns_stresses=True)` with a null closure. This is a **data
  reading, not a closure**, and is labelled as such;
- each cell is evaluated at column j+1, at mid-height (y1 + y2)/2;
- U_x, U_y, V_x and V_y are as in the tool's ctx;
- s = U_x, t = (U_y + V_x)/2, w = (U_y − V_x)/2, |S| = 2√(s² + t²), |Ω| = 2|w|;
- the stress deviator is (N/2, R12) = ((uu − vv)/2, uv);
- 2Δ = angle(N/2, R12) − angle(−s, −t), wrapped to (−π, π].

**Reliable cell**, defined now in units of U_b and H: **|S| ≥ 0.1** and **|a| = √((N/2)² + R12²) ≥ 0.001**, with
all quantities finite. Coverage is reported as reliable cells over tool cells, per region.

**Attached reference.**
- Lee & Moser channel Re_τ 1000 and 5200, outer layer y/δ 0.2-0.8. Here s = 0 and r = 1.
- Measured: tan 2Δ_DNS, its sign against w, and N/(−R12).
- **The reference sign** σ_ref = the majority sign of Δ·w in the channel.

**Clusters** (discriminator points D, F and G):
- α = 0.5 (the crest-bubble cluster);
- α = 0.75-1.0;
- α = 1.25-1.5.

Also reported per geometry: the case name without its height field, at most about 11 geometries. Re_t in the
recirculation cells **cannot be checked**, since the Xiao ε is undefined. This is stated.

**Kills.** A kill counts only if it holds **pooled AND in at least 2 of the 3 clusters**. A cluster with fewer than
10 qualifying cells does not count; if fewer than 2 clusters qualify, the item is NOT EVALUATED.
- **K1 (class, sign):** among recirc reliable cells, the fraction with sign(Δ·w) = σ_ref is **< 0.5**.
- **K2 (class, pure strain):** among reliable cells (both regions) with r < 0.2, the median |Δ| is **≥ 15°**.
- **K-F2:**
  - Among recirc reliable cells with r < r_max, the median of tan 2Δ_DNS/G_WJ(r) lies outside **[1/1.5, 1.5]**. A
    negative ratio counts as outside.
  - **Or** more than 50% of recirc reliable cells have r ≥ r_max, so F2 is undefined over the recirculation (R10).
- **QCR:** reported under the same rule as K-F2, as the published baseline. It is not a kill target of this line.
- **Reported:** the shear region under every rule; the N/(−R12) and tan 2Δ distributions; per-geometry medians.
- **Not in this freeze:** F1 (it needs c_N from the channel and is held).

**Script:** `sketches/a31_class_angle.py`, committed before its single run, after the coordinator's
acknowledgement.

**Audition 31 result (frozen at cad08d0, GO 20:59Z; one run, screen-grade, sketch lane).**
- **Script:** `sketches/a31_class_angle.py`, committed at e4a5cfa and unchanged.
- **Log:** `.log`, on the pinned interpreter.
- **Post-hoc:** `sketches/a31b_k2_cells.py`, asked for by the coordinator after the freeze and reported only. It runs
  the frozen code path through exec and does not edit it.

**Frozen-rule line (verbatim):**

    FROZEN-RULE REPORT: class (all 2-D S,Omega algebraic closures): not killed (K1: no kill (pooled does not meet the kill condition; clusters meeting it: []); K2: NOT EVALUATED (fewer than 2 qualifying clusters));  F2: not killed (K-F2: no kill (pooled does not meet the kill condition; clusters meeting it: ['a1.25-1.5']); undefined over recirc: False);  QCR baseline: KILL (pooled meets the kill condition; clusters meeting it: ['a0.75-1.0', 'a1.25-1.5'])

**Wording, under the coordinator's conditions:**
- **K1 (sign):** the sign of Δ·w agrees with the channel convention in **0.94** of the recirc cells.
  - By cluster: α = 0.5 gives 0.79 (3 geometries), 0.75-1.0 gives 1.00 (4 geometries), 1.25-1.5 gives 1.00
    (4 geometries).
  - So no kill. **A K1 kill could only have removed closures whose b2/b1 keeps one sign** (WJ, QCR and every
    fixed-coefficient quadratic). It does not, and cannot, kill the general 2-D form a = b1 S + b2 [S, Ω].
  - σ_ref is a convention fixed by the channel at r = 1 only. It is not a test of closures at other r.
- **Coverage:** reliable over tool cells is 0.91 in recirc and 0.94 in shear. Both are ≥ 0.80, so there is no LOW
  COVERAGE label.
- **K2 (pure strain), NOT EVALUATED:** all 15 cells with r < 0.2 lie in **one cluster**, α = 0.5. They are recirc
  cells from 3 geometries (4, 4 and 7 cells), with r between 0.019 and 0.196.
  - Their |Δ| is **32-47°** (median 38°).
  - The bounds at r = 0.2 are: F2 3.7°, QCR 4.7°, and an F1-type linear law fitted to the channel 7.4°.
  - Any S,Ω closure with b2/b1 bounded by the channel value gives at most about 7° there.
  - **This is an observation, not a verdict.** It rests on 3 correlated geometries of the crest-bubble cluster:
    columns 0.02-0.045H apart, near the immersed-boundary wall, and at low turbulence Reynolds number (discriminator
    points D and G). It can neither kill nor rescue the class under the frozen rule.
- **F2 (WJ, P = ε):** no kill. The pooled recirc median tan 2Δ_DNS/G_WJ is 1.28.
  - By cluster: 0.74 (3 geometries), 1.42 (4) and 1.71 (4). Only α = 1.25-1.5 meets the kill condition.
  - Per geometry: 0.48 to 1.86.
  - F2 is undefined at r ≥ r_max in only 4% of recirc cells.
  - F2's shape is not tight: its ratio trends with α across clusters.
- **QCR baseline: KILL** under the same rule. Its pooled ratio is 1.98, and 1.91 and 2.57 in two clusters. QCR
  under-predicts the misalignment, which is consistent with its known small channel normal stresses.
- **Channel reference (r = 1):** DNS tan 2Δ is 1.29-1.38 and N/(−R12) is 2.58-2.76. F2 gives 0.84 (1.67) and QCR
  0.60 (1.20). In the attached layer, both published baselines under-predict the normal-stress misalignment by
  1.5-2.3x.
- **Shear region (reported):** F2 ratio 0.83, QCR ratio 1.26. Sign agreement is 0.97.

**Reading:**
- The class is not killed.
- The S,Ω-only class's one sharp prediction, Δ → 0 as w → 0, is contradicted in the 15 near-pure-strain cells
  available (about 38° where the class allows at most about 7° with channel-bounded coefficients). But those cells
  are all in one cluster of 3 geometries in the least reliable part of the data set.
- **A decisive version needs pure-strain cells from independent geometries.** Candidates: stagnation and
  reattachment regions in the other DNS (the Coleman bubbles, the curved step, the hump), read with the same rule.
- That would be a new freeze, and it is the cheapest next test of the whole class.

## Audition 32: K2 on near-pure-strain cells from independent geometries (frozen before any data is read; admitted 21:02Z)

**Geometries (5):** Coleman A, B and C; the Bentaleb curved step; the Uzun hump WRLES. The committed columns carry U,
V, uu, vv and uv. The Xiao hills are not used.

**Reference scales**, for comparability across flows: U_ref is each flow's reference velocity, and L_b is the bubble
length.
- **Coleman:** U_ref = 1 (inflow). x_s and L_b are as in a20/a22: C −1.439 and 1.838 Y; A −0.849 and 1.272; B −1.198
  and 1.415.
- **Curved step:** U_ref = U_in, with x_s 0.812 and reattachment 4.348 H, so L_b = 3.536 H.
- **Hump:** U_ref = U_∞, with x_s = 0.665c.
  - Reattachment is fixed by rule at run time: the first x > 0.665 where the reader's surface C_f turns from negative
    to positive and stays positive for 0.02c.
  - L_b is reattachment − 0.665.

**Cells (stencil).**
- **Spacing:** columns as committed: Δx = 0.05 Y (Coleman), 0.1 H (curved step), 0.01c (hump).
- **Derivatives:** at column j, U_x and V_x use the tool's three-point non-uniform formula over columns j−1, j, j+1,
  with neighbours interpolated to the y points of column j. U_y and V_y use `np.gradient` in y.
- **A cell:** column j, centred at y_c, height h = 0.05 L_b. Quantities are averaged over the column-j points within
  y_c ± h/2. Cells tile y from the wall exclusion up to the height of max U over the lower half of the column, as in
  the torque tool.
- **Domain:** columns with x between x_s − 0.5 L_b and reattachment + 0.5 L_b, clipped to the available columns.
- **Angle:** s, t, w, |S|, |Ω|, a = (N/2, R12) and 2Δ exactly as in a31.

**Reliability (scaled):**
- |S|·L_b/U_ref ≥ 0.4. This is a31's |S| ≥ 0.1 U_b/H with L_b ≈ 4H.
- |a|/U_ref² ≥ 0.001.
- **Noise rule:** each flow's |S| floor is raised to 5 × the median continuity residual |U_x + V_y| over its domain,
  if that is larger. Δ is ill-conditioned as S → 0, so the floor must exceed the data's gradient error.
- **Coleman check (reported):** the median |ω_computed − Ω_z,tabulated|/|Ω_z| over reliable cells, where
  ω = V_x − U_y.

**Wall exclusion.** The **primary** reading excludes cells whose centre lies within **0.05 L_b** of the wall.
Without exclusion is reported.

**Predictions, written first:**
- **Class bound** (S,Ω closures with b2/b1 analytic, hence bounded, at Ω = 0): tan 2Δ ≤ 1.33 r, the channel-fitted
  linear law and the largest of the three a31 baselines at small r. That gives |Δ| ≤ ½ arctan(1.33 r), which is
  ≤ 7.4° at r = 0.2 and ≤ 3.8° at r = 0.1. The bound at each geometry's median r is printed.
- **History or transport effect** (stress axes relaxing along streamlines from an upstream shear state): |Δ| of order
  the upstream shear-layer misalignment, which is 20-40° (channel/shear-region tan 2Δ 0.8-1.4). It persists at r → 0
  and does not scale with r.

**Rule.** K2 cells are reliable cells with r < 0.2. A geometry counts if it has ≥ 5 K2 cells. The statistic is the
**median over geometries of the per-geometry median |Δ|**.
- **Class KILL** (for S,Ω closures with b2/b1 bounded at Ω = 0): at least 3 counting geometries, and that median of
  medians **≥ 15°**.
- **Class not killed:** at least 3 counting geometries, and the median of medians < 15°.
- **NOT EVALUATED:** fewer than 3 counting geometries.
- **Reported:** per-geometry n, r distribution, |Δ| median and IQR, the class bound at that r, and the region
  (recirc, U < 0, or not). Both wall-exclusion settings are reported. The verdict is on the primary (excluded) setting.

**Novelty:** a BEFORE check is running at the coordinator's end. There will be no write-up beyond the sketch log until
it is rated.

**Script:** `sketches/a32_k2_independent.py`, committed before its single run, after the coordinator's
acknowledgement. The queue is read immediately before the run.

**Audition 32: tightening (coordinator, queued 21:03Z; it can only make a KILL harder).**
- Coleman A, B and C are one family. A KILL now also needs the ≥ 3 counting geometries to span **at least 2 of the
  3 families** (Coleman, curved step, hump).
- If every counting geometry is a Coleman case, the result is reported as "one family: observation only".
- **Disclosure:** the message reached this session only after the script had been committed (bee9431). The script
  is amended in the next commit, before its single run. The amendment adds the family condition and nothing else.

**Audition 32 result (frozen at 12f4607 plus the family condition at 4476a74; one run; screen-grade, sketch lane).**
- **Script:** `sketches/a32_k2_independent.py`.
- **Log:** `.log`, on the pinned interpreter.
- **Queue:** read immediately before the run, and it was empty.

**Frozen-rule line (verbatim):**

    FROZEN-RULE REPORT (primary, wall exclusion 0.05 L_b): NOT EVALUATED (0 counting geometries < 3)  [applies to 2-D S,Omega closures with b2/b1 bounded at Omega = 0]

**Per flow:**

| Flow | |S| floor (scaled) | Set by |
|---|---|---|
| Coleman A | 0.3145 (0.400) | base floor |
| Coleman B | 0.2827 (0.400) | base floor |
| Coleman C | 0.2176 (0.400) | base floor |
| Curved step | 0.1131 (0.400) | base floor |
| Hump | 0.9305 (0.400) | base floor |

- The noise rule never bound. The continuity residuals are 0.0003-0.0077, far below the floors.
- **Coleman ω check:** the median relative error of the computed against the tabulated Ω_z is 0.001, 0.000 and
  0.000, so the derivative stencil is accurate.
- Hump reattachment by rule: x/c 1.0949 (L_b 0.430c).

**Per-geometry table (primary, wall exclusion):**
- Reliable cells: 270, 285, 296, 309 and 285.
- K2 cells (r < 0.2): **0 in every geometry**.

**Without wall exclusion (reported):**
- K2 cells: 0, 0 and 0 in Coleman A-C; 2 in the curved step; 2 in the hump.
- The curved-step cells have r 0.033-0.140 and |Δ| 58-66° (bound 3.3°).
- The hump cells have r 0.131-0.155 and |Δ| 68-77° (bound 5.4°).
- None counts (< 5 cells). All 4 lie within 0.05 L_b of the wall.

**Reading:**
- **NOT EVALUATED.** These five independent geometries have no reliable near-pure-strain cells away from the wall in
  the frozen region (below the U maximum, inside the shear-layer band). Reliable cells exist (270-309 per geometry),
  but they all have r ≥ 0.2.
- The only r < 0.2 cells, in a31 (the Xiao α = 0.5 cluster) and here (4 near-wall cells), sit next to a wall. There
  the class's bounded-coefficient assumption is not the only thing at stake: wall blocking and viscous effects are
  outside any S,Ω closure's scope too.
- **So the class's pure-strain prediction has no test site in the committed separated-flow data away from walls.**
  The K2 route is exhausted on these data.
- What the class-level work leaves:
  - K1 holds (the sign follows w);
  - the published S,Ω baselines under-predict the attached misalignment by 1.5-2.3x;
  - QCR fails the recirc angle test;
  - WJ/P = ε is not killed, but trends with α.
- No write-up beyond this log until the novelty rating returns.

## Next foundation (strategy review 8): choice, one paragraph, before prior art

**F3: a co-rotationally transported in-plane anisotropy direction, relaxing on a mean-strain time scale.**

**What is carried.** The traceless in-plane anisotropy a, which holds both N/2 and R12. Only its *direction* is
transported, by D_J a/Dt = −(a − a_eq(S, Ω))/τ_r:
- D_J is the Jaumann (co-rotational) derivative, so the equation is objective (R2);
- a_eq is a local S,Ω map with a fixed constant set (the QCR/F1 form);
- τ_r = c_r/|S| is set by the mean strain alone, with no k or ε (facts 38-42, d3, a30).

The magnitude of the stress comes from a separate local mixing-length level. So the history acts on the angle and not
on the stress level.

**How it avoids the ledger negatives:**
- the judged streamline lag of the stress *magnitude* (Results 14, 15, 41, 48, 50);
- carried fact 16 (transported k/ε time-scale history).

**Why it fits the findings.**
- In parallel shear it reduces to an algebraic steady state. The co-rotational term then adds a misalignment
  tan 2Δ = f(c_r|Ω|/|S|) on top of a_eq. That supplies the extra angle the channel shows (1.29-1.38 against 0.60-0.84
  for the local maps, a31) with one constant.
- In the separated layer, the axes lag the strain as fluid enters the recirculation or reattachment strain. That
  allows the large Δ seen near pure strain (a31/a32), which no bounded local map can give.
- It runs unchanged in the 1-D parallel solvers, where it is algebraic, and in 2-D (R11).

**Cheapest decisive test (to be frozen after the prior-art check).**
1. Fix c_r from the channel outer-layer tan 2Δ alone.
2. Integrate the direction equation a priori along the DNS mean streamlines of the 29 Xiao hills, on the fixed mean
   field.
3. Grade the recirc-cell tan 2Δ ratio by geometry against the a31 cells. **Kill** if the ratio is outside 1.5x, or
   it still trends with α as F2 did.
4. Only then run the torque score.

## Audition 33, part 1 (paper; data-free): F3 fails on paper

**The prior art was rated N2** (`prior_art_reports/wildcard_F3.md`, main 2cd051b). The nearest work is Hamlington &
Dahm 2007 and lagRST.

**The steady state in parallel shear,** solved symbolically by `sketches/a33_paper.py` with its `.log`, for:
- D_J a/Dt = −(a − a_eq)/τ_r, using the Zaremba-Jaumann rate ȧ − W a + a W, with W = ½(∇u − ∇uᵀ);
- a_eq = −α S (the Boussinesq direction);
- τ_r = c_r/|S| > 0.

It gives a11 = −αG c_r/(2(1 + c_r²)) and a12 = −αG/(2(1 + c_r²)). So **N/(−R12) = −2 c_r**: the normal-stress
difference has the **wrong sign**. The model gives uu < vv in simple shear, where every DNS has uu > vv: the channel
N/(−R12) is +2.58 to +2.76 (a31).

**The reason.** The co-rotational rate applied to the Reynolds stress R = −τ_turb reproduces the corotational Maxwell
fluid's N1 > 0 for τ_turb, and so N < 0 for R. The frame rotation alone turns the stress axes the wrong way.
- The magnitude of c_r cannot fix this. Only c_r < 0 can, and that is a negative relaxation time, which is
  unphysical and anti-dissipative.

**The sign-correct alternative** is the upper-convected structure of the exact production term,
P_ij = −R_ik U_j,k − R_jk U_i,k. That is a lag Reynolds-stress-transport model, which is the prior art: Hamlington &
Dahm, and lagRST, which fails mixing-layer spreading by about half.

**Verdict:** F3 as chosen is dead on paper. There is no channel constant to fix, and the separated data were never
opened. The history foundation that survives this is the production-structured one, and it is not new (N2).

## Next-foundation proposal after F3 (coordinator ruling (b), 00:43Z): on paper, and it fails the entry condition. Recommendation follows.

**Entry condition:** N and R12 both returned, with N > 0 and N/(−R12) ≈ 2.6-2.8 in plane shear, without a fitted sign.

**The natural sign-correct local family** is a production-structured algebraic stress model (IP form). Its sign comes
from P11 = −2 uv U′ > 0 and P22 = 0, so nothing is fitted. Solved numerically in plane shear at P = ε (screen-grade):

| C1 (C2 = 0.6) | N/(−R12) | −uv/k |
|---|---|---|
| 1.8 | 1.31 | 0.34 |
| 1.0 | 2.00 | 0.40 |
| 0.8 | 2.45 | 0.41 |
| 0.6 | 3.46 | 0.39 |

So **N/(−R12) = 2.7 needs C1 ≈ 0.7, and then −uv/k ≈ 0.40.** The channel outer layer has 0.26 (a30). One return
constant cannot match both. Two constants (C1 and C2) can be fitted to the two channel numbers, but that leaves no
plane-shear prediction.

**A stronger, class-wide point** from committed numbers (a30, exact identity):
- In plane shear the only local dimensionless group is S k/ε, which equals P/ε up to the anisotropy, plus Re_t.
- So **any** local closure (QCR, WJ, ASM, F1, F2) maps P/ε to a unique anisotropy at high Re_t.
- The channel (P/ε 0.96, −uv/k 0.263) and Couette (P/ε 0.98, −uv/k **0.200**) sit at the same P/ε with a 1.3x
  different structure parameter.
- **No local stress-strain closure can give both.** The difference has to come from a nonlocal term, such as
  turbulent transport of the anisotropy or blocking, or from the Re_t dependence.
- Couette's N/(−R12) has not been read. It is the next number to check on committed data. It is this line's
  observation, screen-grade.

**Recommendation.** The entry condition, together with the channel-Couette fact, forces the next foundation into the
**nonlocal anisotropy-transport class** (Reynolds-stress transport with exact production, which gets the sign
automatically, plus transport or blocking). That class is prior art: RSM and EB-RSM.

What is not obviously done is the a-priori question: **is one pressure-strain constant set consistent with channel,
Couette and mixing-layer budgets at once?** The committed DNS budgets can test this. Lee-Moser Couette and Hoyas
channel component budgets are needed; their availability is to be checked.
- The test would be a diagnostic of a ledger assumption, not a law.
- Alternative: close the wildcard constitutive search, and hand the channel-Couette constraint to the nonlocal line.
- The coordinator decides between the two.
