# Annulus and Couette-Poiseuille: which assumption fails? (direction, first page)

**Status:** Clara, 2026-12-23. Reading of our own record plus one small [calculation](screens/two_wall_premise.py) ([output](screens/two_wall_premise_output.txt)), screen-grade, not judged.
No candidate, nothing fitted, no row solved. "Version 1" is unchanged throughout.

## Answer
1. **The 28 rows are not one problem, and for the annulus unequal walls are not the main one.** At radius ratio 0.5, version 1's miss is already there in a plain channel at the same low Reynolds number; Result 25 points the same way down to about 0.2.
   For thinner inner cylinders the known fault is the curved viscous layer.
2. **Claim to work on: the wall layer at low Reynolds number.** It has no form today: the ones tried failed (E4).
3. **One fault does belong to unequal walls, and it follows from continuity alone:** the split between the walls jumps when one wall's stress passes through zero (E2b).
4. **No test version now.** For every form at hand we already know what a score would teach.

## The explanations
| | Assumption of version 1 it breaks | Speaks for | Speaks against | Test on allowed flows |
|---|---|---|---|---|
| **E1** zero of stress: something crosses it | strength and size both local (ledger 144) | exact for a smooth centre; version 1's centre velocity in a plain channel is 1.1% high at Re_τ 1370 and 2512 | a finite viscosity put across the zero moves the annulus by under 3% ([inventor](../ideas/inventor_unequal_walls_2026-12-23.md)). D7 has a finite core viscosity, yet misses Cheng's flow at Re 10⁴ and 2×10⁴ just as version 1 does (Results 89, 43) | part B below: **undecided** |
| **E2a** each wall limits the eddy, or the width sets the length | a wall without friction owns nothing | - | Results 32, 43, ledger 147; widths in Results 87, 89, 92, 93 all failed | done; closed in these forms |
| **E2b** the split jumps | one-signed stress is split at mid-gap, opposite signs at the zero | friction must vary continuously with the inputs; version 1's velocity difference jumps from 24.06 to 25.65 there ([judge](../judge/v2_every_wall_limits.md)) | touches few flows | the limit from both sides, no data |
| **E3** strength where production is small | strength from the local stress | energy balance at zero production | Result 50: a carried strength with version 1's length moved parallel flows by at most 0.1 point (supply constant up to 1) | the same test as E1: strength alone leaves the viscosity zero |
| **E4** low Reynolds number | the wall layer depends on the local stress only | part A below; the near-wall length falls in channel and pipe, not in Couette flow or the flat plate ([page](../ideas/buffer_layer_uniform_fall.md)) | no working form: S-DAMP-1, 3 and 4 failed, and two later ideas died on paper | does any *carried* model show that fall in channel and pipe and none in Couette flow? |
| **E5** thin inner cylinder | damping taken from flat walls | Results 25, 40; Result 87: the choice of damping moves the thinnest inner wall by 19 points | - | annuli off the rows, radius ratio 0.1 |
| **E6** the limits are tighter than the sources | (none: the target) | part C below | the rows' own source may be the better one | sources only, by a judge |

## What the calculation gave
- **A. Same authors, same bulk Reynolds number (Wang et al., not rows).** Version 1's friction is 5.7% high in the plain channel; at radius ratio 0.5 it is 3.3% (inner) and 4.2% (outer) high; at 0.1 it is 5.5% **low** (inner) and 3.3% high (outer).
  Measured against the channel's 5.7%, **four of the six annulus walls (two Reynolds numbers at ratio 0.1) lie within 3 points; the two inner walls at 0.1 don't** (11 points off).
  *Withdrawn the same day:* "unequal walls make the miss at ratio 0.5 smaller". Zhao's simulations have it the other way round, see below.
- **A, against every source held** (asked by the coordinator; [script](screens/two_wall_sources.py), [output](screens/two_wall_sources_output.txt), arithmetic only).
  - *Size in the plain channel:* version 1 is 5.7% (Wang), 4.7% (Zhao), 2.6% (Iwamoto) or 2.5% (Lee & Moser) high. **So the size is 2.5 to 5.7%, not 5.7%.** The sign holds in all four.
  - *Shared by channel and annulus:* at ratio 0.5, 3.3 / 4.2% against 5.7% (Wang), and 4.9 / 5.3% against 3.9% (Zhao, rounding ±0.5% in each). The difference changes sign, so unequal walls leave no resolved effect there, up to about 2.5%.
  - Wang and Zhao are one group with one solver: this isn't independent confirmation, and that group has the lowest plain-channel friction of the sources held.
- **B. One wall without friction.** In version 1 this flow is exactly a half channel of twice the depth. Its excess over the gap data splits in two:

  | Re | plain channel's own fault | what the second wall changes in the real flow |
  |---|---|---|
  | 10⁴ | +1.1% | +0.4% |
  | 2×10⁴ | +1.1% | −1.1% |

  **Undecided by the line written beforehand** (one side had to be larger at both). The second column changes sign between two large-eddy simulations, so these data don't resolve 1%.
  After the first run I replaced an extrapolated channel value by the committed Re_τ 1000 and 5186 profiles; the outcome didn't change.
- **C. Plain channel, four simulations brought to the annulus rows' bulk Reynolds number:** 1000 C_f = 8.17 (Wang), 8.26 (Zhao), 8.42 (Iwamoto), 8.43 (Lee & Moser). **They differ by 3.1%; eleven of the twelve annulus limits are 1.0 to 1.7%.**
  Rounding of the printed Re_τ is about 0.6% in Wang's value. Bringing Re_b 2284 to 3000 together assumes an exponent (−0.27; −0.25 and −0.30 give 3.2 and 3.6%).

## Two questions from the coordinator
- **What tells channel and pipe from Couette flow and the flat plate?** Not the stress slope alone: at equal slope the pipe's length is 4 to 8% shorter than the channel's near Re_τ 181 (judged). Not the pressure gradient alone either: it is twice as large in the pipe, and the pipe falls 1.35 to 1.7 times as much.
  What is left is something that comes with a falling stress and depends on the shape of the section, such as how much turbulence the rest of the section can supply. That is a guess; Nadia's reading tests it.
- **Does E4 say anything for Couette-Poiseuille flow?** Little. With one frictionless wall the stress falls over the whole gap, so the layer is a channel's of twice the depth; at the off-row points that is Re_τ 1370 and 2512, where the low-Reynolds-number fall is all but gone. It may matter beside a weakly stressed wall, where the layer is thin.
  **So these 16 rows need their own line: E1 and E2b.** E1 waits for data that resolve 1% off the rows; see the outcome below. E2b is with Felix.

### Outcome of the search for better data (Iris; sources read or marked as not read in the report)
- **No downloadable profiles or budgets of a gap with a frictionless wall were found off the rows, and none of the sources read states a statistical uncertainty of the wall stress.**
  Nearest: [Coleman & Spalart 2015](https://torroja.dmt.upm.es/congresos/etc_15/proceedings/documents/22.pdf), figures only, called preliminary and slightly under-resolved at the rough wall; Yang, Zhao & Andersson 2017, statistics, not opened;
  [Johnstone et al. 2010](https://cfd.spb.ru/agarbaruk/doc/2009_Johnstone-Coleman-Spalart_The-resilience-of-the-logarithmic-law-to-pressure-gradients-evidence-from-direct-numerical-simulation.pdf), both walls loaded, figures only.
- No published comparison of the velocity difference across such a gap with a half channel was found (not an exhaustive search).
- **Decision: E1 is parked.** What the second wall changes can't be settled at 1% with allowed data. It reopens with off-row data that state an error, or with a form that needs none. More cases may exist at the authors; asking them is outside contact and the owner's call.
- *Seen:* Iris listed velocity differences of the row simulations (CPQS, Cheng) from their papers. No comparison was made with them and none may be argued from them.

## Test version: none now, and why
| Form at hand | What a score would teach |
|---|---|
| driving-eddy damping (S-DAMP-4) | nothing new: it was run on Wang's annuli (ratios 0.5 and 0.1), close to rows. Good on wide annuli, −33% on the thin inner wall; its chosen edge value moves friction by 12 points |
| D7's width | nothing new: Results 87 and 89 ran it on these same flows; failed |
| continuous split (E2b) alone | whether rows without an answer get one. It needs no derivation waiver, so it should go in by the normal Entry, with the next version |

**What would earn the first look:** a form for E4 that holds channel, pipe, Couette flow and Wang's annuli with one set. *If it then passes the wide annuli,* the low-Reynolds-number wall layer was the fault and we go on to the compressible rows. *If it fails there,* unequal walls matter after all and E1 comes back.

## The target for E4, restated (after Rosa's remark; read after the fact, no line)
The momentum balance is exact: −⟨uv⟩⁺ = (total stress)⁺ − S⁺. So part of the fall of the length follows from the falling stress even if the shear S⁺ at fixed y⁺ never changed
([script](screens/low_re_fall_split.py), [output](screens/low_re_fall_split_output.txt); means over y⁺ 10 to 40, in ln).

| | fall of the length | of it: exact, with S⁺ unchanged | what S⁺ really does | what S⁺ would do if the length kept its high-Re value |
|---|---|---|---|---|
| channel, Re_τ 186 against 2004 | 0.146 | 0.079 | **rises** by 0.053 | falls by 0.068 |
| pipe, 181 against 1000 | 0.215 | 0.075 | **rises** by 0.110 | falls by 0.063 |

- **The exact part is about the same in channel and pipe. What differs is the rise of S⁺.** So the thing to explain is why the shear near the wall rises while the stress falls, and about twice as much in the pipe.
- *Idea, noticed here and in substance published (Luchini 2017, a term of the velocity law proportional to the pressure gradient: twice as large in the pipe as in the channel, none in Couette flow); not for me to rule on:* the pressure gradient in wall units changes by 0.0049 (channel) and 0.0090 (pipe) in these pairs, a ratio of 1.9, against 2.1 for the rise of S⁺. It is zero in Couette flow and the flat plate.
  Two points and different high-Re references can't show it. The earlier finding that the pressure gradient alone overshoots was about the length, exact part included. Kays's A⁺(p⁺) is a published relative and was too strong on the length.

- **What this comparison can't do** (coordinator's point): the pressure gradient in wall units is twice as large in the pipe at equal Re_τ by construction, so it fits any factor of two. On the calibration list channel and pipe are the only flows that part it from the stress slope;
  so these data can refute the idea, not confirm it. At least three Reynolds numbers per flow are needed. In Couette flow "no rise" follows exactly from the balance once the length doesn't fall, so it is no extra evidence.
- **Damping on a carried quantity** (k²/(νε), √k y/ν, Kolmogorov velocity): searched in our record. It is named in two scout pages and in the algebra of the derivations; no forward test of it as a form of ours was found. Beside k-ε as published, what was tried here is local stress, stress at one height, and Kays's A⁺(p⁺). The prior-art agent is on it; no form before that report.

## Added the same day: can the wall-normal share explain it? (Rosa's idea, tested by me)
*Idea:* keep production and frame terms exact, balance them locally against one simple redistribution law, and let the wall-normal stress set the momentum transport.
- **Unequal walls: not by itself.** In plane shear such a balance fixes the anisotropy by production over dissipation alone. Where the two balance, that is one number, whichever wall is near and whatever its stress.
  The share then varies only through a wall-blocking term or through transport, and those are the parts the idea leaves out. (My argument on paper, not judged.)
- **Low Reynolds number: fails its line** ([script](screens/normal_share_low_re.py), [output](screens/normal_share_low_re_output.txt), line first). Plane channel, Re_τ 186 against 2004, y⁺ 10 to 40, simulated values put in.
  The viscosity falls by 0.24 (in −ln); v'²k/ε falls by 0.62, and k²/ε, without the share, by 0.56. The miss is 0.38 with the share and 0.32 without.
- **With the mean shear as the clock instead of k/ε (Rosa's second form): fails too,** in channel and pipe ([script](screens/normal_share_shear_time.py), [output](screens/normal_share_shear_time_output.txt), line first).
  v'² falls by 0.42 (channel) and 0.45 (pipe), −⟨uv⟩ only by 0.19 and 0.21. Assuming a constant v'² does slightly better. Durbin's floor on k/ε changes nothing between y⁺ 10 and 40, as Rosa expected.
  *What it shows:* at low Reynolds number the wall-normal motion weakens about twice as much (in ln) as the stress it carries, in both flows. *Seen after the run, no evidence:* −⟨uv⟩ then goes roughly as v' to the first power.
- **On record already:** Result 65 (Rodi's algebraic model) and Result 66 (v'² as the missing state) are negative across free flows and walls; Result 97 passed on jets with a share and lost the plane wake. The form ν_t ∝ v'²k/ε is Durbin's (1991).
- **Not refuted:** the idea for rotation and curvature, where the exact terms act; time scales other than k/ε and 1/S; a share carried by its own equation. For rotation the ruling stands that terms vanishing in plain shear can't be set from our calibration flows.

## Answers from colleagues and the judge (2026-12-23)
- **E2b, the split** ([Felix](two_wall_split_check.md); log replayed here). My formula holds in a plane gap: continuous, one solution in every scan. It **fails where the stress isn't linear** (annulus, curved channel). Felix's form B mends that:
  split where the stress equals (τ₁|τ₂| + τ₂|τ₁|)/(|τ₁| + |τ₂|). *Decision, withdrawn the same day:* form B as the candidate for the next version. A [second code](screens/two_wall_split_second_code/README.md) shows that ownership by a stress **level** is ill-posed where the stress is flat or not monotonic: in Couette flow a last-digit error hands the gap to one wall (−46% in the velocity difference; a tolerance repairs that),
  and with a body force antisymmetric about mid-gap a stress difference of 10⁻⁹ does the same, where version 1 is smooth (no repair known). It removes one jump and brings others. **E2b is therefore a known flaw of version 1 without an accepted repair.**
  *Being tested:* [rule C](two_wall_split_position.md) (Felix): version 1's zero of stress for opposite signs, the position H|τ₁|/(|τ₁| + |τ₂|) for equal signs. It branches only on the sign of the wall stresses, as version 1 does. A choice, not derived.
  *Outcome of the [second code](screens/two_wall_split_second_code/rule_c/README.md):* where the stress is monotonic it removes version 1's jump (0.5 to 18%) in plane gap, annulus and curved channel. Where a body force makes the stress turn it is sometimes worse than version 1 (several solutions; 39% change with the ratio of two tiny wall stresses).
  **Decision: rule C is kept as the candidate repair for the next version, with those faults declared, and rests until there is one.** It is no version by itself: few rows, no new physics.
  A tie rule belongs to it: a point whose stress equals the level goes to the nearer wall; without it plane Couette flow has no split ([Felix's note](two_wall_split_form_b.md)). The reason for the change is the jump in version 1, not a switch by flow: version 1 asks only for the signs too.
  *To be declared with it:* a choice, not derived (continuity fixes the end points only); the length jumps more at the split (4.5 times at a stress ratio of 20, against 0.66); it breaks in a moving-wall annulus with equal wall stresses and an opposing pressure gradient, which is no row.
- **E4, is transport the missing part?** ([Nadia](carried_wall_pattern.md); output replayed here). **No published model tried shows the pattern, so I drop transport of this kind as the explanation,** as said beforehand. Five forms were read, not every form.
  All fail on evenness: the real length falls by the same share at y⁺ 5 as at 40. Only k-ε comes near, and its damping follows its own k and ε. *Open question from it:* what does the viscous damping depend on?
  *Warning:* SST has the right mean fall and friction 12.6% too high at Re_τ 109; S-A has a very uneven fall and the right friction. So the length's fall is not the target; the rise of S⁺ is.
- **E6, the limits: closed.** The judge upheld all twelve ([Harriet's report](https://github.com/gimbalzero/transition-research/blob/claude/upbeat-ptolemy-prz23u/reports/turbmom_ops/judge/annulus_limits_audit.md)). My part C stands as a spread between channels, but it may not be used against an annulus limit.
- **E5, weaker than written.** At a radius ratio near 0.1 the sources disagree on the inner wall. "5.5% low" there is one source's figure, not a settled one.

- **The pressure gradient ALONE is closed** ([section 6](carried_wall_pattern.md)): with the channels at Re_τ 109 and 150 both halves of a second check fail, by lines committed before the files were opened. The pipe at 181 has the larger gradient and the smaller rise (0.110 against 0.140); at equal gradient the pipe lies 0.026 below the channel at 150 (limit 0.024).
  The margins are small and Iwamoto's channels are one laboratory's. Not closed: the gradient together with something else. *Description only, fitted, nothing may be built on it:* one factor of about 1.47 on the pipe's Re_τ puts pipe and channel on one curve within 0.009.
- **Before that check: my pressure-gradient idea was dead by Nadia's first line, but in substance undecided** ([sections 4 and 5](carried_wall_pattern.md)). At equal pressure gradient in wall units the pipe's shear rises by 0.034 (Re_τ 361, one simulation), the channel's by 0.057; scatter 0.017.
  The kill is fragile: with errors in both flows and an uncertain zero the gradient still fits (Nadia's own check, after the fact). Nor can the data tell a pipe-to-channel ratio of 2 from 1.5: it is 1.9, but 1.2 to 3.0 if both flows are off by the scatter.
  *What stands:* near Re_τ 182 the shear rises clearly more in the pipe than in the channel (0.110 against 0.057), three simulations each against one reference. **The size of the ratio isn't known.** None rises in Couette flow or the flat plate.
- **E5, an independent source** (Iris; [Boersma & Breugem 2011](https://repository.tudelft.nl/file/File_d093ba90-b794-42b5-8904-0638887a5ef2), read by Iris, not by me). At radius ratio 0.1 their inner-to-outer stress ratio is 1.65 and 1.58, at bulk Reynolds numbers of about 4200 and 6300 (inferred: the paper doesn't define its own). Wang et al. have 1.61 and 1.59.
  A third group, [Bagheri's thesis](https://mspace.lib.umanitoba.ca/handle/1993/35719) (Table 3.2, read by me), gives 1.53 from its printed values, 1.56 from its zero of stress, rounding about 2%, at a bulk Reynolds number of 4470 with 64 radial points.
  **So three groups give 1.53 to 1.65, a spread of 8%** *(corrected the same day: I first wrote "within about 3%", from two of them)*. Version 1 gives 1.47 and 1.45 for Wang's cases (Result 40): below all of them, by 4 to 11%. The thin inner cylinder stays a real fault in sign; its size is loose. No uncertainty is stated; two grids agree to about 1%.

## What the missing shear costs in friction (asked by the coordinator)
**Judged: UPHELD WITH LIMITS for the near-wall deficit; "−2 whatever the cut" and "two repairs are needed together" NOT UPHELD** ([report](../judge/friction_split_audit.md)). This section is rewritten to it. The split diagnoses version 1. It is **never a target:** nothing may be aimed at or compensated with these numbers.
Scripts: [mine](screens/low_re_shear_to_friction.py) ([output](screens/low_re_shear_to_friction_output.txt)), [Nadia's, separate code](friction_split_second.md). The channels at Re_τ 109 and 150 are Iwamoto's; the database's terms keep the files out of the repository, so **these channel numbers can't be replayed from it alone** (download: `https://thtlab.jp/DNS/CH12__PG.WL6` and `.WL7`, into `data/sources/kasagi/`).

What may be claimed, in the judge's words:
> (a) With the cut at y+ 30 to 60, version 1's near-wall shear deficit beyond its high-Re error costs about +5 (+-1, source shift only) in C_f at channel 150, more than the whole +3; about +10 at channel 109 and +6 to +7 at pipe 181. At pipe 361 it is not resolved.
> (b) For those cuts the remainder is -1.4 to -2.6. It depends on the cut and on how the outer flow is matched.
> (c) Removing only this near-wall part, with all else unchanged, would leave friction roughly 1 to 2.5% low. Whether the remainder is a constant-stress shape error or a low-Re effect is open.

- **My errors:** I wrote that a repair of one part alone "must" fail and that two repairs belong together, and took the driving-eddy form as proof. It left −2.0% at channel 150, but −0.2% at 109 and −0.6% at pipe 181. Version 1's whole error at high Reynolds number is only −0.1% (channel) and −1.0% (pipe), so much of the remainder appears only at low Reynolds number.
- **So a form that mends only the low-Reynolds-number wall layer is a legitimate candidate.** One mechanism for both facts is a wish, not a finding.
- The second script's root search evaluated a bracket end at Re_τ 188.1, 0.95% from channel row 0, without showing it to the row guard. No value was printed or used. It is being repaired and rerun.

**Damping on a carried quantity: published, no new physics** (prior-art report by Tomas, N0; Jones & Launder's is a function of k²/(νε)). The one such model read here, k-ε, overdoes the fall. Not pursued as our form unless someone brings a new argument for it.
**Luchini's velocity law** also allows a near-wall term in 1/Re_τ alone. With both terms the pipe-to-channel factor lies between 1 and 2, which fits what Nadia found. It describes the velocity, not a cause, and his channel data start at Re_τ 550.

**The thin inner cylinder is a second line of its own.** Question: what is the viscous layer on a cylinder whose radius is 20 wall units? Its form must come from an exact limit (the sublayer on a cylinder is logarithmic in r) or the calibration list, never from an annulus. Owner: Felix, after the note on form B.

**Outcome of the thin-cylinder line, on paper** ([Felix](thin_inner_cylinder.md); [judge](../judge/thin_inner_cylinder.md): **UNSOUND AS WRITTEN**, algebra right, claims too strong; this paragraph is corrected to it). **No form.**
What stands is conditional. *Assumption W:* on a convex cylinder of radius a without pressure gradient there is a range a ≪ r ≪ outer scale, with viscosity unimportant, in which the mean shear depends on neither a, ν nor the outer scale. Then the complete mixing length tends to c r. Version 1 doesn't meet W (it leaves (a/r)^0.287).
W is unproved. Failing it is no refutation and passing it no evidence, so it is **not** a hard requirement. It says nothing about the buffer layer at a radius of 20 to 25 wall units, and the annuli at issue have no such range.
*Withdrawn:* that a limit settles y√τ/ν against y⁺ (the choice behind Result 87's 19 points stays open), and that curvature acts in wall units. The limit doesn't select a form; other data, such as boundary layers along thin cylinders, might, but none are held here.
The line rests; version 1 isn't changed for it.

**Reopened the same evening: a measurement** ([data, readings and limits](../../../data/thin_cylinder_neves1992/README.md); [Felix's check](thin_cylinder_check.md); [judge Noor](../judge/thin_cylinder_reading_audit.md): **UPHELD WITH LIMITS**, this part corrected to the ruling). A simulation of flow along a thin cylinder with no second wall. The only wording that may go to people with ideas, verbatim:

> "In one 1992 simulation of flow along a cylinder (radius 21 and 43 wall units, one wall, stress-free outer edge), the mixing length at equal y+ from 15 to 30 is the same, within about 0.1 to 0.15 in ln, as in a plane channel at Re_tau 182, and probably shorter, by roughly 0.1 to 0.15, than in a channel at high Re_tau. The total stress at y+ 30 is 0.41 and 0.56 of the wall value, mostly because it spreads over a larger area. Which channel is the right partner is open. The eddy viscosity is lower than in the channel."

| ln of the mixing length, mean over y⁺ 15 to 30 | simulation | version 1's formula on the exact stress, same comparison | version 1 minus simulation |
|---|---|---|---|
| (a) against the channel at Re_τ 182: radius 43 / 21 | +0.03 / 0.00 | −0.17 / −0.33 | −0.20 / −0.34 |
| (b) against the channel at Re_τ 5186: radius 43 / 21 | −0.12 / −0.15 | −0.29 / −0.46 | −0.17 / −0.31 |

- **Which channel is the right partner is open, so (a) and (b) always appear together.** Against a channel with the same driving force in wall units, or the same loss of r τ, the cylinder's length is shorter by 0.10 to 0.14 (judge). The data don't choose.
- **Version 1's length is too short at radius 21 by about 0.31 to 0.34,** more than the uncertainty. At radius 43 the gap is marginal and only indicative. This is its formula on the exact stress, not a solve and not a friction result.
- **Use as a test:** only radius 21, a form evaluated on the exact stress and compared like for like, off by clearly more than about 0.2; never the sole ground for discarding a form, never to set or choose one.
- The far-set strength of the two inventors (−0.61 at radius 22) and the driving-eddy form (−0.58 to −0.77) were computed by their examiners; the judge didn't check these numbers.
- **Not shown:** that stress lost and stress spread act differently; that the eddies ignore curvature or the falling stress; any trend between the two radii; anything beyond y⁺ of about 40.
- *Withdrawn (my wording):* "the eddies are not shorter"; "a stress that falls around a cylinder adds nothing to that"; "not shorter" known better than 0.1; "two to three times too much"; version 1's −0.29 and −0.46 set beside (a).
- **No clean second flow is held** ([Nadia's list](fast_falling_stress_held.md), conditions only, no profile opened). The sink flow would fit, but we hold no profiles and every K is a row. Two 2-D bumps with an accelerated stretch are doubtful, because eddies carried in from upstream could mask a shortening. **Decided:** they stay closed. What the judge found missing is the sampling error and the right partner, and a bump gives neither.
- **Decided: no line W5 for round two.** A test that may not discard a form alone can't be a kill line. The examiner may report it beside the lines.

**First ideas** ([Marta](../ideas/wall_layer_marta.md), [Idris](../ideas/wall_layer_idris.md), separately, from the brief alone; not tested). Both arrive at carriers whose strength was set by the stress near y⁺ 51 to 53 and not where they act, which gives an even shortening of the length; and at an average of the shear over a reach for the shape at constant stress.
Two cautions. The agreement is weak evidence: an even shortening of that size asks for a common factor of about 1 − 26/Re_τ, whatever the picture. And both say themselves that the two parts are one idea and not yet one equation. They resemble the driving-eddy form stopped in S-DAMP-4, so the archive is searched before anything is tested.

**Outcome of the examination** ([verdicts and reading](../ideas/wall_layer_exam/verdicts.md)): both forms are dead as written, because they have no value at zero wall stress; the ideas are parked. The control passed every line although we know that it fails in friction, so the lines were too weak to recommend anything. **E4 still has no form.**

**Outcome of round two** (Maya, 2026-12-23; two examiners, codes written apart, the same eight verdicts; `ideas/round_2/exam_result.md` on `claude/idea-round-1`, a5ff2c93). Six laws and two controls: **five of the six forms are dead, no core is dead, one law is not killed.**
The survivor, "the deductible": each transfer of momentum has the size set by the stress where it formed, and loses a fixed amount to viscosity on the way.

| Friction error, % | channel 109 | 150 | pipe 181 | channel 298 | 396 | 643 | pipe 361 | 550 | 1000 |
|---|---|---|---|---|---|---|---|---|---|
| version 1 | +8.3 | +2.9 | +4.6 | 0.0 | 0.0 | +0.4 | held | held | held |
| the deductible | +0.5 | −1.5 | +2.2 | −2.2 | −1.8 | −0.8 | −0.5 | −0.4 | +0.6 |

- **It is the first form here that mends the low end without spoiling the pipes. It isn't confirmed:** every condition where it holds had been looked at. Status: *not killed, not tested.*
- *Speaks against it:* it is too low at 298 and 396, the only flows nobody had looked at, close to the limit; the shear on the flat plate rises by about 0.04 where the data show none (undecided); its floor and its pipe exponent were chosen after sight, and moving the floor by 1.5 either way kills it.
- *Common to all six:* no pipe term derived from the core, and one underived length of 25 to 60 wall units.
- **Judged since: UNSOUND, form closed,** the idea neither supported nor refuted ([report](https://github.com/gimbalzero/transition-research/blob/6b6ad6d/reports/turbmom_ops/judge/deductible_derivation.md)). In a channel it reads the stress at one edge; its effect fades too slowly with Re_τ and causes its own miss on the plates. **E4 again has no form.** What follows for version 2: [one equation](version2_one_equation.md).

**Against one mechanism for both** (Nadia's opinion, 3 to 1): the shape error stays in Couette flow and hardly changes from Re_τ 1000 to 5186, while the low-Reynolds-number response is absent in one and gone in the other. The inventors work from [the neutral brief](../ideas/brief_wall_layer.md) and don't know this.

## What would change my mind
A plain channel at Re_b near 2500 on which version 1 is right while it misses the wide annulus of the same source; or annulus profiles showing the needed length off mainly away from the walls.

## Counted, seen, not checked
- **Count: 14 by me (two for version 1 as control at Re_τ 150 and 5186); Felix 28, Nadia 36 and at most 18 more from a stopped run, then 4.** Mine: Two for "S⁺ unchanged" (channel, pipe). Five for version 1 as control (plain channel at three Reynolds numbers, frictionless-wall gap at two), five for the share (data only: k²/ε and v'²k/ε in the channel, v'²/S in channel and pipe, the floored k/ε in the channel). All solves through the row guard, none near a row.
- **Seen:** Results 25, 32, 40, 43, 50, 87, 89, 92, 93 and their logs, which print version 1's errors on the annulus and Couette-Poiseuille rows. So this page is not blind. Its reasons come from parts A to C and the pages cited, not from those errors.
- **Not checked:** why four rows have no answer; annulus profiles (none held); Iwamoto's friction was recovered through version 1 from a committed percentage, not read at source; a full prior-art search.
