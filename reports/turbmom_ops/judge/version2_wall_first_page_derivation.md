**VERDICT: section 2 SOUND WITH LIMITS (W2's last clause, G4 and G5 not as worded); section 3 SOUND; section 5 UNSOUND as a list of necessities; section 7 UNSOUND as an implication, usable as a heuristic; section 14 SOUND WITH LIMITS (size is open, and so is more).**

JUDGE REPORT  mode=DERIVATION  item=pieces/wall/page.md  commit=aaf97bb3 (sections 13, 14: 9b3f61d0). Judge: Alma.
Ran: `verify_logs.py`, both scripts OK. Own programs: `own.py`, `one_swirl.py` (this directory).

## Section 2
Conditions missing throughout: plane parallel walls, constant density, averages uniform along the wall. A pipe adds a/2R to u's y² coefficient; wall-normal rotation puts a force at order y, against W2.

| | Ruling |
|---|---|
| W1, W3, W4, W5, W6 | Follow, with those conditions. W3 is leading order only |
| W2 | Orders correct, main flow included. **Bold clause wrong [decides]:** a and c are free in the series and are set from above by diffusion. Wall-normal vorticity has no pressure term, yet is fed by U'v_z, so streaks reach the wall without the wall pressure. This also touches route C |
| G1 | Holds. My solver, wide wave net: 49.62 at kz 2.0, 20.67 at kz 1.6 (coarse net), both k_x = 0. True at fixed gradient or fixed flow rate |
| G2 | Holds, steady or time-averaged; plane channel, walls at rest |
| G3 | Holds between parallel walls, per unit wall area. It needs a background profile, not G1's laminar one (for the channel, zero will do) |
| G4 | **Doesn't follow from the common rules [decides]** |
| G5 | **Exact only without rotation or streamwise curvature [decides]** |
| G6 | Exact for the plane channel. In a pipe, curvature also brings 1/Re_τ into the swirls' own equation |

**What G1 to G3 use.** Of the exchange: its energy, summed over components and waves *and integrated across the layer*, is zero or negative (no flux through walls); R stays solenoidal and without slip, so pressure does no work. Local or triad-by-triad conservation isn't used. Of R: the two-point average is non-negative at each time; finite loss. Also exact mean momentum and full viscous loss. Page to correct: without positivity the *proofs* are lost, not shown false ("has none of the three").

**G4.** "None needs to know the exchange" is false here. It needs exchange = o(R), in a norm viscosity controls. With exchange ~ θR², θ ~ R^-m: decays for m = 0, 0.5, 0.9; fails at m = 1 (toy run). With a memory it holds if the lag integral stays bounded, or grows slower than 1/R, as R → 0, and any separately carried memory or triple correlation also starts small and decays. Laminar linear response gives this where laminar flow is linearly stable. "Pipe always" is, from memory, numerical plus a proof at high Re; Couette is proved (Romanov). G4 doesn't imply that the state ends at a fold (route B).

**G5.** Spanwise rotation turns u into v. Plane Couette at Re 100, k_x = 0: largest growth -0.027 without rotation, **+0.31** with 2Ω = 0.5. Curved walls do the same (Dean, Taylor vortices; from memory). Rotating and curved channels are benchmark rows. "Must feed" is a property of the exact triads, not of energy.

**Data sentence [limits].** "What the wall layer answers to is the fall of the stress at heights 20 to 50" doesn't follow from G6: the far wall and outer swirls remain. The page it cites says pipe and channel differ at *equal* stress.

## Section 3
Identity re-derived (symbolic residual 0); the estimate |∫uv| ≤ (δ²/4)(...) is right. Constant 8/(3√3) = 1.5396, so "1.54" is rounded up: write 1.539 [minor]. The construction needs Re_τ ≥ √3; below that G1 leaves only laminar flow, U_b⁺ = Re_τ/3, which satisfies it. C4 only illustrates the proof. Section 13's correction is right: published bounds using only these integrals carry over, since they are linear in R; 1.54 is weak and not new.

## Section 5
1. First half fine. **"A memory on the receiving side breaks W6" is too broad [decides]:** in the DIA-type term ∫G(y',y'')<N(y)N(y'')> it acts on the other leg; I find powers 2.0 (force leg), 1.0 (response leg), as exact. Only a memory applied to the force itself breaks W6. As worded, it could exclude valid closures.
2. Total energy suffices for G1 to G3; triad by triad is a choice.
3. **Wrong limit [decides]:** weak swirls obey exact linear motion, shear and pressure included, not viscosity alone. "Must not grow without limit" is stronger than G4 needs.
4. Right only without rotation or streamwise curvature.
5. Not shown: viscosity, pressure and mean momentum already couple heights.
6. Practical, not derived.
7. Not a consequence (section 7); it can rest on measured shear flows (R4).
Need 8 (section 13) is an inference from a reduced model. "Without exchange, a steady R sits on neutral waves" is right.

## Section 7
The fence stands (10 is the channel's; Couette 4.55). Neither direction of the argument holds: early growth doesn't exclude later decay, and death in uniform shear doesn't exclude a wall-bound cycle whose size is comparable to y, where the patch picture fails. By G4 a patch test must also start at finite strength. "The wall is not what decides" is unproven. The page does say "not a proof".

## Section 14
Yes: energy balance leaves size open. More than that: it is one equation, giving one A for *each assumed shape*. At fixed kz = 0.4, swirls confined to y < 15, 25, 40, 60 are all neutral, with A = 0.65, 0.83, 0.88, 0.90. So **"one strength and one shape" per wave number is wrong**; it needs an added extremum principle. Sum rule re-derived, correct; its answer grows about as height (10, 17, 27, 40). Neutral energy is necessary, not sufficient, for a steady swirl; by G5 a k_x = 0 one can't be steady alone.

## C3
Reported fairly: miss stated first, later range labelled as added. The cause is credible: the deviation shrinks tenfold with height. But section 6 promised withdrawal, and W6 was kept on C1 instead: justified by algebra, yet a departure to be named [minor].

## MAY CLAIM
- "Between plane parallel walls, any closure with exact mean momentum and exact linear motion, whose exchange creates no energy in total across the layer and keeps R a possible, solenoidal, no-slip average, has no lasting turbulence below Re_τ 9.96 (channel) or 4.55 (Couette), and has bounded energy."
- "In the plane channel its steady or time-averaged states have U_b⁺ ≥ 1.539 − 2/Re_τ."
- "If, in addition, the exchange vanishes faster than R, laminar flow is stable to weak disturbances wherever it is linearly stable."

## MAY NOT CLAIM
G4 from the common rules alone; G5 for rotating or curved flow; that swirls hear others only through wall pressure; that growth in uniform shear is necessary or sufficient for wall turbulence; that any lasting state exists; novelty of the bounds.

## NOT CHECKED
Section 4's verdicts on earlier forms; whether the fifth and seventh forms put memory on the force leg; routes B and C; published theorems (memory only). Section 12: replayed only.
Incident: my first clone briefly filled the shared disk ("no space left"; 1.6 GB free after). Others' writes at that moment may have failed.
