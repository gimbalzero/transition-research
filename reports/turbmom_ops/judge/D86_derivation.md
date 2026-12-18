# Judge report: D86

JUDGE REPORT  mode=DERIVATION  item=D86  commit=9b5eb34
VERDICT: SOUND WITH LIMITS
Item 9′ removes the three-way anchor split, and its exact steps check out. But the P86b interval is set by a chosen f range rather than derived from anything, the mixing-layer mark cannot tell rules apart, and P86c can barely be falsified.

What I ran: `tools/verify_logs.py --jobs 2 validation/turbmom_d86_lobe_anchor.py` on the archive copy, which returned OK. I also ran git diff on 507d165..18c2261..9b5eb34. §0 is unchanged apart from the status header. The derivation text is unchanged between 18c2261 and 9b5eb34; that commit only adds the claims file. No data or log of any item-9′ run appears in the history after the inventor's commit 69819ab.

FINDINGS (most serious first)
1. **P86b's uncertainty is an assumption, not a result** (derivations.md:15431, :15483). The [1.111, 1.531] interval comes entirely from f ∈ [0.5, 2] (A86.2), and no committed evidence supports that range. The log's only measured link between a frozen-shape estimate and the solved response is D55 A67 (derivations.md:6037). It found the response to be the frozen-shape ratio raised to p = 1.88–3.09. Applied to R = 1.2626, that gives about 1.55–2.06, which sits at or beyond the falsifier of 1.56. #70 and D56 (:6324) also show an edge path collapsing ξ_1%. The entry cites #70 only as "not bounds". The label "chosen" is honest, but the band is not derived.
2. **The P86b mark cannot discriminate between rules.** The whole predicted range, 0.0647–0.0891, lies inside the 0.06–0.11 band. S-A already passes both rows (0.0672 and 0.0666; turbmom_r106_verdict.log:155-156), as do K1 and K2. The candidate was picked because it moves these rows toward a pass (inventor report line 17/57; D55's needed factor was known). By E86.3, on a symmetric layer LEA is exactly today's rule with c′ = 2c − 1 = 1.236. On the scored rows it therefore acts like a mixing-layer-specific stretch, and only A86.1 (chosen) separates it from a relabelled constant.
3. **P86c can barely fail.** The falsifying window [0.968, 1.019] allows the wrong sign. The "enters band" condition needs about +5%, which the window already rules out. The entry admits it is "a bound". ym:wall_jet has no prediction.
4. **The extremum locator is tied to the wall, not just numerical.** `walljet.ym_interp` fits a parabola in ln y, so its result depends on where y = 0 is placed, and it falls back to the node when y ≤ 0 (walljet.py:183). On a full-domain wake or jet, or a cell-centred SU2 chord, the anchor at an interior sign change depends on the coordinate origin. No scored 1-D row reaches this case, but R11 does.
5. **The rule text and the code differ, and the anchor jumps.**
   - The text lists the terminators as "chord's end at a wall" (:15407). `lobe_end` accepts any chord end, including symmetry; the axis is handled as a sign change only in the field reading.
   - With the 10⁻⁹ threshold, the 6 Mehta r 0.6 faces with drops up to 0.011 ΔU (log D6) would end the lobe. §5 calls that profile "monotone (noise level)" (:15450), which contradicts the entry's own discrete rule.
   - An infinitesimal dip moves the anchor by O(half-width). This discontinuity is not listed as a limit.
6. **"Identical by construction" holds only conditionally for marched rows.** The sign checks on measured data are genuine and recomputed: 10 ZPG profiles with 0 sign changes, 785 APG stations with 0 faces where dU < 0. They are not the inventor's numbers. But identity depends on the model's states (A86.3, checked only by the P86a replay). SHL31 covers only y/y½ ≤ 2.30, with u′v′ ≤ 1.80, which is short of y_1%. The round jet has paper support only.
7. **E86.5 is not checked.** Angenent 1988 is "not read". The equation degenerates at the wall (u = 0), and D depends on |w| and on the nonlocal edge. The entry declares this.
8. **Smaller points for GATE to pin:**
   - S_today: is it 0.0582 (failure map) or 0.05803 (r106_verdict.log:322)?
   - How does the 2% numerical error combine for a ratio of two runs?
   - "Faces a stream" is still a boundary-type label. It is declared, but §0(i) "no flow label" is therefore met only in part.

Checked and sound:
- E1–E3 re-derived: the edge-shift algebra, (2c − 1)/c = 1.1055, and the E86.5 vorticity equation.
- The predicted numbers reproduce from Δ and f.
- No held-out file is read by the script.
- No solver was run on item 9′.
- Constants are labelled chosen or numerical, and nothing is fitted.

WHAT THE RESULT MAY CLAIM: one anchor definition replaces the #119 split on 1-D chords, with no new fitted constant. It is identical to today's anchor on the parallel and similarity rows. It is identical on marched monotone states, subject to A86.3. P86b tests A86.2, the size of the response.

WHAT IT MAY NOT CLAIM:
- That a P86b in-band mark is blind or discriminating evidence for A86.1.
- That the f range is derived.
- That P86c tests anything beyond a bound.
- That the anchor works off the chord or in SU2 (item 7a is OPEN).
- Stability under small non-monotonicity.
- That "faces a stream" is label-free.

NOT CHECKED: the inventor's screens (not re-run); Angenent 1988 (not available); behaviour of the similarity solver's own edge code under item 9′ (no implementation exists); the prior-art sources themselves.

Files: /tmp/claude-0/s/755704392552/scratchpad/d86_9b5eb34/reports/turbmom_derivations.md (D86 at lines 15277-15555), /tmp/claude-0/s/755704392552/scratchpad/d86_9b5eb34/validation/turbmom_d86_lobe_anchor.py, /tmp/claude-0/s/755704392552/scratchpad/judge_d86/verify.txt
