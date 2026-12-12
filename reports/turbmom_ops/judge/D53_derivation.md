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
