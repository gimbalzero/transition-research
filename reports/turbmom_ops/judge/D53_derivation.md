JUDGE REPORT  mode=DERIVATION  item=D53  commit=02d2f2732b1db6bd46c1d47ca44ad0148d4fc81e
VERDICT: UNSOUND. The fixes are to scope and text, and the core joint result survives them.
Reason: E2's 1.44 threshold does not follow from the claim as worded. The headline's single-group statements (and its pressure-gradient part) do not hold at the error edge. Curvature taken jointly with (g1, g2) could be tested but was neither tested nor named. Some listed members of C_loc are not shown to belong to it. The joint (d_pk/δ, λ) exclusion itself reproduces and survives a corrected threshold.

FINDINGS
1. Threshold logic (§3 E2, §5, STATE 42ed390 item 2). "No F reproduces both within ±20%" puts F between the two flows, so the excluding raw ratio is 1.2/0.8 ≈ 1.44–1.5 with no data error at all. With the hump uv up to 20% high it becomes about 1.73–1.8. Taking "ratio/1.2 > 1.2" pins F to the step value. Re-scored at about 1.73, the five joint readings still count (lowest 2.12), and b_uv/s2 (1.39) stays out. But single-group g3 (medians 1.49–1.67) and b_uv g4 (1.64) are not excluded. The single-group test "not all ratios in [0.8, 1.2]" is a different test: it carries no error edge and is not an exclusion of F. So the headline sentence "The same holds for each of the single groups ... (δ/ΔU²)dp/ds and δ/R" is not shown.
2. Curvature jointly is untested and not named. My scratch screen of (g1, g2, g4) inside the step hull found 3–7 matched points per width. So the 3-D match was possible, and §5/§8 name only the pressure gradient as the open residual. My numbers are judge screen and not evidence.
3. Class membership (§2) is overstated.
   - s1 and s2 are not the measure for a mixing length or an algebraic stress model. For a mixing length, s1 = (l/δ)²(δ ∂U/∂y_pk/ΔU)², which depends on profile shape, not only on (g1, g2). My screen put the hump/step l_m/δ_ω ratio at a median of 1.81 (range 1.09–1.90), but the entry never computes it.
   - "The same rules with a local pressure-gradient or curvature correction" are F(g1, g2, g3/g4) rules. Matching single groups does not exclude them.
   - A rule built on any width other than δ_ω, b_uv or θ_ml is not covered. The width ratios differ between the flows (b_uv/δ_ω is about 0.5–0.9 on the hump and 0.2–0.6 on the step).
   - The title and §1 ("the local layer state") are broader than C_loc. Other local groups are not addressed: Reynolds number, extra strain rates.
4. Where the evidence sits. I recomputed δ_ω/s1 with my own code and got n 5, median 2.39 (1.18–3.26). That holds under the Delaunay scaling forks (2.28–2.46) and without smoothing (2.42); a nearest-neighbour bin match gives 2.05. But the four points above threshold are adjacent columns at x/c 1.026–1.100, only 0.025c apart (δ_ω is about 0.08c), at the reattachment end of the hump. The one early-layer match is x/c 0.70: ratio 1.18, inside the error, in the region-1 column that A-D2 flags as possibly truncated. θ_ml uses the same four columns. The b_uv/s1 early points (x/c 0.70–0.78) run 1.21–1.94. The "2–3x" result is therefore a reattachment-zone result built on about one independent sample per width, and it does not cover the whole separated layer.
5. Error budget. data/hump_greenblatt2006_2dpiv/README.md:59-60 quotes the source: the turbulence data "should not be taken as absolute levels". D53 rests on absolute hump uv levels and does not quote this. The step LDV stress error is unquantified (README: sampling 2–2.6% is a lower bound, and a ±10% band is used elsewhere), and the 1.44 threshold omits it. The interpolation error (A-D3) is not budgeted either.
6. Order of commits. The threshold and the exclusion rule (42ed390, 16:58:33) came after the audition verdict and its post-hoc log (593dcde, 16:57:13), which showed b_uv/s2 at 1.46 raw and "1.22 if 20% high". The script was not edited after dc6098f. Excluding b_uv/s2 follows the declared rule and is not post hoc (it would have counted at 1.46). But §5 says only "stated before the check ran" and does not say the threshold was set after the audition numbers were seen.
7. The R11 consequence (§6) is too strong. "Needs either a history field or a joint pressure-gradient dependence" leaves out several alternatives: joint curvature, other local groups or widths, non-local rules that are not transported (elliptic or integral), and a hump uv bias beyond 20%. It also attaches to R11, which is about implementation, not locality. "Cannot be in C_loc" should read "is not in C_loc as tested: three widths, five readings, two experiments".
8. Prior art. All four items are unread, and the prior-art agent was not run. "As far as we know, no published work tests ..." (§1) is unsupported.

Ran: tools/verify_logs.py on the script (OK); my own recompute and fork scripts in /tmp/claude-0/s/755704392552/scratchpad/judge_d53/ (recompute.py, which.py); git log and git show for b13ace6, 593dcde, 42ed390, dc6098f, 02d2f27; the data READMEs.

WHAT IT MAY CLAIM: on hump (2-D PIV) and step (LDV) data, −uv_pk/ΔU² is not one function of (d_pk/δ, λ) jointly for δ_ω, b_uv or θ_ml. The same holds for ν_t/(ΔU δ) with δ_ω and θ_ml. This survives a +20% hump uv error with F placed between the flows. For δ_ω and θ_ml the evidence comes from the reattachment-end hump columns only. These are screen-grade data from two experiments.

WHAT IT MAY NOT CLAIM:
- that single g3 or g4 rules are excluded;
- anything about joint curvature or joint pressure gradient;
- the mixing length, algebraic stress models or corrected rules as excluded members;
- "the local layer state" in general;
- a two-way dichotomy for R11.

REQUIRED FIXES:
- Re-derive the threshold for "F between the flows plus uv error", and fold in the step error.
- Rescope or drop the single-group headline.
- Test or name curvature jointly.
- Prune the member list, or compute the mixing-length measure.
- State that the matched points are concentrated at reattachment.
- Quote the "qualitative" warning.
- Date the threshold relative to 593dcde.
- Weaken the R11 consequence.
- Run the prior-art agent or drop the novelty sentence.

NOT CHECKED: independent hump uv data sets (stereo PIV); the step Cp reference velocity against U_ref; the step curvature differencing; the Mehta numbers; the earlier scout scripts.


---

# Report 2 (revision 1, commit b2615bc), 2026-12-12

JUDGE REPORT  mode=DERIVATION  item=D53 (revision 1, report 2)  commit=b2615bc4de6bf38b4957a83b744737db5a62b6b2

VERDICT: SOUND WITH LIMITS
The joint (d_pk/δ, λ) exclusions for δ_ω and θ_ml reproduce, follow from the declared thresholds, and hold up under every fork I ran. Several sentences still overstate: the l_m/b_uv paragraph, "no numerical error", the bias tolerance in the consequence, and one falsifier. All the required fixes are text-only, and none of them changes a scored reading.

What I ran:
- tools/verify_logs.py on validation/turbmom_d53_separated_local.py: OK at eb75feb.
- git diff 0a15850..b2615bc: the script is unchanged after its commit; only the .log changed.
- Two judge scripts:
  - /tmp/claude-0/s/755704392552/scratchpad/judge_d53_r2/sens.py: bias tolerance per reading, leave-one-out error for every measure, step grid spacing.
  - /tmp/claude-0/s/755704392552/scratchpad/judge_d53_r2/forks.py: no smoothing; b_uv from interpolated half-level crossings.
  Their numbers are judge screen output, not evidence.

STATUS OF THE NINE REQUIRED FIXES FROM REPORT 1
1. Threshold re-derived with the step error: CLOSED. 1.44×1.2/0.9 = 1.92, and 1.44×√(1.2/0.9) = 1.66 (§4; script line 92). The arithmetic and the error directions are correct. The 20% hump figure is the source's own (hump README lines 59-61). The 10% step figure is labelled an assumption.
2. Single-group headline: CLOSED. g3, g4 and age are reported as not excluded. One residue, see finding 4.
3. Joint curvature: CLOSED as tested (log 68-86). See finding 5 for what the test rests on.
4. Member list pruned and l_m computed: CLOSED.
5. Evidence location: CLOSED. Per-point x/c values are printed (log 50-66) and the text matches them.
6. "Qualitative" warning quoted: PARTLY. The quote and the 49%/60% figures are right, but the consequence generalises them (finding 3).
7. Threshold dating: CLOSED (§4; STATE 102e709). The thresholds were set after every number of report 1 had been seen, including my committed D53_r1_which.py, which printed the (g1, g2, g4) ratios for s1 and s2. This peeking is declared.
8. R11 link: CLOSED.
9. Novelty sentence: CLOSED (dropped). The prior art is still unread, and that is declared.

FINDINGS
1. The l_m/b_uv result is promoted beyond a non-exclusion (§5 "The seed"; Claim, "What is not excluded"; §8).
   - "the local candidate that survives on these data" is false. b_uv/s2 (1.39) and (g1, g2, g4) b_uv/s1 (1.88) are also not excluded (log 57, 75).
   - "agrees" and "consistent with both data sets" mean only that the median does not exceed 1.66. The per-point range reaches 1.57, which is beyond the 1.44 band.
   - The reading depends on the definition of b_uv. The step LDV has Δy = 0.1H at every peak, and b_uv there is taken as a whole number of grid steps (0.1-0.9H). With b_uv taken from interpolated half-level crossings, the median moves from 0.97 to 1.16, and to 1.19 without smoothing as well (range up to 1.69).
   - Required: replace "agrees" with "is not excluded". Delete "and it is the local candidate that survives on these data", "consistent with both data sets" and the word "seed". In §8, write "is also not excluded on a third flow" instead of "also holds". State the b_uv quantisation and the 0.97→1.16 fork.
2. §6 says "There is no numerical error (no solver)". That is false for the data step.
   - The step shear layer at x/H = 1 spans about 4 points (U goes from −0.005 to 0.704 over y/H 0.7-1.1). The hump grid is 0.0025c on layers 0.017-0.09c thick.
   - The resolution forks move b_uv/s1 from 2.12 to 1.98 and l_m/b_uv as above. δ_ω and θ_ml move by 3% or less.
   - Required: state the data-step resolution error and the fork results.
3. The bias tolerance is given for two readings only (§4), but the consequence says "a hump uv bias beyond about 50%". My per-reading tolerances, with the step held at −10%:
   - (g1, g2, g4) δ_ω/m: 21%
   - b_uv/s1: 32%
   - (g1, g2, g4) δ_ω/s1: 38%
   - δ_ω/m: 42%
   - δ_ω/s1: 49%
   - θ_ml readings: 52-96%
   Required: give the tolerance per reading, or write "beyond 21-60% depending on the reading".
4. Several readings sit within one unbudgeted error of the threshold set after the fact:
   - (g1, g2, g4) δ_ω/m is 1.672 against 1.66, and two of its four points (1.04, 1.60) lie below the threshold.
   - The single-group g2 reading is 1.95 against 1.92. It is one reading, since s1 and λ do not depend on the width, yet it is listed as excluding "for all three widths".
   - b_uv/s1 is 2.12.
   With a step error of ±12% instead of 10%, the g2 reading and (g1, g2, g4) δ_ω/m both flip. The leave-one-out medians, which I computed for every measure (the log has s1 only), are 15-23% for s1 and s2 and 6-16% for m. On that scale (judge screen), the readings that clear the threshold are δ_ω s1/s2/m and all θ_ml readings in (g1, g2), and θ_ml in (g1, g2, g4). Required: mark these three readings as marginal, and count g2 once.
5. δ/R has no error estimate. On the hump it is dφ/dx at the peak, taken between columns 0.025c apart, which is less than δ_ω. The values swing −2.74, +2.10, +5.01 (per c) at x/c 1.050-1.100 (log 26-28). Required: say that "holds jointly with δ/R" means δ/R as this script estimates it, and that this estimate is unvalidated.
6. Falsifier bullet 3 (§6) cannot refute the claim. A third flow lying between the hump and the step leaves the hump/step ratio unchanged. Required: delete it, or restate it as a test of something else. Note also that Krank and Uzun became committed at eb75feb, so the words "not committed" are now stale.
7. Minor: E1 says "every measure", but the sympy check (script lines 20-21) omits m = l_m/δ. I verified by hand that m is invariant. Required: add m, or reword.

WHAT THE RESULT MAY CLAIM
On the Greenblatt 2-D PIV and the Driver & Seegmiller LDV, −uv_pk/ΔU², ν_t/(ΔUδ) and l_m/δ for δ_ω and θ_ml are not one function of (d_pk/δ, λ) within ×1.2, at +20% hump and −10% step uv error. The δ_ω and θ_ml evidence is about one independent sample at the hump's reattachment end (x/c 1.03-1.10). The thresholds were set after the data had been seen, and the step error is assumed. This is screen-grade, two experiments.

WHAT IT MAY NOT CLAIM
- that l_m/b_uv agrees between the flows, or that it is the surviving local candidate, or any evidence for a rule;
- b_uv/s1, (g1, g2, g4) δ_ω/m or g2 alone as robust exclusions;
- anything about the young layer (x/c < 0.8), about a joint pressure-gradient dependence, or about the separated layer in general;
- tolerance to a "50%" hump bias for every reading.

TITLE AND STATUS: acceptable. The question form and "OPEN" follow derivation_template.md line 3. "Class statement, not a law" and "nothing frozen" are accurate.

NOT CHECKED
- The new Uzun WRLES and Krank DNS data (outside D53's scope).
- The step Cp reference velocity.
- The prior-art items.
- Whether the r1 script was actually run only after 0a15850. Commit order is consistent with this, but run time cannot be verified.
