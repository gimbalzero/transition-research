JUDGE REPORT  mode=GATE  item="memory under shear, measured"  commit=8c34463ba129ff31d1b7797659e0fe90526f11a2  (Aveline)

**VERDICT: FROZEN WITH CONDITIONS.** The box, the readings and the theory program do what the text says. What isn't ready: the zero of chi is one closure's way of carrying linear motion, not "linear motion alone"; several outcomes say more than their words support; and the paired-check script crashes as committed.
**Before the run:** C1 to C7 pushed. **Before any set is opened:** C8. None changes a window, a seed or the nudges.

## Claims
| # | Ruling | Core |
|---|---|---|
| 1 | UPHELD | Rederived: a traceless strain gives no scalar, and turning gives none. It holds in the cubic box too, by the mirror x -> -x, which also turns S into -S |
| 2 | UPHELD WITH LIMITS | Equal at birth, yes. "Shear during the life" includes the change of the partners and of the base flow, not only of the swirl itself |
| 3 | NOT UPHELD as worded | Findings 1, 2. chi is a position on a line between two closures |
| 4 | UPHELD WITH LIMITS | Findings 8, 9. At a matched clock it isn't 1c as written, but 1c at the fluid's speed of forgetting |
| 5 | NOT UPHELD as worded | Findings 1, 4, 5 |
| 6 | UPHELD for srun.py, predict.py, sanalyse.py. NOT for partners.py run by itself | Finding 6 |

## Findings
1. **[decides] chi = 0 is not "linear motion alone".** "size" lets a sheared piece of the answer go on forgetting at the *old age's* rate: G1(t) = G0(t) x linear motion. Equally "linear motion alone", with round partners: the piece made at time s forgets afresh, G0(t-s) L G0(s). Both have viscosity and linear motion exact.
   - My computation (their Sheory, 36^3, their made-up spectrum, viscosity exact, single swirls):

   | | 2.5-5 | 5-8 | 8-12.7 |
   |---|---|---|---|
   | c "size" | -0.0319 | -0.0299 | -0.0295 |
   | c "fresh" | -0.0343 | -0.0330 | -0.0329 |
   | **chi of "fresh"** | **-0.26** | **-0.25** | **-0.27** |

   - The expected half widths are 0.1 to 0.25. So "yes, the other way: 1c has the sign wrong" can come out with no change of forgetting by lopsided partners. A true 1c-like effect can also be hidden as "not seen".
   - Paper argument for why neither end is exact: a nudge goes k -> k+p -> k, and shear also acts on the wave in between. That enters at S t³, the same order as the lopsided partners. "size" and 1c both leave it out (`second_code.md`: "The stirrers' own shear is left out of h"). So chi above 0 doesn't show that lopsided partners are the cause.
2. **[limits] A matched area isn't a matched curve.** I kept the area and changed the shape (stretched or squeezed, power 0.8 or 1.25 on -ln G). A true chi of 0 then reads as up to ±0.17 (L), 0.15 (M), 0.10 (E), 0.05 to 0.12 (singles). A true 1 reads 0.87 to 1.13. For singles this is as large as the interval. The plan doesn't name this rival.
3. **[decides] `check_vary.py compare` can't run.** It makes 7 curves (L, M, E, four singles) and weighs them with 8 (trio S included). On made-up files: `ValueError: operands could not be broadcast together with shapes (7,11,2) (8,11,1)` (line 30). It also doesn't print the "own error" that the limit in section 8 needs. The runs themselves aren't affected.
4. **[decides] Forks in marks and data.**
   - Trios L, M, E are nudged in A *and* B. Whether M and E take their word from B or from A+B isn't said; `sanalyse.py` accepts either.
   - No commands, seeds, age step or options of the theory, or which spectrum goes with which set. "The finer step" has no number. Equal seed numbers in two sets would mix chains in `groups`.
   - "Clock within 0.7 to 1.4 (45% at most)": the program asks the whole interval to lie within a factor 1.45.
   - "More than 25% off both theories": point or interval isn't said. The program doesn't do it.
   - Section 6 says "trios" where M and E may differ. A word that "hangs on the clock" has no consequence.
   - "Mean length" has words for all readings, L included, though "L carries no word".
5. **[decides] Readings wider than their words.**
   - "Not seen, and wrong" is given for chi in [-0.02, 0.49], and even for [0.01, 0.49] with "label" at 0.2 (run through `say`). "1c's directional forgetting is not in the fluid" doesn't follow.
   - "Singles right, trios wrong: the product breaks" doesn't follow. A trio's answer is one leg's answer times *two-time averages* of the others; the word on singles is for answers only. The plan says so itself in section 9(c). Dashiell's gate ruled the same (C2).
   - "Partners' lopsidedness makes swirls forget less" names a cause that wasn't measured.
6. **[decides claim 6] `partners.py` run by itself stores al and be.** These are 1c's first-order lopsided averages, that is its -uv spectrum per S for this box; with the stored spectrum they give a stress ratio. `predict.py` keeps them in memory only. Also, "no sum over ages ... is formed" is untrue as written: c *is* an age sum, for one class and band.
   The rest is safe. No energy and no uv of the sheared flow is formed or saved. The saved state is always the unsheared field. **The tensor part of a trio's answer is allowed:** it is the transfer caused by one signed nudge, not a stress. It stays allowed only while classes aren't added up.
7. **[limits] The paired limits are loose.** A noisy trio check passes by "less than twice its own error". Three shifts of 0.15 each may add up to more than an interval's half width, and nothing carries them into the word.
8. **[limits] Matching the clock.** It does adjust a theory to the measurement: one number per reading. It isn't a fit of chi, because it uses only the unsheared curve and is the same number for both sides (their unsheared curves are identical). So it is fair as a comparison, but "about right" then means "right change, *given* the fluid's own speed". The round state is also held by the measured spectrum, not by 1c.
9. **[limits] Theory numerics** (mine, 36^3, in units of the gap). Longer or shorter past: 0.015 at most. Four times the directions: 0.001. Age step 0.048 to 0.024: 5 to 7% for singles, **8 to 11% for trios**. The step must be pinned.
10. **[limits] Trio starts.** The fluid's start is a four-swirl average, the theory's is Gaussian. The mix of trio shapes and directions inside a class can differ. Not named in the plan. Singles are free of this: their nudge is random and independent.
11. **[limits] Intervals.** 20 groups in A. In C each chain's 10 windows make groups of 3, 3, 3, 1, so one group per chain holds a single plane of shear. A group lasts 1.44, under one energy turnover (about 2). Such intervals come out somewhat too narrow. The scatter rests on 4 windows, so the expected widths are uncertain by about a factor of two.
12. **[minor]** `np.nonzero(self.cnt)[0][1:]` drops |k| = 1, not zero, so "size", "label" and the common unsheared curve use the rate of |k|² = 2 there. This touches L only (no word).
13. **[minor]** "Every reading" was checked against linear motion: singles 2.5 to 5 were not, though they carry a word. In that check particles stand still; the twin check covers their motion.
14. **[minor]** Peeking: the pilot's scatter and the theories' gap were known when 0.5 to 1.5 was set. Declared. The gap uses a made-up spectrum.

## What stands
- **Equations of 1c.** My own evaluation of (1) to (3) and (5) from `second_code.md`, by plain tensor sums, random lopsided G and R, sheared waves, 256 waves: exchange agrees to 2.5e-8 (factor 1.000000), h to 8e-8. Factor 1/2 in A, present averages in h, birth averages in the source: right.
- **Linear source of the partners.** By hand: d al/dt = U/2 + 2 nu t k² U, d be/dt = -U. Right.
- **Box.** By hand: shear and pressure term, viscosity integral, particle velocity in moving coordinates, order of times, tensor and direction readings on both sides. Right. The base after a sheared run is never carried on.
- **Can the marks fail?** Yes, on both sides for singles and M; for E only a large miss shows. "Undecided" is likely for E, and for 2.5 to 5 in C.
- **Rivals handled:** energies and spectra at birth, moving waves, stirring, size of nudge, viscosity, number of ages (same lags and weights on both sides), mean spectrum (small; window swings mostly go into the clock).

## Conditions (exact wording)
**Before the run**

**C1. Section 4, add, with every blank filled in:**
> "Commands, one line per chain, with seeds (no seed is used in two sets, in the pilot or in the paired checks): ... Theory: `predict.py` with ways 1cX, size, label, at clocks 0.7, 1.0, 1.4, age step ..., past ..., directions ..., once for each set with that set's own spectrum. The change from the next coarser age step is printed in units of the gap. Words on singles come from A and C, each alone; words on M and E come from B alone. A's trios are printed without a word."

**C2. Section 2, replace the two labels of chi by:**
> "0: form 1c with its partners kept round ('size'); 1: form 1c. Neither end is exact at order S t³, and 0 is not the only way to have linear motion alone. A third way, 'fresh', also with round partners, lets each piece the shear makes forget from its own birth: G1(t) = int ds G0(t-s) L(s) G0(s), viscosity exact. Its chi, at the matched clock, is printed for the three sizes of singles (about -0.26 on the made-up spectrum)."

**C3. Section 5, table and below:**
> "'yes, the other way': whole interval below 0, below 'label' and below 'fresh'. Below 0 and 'label' but not below 'fresh': 'below 1c's way, cause open'. For trios 'fresh' isn't computed, so the lowest word there is 'below 1c's way, cause open'."
> "The clock counts as matched if its whole 95% interval lies within a factor 1.45 of 1. A word that hangs on the clock enters no row of section 6. 'Measurement in doubt' uses the measured mean, against both theories at the matched clock. Mean length has a word for the three sizes of singles only."

**C4. Section 5, add:**
> "Shape control: both theories' c are also formed with the fluid's own unsheared curve as weight, c' = sum of w(t) B_fluid(t) r(t) / sum of w(t) B_fluid(t), where r = the theory's first-order tensor answer / its unsheared answer, at the matched clock. If the word from c' differs, both are printed and the word is marked 'hangs on the shape' and enters no row of section 6."

**C5. Section 6, replace the rows by:**
> "Yes 1c's way, about right (singles in A and C, and both M and E): in this box the change of the answers under shear is within half of what 1c gives, once the unsheared clock is matched. No cause is shown."
> "Yes 1c's way, but wrong: the change has 1c's sign, but is less than half (or more than one and a half times) of 1c's. Cause open."
> "Not seen, and wrong: the change is less than half of 1c's, and none is shown. That there is none isn't shown."
> "Yes, the other way: the change is opposite to 1c's, beyond both ways with round partners."
> "Singles right, both M and E wrong: 1c's trio answers fail under shear where its single answers don't. Whether the product fails, or answers and two-time averages differ, stays open."
> "Singles wrong, both M and E right: told as it is; errors may cancel."
> "All else, M and E differing included: line by line, no joint reading."

 And replace the sentence after the table by: "'Wrong' refutes, in this box, how large 1c's change of the answers under shear is, at a matched clock."

**C6. Section 7, replace the sentence on sums by:**
> "c is a sum over ages for one class and one band. Sums over classes or bands are never formed, printed or stored, for the fluid or for a theory. The theory's lopsided averages (al, be) are the theory's own stress: they stay in memory, are never printed or stored, and `partners.py` is not run by itself."

 `partners.py` must no longer save `a`.

**C7. Section 8, limits, add; `check_vary.py compare` must run on the 7 readings and print the mean and its error for each kind, and `check_vary.log` must be committed before the start:**
> "The error is the standard deviation over the 4 fields divided by 2. If twice the error of a trio's check is above 0.30 of the gap, that check is 'not resolved', and the class's word carries that mark and enters no row of section 6. Before a word is given, both ends of the interval of chi are moved outward by the largest mean change among the three checks, and by the theory's change from the next coarser age step."

**Before any set is opened**

**C8.** `sanalyse.py`, pushed, carries C2 to C5 and the widening of C7, the 25% rule, the two joint rules (three sizes in A and C; M and E) and the production limits (dissipation, finite values, k_max eta). `check_sanalyse.py` is run again and passes, with one added case: made-up windows built from "fresh" must not give "yes, the other way". Section 9 gets:
> "(f) A trio's start in the fluid isn't Gaussian; the start ratio to the theory is printed. (g) Shear acting on the wave between two pushes is left out of both theories. (h) With 16 to 20 groups the intervals are somewhat too narrow; a word won by less than 0.05 in chi is called weak."

## WHAT THE RESULT MAY CLAIM
"In steady stirred turbulence at two low speeds, with a weak shear switched on at birth, the first-order change of the xy part of the answer to a nudge is (or isn't) within half of form 1c's, both at the fluid's own unsheared clock." For M and E: at one speed. For mean length: its interval in per cent at S = 0.5.

## WHAT IT MAY NOT CLAIM
- That 1c is right or wrong as a whole, or its memory under shear at its own clock (unless the word stands without matching).
- That shear acts "through linear motion alone", or that lopsided partners are, or aren't, the cause.
- That memories do or don't multiply under shear.
- Anything on flow already lopsided at birth, strong or lasting shear, the cap, the source, walls, high speed, trios L or S, inertial sizes, or the stress of a sheared flow.
- That a number here sets, chooses or adjusts an equation. The clock is a measured number and stays in the comparison.

## Ran
Copies in my own folder, removed; one process. Own tensor sums against `exch` and `hsum`; `partners.py` with other past, directions and age step; "fresh" and shape controls; `check_vary.py compare` on made-up files; `say` and `groups` on made-up input; replay of `check_sbox.py` without its timing line (all pass, orders 2.84 and 2.95 as logged) and `check_srun.py twin` (3.5e-3, as logged).

## NOT CHECKED
The paired runs (still running; not looked at); the pilot windows (closed; log read only); replays of `check_partners`, `check_sheory`, `check_sanalyse`, `check_spline`, the linear and resume modes of `check_srun`; theory on the production grids and spectrum; "fresh" for trios; the hours (plausible from the logged 2.2 s a step); that nothing similar is in print; the text of the coordinator's limit, taken from my brief. The S t³ point is a paper argument and its size in the fluid wasn't computed. My numbers use 36^3 and a made-up spectrum: digits will shift. No closed file opened, repository unchanged.
