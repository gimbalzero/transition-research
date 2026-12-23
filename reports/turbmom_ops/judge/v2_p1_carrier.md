JUDGE REPORT  mode=DERIVATION+GATE  item=v2/P1 p1_carrier.md  commit=1943ef6f

**VERDICT, derivation: SOUND WITH LIMITS.** The equations are the published ones and the algebra is right. One "exact" row (X3) is misstated, and C1 to C6 lack their physical justification and, for C4, the expected failure.

**VERDICT, gate: GO WITH CONDITIONS.** The text changes below go in, are committed, and only then is code run on data. L4 and L5 become "reported, no verdict". The stop rests on L1 and L2 only.

I could read both CTR briefs (1996: pp. 40-45 as page images, rest as text; 1997: pp. 181-186). My own numbers below come from a throwaway script, now deleted. I did not evaluate the IPRM on any line.

## FINDINGS

**1. L4 cannot carry a verdict or a stop (decides).** There are two independent reasons.

*a. It scores the wrong quantity.*
- The inventor's follow-up page (`2026-12-22_stabilised_walls_followup.md:11-12`) demands that the **total** pressure term cancel the source. The rapid share near 1 appears only "if the model's slow return term is kept", i.e. the stress model's term.
- The IPRM has a different slow term. It could meet the balance with its slow pressure and still fail L4.
- Scoring the total instead does not rescue the line. In a steady homogeneous state with a small u_theta u_z the total is near 1 almost automatically.

*b. Transport (the new screen, a24be4f).* I read its log, plan and code, and did not rerun it.
- **The ">500 %" does not show that transport is large.** It compares m, whose denominator C1 eps a_tz passes through zero in the core. At Re_b 19000, N = 1, the local m runs from -707 to +229.
- m also varies with radius whenever the tested model's rapid term is wrong, with or without transport. Transport itself was not measured.
- So the local form of condition 4 is **unproven, not refuted**. It never had a check on transport.
- **An integral form does have a basis.** In the r² moment turbulent transport drops out. With the Rotta-type slow term kept, the needed rapid share at N = 1 is:

| Re_b | needed rapid share, both signs, all constant sets |
|---|---|
| 19000 | 0.89 to 1.11 |
| 5300 | 0.74 to 1.26 |

- That is axis to wall, with estimated dissipation, for that slow term only. A homogeneous computation at r/R 0.3 to 0.7 cannot be scored against it.

*Also:* the band 0.80 to 1.20 is four times wider than the map's 0.95 to 1.05. No reason is given. It takes in the already seen long-eddy value 1.11.

**2. L5 has the same doubt, and its data are misquoted (decides).**
- u_theta u_z is the small remainder of two large terms. With the source at 9.9 per k/eps and a life of 0.38 k/eps, transport of 10 % of the source moves the ratio by about 0.38. That is most of the 0.50 limit.
- The committed file (`rotating_pipe_ashton2019/shear.csv`) holds N = 0.5, 1 and 3 only, at Re_b 5300 and 19000. My medians over r/R 0.3 to 0.7, absolute values:

| Re_b | N = 0.5 | N = 1 | N = 3 |
|---|---|---|---|
| 5300 | 0.11 | 0.35 | **1.65** |
| 19000 | 0.07 | 0.13 | **0.67** |

- So "0.07 to 0.37" describes N = 0.5 and 1. N = 0.25 and 2 were not measured, nor was anything at Re_tau 1140 or 2000. The simulations exceed the limit at N = 3. The map's "N 0.25 to 4" is wrong too.
- The measurement stands. What fails is the inference from a homogeneous run.

**3. L2 can fail but separates little; its start does much of the work (limits).** k(14)/k(0) at R = -1, allowed 2.2 to 8.8:

| Computation | k(14)/k(0) | L2 |
|---|---|---|
| exact linear theory, no nonlinear part | 7.05 (finer grid 7.11), rising | passes |
| published elliptic stress model, start S k/eps 18 | 5.97, rising | passes |
| the same model, start 3.4 | 1.53, rising | outside the band |

- Matching the simulation's start is fair. A pass says only that the nonlinear part does not destroy fast growth by St 14. It does not show survival at R = -1.
- L3 separates better. Linear theory fails both parts (0.99 and 0.70 at St 8). The published model passes one (0.88) and fails the other (0.73).

**4. L1 is a weak test and nearly known (limits).**
- Two constants against three independent numbers leaves one degree of freedom. b_33 is not independent, so the four-term objective counts it twice. With its small spread it gives 10.9 of the published state's 15.7.
- The published set's table values already lie inside all four ranges. "A real test" is overstated.
- The four-paper means and deviations reproduce.

**5. The page missed uncertainties in its own source (limits).**
- Table 1 (1996, p. 45; the page read pp. 33-43) gives for Tavoularis & Karnik r_11 0.51 ± 0.04, r_22 0.22 ± 0.02, r_33 0.27 ± 0.03, r_12 -0.16 ± 0.01, P/eps 1.47 ± 0.14.
- The published model misses r_11, r_22 and P/eps by about 2 to 3 of these. The page says only "inside the range of the seven sources".

**6. The printed equations cannot give the printed P/eps (decides for the code check).**
- With C0 = 11/3, Cs = 3 and the 0.01 term, the steady value is P/eps = 1.667 + 0.02 (S k/eps) sqrt(d_33). At S k/eps = 5.97 that is about 1.75, and at most 1.79. Table 1 prints 1.86.
- A correct code will therefore miss that entry.

**7. X3 is wrong as written (limits).** Under solid rotation n is fixed in the frame **turning with the fluid**. In the inertial frame it turns with the fluid. The equations are right; the sentence is not.

**8. No planned check would catch a wrong Coriolis sign or size (decides).**
- X1 is checked on plain shear only. X3's energy and X5 are blind to the sign.
- With G_12 = S, "R = 2 Omega/S" and "R = -1 is zero absolute vorticity" contradict each other unless Omega_3 = -R S/2. *Reading A:* Omega_3 = +R S/2 puts L2 at twice the vorticity. *Reading B:* zero.
- The Coriolis tensor W does not appear in the papers' equations. It is exact, but it is the page's addition and should be labelled so.

**9. L8 mixes rotation with different inputs (limits).**
- The rotating ducts enter 0.054 and 0.024 lower in uu/q², with different strain and eps/k.
- The published stress model, blind to rotation, gives exit differences of -0.012 (b - a) and +0.001 (d - c). The line can therefore fail and does discriminate. But up to a third of the target size can come from inputs alone.

**10. Smaller forks (minor, each needs a line).**
- *Start (i):* the form of the strain is not given.
- *Start (ii):* nothing is said if Q is not positive.
- *Fit:* no optimiser or tolerance is named.
- *Remeshing:* the method is not named.
- *Published set:* "mean vorticity" in the 0.01 term may be relative or absolute.
- *Signs:* 1996 prints C0 and Cs negative, 1997 positive. The page uses the right ones silently.
- *Fig. 4 start:* I found no S k/eps stated for it on pp. 42-44, so "for a start at low S k/eps" is unsupported.

## THE SIX QUESTIONS

**1. Equations.** Right.
- *Against the briefs:* checked against eqs. 32, 35-37, 39-41 (1996) and 17-23 (1997).
- *Numerically:* isotropic response -(4/15) S to 5e-16; R|n·n stays zero to 1e-14; eq. 39 dissipation exact; energy unchanged under rotation to 1e-14; n normal to the axis does not feel Omega to 1e-14.
- *C4 is not harmless.* Its denominator r_ik d_km r_mi, relative to isotropy, runs in linear theory at St 14 from 0.21 (R = 0) to 2.2 (R = -1). The slow rate at given eps/q² thus changes about tenfold between L1 and L2.

**2. Fit.** Lawful: decay and non-rotating homogeneous shear are on the SPEC section 9 list. The objective is fixed, the optimiser is not. The fitting script must be committed before the fit (rule 3), and the page does not say so. A real test: only weakly (finding 4).

**3. Lines.**

| Line | Ruling |
|---|---|
| L1 | verdict; weak |
| L2 | verdict; weak, limited claim |
| L3 | verdict; factor 1.5 is a choice, not a source |
| L4, L5 | reported, no verdict |
| L7 | verdict, once the starts are fixed |
| L8 | verdict, with a rotation-off control printed |

"Held eps/k" fixes the shear number and lets growth float. It does not by itself decide L4, but "steady" must mean steady b.

**4. Stop rule.** The page matches the coordinator's meaning, but its italic escape clause contradicts it and must go. It also says nothing about L3, L7 or L8 failing while the stop does not fire. *Removing L4 loosens the stop.* That is acceptable because no comparison exists yet and the reason does not depend on P1's outcome. It must be recorded as such.

**5. Code check now: YES,** before the fit, on these terms.
- Published constants with the 0.01 term, start 2.36, compared with the authors' **model** values only.
- Tolerances written first. P/eps is compared with the closed form in finding 6, not with 1.86.
- A mismatch may change code only, never a constant, line or objective.

**6. Deleted rotation term.** Honestly labelled, and the reason holds at equilibrium.
- It cannot touch L4, L5, L7 or L8, where eps/k is given. In L1, Cs absorbs it.
- In L2 and L3 deletion gives slightly **more** dissipation. It slightly harms L2 and lowers k in L3. By my estimate that is about 5 % in k(14), or nothing in L2 if absolute vorticity is meant. It favours no line.

## TEXT CHANGES REQUIRED BEFORE A RUN

1. **Header:** add "Screen-grade. Not evidence for a law."
2. **L4 and L5:** move to "Reported, no verdict", with: "Transport is left out and its size in the pipe is not known. For L4 the rapid, slow and total shares are printed, with the source defined as (2 Omega + A) u_r u_z and, beside it, with S u_r u_theta added. For L5: simulated 0.07 to 0.35 at N = 0.5 and 1, 0.67 and 1.65 at N = 3, Re_b 5300 and 19000; none at N = 0.25 and 2."
3. **Section 5:** "Stop if L1 fails or L2 fails. L4 was a stop until [date]; removed before any comparison, because its target is the total pressure term and leaves transport out. If L3, L7 or L8 fails, P1 has not passed and is not joined. If L1 or L2 has no verdict, P1 has not passed." Delete the italic sentence. "P1 passes only if L1, L2, L3, L7 and L8 pass; this says nothing about the pipe."
4. **`version2_direction.md` and the map:** the coordinator changes P1's "must pass" list and stop, condition 4 (local form unproven) and condition 5 (its N range).
5. **X3:** "Rotation alone changes no eddy's energy; n stays fixed in the frame turning with the fluid."
6. **Section 2:** "Axes: G_12 = S, Omega_3 = -R S/2. W is our addition; the briefs do not print it."
7. **X1 check:** add linear theory at R = -1, +1/2 and -3/2. My k/k0 at St 14 is 7.1, 0.82 and 0.56.
8. **C1 to C6:** one line of physical reason each. Fill C4's empty cell with the denominator's range above.
9. **Section 3:**
   - name the optimiser and tolerance;
   - "script, objective and constants registry are committed before the fit";
   - "three independent numbers, b_33 counted twice";
   - print the model's P/eps over St 15 to 25.
10. **Answer 3:** "a weak test: one degree of freedom, and the published set is already known to lie inside the ranges."
11. **Section 7:** add Table 1's measured values with their ±, and the P/eps inconsistency.
12. **L2:** "A pass does not show survival; linear theory alone gives 7.1." Print linear theory and the published stress model beside L1, L2, L3, L7 and L8.
13. **L8:** print ducts b and d with rotation switched off.
14. **Starts, remeshing, vorticity:** fix each fork in finding 10.
15. **Register:** log the pipe runs as screens before they are made. The count stays 10.

**MAY CLAIM (if L1, L2, L3, L7 and L8 pass):** one set fitted on plain shear meets these homogeneous lines, all data seen before.

**MAY NOT CLAIM:** blind, derived, new, survival at R = -1, anything about the pipe or friction. A stop refutes this constant set and these closures, not direction-carrying models as a class.

**NOT CHECKED:**
- the IPRM itself on any line, by instruction, so I cannot say whether the fit is well determined;
- 1996 pp. 46-51 and 1997 pp. 187-193 as images;
- whether the constants were tuned on rotating flow. The 1996 brief says this version was found to give good results for homogeneous shear and elliptic streamline flow, which has mean rotation, so it is likely enough to disclose;
- a rerun or audit of a24be4f;
- the Brethouwer paper itself;
- `tools/verify_logs.py`, since P1 has no script yet.

My worktree and scratch directory are removed; nothing was committed or pushed.
