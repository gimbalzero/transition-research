# From paths to places: what the exchange should be fed with (Sieglinde, 27 December 2026)
**JUDGED (Swanhild, `judge/push_paths_to_places_derivation.md`, 27 December 2026): UNSOUND as a proposal of A or B. Section 1 and the no-flow numbers stand, with limits.** These words replace the text below where they differ:
- Line 4: "No negative average on the starts we tried up to t = 1.5. Single trios followed longer give them with A and B, without flow; the gain is negative there."
- Section 4: "in A the exchange's own C meets the cap's bound while rho does; G in the path equation doesn't."
- Section 5: "turning is contained in (8), with an antisymmetric gradient; we didn't use it."
- Section 7: "the S t³ demand on G is kept; two of the exchange's three legs lose the scattered part."
- Table: "true harm: none, on paths; at places the true average is about .61."
- Steady flows: A takes viscosity and stretching out of the memory, which is wrong for a swirl fed by partners with short memory. B has no use left as a form.
- The cap's sentence, as an assumption: "A swirl can't remember more of its past than its present energy allows. At fixed places this is exact; we ask it of answers read on paths too, and take the least change that meets it."

Read at commit 714232af. **HINT: one hand, unjudged, candidates and no evidence.** No main flow or viscosity in any number here; nothing was run with shear.

## Answer in six lines
1. **The two missing parts belong together.** At places a swirl's memory follows its own energy, up and down, and loses only to what arrived later from elsewhere. Putting in the .470 alone still gives negative averages, and carrying does harm.
2. **Smallest change, form A ("follow"):** the memory changes with R_k as the exchange itself says, and forgets as the path answer does. No number, no new sum over partners.
3. On the judged start: .10 as it stands, **.85 (A)**, .98 (B), .86 (Kraichnan's equations at places); needed .736, exact .983.
4. **No negative average found with A or B, without a cap**, in starts filled by 1 or 10% and in 12 random ones. That isn't a proof: the losses can't do it any more, the gain isn't shown to be positive.
5. **An average of a square, by construction, only at places** among the forms here, and there slow carrying does harm. That is the demand that has to give way in it.
6. **Weakest points.** A and B break the demand on a sudden addition, B fully, A where the exchange isn't zero. In A, where viscosity or stirring holds a steady state, the memory changes at once: Kaneda's theory comes back only where exchange in = exchange out.

## 1. The t^4 term
n empty, m filled with energy r, kap the exact loss from m to n. The exchange turns m into n through C_nm(t,s), n at t and m at the earlier s:

    dR_nn/dt = -2 kap int_0^t C_nm(t,s) ds + gain
    exact, at places:  C_nm(t,s) = -kap r [ s²/2 + (t-s)²/2 + s(t-s) ] = -kap r t²/2 = R_nm(t)      three times kap² r t^4/12
                                    R(s)   answer at places   trios at s
    form as it stands: C_nm(t,s) = -r [ kap s²/2 + h (t-s)²/2 ]

So the exact statement is short: **C_nm(t,s) = R_nm(t).** The swirl that was m is what is now n.
**The gain misses a part too** (.083 of .247): a bent swirl's average is C_m(t,s) = g t s, for it grows coherently, where the form has g s². That gives .125. The last .122 is a crossed pairing (out through k+q, back through k-q), outside every form here with a derivation.

**Any age, second order.** With the kernels the exchange already has (G_p, C_q inside),

    eta(t,r) = 4 sum b_k G_p C_q b_p,      F(t,r) = 2 sum b_k C_p C_q b_k
    (1) W_k(t) = -int_0^t eta(t,r) C_k(r,t) dr + int_0^t F(t,r) G_k(t,r)^H dr,        dR_k/dt = L R + R L^H + W_k + W_k^H
    (2) places:  dC_k(t,s)/dt = L C_k - int_0^t eta(t,r) C_k(r,s) dr + int_0^s F(t,r) G_k(s,r)^H dr
    (3)        = W_k(t) - int_s^t F(t,r) dr        (second order, no main flow)

W is the average of the exchange's push on k with k itself. **(3) in words: the memory follows W, minus what arrived after s; that is a stranger.** Both missing parts sit in W. Under slow carrying W's loss and gain cancel, and the stranger term is the sweeping. *On paths* carried pieces aren't strangers; there the path loss h takes that place. Hence form A.

## 2. The forms (G in the exchange and all of the path equation stay as they are, with C = G R(s) inside it)
**A. The memory follows the energy.** *Assumption: whatever the exchange does to a swirl now, it does to what is left of its past in the same proportion; beyond that a swirl forgets only as on paths.*

    (4) dE(t,s)/dt = (L + W_k R_k^-1) E,   E(s,s) = 1         ->  E R(s) E^H = R(t) exactly, if no kicks
    (5) C_k(t,s) = E R(s)^1/2 rho(t,s) R(s)^1/2,   d rho/dt = -(U^H h U) rho,   U = the turning part of E R(s)^1/2

- W R^-1 is the best linear guess of the push from the swirl itself. Kicks enter R and not E, so then E R(s) E^H <= R(t).
- **Not unique:** h must act on shares of motions, (5), not on velocity. Tried: h standing at the left, dC/dt = (W R^-1 - h) C. Then h feeds the empty n again; by hand .51 + gain, and the run is ragged (.13 to .73). (5) is the usual cure from plasma closures (Bowman and others, as our record cites them). It is a choice.
- *Mechanism:* pressure of the partners turns part of motion m into n. The new n is made of the old m, so it still knows it. *Cost:* two small matrices per wave and age, no partner sum. *Between walls:* W R^-1 has the same trouble with nearly empty motions as the cap.

**B. Label at the later time.** *Assumption: the exchange acts at places now, so the past is read by going back along paths from now:* C_k(t,s) = R_k(t) G_k(t,s)^H (without main flow; with it G must be the answer backwards). Both missing parts come at once, since C_nm = R_nm(t). Every loss is then R_k(t) times something. *Cheaper than now.* Kraichnan's label time; his own equation for G isn't used, so this is a mixture.

**C. All at places** (Kraichnan's direct interaction): (1), (2) and the same for G. The reference: exact in all three parts.

| | R_nn/t^4 at t = .1 | one slow partner, k v t = 1: two-time average (true harm: none) | energy per trio | sudden independent addition |
|---|---|---|---|---|
| as it stands | .104 | .994 | exact | right |
| only the .470 put in (C = G_places R(s)) | .574 | swept, as C | exact | right |
| **A** | .850 (.861 by hand) | .999 | exact | wrong where W is not 0: old trios' slope scales as 1/(1+c) |
| **B** | .96; .98 at t = .05 | 1.004 | exact | **wrong at once**: the exchange itself jumps |
| C | .853 (.861) | **.580** | exact | right |
| 1c's cap (judge's run) | .817 | - | exact | - |

Energy: one T serves the three legs in all of them, whatever C and G are; drift 1e-15 or less in the settled runs.

## 3. Is R_k an average of a square?
- *Loss:* in A, B, C and with the cap, the leg of k starts from R_k(t). If R_k has nothing along e, no loss acts along e. The form as it stands lacks just this.
- *Gain:* in C it is the average of a true force (Kraichnan's copies). In A and B it is an integral of F G^H, positive when memories are numbers that fall; with turning or lopsided memories I have no proof.
- *Why C pays.* du/dt = Lu - int eta u + f makes a square if k's leg in the trio is that system's own memory. Energy per trio then asks the same leg in p's and q's equations. That memory is swept, and nothing in single legs undoes it; in the fluid the three legs are carried together. **So square + one T for three legs + memory at places costs harmless carrying.** An argument, not a theorem. Others gave up something else: the path system its new labels, the white couplings shear in the memory.
- *Fourth order done in full* (crossed terms, legs carried together) would be right and harmless. It costs a sum over two partners for every trio, and a trio average carried by its plain equation went negative before (19 of 20 nets).

## 4. What the cap is
At this start it forces C_nm = R_nm(t): **both missing parts of the loss at once,** and nothing of the gain. So it isn't a mimic of one part. It is A in one direction only: it acts when R_k falls below what memory left, never when R_k grows.
*The sentence in which it is physics:* "**What a swirl's energy has lost, its memory has lost too.**" At places that is exact. On paths it is an assumption, and its cost is the judge's: pieces carried to emptier neighbours count as forgotten. A has the same cost there. With kicks or without, |rho| <= 1 gives C R(s)^-1 C^H <= R(t), so **in A the cap has nothing left to do**; |rho| <= 1 is sure only while h is not negative.

## 5. Runs (`places.py`, own program; it replays the judge's -.0662, -.0600, -.0430)
| Lowest over total, to t = 1.2 (same at 24, 48, 96 steps) | as it stands | only .470 | A | B | C |
|---|---|---|---|---|---|
| judged start, all filled 1% | -.060 | -.024 | +.0023 | +.0023 | +.0023 |
| filled 10% | -.024 | +.007 | +.016 | +.016 | +.016 |
| judged start, empty | -.066 | -.029 | *not settled* | 0 | 0 |
| committed trio | -.043 | 0 | 0 | 0 | 0 |
| 12 random starts, 1%, to 1.5: lowest (how many below 0) | -.093 (10) | - | +.0019 (0) | +.0019 (0) | +.0020 (0) |

- **A on the exactly empty start fails numerically** (-.01 to -.08, worse with finer steps, energy drifts): W R^-1 divides zero by zero there. Its t^4 value is from a filling of 1e-7. A program needs a way to write (4) without the inverse.
- (mm, mn, nn) at t = .8, filled 1%: as it stands .02 .25 .05; A .21 .12 .15; B .33 .11 .08; C .15 .09 .16. The judge's exact draws, empty start: .19 .08 .14.
- *Tried to break them in a turning frame,* 8 starts, turning 2 and 6: none below zero at 96 steps (at turning 6 some at 48 steps, a step error). The path answer's turning term isn't derived and was left out, so this tests the exchange only.

## 6. What would kill each
- **A:** a start with a converged negative average (look at strong turning or shear, where the gain can change sign). Or: the memory of the smallest swirls. There W = nu k² R cancels viscosity in E, so a fed swirl hardly forgets by viscosity; if true two-time averages fall as nu k², (4) is wrong. *Core dies* if swirls that are fed by strangers keep memory no longer than others.
- **B:** already breaks an exact demand (sudden addition). It could serve only for steady states; there, any case where C read from both labels differs by more than its line.
- **C:** carrying, known.
- **Cheapest next test:** A's two-time average against the measured curves in a true round flow is *not* clean, since (5) is neither purely at places nor on paths. Cleaner: exact draws of made-up nets, R_k(t) only, at random filled starts.

## 7. Not checked
Main flow, viscosity and stirring in A and B (W R^-1 with L is written, not run); box constant (W = 0 in a round inertial range, so Kaneda's equation should stand there; not solved); the S t³ demand concerns G and isn't touched, by hand; walls; cost by timing; a second hand on anything. *Known:* C is Kraichnan's; (5)'s form and the need for it are in Bowman, Krommes & Ottaviani 1993 ([copy](https://www.math.ualberta.ca/~bowman/publications/rmc1.pdf), through our record, not opened by me). Regressing the push on the swirl is textbook. No novelty claimed. *Searched here:* the pages named in the task and `possible-averages/report.md`; not the full log.
**Programs:** `places.py`, `conv.py`, `longer.py`, `tries.py`, `turning.py`, logs beside them.

**Status (coordinator, 27 December 2026):** a hint, stored word for word; judge Swanhild rules on it. No form of it is used before that.
