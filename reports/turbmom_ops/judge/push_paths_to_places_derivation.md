# JUDGE REPORT, mode DERIVATION: `push/paths-to-places/page.md` at b2e8fbf3 (Swanhild, 27 December 2026)

# VERDICT: UNSOUND as a proposal of A or B; section 1 and the no-flow numbers stand
**Forms A and B do give negative averages**, without main flow or viscosity, from starts well inside the possible; the author's own program gives it too (starts filled by 1%). The gain does it, the part the page left unproved. In a steady flow A also drops viscosity and the shear's stretching from the memory.

## Rulings
**1. Section 1: SOUND WITH LIMITS.** By hand: u_n = (t²/2) a u_m, so C_nm(t,s) = R_nm(t) for every s; the three equal parts are right; so are (1), (2), (3), the gain (g t s against g s², .125 against .083) and the crossed pairing.
- "C_nm = R_nm(t)" is the *leading order* at this start, not a law. (3) is second order, no main flow, independent swirls at the start.
- "C exact in all three parts": of the loss only (.861, exact .983).

**2. Form A: SOUND WITH LIMITS as algebra, not well defined for all times [decides].**
- (4) and (5) are one line, which my program uses: **dC/dt = (L + W R^-1 - R^1/2 h R^-1/2) C**, root of R(t), without kicks. So the root taken at s doesn't matter; that h acts through the *symmetric* root of R(t) is a choice, as the page says.
- Energy per trio: exact for any C and G. Linear motion: exact. E R(s) E^H = R(t): right.
- *Inverse:* W has a loss, which vanishes with the motion, and a gain, which needn't. At a motion empty at the start this gives C = g t s, finite and right. But if the gain is negative when a motion empties, R crosses zero in finite time and (4) ends there. That happens (6).
- *"Carrying harmless" only among like waves.* The page tried nine equal waves. Mine, k v t = 1, memory C/R(s): equal 1.00; falling as k^(-11/3) .992; **neighbours ten times weaker .66, ten times stronger 2.62**. As it stands: .995 in all.
- *"In A the cap has nothing left to do":* right for the exchange's C while |rho| <= 1. The path equation still uses C = G R, which nothing bounds. One swirl then has two memories in one form.

**3. Steady flows: this decides against A as the next form [decides].** With M = L + W R^-1 and no kicks, the steady equation reads M R + (M R)^H = 0. So E = R^1/2 (pure turning) R^-1/2: **viscosity, stretching and growth all cancel; only turning and h are left.** (In uniform shear waves drift, so R(t) is R at the drifted wave; between walls it holds as written.)
- *Acceptable?* At places the slope at age zero is L R + W, which cancels in the same way: there A is exact. Later the exact equation subtracts what strangers brought, -int_s^t F; A subtracts h only. A swirl fed by partners with short memory must forget at its own loss rate; in A it doesn't. As their memory goes to zero the gain *becomes* a kick, and A treats kicks rightly and the same gain wrongly. If the feeding is slow, long memory is right.
- On paths the slope at age zero is that of L alone (two-curves ruling): viscosity does *not* cancel there. So A is neither curve.
- *S t³ in the stress.* Each exchange term holds one G and two C. In A the scattered part (S, Z: pressure and viscosity at the bent wave) stays in G and in h's partners, and **is gone from both C legs**; there the exchange's W stands in its place. By counting, for like legs, one third of it is left. "The S t³ demand isn't touched" is true of G and misleading for the stress. The partners' past stays in h. At the lowest order in the exchange all forms agree.
- *Even at W = 0* A's C isn't the next form's G R: S and Z are missing there too.
- *Kaneda's theory:* yes, in the round inertial range at high speed: W = nu k² R is small there and C = rho R = G R. Not at finite speed, in the viscous range, or in decay (there C = rho [R(t)R(s)]^1/2). By hand.

**4. Sudden independent addition: exact demand, SOUND.** The average of three swirls and the slope of C(t,s) don't jump. B: the exchange jumps by (1+c) at once. A: C is continuous, its slope W R^-1 C falls by 1/(1+c), so the exchange has the wrong slope. A steadily fed swirl meets strangers all the time, and A counts them as itself.

**5. Form B: no use left as a form.** To keep linear motion exact it must be C = R(t) g^-H; in a steady viscous state this grows as exp(+nu k² age), above what R allows, unless h beats it. With the forward answer linear motion is wrong. In steady round inertial flow it equals the others.
*C's .580:* right for the square's theory (J1(2)/1 = .577). But the **true average at places is itself about exp(-1/2) = .61**, so "true harm: none" is true on paths only. The harm in C is that three legs are swept separately.

**6. "No negative average found": replays on the page's kind of start, false beyond it [decides].** Own program, written from the equations; steps halved.

| No flow, no viscosity | as it stands | A | B |
|---|---|---|---|
| judged start, 1% / 10% | -.0600 / -.0235 | +.0023 / +.0158 | +.0023 / +.0159 |
| 48 random starts, 1%, to t = 2: below zero | 41 | 0 | 0 |
| one closed trio, 150 starts, 1%, by t = 2 / 4 | 57 / 87 | **2 / 18** | **3 / 10** |
| the same, filled 30% | 0 / 0 | **1 / 12** | 1 / 2 (not settled) |
| the same, filled 100% | 0 / 0 | **1 / 11** | 3 / 4 (not settled) |
| 9 or 13 waves, all trios among them, 64 starts to t = 4 | - | 0 | 0 |

- *B:* zero at t = 2.46, then -.055 of the total at t = 5. *A:* three starts reach zero at about 1.78, 3.79 and 4.0, settled in the step, energy kept to 1e-13 until then. **The author's `places.py` gives the same times** (B 2.47 and 3.17; A 1.78 and 3.78). Her form C stays positive on them. Of A's 24 failures filled 30 or 100%, 22 keep their time within .06 at four times finer steps, two vanish.
- *k with 2 or 4 partners, to t = 5, A:* 5 of 40 and 3 of 20, some times not settled. Small nets show it most; one trio never forgets across its plane.
- *Turning CAN be derived:* solid turning is a gradient A without symmetric part, and (3) to (8) hold for it. The page's "isn't derived" is wrong.
- *Shear and turning with viscosity* (path answer with h only), nine waves, A fails in 1 of 24 (turning 8), 1, 1 and 9 of 24 (shear 1, 4, 8), at settled times; as it stands 0, 3, 18, 16. With S and Z on, two of these nets: A breaks down in both (about t = 2.4 in shear 1; time not pinned in shear 4). Milder shear, S and Z on, twelve starts with two partners: A none, as it stands eight. Turning 6 with S and Z wasn't resolved.
- **1c's cap on the next form stays possible where A fails:** all 24 filled trios; 42 trios filled by 1%, 40 steps, six also 80; nine sheared nets at the finer step (three dip to -.002 at the coarser). No proof.

**7. "Square + one T + memory at places costs harmless carrying": argument, no theorem.** The reason is narrower: a trio's memory made as a *product of three single memories at places* is swept, square or not. Our parked process (W1) is a square, has energy per trio and passes slow carrying in the small box; it isn't a counterexample only because its trio memory isn't made of memories at places. Use the sentence with that premise or not at all.

**8. The cap's sentence: NOT exact as worded.** Exact at places is C R(s)^-1 C^H <= R(t): a limit set by what energy is there *now*. What was lost and refilled doesn't show in it. Allowed, as an assumption:
> "A swirl can't remember more of its past than its present energy allows. At fixed places this is exact; we ask it of answers read on paths too, and take the least change that meets it."

[K] On paths it isn't merely unproved: the exact answer breaks it at small age wherever the exchange takes more than strangers bring.

It is a **second** assumption beside "a swirl meets the same partners only twice", not the one.

| Exact demand | next form | 1c with cap | next form with cap | A |
|---|---|---|---|---|
| energy per trio; linear motion with the exchange off [K] | kept | kept | kept | kept |
| averages possible | **broken** | none broken in our runs [W] | none broken in our runs [W] | **broken** |
| S t³ in the answer | kept | **broken** | kept where the cap is idle | kept in G, not in C |
| sudden addition | kept | **broken** | broken in slope only where the cap acts (by hand) | **broken** in slope |
| slow carrying among unequal waves | kept | cost | cost | cost, both ways |
| two-time limit at places | broken | kept | kept | kept while h >= 0 and R > 0 |
| viscosity in a fed swirl's memory | kept on paths | kept only where the cap is idle [K] | kept only where the cap is idle [K] | **dropped** |
| first slope of the answer on paths, C' = L R [K] | kept | **broken** wherever exchange plus pushes take energy | **broken** wherever exchange plus pushes take energy | **broken** |

By this count the next form with cap breaks fewer than A or 1c. That is a statement, not a choice. [K] Still so after the row on the first slope. But its lead over 1c is S t³ and sudden addition, and both are lost where the cap acts.
[W: later judged, `judge/push_inner_limit_derivation.md`: on finite nets, with births whole and R(s) > 0 but for single moments, the cap keeps averages possible by proof, on the answer or on the inner legs alone.]
[K]: changed by a later judge (Kunegund, `judge/push_remembering_loss_derivation.md`, 27 December 2026).

## Corrections in exact words
- Line 4 of the answer: "No negative average on the starts we tried up to t = 1.5. Single trios followed longer give them with A and B, without flow; the gain is negative there."
- Section 4: "in A the exchange's own C meets the cap's bound while rho does; G in the path equation doesn't."
- Section 5: "turning is contained in (8), with an antisymmetric gradient; we didn't use it."
- Section 7: "the S t³ demand on G is kept; two of the exchange's three legs lose the scattered part."
- Table: "true harm: none, on paths; at places the true average is about .61."

## May be said (widest)
"At second order and without main flow, a swirl's two-time average at places changes as the exchange changes its energy, minus what strangers brought after the earlier time. The next form's exchange misses this in loss and gain; on the judged start 1c's cap restores the loss. Two ways to build it in, A and B, cure that start and most others, but both give negative averages from some possible starts without flow, A also in shear; in steady flow A takes viscosity and stretching out of the memory."

## May not be said
- That A or B keeps averages possible, makes the cap needless, or that only the proof is missing.
- That A leaves carrying harmless in general, or carries S t³ into the stress.
- That the cap's sentence is exact, is the only assumption, or that the cap is proved enough.
- That A's failures show the same for full turbulence: fuller nets without flow gave none.

## Not checked
The size of S t³ in the stress (counted, not run); walls; stirring; box constant; cost; B with flow; other choices of h's place; the cap's cost on these starts; Bowman's paper; novelty. Form C is my reading of her program, not rebuilt. `verify_logs.py` can't take .txt; `places.py` was run, the other logs only read. Theory book read in part. No closed file opened, nothing refused, repository unchanged. Programs and logs lie beside this report (`eng.py`, `full.py`, `t1` to `t14`); `own.py` and `places.py` are committed copies.
