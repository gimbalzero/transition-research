# Supply across the layer: what is exact, who has it, and the smallest law

2026-12-22. Paper only: no flow solved, no profile read, nothing fitted. Exponents checked in [supply_check.py](v2_rival_scripts/supply_check.py) (S1 to S4). By an instruction of the same day, nothing here is argued from the KKH or CPQS rows' values.

## 0. Answer

- **What would ours do that plain gradient diffusion doesn't? Nothing.** Law L below *is* plain gradient diffusion. The coordinator has told me that S-A, k-ω and SST all miss the 15 target rows. They all have such diffusion. So by the test I set in section 6, **L is pointless and is dropped.** SUP-1 needn't run.
- **Necessary condition with a number** (section 8): in a steady layer without mean shear, the velocity scale must fall as distance^-n with n between 1 and 1.5. k-ω 2006 meets it (1.34); standard k-ε, SST and S-A don't. Meeting it isn't enough, since k-ω misses the rows too.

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
- *At a stress-free wall:* that wall "owns nothing", so `l` doesn't know it is there. The velocity exponent is 1.5 - p = 0.86. Taking p to 1 would give 0.5 there but spoil the channel.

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
| S-A | 0.62, with a length set to `y` by hand: without a wall it only diffuses and loses nothing |
| Law L | not predicted: its length isn't defined without walls |
| Version 1 | no turbulence at all |

**Condition S:** *1 ≤ n ≤ 1.5, from the rule's own equations, with no length put in by hand.* It uses no row and no wall. It is necessary, not sufficient. Of the models in the table only k-ω 2006 meets it.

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

> **Added 2026-12-22, text below unchanged; see section 12.** (a) The no-go for ω and ε is **already published**. (b) Condition R also needs `P > 0` in the layer, not stated below. (c) The `k·l` "yes" is **withdrawn** for a plain equation: it can't also give decay in time and growing homogeneous shear.

(There is no section 9; the number was given by the coordinator.) Algebra in [squareroot.py](v2_rival_scripts/squareroot.py) (Q1 to Q4). No flow solved; the SSG/LRR-ω score isn't needed.

**What decides is the length equation, not the stresses.** Next to a stress-free wall, with `τ = p'd` and viscosity left out, Stratford's layer has stresses and `k` proportional to `d`, length to `d`, shear to `d^-1/2`. Any model with constant ratios `uv/k`, `vv/k` allows that *scaling*.
Whether a *solution* exists is another matter, and depends on two balances:
- energy: supply is always positive here, so production must be **less** than dissipation;
- scale equation `ψ/k (c₁P - c₂ε)` + diffusion, `ψ = k^p l^q`: without enough diffusion of `ψ` it demands production **greater** than dissipation, by `c₂/c₁`.

Both can hold only if, with `r = p + q`, `Y = ν_t k/(ε d²)` and diffusion numbers `s_k`, `s_ψ`:

    c₂ - c₁ = Y [ r(r + ½)/s_ψ - 1.5 c₁/s_k ],   Y > 0
    log law:  c₂ - c₁ = q² Y_log/s_ψ,            Y_log > 0      (so c₂ > c₁)

**Condition R:** `r(r + ½)/s_ψ > 1.5 c₁/s_k`. With it, one set of constants gives both laws.

| Scale variable | r | Square-root layer? |
|---|---|---|
| ω: k-ω 2006, SSG/LRR-ω near walls | -½ | **no:** its diffusion is exactly zero there |
| ε: k-ε, elliptic stress model | ½ | **no:** diffusion about five times too weak or more |
| S-A (own equation) | - | **no:** its source is positive for every shear |
| `k·l` type | 2 | **yes** by form, if `c₂` is set by the log law |
| Law L, prescribed length | - | yes |

**So the published stress models don't have it, by this argument.** Separating zero stress from zero shear doesn't help: that is another fault. Where no such layer exists, supply from the strong side takes over near the wall. The velocity then goes as `d^0.75` for k-ω 2006, `d^0.74` for SSG/LRR-ω and `d^1` for S-A, against `d^0.5`.

**This conflicts with a published sentence.** Coleman et al. 2017 write that "models of the classical type will naturally satisfy Stratford scaling and produce square-root layers", S-A with inaccurate constants. They show no derivation in the text I searched. Either they mean the scaling, or a finite range at their Reynolds numbers, or I am wrong.
**I can't settle it on paper; the judge should check Q1 to Q4 first.** My result is for the limit of a long layer, far from viscosity and from the other wall.

**What the near-wall limit adds.** With no wall stress the units are `u_p = (ν p')^{1/3}` and `ν/u_p`, and the velocity starts as `½(y⁻)²`.
- It gives the additive constant, not the exponent, and one condition on form: near-wall damping mustn't use the wall's `u_τ`, which is zero there. Damping on the local stress gives a finite answer. The elliptic model's length and the ω wall value contain no `u_τ` either.
- So `u⁺ = f(y⁺)` can't hold as the wall stress goes to zero. A rule built on it fails there.

**Could it be built?** Stresses from a published pressure model with a `k·l`-type length equation. Such length equations exist (Rotta; Mellor & Yamada), but the ones I remember need a wall-distance term for the log law. Constants: `c₂` from the log law, `c₁` and `s_ψ` free, to be fitted on homogeneous shear, the shear-free layer (condition S) and channel. *Whether conditions R and S can
hold together isn't checked.*

**What it could reach:** the 7 rows with a stress-free wall by form; the 8 sign-change rows only through the stress equations. Rotation, rolls and roughness get nothing. **Odds:** that both conditions can be met with one set, 50%; that this passes most of the 15 rows at our limits, about 5%. The rows score the *driven* wall in the 7 cases, and the weak side may matter
little there. That last point is a reason not to choose this class for these rows alone.

*From memory:* the constants of all models except the elliptic one, and the form of the `k·l` equation.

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

- **Withdrawn:** that the standard models give arriving turbulence the same stress per energy as home-made. They don't. A viscosity `k²/ε` or `k/ω` lowers it as `√(P/ε)`, within 6% of the stress equations when the arrivals carry no stress. (S-A has no energy to compare.)
- **What the stress equations add is memory of the stress:** where there is no shear, `a = a_s/C1`, about 0.56 of what arrives, with its sign. This is the offset between zero stress and zero shear. An eddy viscosity gives zero there.
- **Size:** it matters where production is under about half of the dissipation, so near the zeros only.
- `vv/k` hardly changes (0.52 to 0.58): no new effect.
- *Assumed:* the two pressure constants, local homogeneous pressure, and that supply of `uv` has a definite ratio to supply of `k`. In Stratford's layer that ratio is `a` itself, by similarity, so section 10 is unchanged.

**So supply has two derived faults in the standard models, not three:** no stress memory (eddy viscosities; 8 rows), and no true square-root layer (all by section 10, if it survives the judge; 7 rows). I know of no form that cures both except stress transport with a `k·l`-type length.

**The decay number, sources now opened.**
- *Briggs et al. 1996, abstract read at the journal:* a forced simulation gives 1.35; two-equation models 1.25 to 2.5; grid experiments 1 (Hannoun et al. 1989) to 1.5 (Nokes 1988). My 1.34 for k-ω 2006 and 2.49 for k-ε fall inside their range for models.
- *Eidelman et al. 2002, passage read:* they cite Hopfinger & Toly 1976 for energy falling as distance^-2 (n = 1), and give a length of about 0.12 times the distance.
- *Matinpour et al. 2020, passages read:* the same law, with a warning that circulation in the box changes the decay.
- **Status:** 1.35 is a *simulated* value at low Reynolds number (58 on the Taylor scale). 1 to 1.5 is *measured* by others and quoted by Briggs; I haven't opened those papers. The spread is real, so the condition should stay a range.

## 12. Published k-times-length models in my own conditions

Constants from the sources, algebra in [kl_models.py](v2_rival_scripts/kl_models.py). No flow solved.

**No published model I checked has both cures in my conditions. One claims both: Knopp et al. 2023, a modified SSG/LRR-ω.** It is the next comparison, and the idea of combining the two is theirs, not ours.

| Model | Stress memory | Square-root layer | Shear-free decay (1 to 1.5) | Rotation, rolls, roughness |
|---|---|---|---|---|
| k-kL-MEAH2015 (NASA page) | no | **no** | 3.8, fails | nothing |
| KSKL, `√k·L` (Menter & Egorov; constants from our prior-art report) | no | **no** | 2.8, fails | nothing |
| Mellor-Yamada `q²l` (constants in Kantha 2004) | depends on level | **no** | 1.9 with wall term, 1.4 without | not checked |
| Kantha 2004, general `q^m l^n` | algebraic | **no:** it is the ε equation rewritten | 1, by calibration | nothing in the parts read |
| RSM-kL (Abdol-Hamid 2018) | yes | **no**, if its kL equation is as above | as k-kL, not computed | rotation through exact production; rolls and roughness nothing |
| SSG/LRR-ω with Knopp's term | yes | **claimed**, see below | not checked | as RSM-kL |

- **Why the first three fail.** They pass the diffusion half of condition R, but not `c₂ > c₁`: 0.79 against 1.2, 0.18 against 0.8, 1.0 against 1.8. Their log law comes from an extra term (von Kármán length or wall distance). In the square-root layer that term is too weak, and the source is positive for every length. The limiter changes nothing.
- **Knopp's term** multiplies ω production by `1 + C`. It is on only between blending functions, needs the boundary-layer edge, and is **switched off where the wall stress isn't positive**, so as published it does nothing at our stress-free wall. By my energy balance `C` must exceed 0.5; they derive 0.5 without supply of energy and use 0.335 after calibration.
- **Not evaluated:** Rotta's own constants (not found); Maduta & Jakirlić (search summary: ω of the homogeneous dissipation plus a von Kármán length, no square-root claim seen); Eisfeld & Rumsey's length correction (no square-root claim seen).

**Section 10's no-go is not new.** Rao & Hassan 1996 state it for k-ω and k-ε, and Knopp et al. cite Durbin & Reif 2001, problem 6.14. That supports section 10 against the sentence in Coleman et al. 2017. The judge should know.

**A correction to section 10, from reading Kantha.** Two more flows bind the same constants: decay in time (`k ~ t^-m`) and homogeneous shear, where production exceeds dissipation. For `ψ = k^p l^q` they give `c₂ = p + q/2 - q/m`, and `c₁` between `c₂` and `p + q/2`. With `q > 0` this means `c₂ < c₁`, so **no plain `k·l` equation has a log law**. That is why the published ones all carry an extra term.

**What is left is `q < 0` with little `k` in it.** I asked five flows at once: decay in time, homogeneous shear, log law, shear-free decay, square-root layer. With `q = -1`, over 36 textbook combinations of the measured numbers:

| ψ | 1/(k·l) | k^-½/l | k^-¼/l | **1/l** | k^0.1/l | ω | ε |
|---|---|---|---|---|---|---|---|
| combinations that work | 0 | 24 | 24 | **36** | 0 | 0 | 0 |

An equation for `1/l` with plain gradient diffusion passes all five with its four ordinary constants. Its `c₁` comes out near zero: shear doesn't act on the length, which is Tennekes' argument (quoted by Kantha).
- **This is form, not evidence:** the constants are set by four of the flows, and the fifth only had to exist.
- `1/l` sits at the edge of the window, and production vanishes in the layer at decay exponent 1.
- *From memory:* `m` = 1 to 1.4 and production over dissipation = 1.4 to 1.8. *Not checked:* near-wall behaviour, turbulent edges, stability, other `q < 0`.
- **It may well be published.** Catris & Aupoix 2000 calibrate length equations on this kind of condition; I couldn't get the paper. It should be read before anybody calls `1/l` ours.
