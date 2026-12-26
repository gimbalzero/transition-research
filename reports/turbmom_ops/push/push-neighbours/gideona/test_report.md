EXAMINER REPORT  mode=EXAMINE  commit=38bb87fc (card), 769c9051 (lines)
# Neighbours that give shear back (Florian's card), examined by Gideona, 2026-12-26
Own programs, logs beside this page. Flow solves: 0. Homogeneous-shear runs: 0; the signs in section 4 were checked by linear theory, integrated over directions. Lines added after reading the card, before computing: `lines_later.md`. No line was moved.

| Item | Verdict |
|---|---|
| (E) | **right**, for levelled columns; conditions in part 1 |
| (B), "at most 2/(2-a)" | **right in even mean shear with 0 < a <= 1**; false where mean shear varies within a patch, false as "never above twice" for a plain average or a > 1 |
| "The accounts leave rate and size open" | **right for accounts of V**; not shown for the swirls' own equations |
| Form 1, (1a) to (1c) | count closes given K and q. **FORM DEAD as written** at the wall (marks 1.8, conceded on the card); K and q missing |
| Form 1, smallest case (1d) | **FORM DEAD** as "one number left": it leaves two, h* and beta |
| Form 2 | **FORM DEAD** as written: energy line wrong, answer depends on how patches are counted, trigger ill-defined |
| Section 4 | exact equation right to first order; growth² = -Delta k² leaves out a term of the same order |
| "One burst in uniform shear has no parameter" | **wrong as worded** |
| **The idea** | **PARKED**, not dead |

## 0. Controls (`ex1_controls.log`)
Lorenz at 2 times onset: 0 free directions at all three states; returns from 10% up and down (6e-12). Stirring population with free rate: 160 of 200 and 240 of 300 directions free, fails C1 as it must. Hand-set size and rate: passes C4 (1.0), fails C2 (x1.50, x1.22). All as they should be, so the lines count.
## 1. (E) and (B)
**(E) by hand.** One burst changes ½û² by -∫(s - U')Φ + ½∫Φ'². In a steady state the sum over bursts equals what viscosity takes. Same as my statement 6. In my 11 populations, two with viscosity: 1.000000.
*Holds for:* columns that trade no momentum sideways, any overlap, any U(y), any Phi that is zero at its ends, steady û², û averaging to zero over columns and time.
*Not covered:* patches with width that trade momentum with their sides, rolls that carry a streak (û·grad û), and patches of finite length, which U(y) shears apart; each adds terms.

**(B) by hand.** W = a(2-a) x ½∫(V-Vm)² and ∫Phi = a S l³/12 are right, and so is the bound, if the average is weighted with **a l³** and a is the largest share that occurs. Viscosity only lowers it.

| My population (`ex2_accounts.log`) | S/U', weighted l³ | plain average over bursts |
|---|---|---|
| independent, without / with viscosity | 0.997 / 1.003 | same |
| bricks | 1.503 | same |
| always most shear first; with viscosity; two sizes | 1.78; 1.77; 1.80 | same |
| same, a = 0.5 (bound 1.333) | 1.27 | same |
| same, a = 1.5 and 1.8 (bounds 4 and 10) | **3.43, 8.73** | same |
| small bursts on the steps large ones leave | 1.39 | **4.05** |
| **mean shear that varies**, five levellings in a cycle, S and U' weighted alike | **9.6** | - |

The last one obeys energy exactly (taken = given by the mean) and has a = 1. It works because the patch lies flat most of the time and is loaded just before it bursts, so its own mean shear is small.
**So:**
1. I couldn't break it inside its stated range. The highest I found was 1.80 of 2.
2. Where U' varies, only this follows: S is at most 2/(2-a) times the *largest* mean shear inside the patches. For a log layer with patches as large as their height, "at most double" and "slope moves by at most root 2" are **not shown**.
3. The "Surprise" in section 7 fails as worded: it needs the l³ weight, a <= 1 and even shear.
4. **"Strangers" is defined wrongly.** "Times and places don't depend on the shear" isn't enough: bricks follow a timetable blind to the shear and have 1.5. Needed: each burst is independent of the *earlier bursts*. By the same example "bursts of fixed strength that don't know the shear can't be steady" is false: fixed triangular pushes laid as bricks are steady.
**"At most double the stress of the same bursts"** is the right reading if "same" means equal number, size, a *and* mean shear, in even shear. It isn't a bound on what neighbours can do to the *rate*, and there is no lower bound, as the card says.
## 2. Section 2.3: how far it reaches
**"For every rising mean profile some population meets all accounts": follows**, with three words added. The stress asked for must not be negative anywhere (U' at most the total stress over nu); the accounts are those of V; it is exact in the limit of small bursts. I also found counts >= 0 at finite size for two slopes four times apart and one even shear, all with the same stress, miss below rounding.
**"Any law for the next burst obeys the accounts by itself": follows only if a steady state exists.** Independent bursts of fixed strength have none, so the accounts do exclude some laws. Among those that settle, they can't choose.
**It doesn't reach the swirls' equations.** Example, by hand: -uv is at most the swirl energy e. A burst must move ∫Phi = a S l³/12, and its energy never exceeds what it starts with, e0, plus its take W. So it lasts at least ∫Phi/(e0 + W). For bricks that is (1/U') W/(W + e0). Bursts on overlapping patches can't run at once, so the period of a row is at least (2/U') W/(W + e0).
The card's "nothing links th to 1/U'" is thus true for V and false once swirl energy is limited. This is a limit on one side; it doesn't fix the rate.
**Widest safe wording:** *"Momentum, the shear account and the energy of the column V fix neither how often nor how high bursts come: for every mean profile whose stress isn't negative there are populations that meet them, and every law for the next burst that reaches a steady state obeys them. Whether the swirls' own equations fix it isn't touched."*
Section 2.3's scaling argument is right (I checked each term), but it shows that no size is *preferred*, not that "no steady size exists at all". Line 2 of the card's answer needs "accounts of V".
## 3. Form 1
| Line | Result |
|---|---|
| B1, B2 | pass; shear account not listed as a condition |
| B3 | pass for V; the swirls' energy isn't carried, so seeds are born unpaid: B11 no decision |
| B4, B6 | (1a) pass. (1d) **kill**: l = beta y by hand |
| B7 | no credit: (1d) assumes it, (1a) doesn't give it below |
| B5, B8, B9 | rolls no answer; rotation named but not written, no decision; no walls: honest "none" |
| B10 | n = 0 allowed, reason given in time (R0 > 1). Whether bursts die below Re_tau 9.96 depends on the missing K: no decision |
| C1 | (1a) given K and q: **0 free of 567**, and 0 of 381 on the second grid: pass. Card's "one number h*" in (1d): h* **and** beta remain: **kill** |
| C2 | q up 1.5: yU' up 28 to 35%. K and q are missing, not chosen: counts as "function missing" |
| C3 | halves 7e-14, pass. Finer sizes: 5 to 6% at mid height, 20% at 0.1: no decision |
| C4 | pass by hand without viscosity |
| C5 | pass by hand, if a large slow burst comes at the rate of its own shear; exactly tenfold, no margin |
| C6 | pass |
| C7 | no law in time on the card: no decision |
| marks 1.8 | **kill, conceded.** A patch on the wall gives y; a smooth spread of patch ends gives y²; asked y³ |

**(1a) with many sizes (`ex3_form1.log`), K and q made up, stress given.** Three earlier arrangements of my program didn't converge; their logs are kept in `unconverged/`. The fourth gives a miss of 3e-11, and two very different starts agree to 1e-11.
- **It settles for three made-up K** (seeds as large as the parent on average, 1.35 times larger, 1.35 times smaller). With seeds 2 and 3.3 times larger my program finds no solution: no decision there.
- **No log law comes out in any of the three.** yU' should be even in height. From 0.1 to 0.5 it rises 3.5, 2.6 and 5.0 times; the last is an almost even U'. Burst size hardly follows height: size over height falls from 1.44 to 0.53. Line missed by far (10% allowed).
- **The cut matters.** Viscous size halved: yU' at 0.5 goes from 17.8 to 25.1 (line 5%). By my stricter line, "half the stress near the cut", it isn't set by the cut *alone*.
- *Why, by hand:* larger patches are overlapped by more bursts, so they are wiped more often and small sizes win. "K has no length" isn't enough for S ~ 1/y; the cut supplies a length.
- *What this can't show:* the range is only about 18 sizes in ratio and K is invented. The real K may behave otherwise. The card said it hadn't shown this step; the test says it isn't automatic.

**Is h* one number?** No, a function. In one solution, at one height, wipings per unit of tilt run from 0.39 for the smallest to 2.8 for the largest patches (`ex3c_extra.log`). It is one number only if one size per height and one successor rule are put in.
**Own breeding program (`ex3b_lineage.log`):** h 0.469, 0.485, 0.727 against the card's 0.461, 0.476, 0.722; stress factor 1.55 against 1.56. Confirmed.
*Broken assumption:* that a K without a length makes size follow height. *Worth another look if* K is derived with its size dependence and (1a) then gives even yU' whatever the cut, and bursts at the wall obey no slip.
## 4. Form 2 (`ex4_form2.log`)
Not complete enough to be tested as a law; complete enough to fail three ways as written.
1. **Energy (B3, marks 1.4): kill.** Card: work of the mean = sum of (1-f)W. By the card's own (E) it is the sum of W; my toy gives 1.0000. The part fW has no payer, the growth 2gSe between bursts is charged to nobody, and the old e_J that is overwritten goes nowhere.
2. **Relabelling (C3): kill.** "Equally over all that overlap" depends on how many patches are listed. Every patch listed twice and four times: rate 0.387, 0.330, 0.282 (-15%, -27%). Patches at twice as many places: -13%. A list of patches is thus a hidden number.
3. **Trigger.** Just after a burst W_I = 0 while e_I > 0. Read as "e >= W", the same flat patch bursts for ever (59 999 of 60 000 bursts take nothing). Read as "e grows up to W", it runs. The card must say which.
*Open besides:* f, g (one rate for patch shear, though the card says steps and not shear feed swirls), sharing, sizes allowed, wall, start. So "one number left: f" isn't so.
*Broken assumption:* that a leftover can be handed on while the column still pays the full W. *Worth another look if* the ledger closes swirl by swirl and sharing goes by overlap area and size, so that splitting a patch changes nothing.
## 5. Section 4 (`ex5_streaks.log`)
- **Exact equation:** right, with two terms unsaid: rolls carrying their own vorticity (second order, harmless here) and 2 Omega du/dz. B5: pass as a mechanism, not part of either form.
- **growth² = -Delta k²:** algebra right, for a streak even in y. **But the same assumption gives the momentum stress t along grad V, and that damps the streak at (t/U')k², also first order.** Swirls also act on the roll. Then (s + nT k²)(s + nR k²) = -Delta k² with nT = t/U'.
  Delta < 0 is enough only if nR = 0. With nR > 0, growth needs k² < -Delta/(nT nR), that is, wide streaks. "The mean shear drops out" no longer holds. nR isn't known from the card.
- **Streak with height scale:** the sign rule is right; the growth has a further factor k²/(k² + M²).
- **4/35 and 8/35:** right (0.1142 and 0.2285 by my integration at x = 0.05). They need: round start of the swirls, even shear, no viscosity, no rotation, no swirl on swirl, no walls. The spectrum doesn't matter. In the same linear theory the sign stays: Delta/start -0.31, -0.95, -4.1 at x = 1, 2, 8. So "later: not shown" can be closed for linear motion. Nothing follows for swirls that act on each other.
- To use both together one also needs swirls small against the streak and quick against its growth.
## 6. "One burst in unbounded even shear has no parameter"
Not so. Without viscosity, S and l can be scaled away. What stays is the **starting field**: its strength u/(S l), its shape, its tilt, its length and width against its height. That is a function, not a number. (Scaling u(x) to lambda u(x/lambda) keeps u/(S l), so it can't remove the strength.)
It would be free of parameters only if bursts forget their start and make copies of one shape, which would have to be shown. Two further gaps: in a population the burst finds steps and not even shear, and K near walls or the viscous size isn't in this problem. "Ripe" needs a threshold, as the card says. With viscosity, S l²/nu comes in.
## 7. Verdict on the idea
**PARKED.** No exact result contradicts "bursts reload each other and breed to a steady rate"; on made-up numbers it settles. What fails are the forms, each for its own reason, so this isn't three failures for one reason. **Missing:** K, with its dependence on size, or f and g.
*Useful and standing:* reload without viscosity; (E); (B) in even shear; accounts of V can't choose the law; the short-time signs.
*Worth another look if* the swirls' own equations give how many successors a burst leaves and at which sizes, without a threshold.
## 8. Questions for the author's one reply (I can re-examine one repaired form)
1. What does (B) say in a layer where U' varies as 1/y, with patches up to the height? If nothing, which sentences go?
2. How do you define strangers so that bricks aren't among them?
3. Which form do you want re-examined? For form 1: what in K makes size follow height although larger patches are wiped more? For form 2: who pays fW, and which sharing survives splitting a patch?
4. Does the streak's own momentum stress change your conclusion from (4)?
5. What fixes the starting field in section 7's problem?
## 9. Not checked
- Papers and novelty: none opened. The card's costs and its guess for g ("k J/2").
- The bound where mean shear varies is broken by a made-up cycle in columns all alike; I didn't look for the largest value in a log layer.
- (1a) with K that sends seeds much larger, over a longer range of sizes, or with patch clocks; Lorenz's three-wave model is the only "must hold" run. The duration limit in part 2 and C4, C5 are by hand only.
- Section 2.4's "grows for ever": not tested. Patches with width: argued, not computed.
- I started several short runs without the thread limit; at least one (`ex3_form1`, 34 s) used four threads against the limit of two. The runs behind `ex3_form1.log` and `ex3c_extra.log` used one.
