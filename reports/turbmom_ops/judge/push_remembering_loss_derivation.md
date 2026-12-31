# JUDGE REPORT, mode DERIVATION: `push/remembering-loss/page.md` at 1c1cc300 (Kunegund, 27 December 2026)

# VERDICT: SOUND WITH LIMITS
**The main finding is right and wider than claimed: on paths the exact answer passes R(t) from age zero wherever the exchange takes more than strangers' pushes bring.** So the cap is no exact limit on paths, and the working form with cap loses the exact start there. **But the label ceiling can't do the cap's first job, possible averages.** Form 2 as printed misses part of the turning. Test B's proof and the strain sentence need repair.

## Rulings
**1. The ceiling: SOUND [decides].** By hand, before reading their steps. W(a,t) = velocity of the fluid marked at place a at time s; W_k = its wave k in labels, part across k(t); average over all labels and draws; un-nudged paths.
- *C R(s)^-1 C^H <= Q is exact* (Schwarz) for **any** start, not only Gaussian, with main flow, viscosity, stirring.
- *Slopes:* at age zero label is place, carrying drops out, and slow pressure is a gradient along k. So C' = L R and Q' = L R + R L^H for any start; viscosity and fast pressure sit in L. By place R' = L R + R L^H + X. Pushes from strangers (white in time) add F to Q' and R'. A force with a memory adds to C' too.
- *Hence C R^-1 C^H - R(t) = -(X + F) a + O(a²).* **Neither a steady state nor a main flow is needed.** The page's road through "L R + R L^H = -X" is narrower: in uniform shear the waves drift, and at a followed wave R' isn't zero in a steady flow. Its result -X a holds without that step.
- *Own exact draws* (`ceil2.py`: two-dimensional flow, 80 waves, no main flow, 20 by 20 marked particles, energy by component across k):

| ring of waves, C²/(R(s)R(t)) at age | .01 | .04 | .10 | .30 | (X+F)/R |
|---|---|---|---|---|---|
| fed by a linear operator, steady | **1.0064** ± .0004 | **1.012** ± .002 | .961 | .46 | -.75 |
| decaying, nothing feeds | **1.0054** ± .0003 | **1.011** ± .001 | .972 | .55 | -.63 |
| stirred by white pushes, steady | .9945 | .961 | .825 | .24 | +.38 |

  Against Q the same ratio never passes 1.0000. At fixed places it never passes 1.
- *Limit:* Q bounds C, not G. The nudged answer times R(s) equals C only from a Gaussian start at s. **In a settled flow neither ceiling is exact for G R G^H**, though the first slope, L, still is. The page says the first half only.

**2. What follows for our cap [decides].**
- *It spoils the start:* yes. The capped slope is L + m with m R + R m = X + F (where that takes in every direction); for one number L + (X+F)/2R. In a steady fed swirl the growth by the main flow is cut to nothing. This is an error at first power of age, two before S t³.
- *Size, by hand:* x = |X+F|/R, s the strength of forgetting (energy 1 - s a²). Overshoot at most x²/4s in energy, x²/8s in the answer, over ages up to x/s; the cut stays in the answer afterwards. With x = sqrt(s): 25%, 12%. In my fed box: 1.2% in energy. So small when a swirl is fed slowly against its forgetting, not small when both are alike.
- *Contradiction with earlier findings?* No, but two words were too wide.
  - "Idle in round stirred flow" **stands** for pushes from strangers. It fails for a round flow held by a force proportional to the swirl, and in decay.
  - "Idle at first order in a weak gradient on a round steady state" **stands**: the overshoot is second order in S if viscosity or pushes leave room.
  - "Cap needed for possible averages" (Sigrun; round start in shear) **stands**.
  - "It acts from birth" in every direction living on production was already judged for form 1b (its finding 5). New is that the *exact* answer goes past it.
- *What was the cap for?* First: possible averages **in the exchange**, which counts energy by place. Then, as a side effect, a bound on the answer. **The label ceiling can't serve the first.** Proof: at Sigrun's start the uncapped answer is exact at the order that matters, so it already meets the label ceiling; the averages still go negative at t^4. Nor does it serve the second while Q is unsolved. In form 3 G R G^H <= Q holds by construction, so it stops nothing.
- *So "the wrong energy" is right for the exact answer and wrong for the cap's task.*
- **Words that change** in `push_paths_to_places_derivation.md`, 8:
  - Row "viscosity in a fed swirl's memory", 1c with cap and next form with cap: "kept" -> **"kept only where the cap is idle"**.
  - Row "linear motion": add **"with the exchange off"**.
  - New row, "first slope of the answer on paths, C' = L R": **next form kept; 1c with cap and next form with cap broken wherever exchange plus pushes take energy; A broken**.
  - After "breaks fewer than A or 1c": **"Still so after the row on the first slope. But its lead over 1c is S t³ and sudden addition, and both are lost where the cap acts."**
  - The cap's sentence: add **"On paths it isn't merely unproved: the exact answer breaks it at small age wherever the exchange takes more than strangers bring."**
- *Stand:* the no-cap failures, "none found with cap", 43% with its weights, "no proof", the same-equation audit, "S t³ kept where the cap is idle". Eberhard's "bounds G by the averages" stands as algebra; it isn't a bound the exact answer obeys.

**3. Fact B: statement SOUND with a definition, proof INCOMPLETE [limits].**
- *System gives positive:* own proof. Motions that shrink, with fresh noise filling up, make a real process whose two-time average is the completed kernel; averages and parts of positive kernels stay positive (200 random systems, none below zero).
- *Positive gives system:* V(t), then W(t)W(s)^H, is right as a **family of motions**. "Smooth G" isn't enough for an equation with finite coefficients: mirrored, exp(-lam a)G has a kink at age zero whenever L is below lam. For G = exp(.2a), lam = 1, |V(t+d)-V(t)|/d grows 3.9, 5.6, 8.0, 11.3 as d halves. Needed too: G(s,s) = 1, a bigger space.
- *"Any one loss ... suffices":* SOUND. It is sufficient only.
- *Turning passes:* right. ***"Strain passes for one sign of S only" is WRONG in general:*** only where all of it takes. Strain of both signs fails for S and -S alike, as in the page's own main case (simple shear, k across it, -1.86 and +1.86 in `window.log`).

**4. Fact A: SOUND at second order; the headline is too wide [limits].**
- Unique (by hand) if the loss doesn't know the nudge time and linear answers stand inside. With full answers put in there are again many, all equal at second order. Strength 10 and 100 lie far beyond that order. So the growth belongs to the *bare* loss.
- *Growth is real, 22 isn't a number of the law.* By hand: a loss g(1 + c a) grows at rate c/2 for any large g; the asked c = 1.15 to 1.86 S gives .6 to .9 S. My marching gives 22.0 (their 22.1). With 20 directions instead of 8: **30 and 33**. Unsaid on the page: its partners' energy grows 2.5 to 4.5 times by age 5. Held: **11**, just below what a real feeding S/2 could reach (12.2).
- *Bare loss "excluded" at feeding S/2:* shown by the runs with growing partners, strengths 10 and 100, and with held ones at 100 (62).
- *"A rate can be safer":* fair for these partners. Not a rule: earlier judged cases have the rate feeding.

**5. Form 1: SOUND WITH LIMITS.** |G| <= 1, possible G in steady round flow, energy per trio: right by hand. Given R >= 0; no steady state is shown.
- *Different from Kaneda's:* yes; the page's areas replay with a longer step (.79 to .99 of his at all but the largest).
- *Not a new kind:* its loss is the direct-interaction one (partner's average times the bent wave's answer) in its known random-oscillator form, with Kaneda's path factor. Say so.
- *Hidden choice:* the stranger is the part *along* m, which pressure holds. That it fades with G_m, the answer *across* m, is no result.
- "Possible" covers each wave's G. The tree's loss isn't the exchange's loss, so it doesn't stand behind the energy equation.
- Slow carrying, all orders, without main flow: right.
- *Stands on:* "What pressure takes from a swirl is held by a stranger and handed back." *Kill:* its constant in the round box.

**6. Form 2: SOUND WITH LIMITS as a program, INCOMPLETE as printed [decides for its use].**
- *Both at S t³ and bounded, round partners:* right for `both.py`. **But the printed equations don't say how V turns in time.** V V^T = H/2 leaves that open. With the plain symmetric root the turning misses by a quarter of the exact C term (`vrot.py`, all three sizes). The program puts it in through V1; the page doesn't.
- *l is a matching,* not a derived strain: solved for so that the known S t³ comes out. No measured number, but no mechanism either. `both.log` therefore tests algebra, not an idea.
- *Bound:* with l held constant. "At every strength" is shown for round partners; where H has an empty direction V^-1 doesn't exist.
- *Feeding up to 2.28 times:* breaks no exact demand on an average answer, since real partners feed nudges too. It does show that the strangers are no swirls of this fluid. A defect of the physical story, not of exactness. 2.28 is the largest of 144 cases, no upper limit.
- *Stands on:* "Pressure only turns marked fluid", for crowd 1; crowd 2 stands on none. *Kill:* the exact start with lopsided partners.

**7. Form 3: ceiling SOUND; as a cap for the exchange UNSOUND.** The formula for Q assumes that the strangers' free part is unrelated to the swirl; unsaid. "Relabelling forgets nothing" is shown at second order only. *Stands on:* "Marked fluid pays to pressure and viscosity, not to relabelling." *Kill:* C R^-1 C^H above Q can't happen; a closed Q that falls below the exact one would.
Answer (a), "not excluded": fair for that one example. Answer (b), "no settled fields can have C = G R with the exact slope where fed": SOUND.

## Corrections in exact words
- Line 1: "Taken bare, with linear answers inside, the one remembering loss that is right at second order grows with strong partners (11 to 33 at S a = 5, strength 10, by set-up)."
- Line 4 and "It says of the cap": "The exact answer passes R(t) by -(X + F)a wherever exchange plus strangers' pushes take energy: in fed swirls, and in decay without any main flow."
- Section 1: "Its strain half passes only where it takes in every direction; in simple shear it fails for both signs of S."
- Section 1: "The system is a family of motions; an equation with finite coefficients needs more."
- Form 2: "V must also turn in time; the exact turning fixes how."
- Form 3: "The label ceiling doesn't keep averages by place possible, so it can't replace the cap in the exchange."
- Blackboard hint: replace "may use the wrong energy" by **"The cap isn't a limit the exact path answer obeys: it is passed from age zero where exchange plus pushes take energy (judged). The exchange counts energy by place, and the energy by label doesn't keep that possible."**

## May be said (widest)
"On paths, memory is bounded by the energy marked fluid still holds, for any start. It may pass the energy now at that size, and does so from the first moment wherever the exchange takes more than strangers bring; exact draws show it by about 1% in a small two-dimensional box. Our cap forbids this, so there the working form's start isn't exact. It still is the only thing we have that kept averages possible on the starts tried." [W: later judged, `judge/push_inner_limit_derivation.md`: on finite nets, with births whole and R(s) > 0 but for single moments, the cap keeps averages possible by proof, on the answer or on the inner legs alone.]

## May not be said
That the cap is refuted as a guard, or should go; that the label ceiling replaces it, ends memory or is solved; that 1% is the size in shear or at walls; that no remembering loss can work in shear; that strain passes for one sign; that form 2 is complete as printed, or l derived; that form 1 is a new kind of equation, or gives possible averages with the exchange.

## Not checked
Sizes in sheared flow (not run, as told); the exact strain numbers of `window` (author's series program, replayed in `both` only); crowd 1's many copies; lopsided l; the "trap"; viscosity in forms 1 and 2; walls; costs; print. The direct-interaction comparison is from memory. A stronger-fed box ran away twice and was dropped. My box is one net and step, two seeds in the fed and pushed cases. `verify_logs.py` can't take .txt; `both` gave identical numbers. No closed file opened, nothing refused, repository unchanged. Programs: `ceil.py`, `ceil2.py`, `grow.py`, `facts.py`, `vrot.py`, logs beside them; `rep/` holds the author's copies.
