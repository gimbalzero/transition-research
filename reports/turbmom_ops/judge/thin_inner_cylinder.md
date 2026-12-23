JUDGE REPORT  mode=DERIVATION  item=b1d/thin_inner_cylinder.md  commit=55f2b90 (judge: Agnes)

VERDICT: UNSOUND AS WRITTEN.
The algebra is right and the script reproduces. But the headline calls "exact" a limit that needs an unproved similarity assumption, says it "settles" more than it does, and claims to exclude factors it doesn't exclude. The condition can be recorded if it is stated as conditional.

| Question | Verdict |
|---|---|
| 1. Section A | SOUND WITH LIMITS |
| 2. Section B | UNSOUND as an exact limit. The conditional derivation follows, and the table holds only for complete lengths |
| 3. Section C | Relation: SOUND WITH LIMITS. Reading of the data: stronger than its source |
| 4. The condition | Recordable under a named assumption, not as exact |
| 5. "No form follows" | Earned in a narrow sense; the supporting sentence is too strong |

FINDINGS

**1. Section A**
- Verified by hand and by script: a⁺ln(r/a), y⁺−y⁺²/2a⁺, equal first terms, and the sign of a ln(a/r) in a pressure-driven pipe.
- 1a. **limits.** "Exact" means zero turbulent stress. In a real layer it is the leading near-wall behaviour.
- 1b. **limits.** "Feels the fall of the stress, not the shape of the wall" is true only once τ(y) is given. On the convex wall the shape alone causes that fall: slope = −G−χ, with G = 0.
- 1c. **limits.** "It can't be the one formula for both walls" holds for the pressure-driven pipe. On a concave wall without pressure gradient (τ = R/r) the sublayer is exactly R⁺ln(R/r). So the wrong sign comes from the forcing, not from which wall it is.

**2. Section B**
- 2a. **decides. An assumption is presented as exact.**
  - Answers 2 and 3, the heading "Exact" and the choices table say "exact limit", "required" and "contradicted". The page's own "Assumed" line says "it is no exact statement".
  - Exact: τ = F/r, and the dimensional analysis *once* the variables are chosen. That a drops out is a similarity assumption. A leftover power (a/r)^m, which is what version 1 has, is dimensionally allowed.
- 2b. **decides. The list of assumptions is incomplete.** It names only independence from what lies farther out. Also needed:
  - The layer forgets a, the *inner* side. The page has this only as an "if".
  - For l = c r, it also forgets ν, so r√τ/ν ≫ 1.
  - rτ is constant: no pressure gradient.
  - There is a range a ≪ r ≪ outer scale.
- 2c. **limits. That range is absent in the annuli at issue.** My algebra, for radius ratio 0.1 and the inner/outer stress ratio of about 1.6 on the direction page: zero stress lies at r/a ≈ 3.8. rτ/(aτ_w) is already 0.78 at r/a = 2 and 0.41 at 3. The page's examples at r/a = 2 and 4 are not in the limit there.
- 2d. **decides. "Settles the choice behind Result 87's 19 points" isn't earned.**
  - The limit speaks for r ≫ a. Result 87's difference arises where y ~ a, which Answer 4 says the limit doesn't fix.
  - The form isn't "required" either. d⁺(a/r)^½, or y√τ/ν times any function of r/a that levels off, passes equally. In this limit stress and radius can't be told apart.
  - What survives: under the assumption, y⁺ and Rao's variable fail as damping variables for r ≫ a.
- 2e. Damping table: all three entries hold under the assumption. The thickness of order 1/a⁺ and the 1/√r velocity are correct.
- 2f. **decides. "Already excludes every factor marked 'fails'" is false.** The length table tests complete lengths, and only version 1's includes a stress factor.
  - y√(r/a) fails bare but passes with τ̂^½.
  - y(1+y/2a) fails bare but passes with τ̂¹.
  - r ln(r/a) fails with any power of τ̂.
  - Version 1 fails as (a/r)^0.287, and equal exponents pass. Both are confirmed.
- 2g. **minor.** The column headed "over r" is over κ(distance → r). At r/a = 2 and 4 the values 0.82 and 0.67 are version 1's factor on κy, not l/r.

**3. Section C**
- The relation follows. I re-derived it, and it holds in the exact sublayer. The flat reference cancels: convex = 2 channel − pipe. So "all calibration list" is right.
- 3a. **limits. "With no model" needs conditions.** They are: the layer depends only on local slope and curvature, the response is smooth and linear in 1/a⁺, and the convex wall has *no pressure gradient*. C doesn't repeat that last one. An annulus inner wall has slope −1/a−G, so these coefficients don't apply to it.
- 3b. The range is right in direction: y ≪ a, and useless at a⁺ 20 to 25. Both a⁺ ≫ 1 and y/a ≪ 1 are needed.
- 3c. **decides for this paragraph. "Curvature seems to act in wall units, not as y/a" exceeds its source.**
  - Condition 14 says "Which part of the geometry acts isn't shown" and "shown at that Re_τ only".
  - One radius can't establish a 1/a⁺ scaling. "7 to 14 over a⁺" is just 4 to 8% times 181.
  - "About evenly from y⁺ 5 to 40" isn't in condition 14. The audit behind it says the size at one height isn't resolved (`judge/v2_low_re_audit.md`, pipe against channel).
  - Version 1's 1% and 8% are correct.
- 3d. **limits.** "The convex wall's length is longer" is an inference from C near a⁺ 181, not a measurement. It can't be carried to a⁺ 20 to 25.

**4. The condition**
Not as exact. As a condition under a named assumption, yes. Wording I would accept:

> *Conditional, not exact (assumption W).* Take a convex cylinder of radius a without pressure gradient or body force, so that rτ is constant. Assume a range a ≪ r ≪ outer scale, with r√τ/ν ≫ 1, in which the mean shear depends on neither a, ν nor the outer scale. Then the complete mixing length, all stress, radius and damping factors included, tends to c r, with c finite, non-zero and not fixed by the argument. If viscosity still matters, l/r may depend on r√τ/ν only.
> W is unproved, and large eddies sweeping across the cylinder may break it. The condition says nothing at r/a of order 1, nor about the buffer layer at a⁺ 20 to 25. No row tests it. Failing it is a conflict with W, not a refutation; passing it is no evidence for a rule.

It must not enter the hard requirements list as a rejection criterion. Version 1 "does not meet W"; it does not "contradict an exact limit".

**5. "No form follows"**
- Earned as: "this limit, with version 1's wall slope, doesn't select a form". Three counterexamples prove that. It doesn't show that no form can be derived.
- 5a. **limits. "Only an annulus could choose" is too strong.** The page itself says the three move the pipe by 3 to 7%, so calibration data discriminate in part. Boundary layers along thin cylinders are another source. From memory, not checked: Neves, Moin & Moser 1994 simulated a⁺ of about 21 and 43. The accurate statement is "no such data are held here".
- 5b. **minor.** The lengthening at r/a = 2 is 3.4 to 6.6%, not "4 to 6%"; at 4 it is 14 to 24%. The forms differ among themselves by about 3 points at 2, against 3 to 7% lengthening, so "almost as much" is loose.
- 5c. **minor.** "It costs nothing" conflicts with "p and q would have to be fitted again".

**Other**
- **minor.** "At y⁺ 44, not 25" is correct (I get 43.5 at a⁺ 22) but isn't in the script.
- **minor.** "No data read", yet C relies on a data reading through condition 14.
- The page is not blind and says so. The missing prediction is not held against it.
- The direction page (lines 133 to 135) names the outer assumption, but still says y√τ/ν "passes an exact limit that rules out y⁺". Findings 2a and 2d apply there too.

WHAT IT MAY CLAIM: the sublayer results; the wire-limit results under W; that version 1's complete length doesn't meet W; the first-order relation under 3a; that W doesn't select a form.

WHAT IT MAY NOT CLAIM: an exact limit against version 1 or y⁺; that Result 87's damping choice is settled; exclusion of radius factors on their own; that curvature acts in wall units; anything about the cause or cure of the thin-wall friction error.

NOT CHECKED: Rao, Afzal & Narasimha (236/a⁺) and Ali & Dey at source; prior art for B; the data behind condition 14 (I read the committed audit only); how S-DAMP-4 failed; annulus profiles.

RAN: `tools/verify_logs.py` on the script (OK), plus a short calculation of my own from the formulas. No flow solved.

EXPOSED TO: the first part of Result 87 (its index lines and channel/pipe table); one verdict line of Result 25; excerpts of the direction page and its version 1 annulus errors; the low-Re audit file; excerpts of SPEC and of idea 12. A text search over `reports/` also returned a few number-only lines from `edition1/rows.json` and one line from a Reynolds-stress-model run record. They were matches on digits and I didn't use them. I opened no scores, sealed or vault file, nor any of the three closed items.

I edited nothing in the repository and removed only my own scratch directory. Two untracked items that I did not create were present at the end: `b1d/screens/two_wall_split_second_code/` and `ideas/wall_layer_idris.md`. I didn't open them.
