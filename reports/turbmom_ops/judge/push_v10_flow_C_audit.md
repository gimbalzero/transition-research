JUDGE REPORT  mode=AUDIT  item=v10 flow C, the bed's errors  commit=32815fb872697e8cb4e63f784c6ed97e5753cd44   (Asdis, judge)
VERDICT: UPHELD WITH LIMITS
The flow is right and the errors of total sigma and <u'^2> stand (conservative if anything); the stated errors for sigma by size and for the memory curve are not the bed's errors and are too small, and E(k,t) has none.
(Paths below are in reports/turbmom_ops/push/v10-gas-of-swirls/yardstick/.)

FINDINGS (most serious first)

1. [decides, memory] result_C.md gives ".7 to 1.0% of the value at age 0" as the error of v now with v earlier. That is scatter only. The 40 small draws carry the same curve, and the bed's own box rule (|d| + e) was never applied to it (bed_C2.py.txt: tot only for sigma and u2). Applied to the committed draws it gives 2.1, 2.3, 2.5, 2.4% of age 0 at ages .4 .8 1.2 1.6; with scatter, 2.3 to 2.7%. So the stated figure is 2.5 to 3 times too small. As with sigma, much of |d| + e is the small box's scatter.

2. [decides, sizes] "sigma by size: at most .6 at .8 and .8 at 1.6" is the scatter of the label-shell part only.
 a. A jackknife of the whole conversion (which also carries the scatter of E(k,t)) gives up to .66 and .91% of total sigma.
 b. Small box put through the same conversion against large box, shells 1-6: |d| up to 4.2% of total at .8 and 3.9% at 1.6, against e of 1.0 and 1.5. These are not within scatter. No box part is stated for any shell.
 c. Border term: ln-linear against cubic interpolation of the energy ratio moves a shell by up to 1% of total. No error carries this; the interpolation is not listed as a choice.
 So shells are known to a few per cent of the total, not to under 1%.

3. [decides, E(k,t)] values_C2.npz holds E with no error, and result_C.md states none. The endless-box shells are (counted shell at t / at 0) x exact shell at 0. On viscosity alone, where the answer is exact, this misses by up to 2.3% in the large box at 1.6 (shells 1-6) and 13% in the small one. With swirl on swirl the two boxes' ratios differ by up to about 16% (many times their scatter). Large-box scatter alone is up to 3.7% in a shell. A run "with the exact E(k,t) put in" has no stated uncertainty on what is put in.

4. [limits] The sharper estimate does not sharpen sigma at the deciding times. Its algebra is right: regression estimator at the known mean, correct standard error formula (jackknife 1.05 to 1.07 times it for sigma, up to 1.15 for <u'^2>), bias below .09 of a standard error with 12 draws. But its variance against the plain one is about .96 and 1.07 at .8 and 1.6 (it helps sigma at .4, and <u'^2> a lot). The fall in the bed's error there, 5.05 to 3.80 and 5.21 to 4.20, comes mostly from the realised |d| becoming smaller (1.6: |d| 2.31 to 1.30, e 2.75 to 2.69, scatter 1.25 to 1.34). That is chance, not precision. result_C.md does not say so.
 Order of events: the change is written in 6cf458b (20:05:20); values_C2.npz has file time 20:06:49; bed_C2.py is first committed, with its log, in 32815fb (20:07:30). The plain values were already on disk (values_C.npz, 20:04:27). bed_C prints no value. That nobody opened them, or ran the sharper code before writing the change, cannot be shown; file times are not committed evidence. It was declared as made after the errors were seen.

5. [limits] "A miss below twice the bed's error says nothing" for two deciding times: their errors are strongly correlated (correlation about .83 between .8 and 1.6, both in the large box's scatter and in the box difference). They are close to one test, not two. The bed's error adds a one-standard-error scatter to a bound-like |d| + e, so "twice" is not a stated confidence level. It can be read only as: a miss below 7.6% (.8) or 8.4% (1.6) is not distinguishable. It does not say that a miss just above it, at one time, is decisive. No line tighter than that, and none on sizes or memory at the stated errors, is supported by the bed.

6. [limits] Box part of total sigma. |d| + e is defensible and on the large side. Confirmed: it is mostly the check (|d|/e .5 to 1.1; the small box gives 62 to 75% of e^2), and the exactly known linear part differs between the boxes by only .4 to .7%. e already contains the large box's standard error, which is then added again in quadrature (double count; without it 3.46 and 3.86 in place of 3.80 and 4.20). Twelve draws fix a standard error to about +-20%.

7. [limits] Shells fault not mended at source. flow_C2.py.txt still uses round-half-to-even, so large-box shells are not the "n - .5 <= k < n + .5" of build_C.md item 6 (waves counted, shells 1-4, code/definition: 86/92, 422/392, 850/880, 1706/1604). This confirms the suspected cause, which had no committed count. Only a rescaling afterwards corrects for it (finding 3). Also: build_C.md item 1 says both shell versions are kept in the values file; values_C2.npz has one. "sigma by size" rests on an assumption (swirl-on-swirl part of a shell scales with its counted energy) that no check tests.

8. [limits] Gate conditions.
 C1 met: step, seeds and counts in 240c692 (19:02) before the first draw (19:19).
 C2 partly met: flow_C2 and the checks are committed and the checks replay; grid.py and the job list that made the draws are not committed; no resume test (only the same draw twice); no committed check runs the paths or the sizes; bed_C and bed_C2 cannot be replayed by tools/verify_logs.py (data outside). They do replay by hand.
 C3 met in substance (finite S replaced by S = 1e-5, halving check at 48^3).
 C4 met: consequences and 40 small draws stated in advance.
 C5 met: the sentence on B is narrowed.

9. [limits] Values in committed files. The values file's numbers are not in the files I read. But build_C.md and bed_C2.py.txt print sigma without swirl on swirl to four figures at all four times, and the pilot log and the gate report publish how much swirl on swirl changes it (pilot at another viscosity; gate at this one, roughly). A rough estimate of the deciding values can therefore be made from public files. I deliberately did not work out or say how close it comes. "Blind" can mean no more than "not read from the values file".
 [minor] bed_C.log.txt prints one ratio with sigma in it (border flux over sigma); it needs an unpublished energy, so I see no practical use of it.

10. [minor] No closure or standard model stands beside the bed, so there is no baseline; none is claimed.

WHAT PASSED
 Flow (item 1): my own program (same start; linearised equations solved directly for the first order, rotational form, integrating factor, no finite difference in S) against their 64^3 draws: total sigma to 2e-5 at all four times (seed 20001, three turns; seed 20007, one), shells 1-6 to 1e-5 of the total, <u'^2> to 1e-6; my half step the same. So program, first order, turns and step .02 are right. Start cut at 21: spectrum negligible there.
 Sizes conversion (item 5): the border term t[kE/15] is right by my own derivation, and it is exact on average for the total flux, swirl on swirl included, since it needs only E(k,t) without shear.
 Memory (item 6): definition is as written (average over three components, bare paths, no shear). On seed 20001 (same spacing and cut as the large box) the curve replays bit for bit; halved step changes it by under .01% of age 0; cubic interpolation is off by 3e-4 rms of the velocity, 7e-5 in its mean square. Accurate; only its error bar is wrong (finding 1).
 Replay (item 9): both values files rebuilt from the draws, every entry identical; logs identical, hashes 06b8643c... and b1a01966.... validation/turbmom_v10_flow_c_checks.py: verify_logs OK.
 Grid: one draw, one turn, total sigma and <u'^2> only; .01%.

WHAT THE RESULT MAY CLAIM: total sigma(t) and <u'^2>(t) of this one flow (decaying, low Reynolds number, one weak sudden shear, first order) with the stated errors.
WHAT IT MAY NOT CLAIM: the stated errors of sigma by size or of the memory curve; any error for E(k,t); two independent tests from t = .8 and 1.6; that the estimate chosen later is more precise for sigma at those times; blindness beyond declaration; that a closure fitting sigma has its memory right.

NOT CHECKED: the draws of the 128^3 box were not recomputed (only their 64^3 counterparts and the replay of the post-processing); 160^3; the ride beyond the committed check; grid effect on sizes, E and memory; whether any draw was made and dropped; other branches, including the customer's page and its linear numbers; pilot logs not rerun; sealed, scores, exam, final-check and CLOSED files not opened (a hook stopped one of my searches that was too broad and would have reached a scores file; it read nothing). About 18 core minutes used. Nothing in the checkout or Cprod was changed by me.
