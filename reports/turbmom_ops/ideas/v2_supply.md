# Supply across the layer: what is exact, who has it, and the smallest law

2026-12-22. Paper only, except one gap that is no row (section 10): no profile read, nothing fitted. Exponents checked in [supply_check.py](v2_rival_scripts/supply_check.py) (S1 to S4). By an instruction of the same day, nothing here is argued from the KKH or CPQS rows' values.

## 0. Answer

> **Judged 2026-12-22: unsound as written at 9b1e740; corrected since.** S-A was wrong (section 10). No direction for a new rule comes out of this page, except stress memory at the 8 sign-change rows (section 11).

- **What would ours do that plain gradient diffusion doesn't? Nothing.** Law L below *is* plain gradient diffusion. The coordinator has told me that S-A, k-ω and SST all miss the 15 target rows. They all have such diffusion. So by the test I set in section 6, **L is pointless and is dropped.** SUP-1 needn't run.
  **Note of 2026-12-23 (coordinator):** what I told the author held for the first edition's limits only, and not fully (k-ω passed 2 of 18). Under edition 2 some standard models pass up to 8 of the 16 rows of this family. The reason for dropping L is gone; the study is reopened ([decision, point 8](../b1d/version2_direction.md)).
- **A number to watch, not a criterion** (section 8): in a steady layer without mean shear, the velocity scale should fall as distance^-n with n between 1 and 1.5. k-ω 2006 gives 1.34; standard k-ε and SST fall outside. The range rests on abstracts and quotations.

- **Version 1 fails by form where the stress vanishes.** Its viscosity goes to zero there. Next to a stress-free wall its velocity rises as distance^0.86, where Stratford's argument, supported by a published simulation, gives distance^0.5. No constant repairs that while the
  length is tied to the far wall's stress.
- **The smallest repair is an old model:** Prandtl's one-equation closure with a length set by geometry. It gives the square-root law and a finite viscosity by itself.
- **It can't leave the channel unchanged.** Version 1's factor `τ̂^p` already stands in for supply. Add supply and `τ̂^p` must go, and channel and pipe must be refitted.
- **It should make plane Couette flow worse,** unless rolls are added.
- The standard models already have supply by form.

## 1. The exact terms

    energy:        0 = -uv U' - ε - d/dy( <vk> + <pv> - ν k' )
    shear stress:  0 = -<vv> U' + Π - d/dy( <uvv> + <pu> ) + viscous

- **Where `U' = 0` or `uv = 0`, production is zero, so all dissipation is supplied.** This is exact at the channel's centre, at every interior zero of stress or shear, and in the annulus. The *size* question is only how wide the starved region is.
- Between a zero of stress and a zero of shear, production is *negative*: energy goes to the mean flow.
- Where `U' = 0` but `uv` is not zero, pressure and transport of shear stress must balance alone.

| Place | Published on the size of transport | How I know it |
|---|---|---|
| Channel centre, interior zeros | equals the dissipation | exact, no data needed |
| Channel with one rough wall (no scored row is labelled so; kept as physics only) | "strong diffusional transport of turbulent shear stress and kinetic energy from the rough towards the smooth wall region" | abstract of a paper I take to be Hanjalić & Launder 1972; search summary, authors not shown |
| Stress-free wall | budgets exist (Choi, Lee & Hwang 2021); values not found | search summary |
| Stress changing sign; annulus | nothing found in these searches | - |

Budgets by component for the channel are committed (`wall_budget_dns`); I didn't read them for this page.

## 2. Who has it already

| Model | Supply of energy | Finite viscosity at zero stress | Zero stress apart from zero shear | Short by form |
|---|---|---|---|---|
| S-A | diffusion of its viscosity | yes | no | the offset |
| k-ω | gradient diffusion of `k` | yes | no | the offset |
| SST | the same, with a wall-side blend | yes | no | the offset |
| Stress models | triple correlations modelled as gradients | yes | **yes** | nothing here; their faults are elsewhere |
| **Version 1** | **none** | **no** | no | all three |

So in supply the eddy-viscosity yardsticks fall short by *constant* only, if at all.

**Version 1 in detail (S3, S4).** `ν_t = l√τ` with `l` proportional to `τ̂^p`, p = 0.639, so `ν_t` goes as `τ^1.14`.
- *At an interior zero:* viscosity zero, and shear grows as `τ^-0.14`. Both are wrong: smooth averages need a finite viscosity (D77 found this for the centre).
- *At a stress-free wall:* that wall "owns nothing", so `l` doesn't know it is there. The velocity exponent is 1.5 - p = 0.86. Taking p to 1 would give 0.5 there. That it would spoil the channel is my assertion, not shown.

## 3. The smallest law

**Law L.** Keep version 1's damping, but replace its local stress by a transported velocity `q`:

    ν_t = l q
    0 = ν_t U'² - q³/l + d/dy[ (ν + ν_t/σ) d(q²)/dy ]        (with r in pipe and annulus)
    l = κ D (d₁^-m + d₂^-m)^(-1/m)                            (d₁, d₂: distances to the two walls)

- **No wall-side switch:** both walls enter alike. Owner, stress split and mid-gap jump disappear.
- **Unchanged where supply vanishes:** at constant stress `q² = τ` solves it exactly, so the log law and κ stay.
- **Constants:** κ, A, σ, m. Out: p, and q (the pipe's radius exponent) as a *prediction*. The damping exponent and the free-edge constant stay.

**It must change the channel (short argument).** Near a zero of stress the channel's centre looks to a local law like any other zero. A law that keeps version 1 bit for bit in the channel keeps zero viscosity at that zero too. The way out used before, transporting only the departure from version 1
(candidate C2), has "no departure" as an exact solution in every straight flow, so it does nothing here.
So supply with version 1 untouched is impossible in this form.

**Exact limits, as constraints**

| Limit | What L gives | Known | Use |
|---|---|---|---|
| Steady shear-free layer, `l = βy` | `q` as `y^-n` with `σ = 6n²β²` (S1) | n between 1 and 1.5 in grid experiments, 1.35 in a simulation (Briggs et al. 1996, search summary) | ties σ to β. With β = κ = 0.4: σ 0.96 to 2.2. β isn't known, so this gives the **order of σ, not its value** |
| Stress-free wall | square-root law for any `σ > 1.5κ²`; `q = a√τ`, `a^-4 = 1 - 1.5κ²/σ` (S2) | Stratford's law | form satisfied; its slope is left unused, since the measured one comes from rows |
| Shear-free wall with no shear anywhere | dies away toward the wall as `y^+n`, same relation | - | consistency |

**Can the calibration list fix σ?** Perhaps not. In channel and pipe, σ and m both act in the core and can trade off. Earlier work here found drag almost blind to core mixing. The profile near the centre is the only strong handle. If σ stays loose, L has a constant that nothing allowed can set.

**What L doesn't do**
- *The offset* between zero stress and zero shear. It needs transport of the shear stress itself: one more equation or term.
- *Rolls.*
- *Couette flow (argument):* there `q² = τ` exactly, so supply does nothing, while the new `l` is shorter at the centre than version 1's (at most half for m = 1). Drag falls, the wrong way by ledger L9.

## 4. Rows it would reach

| Rows | Effect |
|---|---|
| Couette-Poiseuille, stress-free wall 7, sign change 8 | **the target:** 15. The offset is missing in the 8 |
| Annulus | 12: reached. Stress split replaced |
| Channel 5, pipe 12 | changed; to be refitted. **Must not get worse** |
| Open channel 6 | changed; the free surface needs a rule for `d₂` |
| Plane Couette 6, Corenflos one-signed 2 or 3 | **likely worse** |
| Supersonic 7, sink flow 6 | changed through the channel's refit |
| Rotation, curvature | the channel's change only; no new response |
| Free shear 5 | should stay as they are, but `q` transport would change them: open |
| Rough | no form |

**No row can be guaranteed unchanged.** Only the log layer is.

## 5. Published work, and one test

**Closest:** Prandtl 1945; Wolfshtein 1969 (energy equation with a prescribed length). **In this repository:** D52 is nearly the same law and closed negative: in the Couette core it can't give the measured balance of production and dissipation. L uses another
dissipation, so D52's proof doesn't carry over word for word, but at constant stress L has the same single-minded answer. **Novelty: none (N0)** for the law. Not found, one search: the exponent argument against version 1.

**Test SUP-1 (not written, not run).** Fit κ, A, m, σ once on two committed smooth-channel profiles, Re_τ 550 and 2000. The channel is on the calibration list, but both lie at Reynolds numbers of rows, so all channel rows then count as calibration. Then predict, with nothing changed:

| Line | Fails if |
|---|---|
| U1 fit | the fitted channel's bulk velocity is off by more than 0.5% at either |
| U2 σ is determined | σ can move by ±50%, others refitted, with the fit error rising by less than half |
| U3 pipe, no radius exponent | bulk velocity off by more than 1% at two pipe Reynolds numbers that aren't rows |
| U4 annulus | ratio of the two walls' friction velocities off by more than 3% at either radius ratio of Wang et al. 2026 (not rows) |

- **Killed** if U1, U3 or U4 fails. If only U2 fails, σ is declared *chosen* or L stops; that is the judge's call.
- *Beside it, no line:* version 1 on the same cases, and plane Couette at a Reynolds number that isn't a row, to see how much is lost.
- **Weakness:** none of these has a stress-free wall. U4 is the nearest off-row case with unequal walls that I know in the repository.
- **Cost:** a small boundary-value solver and minutes of computing; not timed. Screens: about 6 for L, 6 for version 1.
- **Odds:** U1 60%, U2 35%, U3 40%, U4 45%. U1, U3 and U4 together: about 15%.

## 6. My advice

*Settled since: the yardsticks fail too (told by the coordinator, scores not seen by me). So point 1 below says stop.*

Don't build L as version 2 on its own. It trades Couette rows for Couette-Poiseuille rows and lands on a model class the yardsticks already represent. Two cheaper steps come first:
1. **Look at the yardsticks' published scores on these 15 rows, once the coordinator may.** They have supply by form. If they pass where version 1 fails, supply is the missing piece. If they fail too, it isn't, and L is pointless. *This costs nothing and decides more than SUP-1.*
2. Only then SUP-1.

## 7. Disclosures

- **Exposure:** I now know that the three yardsticks miss the 15 rows. No size or value was given.
- Not checked: that version 1 misses the 15 rows; every flow effect in section 4 is argument.
- Seen: old Couette drag errors of version 1's rule and k-ω, in D52's text. Not used for a line or a constant; the direction for Couette uses ledger L9 and the form alone.
- Coleman et al. 2017 supports the square-root law and is also the source of the CPQS rows. I use its published conclusion about the form, not its values. The judge should rule whether that respects the instruction.
- The other helper's new pages were not read.

## 8. What supply needs beyond gradient diffusion

**The number.** Turbulence made in a plane and spreading without mean shear. Velocity scale `y^-n`, length `y`; no production, no wall. Exponents from each model's own equations, with published constants from memory ([shearfree.py](v2_rival_scripts/shearfree.py)):

| | n |
|---|---|
| Grid experiments; simulation (Briggs et al. 1996, abstract; section 11) | 1 to 1.5; 1.35 |
| k-ω 2006 | **1.34** |
| standard k-ε | 2.49 |
| SST away from walls | about 16: it hardly spreads at all |
| Law L | not predicted: its length isn't defined without walls |
| Version 1 | no turbulence at all |

**Condition S:** *1 ≤ n ≤ 1.5, from the rule's own equations, with no length put in by hand.* It uses no row and no wall. It is necessary, not sufficient. Of the models in the table only k-ω 2006 meets it. SST's 16 comes from a near-cancellation and is very sensitive to its constants. *Not usable as a criterion yet:* the range rests on abstracts and quotations. (An S-A value stood here; it wasn't a decay exponent and is removed.)

**What plain diffusion of one scalar can't do, by form**

| Missing | Exact reason | Who has it |
|---|---|---|
| Stress where the shear is zero, and the reverse | `uv = -ν_t U'` ties the zeros together. The stress equation has its own transport | stress models |
| Negative production | the energy is returned to the mean flow only between those two zeros | stress models |
| Supply by pressure | the pressure term isn't a gradient of anything local. Its size here: not found | none as a non-local term; models merge it with turbulent transport |
| Two populations | arriving eddies are large and carry little stress; local ones are small and carry it. One energy and one length can't tell them apart | multi-scale models; one such form failed in this repository on the Couette core (backlog I19) |

The first two matter only in the 8 sign-change rows, not at a stress-free wall. The last is my best guess for what all four rules share: they give arriving turbulence the same stress per energy as home-made turbulence. **It is a guess, not derived.** *(Tested in section 11 and withdrawn.)*

**Where that leaves supply.** I have no law to offer that does more than the yardsticks. The next honest step isn't a law but a diagnosis: *which way* do the yardsticks miss, too much or too little friction on the driven wall and on the weak wall? That separates "too much supply" from "too little", and "wrong stress per energy" from both. It needs the scores, so it is
the coordinator's to do. Odds that a one-scalar supply law passes most of the 15 rows: under 5%.

## 10. Stress models: Stratford's square root and the log law from one set of constants

> **Corrected 2026-12-22 on the judge's report.** S-A was wrong: I used its near-wall shear correction where it has died out. The `k·l` "yes" was existence only. Condition R is probably known already.

(There is no section 9; the number was given by the coordinator.) Algebra in [squareroot.py](v2_rival_scripts/squareroot.py) (Q1 to Q5). No row solved; the SSG/LRR-ω score isn't needed.

**What decides is the length equation, not the stresses.** Next to a stress-free wall, with `τ = p'd` and viscosity left out, Stratford's layer has stresses and `k` proportional to `d`, length to `d`, shear to `d^-1/2`. Any model with constant ratios `uv/k`, `vv/k` allows that *scaling*.
Whether a *solution* exists is another matter, and depends on two balances:
- energy: supply is always positive here, so production must be **less** than dissipation;
- scale equation `ψ/k (c₁P - c₂ε)` + diffusion, `ψ = k^p l^q`: without enough diffusion of `ψ` it demands production **greater** than dissipation, by `c₂/c₁`.

Both can hold only if, with `r = p + q`, `Y = ν_t k/(ε d²)` and diffusion numbers `s_k`, `s_ψ`:

    c₂ - c₁ = Y [ r(r + ½)/s_ψ - 1.5 c₁/s_k ],   Y > 0
    log law:  c₂ - c₁ = q² Y_log/s_ψ,            Y_log > 0      (so c₂ > c₁)

**Condition R:** `r(r + ½)/s_ψ > 1.5 c₁/s_k`, and `P > 0` in the layer. It is necessary for a solution to exist. It doesn't say that a flow would approach it.

| Scale variable | r | Square-root layer? |
|---|---|---|
| ω: k-ω 2006, SSG/LRR-ω near walls | -½ | **no:** its diffusion is exactly zero there |
| ε: k-ε, elliptic stress model | ½ | **no:** diffusion about five times too weak or more |
| S-A (own equation) | - | **not exactly, but only just:** destruction reaches 6.495, diffusion is 6.599 |
| `k·l` type | 2 | **exists on paper only:** not approached from its ends (Q5) |
| Law L, prescribed length | - | yes |

**So ω and ε equations of this form have no exact square-root layer.** Where none exists, supply from the strong side takes over near the wall in a long layer. The velocity then goes as `d^0.75` for k-ω 2006, `d^0.74` for SSG/LRR-ω and `d^0.51` for S-A.

**In a full gap, with viscosity** ([stressfree_gap.py](v2_rival_scripts/stressfree_gap.py); my own solver, terms as in `src/turbmom/b1d.py`; it reproduces the judge's table). Zero stress at one smooth wall, gap `H` in `ν/u_p`. Local exponent, 0.5 for a square root; 400 and 800 cells agree to 0.007:

| y/H | 0.001 | 0.01 | 0.1 | 0.2 |
|---|---|---|---|---|
| S-A, H = 10⁶ | 0.546 | 0.555 | 0.602 | 0.891 |
| k-ω 2006, H = 10⁶ | 0.747 | 0.771 | 0.993 | 1.234 |
| S-A, H = 10³ | 2.00 (viscous) | 0.37 | 0.61 | 0.89 |
| k-ω 2006, H = 10³ | 1.82 (viscous) | 0.46 | 0.96 | 1.22 |

- **S-A looks like a square root** with a slowly drifting slope. **k-ω never does.** Its 0.75 shows only close to the wall of a long gap.
- **Coleman et al. 2017 stand for S-A.** They write that "models of the classical type will naturally satisfy Stratford scaling and produce square-root layers". For k-ω a conflict is left only if they mean solutions and not scaling.
- **S-A comes close and still misses these rows** (told by the coordinator). So a missing square-root layer isn't shown to be the standard models' fault.

**The `k·l` layer isn't approached (Q5).** Small departures from it go as `d^s` with s = +4.39, -1.96, -3.44, -7.49. Two conditions at each end need two of each sign. The judge also solved it over four decades: it leaves the square root, and a 2% change at the outer end removes it (that solve isn't committed). Also, a wall term folded into a constant `c₂` would differ between the two layers. Tested for this one set of constants.

**What the near-wall limit adds.** With no wall stress the units are `u_p = (ν p')^{1/3}` and `ν/u_p`, and the velocity starts as `½(y⁻)²`.
- It gives the additive constant, not the exponent, and one condition on form: near-wall damping mustn't use the wall's `u_τ`, which is zero there. Damping on the local stress gives a finite answer. The elliptic model's length and the ω wall value contain no `u_τ` either.
- So `u⁺ = f(y⁺)` can't hold as the wall stress goes to zero. A rule built on it fails there.

**Withdrawn as a direction:** stresses with a `k·l`-type length equation.

**Prior art.** Huang & Bradshaw 1995 and Catris & Aupoix 1999/2000 put conditions of this kind on length equations (the judge read abstracts only). The no-go for ω and ε is also in Rao & Hassan 1996 and, as cited by Knopp et al. 2023, Durbin & Reif 2001, problem 6.14.

*From memory:* the constants of k-ε and `k·l` (the judge found the others in the repository), and the form of the `k·l` equation.

## 11. Stress carried by arriving turbulence: derived, and my guess in section 8 was wrong

**From the stress equations with transport kept.** Pressure terms in the simplest form (return `C1`, rapid `C2`), `x = P/ε`, `a = -uv/k`, `b = vv/k`. Arriving turbulence makes up the share `1 - x` and carries `a_s`, `b_s`. The balances of `uv` and `vv` give ([arriving.py](v2_rival_scripts/arriving.py)):

    C1 a² - a_s (1 - x) a - (1 - C2) b x = 0          C1 b = (2/3)(C1 - 1 + C2 x) + b_s (1 - x)

| P/ε | arrives without stress | with home-made stress | with opposite stress | eddy viscosity, `a₁√x` |
|---|---|---|---|---|
| 0.75 | 0.30 | 0.32 | 0.28 | 0.29 |
| 0.5 | 0.25 | 0.30 | 0.21 | 0.24 |
| 0.25 | 0.18 | 0.26 | 0.12 | 0.17 |
| 0.05 | 0.08 | 0.21 | 0.03 | 0.08 |

(C1 = 1.8, C2 = 0.6, from memory; `a₁ = 0.34` at P = ε.)

- **Withdrawn:** that the standard models give arriving turbulence the same stress per energy as home-made. They don't. A viscosity `k²/ε` or `k/ω` lowers it as `√(P/ε)`, within 6% of the stress equations when the arrivals carry no stress **and have the home-made `vv/k` of 0.52**. If they arrive with `vv/k` = 1 it is 18 to 21% too low at P/ε of 0.25 and below, and up to 32% with C1 = 1.5, C2 = 0.4. (S-A has no energy to compare.)
- **What the stress equations add is memory of the stress:** where there is no shear, `a = a_s/C1`, 0.56 of what arrives, with its sign (0.67 at C1 = 1.5, 0.33 at C1 = 3). This is the offset between zero stress and zero shear. An eddy viscosity gives zero there.
- **Size:** it matters where production is under about half of the dissipation, so near the zeros only.
- `vv/k` hardly changes (0.52 to 0.58): no new effect.
- *Assumed:* the two pressure constants, local homogeneous pressure, and that supply of `uv` has a definite ratio to supply of `k`. In Stratford's layer that ratio is `a` itself, by similarity, so section 10 is unchanged.

**What is left of supply: stress memory only,** at the 8 sign-change rows. Eddy viscosities lack it, stress models have it. *Judged sound with limits, as a statement about form.* The square-root fault is withdrawn: S-A has the layer in practice, and k-ω doesn't (section 10).

**The decay number, sources now opened.**
- *Briggs et al. 1996, abstract read at the journal:* a forced simulation gives 1.35; two-equation models 1.25 to 2.5; grid experiments 1 (Hannoun et al. 1989) to 1.5 (Nokes 1988). My 1.34 for k-ω 2006 and 2.49 for k-ε fall inside their range for models.
- *Eidelman et al. 2002, passage read:* they cite Hopfinger & Toly 1976 for energy falling as distance^-2 (n = 1), and give a length of about 0.12 times the distance.
- *Matinpour et al. 2020, passages read:* the same law, with a warning that circulation in the box changes the decay.
- **Status:** 1.35 is a *simulated* value at low Reynolds number (58 on the Taylor scale). 1 to 1.5 is *measured* by others and quoted by Briggs; I haven't opened those papers. The spread is real, so the condition should stay a range.

## 12. Published k-times-length models

Stopped on the coordinator's word; the longer version is in commit df7028d, algebra in [kl_models.py](v2_rival_scripts/kl_models.py).
- **Read:** k-kL-MEAH2015, KSKL and Mellor-Yamada `q²l` have no square-root layer with their published constants. A stress model on kL exists (Abdol-Hamid 2018). Knopp et al. 2023 add a half-power term to SSG/LRR-ω, switched off where the wall stress isn't positive. So stress transport with a repaired length equation is published, not ours.
- **An option, not built** (coordinator's decision): a plain equation for `1/l`, to be used only if a route needs a length equation. It can satisfy decay in time, homogeneous shear, log law, shear-free decay and the square-root layer at once.
  - *The test is thin.* Given the other four, its layer exists exactly when `2n² > 1 + n`, so for any shear-free exponent n above 1. My scan started at 1.05. At n = 1, a measured value quoted in section 11, 0 of 9 sets pass. This is a consistency check, not a prediction.
  - *A family, not a point.* All 36 sets pass for `k^p l^q` with q = -½, p -0.66 to -0.26; q = -1, p -0.83 to -0.51 and -0.21 to 0.01; q = -2, p -1.16 to -1.01 and -0.42 to 0.27. `1/l` sits near an edge and nothing selects it. Its `c₁` runs from -0.10 to 0.21.
  - *In its favour:* the layer is approached from both ends in all 36 sets, though slowly (slowest exponent 0.05 to 0.55).
  - *In a full gap without viscosity* the local exponent is 0.51, 0.54, 0.66, 0.83 at y/H = 0.001, 0.01, 0.1, 0.2 (one set of constants). S-A gives 0.55, 0.56, 0.60, 0.89. Over the outer 1 to 10% it is no closer to a square root than S-A.
  - *Prior art:* a member (m = 0, n = -1) of the family `k^m l^n` of Umlauf & Burchard 2003, by the prior-art check; that paper wasn't read.
  - Script: the second part of [stressfree_gap.py](v2_rival_scripts/stressfree_gap.py).
