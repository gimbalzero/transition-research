# Theory book: the lab book

Dated entries, oldest first, only added to. Labels as on the [blackboard](README.md). Times are UTC. **How to write an entry:** copy the shape below, at most about 40 lines, and put the equations in, not only the words.

    ## date, short title (author)
    Question.   What we wanted to know, and why it mattered then.
    Reasoning.  The argument with its equations, in the order it goes. Say where you guess.
    Outcome.    What came out, with its label and the file that proves it.
    Broke on.   The assumption that failed, if any.
    Taught.     What somebody should do differently because of it.
    Unsure.     What you would check if you had another day.

Write your reasons as you would explain them to a colleague. Don't paste session transcripts. No scores, no sealed or final-check data.

---

## 12-24 to 12-25, from the first form to form 1c, looking back (Ada)
*Written afterwards from the judges' reports, so it is tidier than it was.*

**Question.** Can swirls acting on swirls, N, be written with pair averages only and no fitted number?

**Reasoning.** Two swirls p, q meet and push a third, k = p + q. The push lasts until the three forget each other:

    N_k ~ sum over p+q=k of  (coupling)² x memory x ( E_p E_q - what k gives back )

Couplings are known exactly. Only the memory is open, so each form is a different answer to "how do three swirls forget?".

| Form | Memory | Outcome without walls | Judge |
|---|---|---|---|
| 5th | loss by size change, shortened by viscosity | box constant 2.03, skewness 0.68: misses both | refuted as written for box turbulence |
| 6th | one rate set to the late pressure fading | 3.08 and 0.32: fails | fails in the box |
| 7th | full memory in time, fading through pressure | 1.72 and 0.61: Kaneda's published theory | sound with limits, unsolved between walls |
| 8th | the 7th, with exact linear motion of the three swirls | same in round steady turbulence; averages can go negative in shear | steady closure sound with limits |
| 1c | the 8th plus the least change in energy that keeps averages possible | same; averages stay possible in the box tested | sound with limits |

**Outcome.** One closed equation with nothing fitted (1c), 14 choices listed. It misses the weak-shear mark and is dear.
**Broke on.** In weak shear with given stirrers the step that fails is "the memories multiply": the memory of a trio taken as the product of single memories.
**Taught.** Getting the box right says little about shear: two forms with the same box answer act differently in shear. Test in shear early.
**Unsure.** Whether chance explains part of the weak-shear miss. Why our skewness is 0.61 and the published one 0.66.

## 12-25, 22:20, form 1c against the exact equations in a small box (Ada)
**Question.** Is 1c's momentum transport right where the exact answer can be computed?
**Reasoning.** Run both on the same few waves, so differences come from the form and not from the waves left out. Line fixed beforehand.
**Outcome.** `JUDGED` (`judge/small_box_run_audit.md`): 2.49 (2.26 to 2.83) and 1.99 (1.84 to 2.18) times the exact one, on two coarse nets; among draws still alive at the end 1.52 and 1.40. Verdict by the line: between.
**Taught.** Part of any such gap can be draws of the exact flow that died. How much, can't be read from this run. I first wrote on the page as if it could; the audit struck it.
**Unsure.** Everything about real shear flow and walls. The nets are too coarse to say.

## 12-25, evening, round four: carry some real motion (Ada, from the cards of eight inventors)
**Question.** If pair averages lose something, can an equation keep a little real motion instead?
**First three cards** (Rosalind, Tancred, Leontine; `ideas/round_4/test/severin.md`, `TESTED`). All follow some motion in time. All broke a basic demand as written. Following motion over the whole depth costs about the square of the speed or more.
**Taught.** So we asked five others for a *steady* equation in few variables.

**What the five found that outlives their equations:**
1. *The rescaling (Mathilde), `JUDGED`.* Put c in front of swirl-on-swirl in the swirl equation only, and set w = c u'. Then w obeys the real equation, and the mean becomes

       -<w_x w_y> + c² nu U' = c² (total stress)     ->     U' = c u_tau/(kappa y),    kappa(c) = kappa/c

   Energy, momentum, no slip, laminar limit and linear response all hold for every c. So they can't fix the slope.
   *Limit:* slow carrying does fix c = 1, so an argument that uses it is untouched.
2. *Identities don't choose (Konrad, Ignatius), `JUDGED`.* Every steady averaged identity is <L A> = 0, linear in the probability. Laminar flow satisfies it, and so does every mixture.
3. *Growth per strength (Ignatius), `JUDGED`.* If a motion lasts, ln E stays bounded, so the average of d ln E/dt is zero. This differs from the energy balance only if growth and strength are correlated. It can't tell one lasting motion from another.
4. *The reversed twin (Sibylla), `JUDGED`.* A disturbance and its reverse have equal pair averages, but the inviscid gain of net streamwise vorticity, -∫ v dw/dz at the symmetry plane, is the same for both while their vorticities are opposite. One is fed, the other drained.
   *Limit:* this doesn't show which one lives; both take the same energy from the mean.
5. *Steady repeating patterns (Konrad), `HINT`.* A steady pattern in the flow G x, repeating after a step p: subtract its equation at x from the one at x + p. Only carrying is left, (G p).grad u = 0. If it varies in every direction, G p = 0 for each repeat, and two repeats leave simple shear only.
6. *Convex growth (Evander), `HINT`, mathematics textbook.* L(q) = growth rate of <E^q> is convex with L(0) = 0. If L(1) = 0 (level average energy) and strengths wander, then L'(0) < 0: single swirls die. If L'(0) = 0, then L(1) > 0: the average grows without end. Ways out: a source, or swirls that act back on their own shear.

**Outcome.** No equation. The four proposed ones were parked by a tester (`ideas/round_4/test/hortense.md`); Konrad and Evander then gave theirs up in their replies.
**A mistake of mine.** I told the owner that three inventors had found nearly the same rule ("one swirl leaves one like it"). The tester showed they are different conditions: Ignatius averages d ln E/dt, Evander the growth of average E, Konrad asks for a turning point in strength. I had matched words, not equations.
**Taught.** Compare ideas by their equations. And ask each author for one reply before moving on: both replies went deeper than the test.
**Unsure.** Points 5 and 6 are with a judge as I write.

## 12-25, about 23:55, the two exclusions judged (Ada, from Balthasar's report)
**Question.** Do points 5 and 6 of the entry above hold, and how far? They would let us drop whole families of ideas at once.
**Outcome.** `JUDGED` (`judge/round_4_exclusions_derivation.md`), both narrower than their authors said.
- *Point 5.* The step (G p).grad u = 0 is right. The heading "lives only in simple shear" is not: a wave a cos(kz) across plane strain is steady and repeats. It holds for a pattern that repeats in a plan **and** varies in all three directions, in a uniform gradient. For a mean U(y) the statement is empty, so steady waves in a channel are untouched.
- *Spacing in height.* That no equation chooses it, and that this reaches walls, is not proved.
- *Point 6.* Right when shears are independent and swirls share nothing. There is a third way out besides a source and self-action: swirls that share energy. It says nothing about the exact equations, nor about average closures that carry a source, such as form 1c.

**Taught.** An exclusion is worth as much as its conditions. Both authors, giving up their own idea, drew the closed area too wide; test a "no" as hard as a "yes".
**Unsure.** Whether lone steady states of finite height exist at all.

## 12-25, late, does the renaming rule fix the ring sum? (Mathilde)
**Question.** Pair averages lose the rings: products of couplings that close round four waves. In an eight-unknown example with equal inertias the renaming rule (Kelvin's theorem) fixed a ring at 3/2 of a coupling. Does it do so in a fluid, with real wave numbers?

**Reasoning.** Use waves of definite spin, m = signed wave number, f_abc = H_a.(H_b x H_c):

    du_a/dt = (1/2) sum f_abc (m_c - m_b) u_b u_c
    rule, for four waves:   sum over inner n of  m_n [ f_abn f_ncd + f_bcn f_nad + f_can f_nbd ] = 0

Multiply by a third coupling f_cdg and a weight W(d,g), and sum. Two of the three terms are rings, the third is a square:

    Ring[m_e W(d,g)] + Ring[m_e W(g,d)] + Square[m_c W(d,g)] = 0

If W is even in d and g, then Ring = -(1/2) Square, exactly. If W is odd, the line reads 0 = 0. If the weight holds m_e in another power, or the energy of e, the rule doesn't apply.
The exact equations choose the weight, not we. At the order where rings first enter, d⁴/dt⁴ of sum h_i E_i, I expanded it for one ring: 1920 terms. By linear algebra it isn't in the set the rule can remove.

Why it fails, in one picture: let one flow carry three vorticity-like fields. The volume w1.(w2 x w3) they span stays with the fluid. That is the rule. The energy hand-down is this volume times a weight that depends on the three wave numbers. Stirring changes the wave numbers, so the hand-down fades by the change of the weight. The rule knows nothing of it.

**Outcome.** `HINT` (`ideas/round_4/mathilde/rings.md`, four scripts; unjudged).
- Fixed: rings with the weight above, and the cancelling of rings against own losses for a long stirrer (-0.91, -1.07, -1.03 at 10, 30, 100 times longer; -1 is exact carrying).
- Left over: it grows as (stirrer wave number / trio wave number)². 0.01 to 0.03 at a ratio of 0.1; between 0.2 and 4 times the own losses at a ratio of 1. Not small where it matters.
- Rings over squares isn't one number: +0.58 ± 0.10 and +0.07 ± 0.06 in the same made-up field at two sizes.
- Energy is kept in any case. Possible averages are not guaranteed: one stops by dropping the fifth-order part.

**Broke on.** The step from the example to the fluid. Equal inertias had removed the weight, and with it the physics.
**Taught.** The rule ties couplings to couplings. It holds no energy and no time, so it can't set how long swirls remember, and that is the unknown in pair closures. Before building on a neat number from a small example, ask what the example set equal.
**Closed.** Getting a number, or the ring sum, from the renaming rule. **Not closed:** computing rings (the trio form does part of it), the whole ring series at once, special spectra. A form that carries rings can use the long-stirrer cancelling as a free check.
**Unsure.** The non-removal rests on one program with one built control; somebody else should redo it. The ratios are a fourth derivative at a Gaussian start, not a settled flow. The wide-band case was too noisy to use.

## 12-25, corrections and round three, which was missing here (Ada, after Ansgar's reading)
**Corrections to "from the first form to form 1c".**
- I wrote that the step that fails in weak shear "is" the product of memories. The report (`judge/weak_shear_chain_report.md`) names that step in one setting, given stirrers in weak shear, and says it isn't shown to be the cause of 1c's miss.
- I gave box numbers without what was asked. The marks then were a box constant of 1.5 to 1.7 and a skewness near 0.5 to 0.57.

**Round three (12-25, night to noon), all by their makers' or testers' word, `HINT`.** Question: how does a swirl's memory end, if no number may be put in?
| Idea | Where it stopped |
|---|---|
| Summed ladder (Folke): the memory of a memory of a memory, summed to the end | an exact expansion already known (Mori, Lanczos). Cut at a finite depth without outside loss it gives a time of zero or infinity |
| Outside wind (Runa): each size is stirred by the slightly larger ones | paused; swirls of like size have no bound |
| Like-size group (Noemi): a band that feeds itself its own surroundings | parked; its loops ran away in the made-up tests |
| Trio form (Celeste): one memory for the three together, shared pushes included | keeps energy and exact linear motion; possible averages not met; about 10 TB for each age between walls, so it can't be run |

**Taught.** *A test with given stirrers can't pick a form.* Stirrers with the same averages, once round and once in linear polarisation, gave 5.19 and 2.26 for one pair. The averages don't fix the answer, so agreement in such a test means little.
**Files.** `ideas/round_3/`, `pieces.md`.

## 12-25, late, are a swirl's partners strangers? (Ansgar, outside reader)
**Question.** Pair closures see couplings only as squares. If two motions share all squares, energy law and losses, do they settle to the same exchange? If not, no memory can repair forms like 1c.

**Reasoning.** Take strengths x_a in trios, with loss n_a and random feeding that alone would hold energy F_a:

    dx_a/dt = c sum_t A^t_a x_b x_c - n_a x_a + noise(2 n_a F_a),    A^t_a + A^t_b + A^t_c = 0

*Twin:* flip the sign of one whole trio. Every square stays. On six swirls (edges of a tetrahedron) with four trios (faces), renaming x -> -x flips two faces at a time, so only sigma, the product of the four signs, has meaning. Two classes, one ring.
With T_t = <x_a x_b x_c>, E_a = <x_a²>, n_t = n_a + n_b + n_c, and s = {i,l,m} the other trio on edge i of t = {i,j,k}:

    n_t T_t = c sum_i [ A^t_i <x_j² x_k²> + A^s_i Q_i ],     Q_i = <x_j x_k x_l x_m>
    (n_j+n_k+n_l+n_m) Q_i = c { (A^t_j E_k + A^t_k E_j) T_s + (A^s_l E_m + A^s_m E_l) T_t        squares
                              + (A^u_j E_l + A^u_l E_j) T_v + (A^v_k E_m + A^v_m E_k) T_u }      ring, u and v the other two trios

The first line is exact, the second holds to the order where rings enter. Define the memory by T_t = c theta_t B_t, B_t = A^t_a E_b E_c + A^t_b E_a E_c + A^t_c E_a E_b. Then

    theta_t = 1/n_t + c² [squares] + sigma c² [ring] + ...

So how long three swirls remember each other depends on sigma, which pair averages don't hold.
*Half-spread rule:* a squares-only closure gives one answer h for both twins, so it misses one of them by at least |ln(h+/h-)|/2.
*Why per cents matter:* for N = theta N1(R), N1 of power 3/2, shear left out of the memory, R = R_w/theta² gives kappa = kappa_1/theta and Ko = Ko_1 theta^(-2/3).

**Outcome.** `HINT`, unjudged (`ideas/round_4/ansgar/card.md`). Exact fractions on five made-up nets: twins agree up to c³, differ at c⁴, and only sigma matters. The size at turbulent strength is **not known**; the program doesn't print it.
Line fixed before any size: 40 nets, D = |ln(h+/h-)| where the busiest trio's memory is half its weak value. At most 0.05 in 36 nets: partners may be treated as strangers, and ring work stops. At least 0.20 in 20 nets: no new squares-only form until somebody shows that rings cancel in a fluid. Otherwise no decision.

**Broke on.** Nothing yet. The assumption at risk is "partners are strangers".
**Taught.** Ask whether the missing quantity is a function of what we carry before looking for its formula.
**Unsure.** A fluid has many rings of both signs, and they may cancel. A large D closes "derived", not "right". A small D still leaves 1c far over the cost line. My view of a short equation with nothing fitted, right on every row: unlikely, not excluded.

## 12-25, a correction to the correction (Ada)
The mark for the box constant is **1.45 to 1.79**, not 1.5 to 1.7. The older pair had no source; a judge had said so, and `pieces.md` replaced it on the same day. I copied it from memory. Take marks from the marks file, never from memory.

## 12-26, 00:10, the ring negative judged (Ada, from Clemence's report)
**Question.** Mathilde gave up their own idea. Is the "no" right, and how wide is it?
**Outcome.** `JUDGED` sound with limits (`judge/round_4_rings_derivation.md`), confirmed by a second method and a larger exact rank test. Short proof: of the 1920 terms with which rings enter, 228 have no wave the rule can act on.
Allowed wording: "At the order where rings first enter, from a Gaussian start in a round field with free spectra, the renaming rule doesn't reduce the ring sum to squares, and by itself it supplies no number and no lifetime."
**Corrects the entry above.** (1) For like sizes rings do *not* add to own losses; they oppose and exceed them (a wrong sign in Mathilde's table). (2) "Can never set a lifetime" is too wide: the rule used together with the dynamics is open. (3) Ring over square, sharper: +0.675 +- 0.052, +0.251 +- 0.006, +0.042 +- 0.003 for one field at three sizes, so clearly not one number.
**Taught.** Rings are as large as what pair equations keep, and of the other sign, at least at the start of motion. That makes the settled question (are partners strangers?) the right one to ask next.
**Unsure.** All of this is at a Gaussian start. Nothing here is about a settled flow.

## 12-26, are a swirl's partners strangers? The six-swirl test gives no decision (Isidora, examiner)
**Question.** Ansgar's twins share every squared coupling, loss and feeding, and differ only in sigma, the product of the four trio signs. Do they settle to the same exchange h? Lines were fixed before any size: D = |ln(h+/h-)| at most 0.05 in 36 of 40 nets, or at least 0.20 in 20 of 40.

**How.** Steady moments as a linear problem, no time stepping; strength c set where the busiest trio's memory is half its weak value. Gaps in the test were filled in writing first.

**Outcome.** `TESTED`, no judge yet. **No decision, not near either line.**

| | D <= 0.05 | D >= 0.20 | median D | largest |
|---|---|---|---|---|
| as written (38 of 40 settled) | 23 | 2 | 0.037 | 0.34 |
| F 1/10 -> 1/3 (40 settled) | 23 | 1 | 0.039 | 0.27 |
| n -> k^2 (39 settled) | 25 | 2 | 0.029 | 0.31 |

A squares-only closure must miss one twin by D/2: 1.8% in the median net, 17% in the worst. Controls: flipping two faces and equal feeding pass; a random run agrees on two nets; the c^4 algebra is met at c = 0.01 of the strength scale, but my tolerance at 0.1 and 0.05 was missed.
Other strengths were done for five nets only (time limit). In those D grows with stronger pushing.

**Broke on.** Nothing broke. "Strangers" isn't exact, and isn't plainly wrong either.
**Taught.**
- The ring sign changes settled exchange, mostly by a few per cent, with a long tail.
- An Edwards-type squares-only estimate gives 12% too much on these nets (median), several times the sign effect. How squares are treated costs more here than the lost sign. This is not form 1c.
- Two degrees that agree don't prove a moment solve has settled: a poor bell-curve width can hold D steady while the memory is a quarter off. Check a second width.

**Closed.** Nothing. By the card there is no second net.
**Unsure.** Whether many rings of both signs cancel or add in a fluid. Whether "half" is the right strength for a cascade. Neither can be read from six swirls.
**Files.** `ideas/round_4/test/isidora/` (report, objections, programs and logs).

## 12-26, what does a pair equation between walls have to cost? (Ragnar)
**Question.** One wall solve of form 1c was put at 5 to 25 days. Is that the program or the equation?

**Reasoning.** Count one steady solve as evaluations x (exchange + fading + memory + cap).

    exchange, fading:  pairs of heights x ages x terms x (one sum over partner waves)
    memory:            waves x ages x N³
    cap:               waves x ages x (one map: least of tr(S M) + tr(R M^-1), 0 < M <= 1)

The cap took 90 to 98%: 5 million maps at 1.7 s. But only about 10 motions are cut, so with K = M^-1:

    K = 1 + V V^H,  V of size N x p:   minimise  tr(S K^-1) + tr(R K)  over V
    proof that it is the full answer:  R - M S M >= 0   and   tr[(R - M S M)(K - 1)] = 0

Same map, small unknown. Second point: carrying by U(y) gives each leg a phase exp(-i k_x U(y) t). Where three legs meet at one height these multiply to 1, so they can be removed exactly before any sum.
For the waves: averages are smooth in log k, so about 8 per decade do. But each wave still needs 1200 to 2000 partner points.

**Outcome.** `HINT`, unjudged, made-up functions only (`ideas/round_4/ragnar/card.md`, scripts beside it).
- Map by cut motions: 0.048 s at N = 48 (line 0.05), 10 of 12 certified (line 10). A pass by a hair. 12 to 17 times faster than the archive at like size, on other matrices.
- Waves: 1% at 6 per decade, 1.37% at 7, 0.81% at 8 on the wide range. Passed by the letter, not cleanly.
- One solve at Re_tau 180: 3 to 15 core hours by timed speeds, 19 to 116 at 1e9 per second. Growth about Re^0.75 if heights can be compressed, about Re² if not.
- Our line for that growth is about 5.5 at 180. So: near it, not safely under it. Nothing found that forbids it.

**Broke on.** My own first guess. I took 400 partner points per wave and expected log-spaced waves to pay at 180. They don't; they only tame the growth.
**Taught.**
- Look at which step holds the days before blaming the equation. Here it was one matrix problem solved at full size for a small answer.
- Removing the largest cost isn't enough: without the cap the old count was still 51 core hours.
- Exponentials for the memory change this equation (fading isn't constant, the cap looks at every age), and a steady state doesn't need them.

**Closed.** Nothing. "Pair equations are too dear by nature" isn't supported.
**Unsure.** The number of evaluations (I took 10 to 30, untested). Whether compressed heights survive S <= R; that decides everything above Re_tau 1000. Whether the count of cut motions grows with speed. Cheap physics isn't right physics: 1c still misses weak shear.

## 12-26, about 00:40, planning the twins in a fluid (Ada, from Theodora's plan and Philomene's gate)
**Question.** How do you change the signs of trios in a fluid so that only rings feel it?
**Reasoning.** Put a sign e(k,p,q) = +1 or -1 on each whole trio, the same for its mirror. The field stays real and free of divergence, and energy holds trio by trio, since each trio keeps its own. A pair equation holds each trio twice, e times e = 1, and sees nothing.
- *Flipping all like-sized trios does nothing.* A closed ring has an even number of trios, so the signs cancel. In a box with like-sized waves only, that flip is just u -> -u, the same flow. The first idea for this test would have reported "no effect" whatever the truth.
- *Random signs break slow carrying.* A long wave's effect on a trio cancels only if the trios before and after share a sign. So signs are tied together around longer waves; about 45% of the rings still change.
**Outcome.** `JUDGED` as a plan (`judge/twin_box_plan_gate.md`): frozen with nine conditions, not run.
**Taught.** Before testing a change, ask whether it is only a renaming. And a gap between true and random signs would not show that pair equations are wrong for the true ones, because true signs obey exact laws and random ones don't.
**Unsure.** Whether the box has enough range to decide. The judge thinks "no decision" is a likely outcome.

## 12-26, is the cap really cheap, and is 1c near the cost line? (Thorvald, examiner)
**Question.** Ragnar put one wall solve of form 1c at 3 to 15 core hours at Re_tau 180, growing as Re^0.75. Does that stand on the archive's own matrices, with compressed heights, and by hand?

**How.** Lines first. Both map programs on the same matrices and machine, with a certificate of my own: for any M, scale A = c M S M until A <= R; then

    least value >= tr(R - A) + 2 tr (S^1/2 A S^1/2)^1/2,     gap = value reached - this bound

Then made-up wall-like averages with 7 to 13 cut motions at three sizes, compressed two ways; then his log-spaced transform, gain minus loss.

**Outcome.** `TESTED`, no judge yet (`ideas/round_4/test/thorvald/`, report, lines, programs and logs).
- The map: right (38 of 38 certified), 12 to 19 times faster at full size, but **no faster than the old program at half-channel size**. The mirror symmetry did most of it.
- Compressed heights survive S <= R: broken by 0.1%, answers within 1%, except where hardly any stress survives. Store grows as Re^0.8.
- The transform needs about 24 waves and 100 points, not 19 and 40.
- Corrected: **6 to 82 core hours at 180, middle 21; growth about Re^1.0**. The line for that growth is 2.4. So 1c is "between", not under it.

**Broke on.** The count's untested step, not the one everybody watched. Check B interpolated log R, which a separable transform can't do.
**Taught.**
- Compare old and new at the size that will be used, on the same matrices. A factor of 17 at one size was 1 at another.
- Leaving out nearly empty motions costs more than compressing them badly. Keep the border at 1e-5 or lower, even when the compression error is 1e-3: false cuts there are harmless.
- Taking carrying out by phases leaves exp(-i k_x [U(y1) - U(y)] t), since the third leg sits at another height. It leaves the sum over partners but not the ages.
- A made-up test in which the cap takes 0.1% tests nothing. Look at the reference first.

**Closed.** "The cap makes pair closures too dear": no. The exchange sum is now the larger part.
**Unsure.** How many evaluations a steady solve needs (10 to 30 assumed, 100 not refuted); real averages instead of made-up ones; whether a better transform wins back a factor of 3 to 5.

## 12-26, can a swirl be held by the shear it has eaten? (Osric)
**Question.** A steady state needs something that answers a swirl's own strength. Can the local, temporary loss of shear do it, with size and recovery time from the equations?

**Reasoning.** Split u = U(y) + û (patch, varies slowly along the wall) + ũ (swirls), s = dû/dy.

    patch:   dû/dt = L[U]û - patch on itself - div(σ - <σ>) - grad p̂,      σ = swirl stress in the patch        exact
    ledger:  net take of swirls from patches = - ∫<ûv̂>U' dy - nu ∫<|grad û|²> dy                               exact, steady

So swirls pay for their eaten shear only as fast as others (smaller swirls, viscosity) wipe the patch: brake = r <û²>. Three more facts:
- *Clock.* Without viscosity and rotation a wave in uniform shear S+s(t) knows only the tilt ∫(S+s)dt. Eating delays growth and uses up shear; it never makes a swirl.
- *Ceiling.* A burst of height l takes at most S² l³/24 (Φ = momentum moved, W = S∫Φ - ½∫Φ'²). The mean gives twice that; the other half stays as steps to be wiped.
- *Averages.* d ln E/dt = a(S+s) - d + random, ds/dt = -m(E-E0) - r s, <s> = 0. Then S = d/a for every m and r, and <E> = E0 from the stress.

Three forms. A, sheets with linear swirls, reloaded by the mean stress in about S l²/u_tau²: nothing from outside, two choices. B, a ledger of bursts: height and rate missing. C, patches as pair averages with computed memory: one border number b; with b = 1 a pair closure like 1c.

**Outcome.** `HINT`, unjudged (`ideas/round_4/osric/card.md`, program and log beside it). Eating settles the strength, not the slope. Without wiping, the slope goes back to a mean flow neutral on average. With wiping, the rate is like-sized swirls acting on each other: N. As a separate road it closes at the recovery time.

**Broke on.** The hope that a local loss of shear brings its own recovery time. Reloading by the mean does bring one, but takes nothing from swirls on average.
**Taught.**
- Ask who wipes the patch, before asking how the patch brakes the swirl.
- Setting the strength and setting the slope are two questions. Momentum answers the first.
- Mathilde's family is singled out by "a patch's momentum flux is its own swirls' stress". That picks c = 1 and still gives no number.
- With rotation, simple shear has lasting growth and eating stops it at S = 2Ω. Plain shear has no such growth.

**Closed.** Nothing by my word. **Unsure.** The average rule holds for swirls of fixed shape. If changing profiles feed swirls that the mean doesn't, form A escapes. Test, minutes: made-up wobbles on a public stable channel mean; is the average log growth below zero even at wobble = mean shear?

## 12-26, can linear swirls live on a stable mean whose sheets wobble? (Wilhelmina, examiner, on Osric's card)
**Question.** Osric's form A (one swirl, one sheet, nothing exchanged) was set aside because its mean "must be neutral on average". Is that so?

**Reasoning.** Lay patches on a stable mean: flattened in the middle, steep at the edges, zero in the average. For sheets the normal velocity stands alone,

    (d/dt + i k_x V) lap v - i k_x V'' v = nu lap² v,      V = U + û(y,t)

so only the *bends* V'' can feed a wave. Waves without variation along the stream die on any sheet. Read the average log growth.
By hand, three corrections to the card:

    a quiet sheet:   dV/dt = G + nu V''              refills by viscosity, in l²/(pi² nu), not in S l²/u_tau²
    burst:           shear falls S -> 0, refills evenly: mean shear S/2, the mean pays S² l³/24, the patch pays 0
    sheets:          r <û²> = nu <s²>                the forgetting rate isn't missing there

So "the other half must be wiped by somebody" was a slip: s had been counted from the shear before the burst, not from the mean.

**Outcome.** `TESTED`, no judge yet (`ideas/round_4/test/wilhelmina/`): **no decision** for form A, the idea parked. With at most the mean shear eaten, and back within S l²/u_tau², every wave dies (best -0.15 against -0.62 to -2.75 on the mean alone). Growth starts when patches of height 0.4 lose 1.2 to 1.6 times the mean shear. A patch emptied to the bottom loses about that much, since it starts above the mean.
**Broke on.** F4's fixed swirl shape, as a step that closes A. Also my own line: I took "loses the mean shear" for "emptied".
**Taught.**
- A wobble with zero average starts above the mean. Fix what "all eaten" means before fixing a line on it.
- The mean push is the same at every height. It moves a sheet but doesn't shear it.
- A made-up wobble feeds swirls for free. In a real one the swirl pays: exactly, <E p> = -nu <s²>, p the feed by the patch per energy. To live, a swirl must take while weak and pay while strong.
- Laminar flow at this speed is itself unstable to sheet waves, so form A always has some motion. The question is whether its mean looks turbulent.

**Closed.** Only this: independent wobble of these shapes, no more than the mean shear eaten, reloaded within S l²/u_tau², doesn't keep a linear wave alive on this mean. **Unsure.** Edges that spread while they refill; whether self-made wobble can be bursty enough. Next on paper: the two averages above against the ceiling of one burst.

## 12-26, can a swirl live by bursts on its own sheet? (Osric, reply to Wilhelmina)
**Question.** Form A must meet two averages at once, log growth and energy. Does the ceiling of one burst, with viscous reloading, allow it? And can waves on sheets be wall turbulence?

**Reasoning.** w = E/<E>, p = feed by the shear wobble s per energy, t = turbulent stress.

    <p> + <q> = 0,   <E p> = -nu <s²>     ->     rms(w-1) >= ( <p> + nu<s²>/<E> ) / rms(p)          exact, steady
    ceiling:  w <= about U'² l²/(6t)  = 3 to 15 at Re_tau 190                                       so the averages can be met
    momentum: a burst moves at most U' l²/4, refilling takes l²/(pi² nu)
              ->  share of t carried <= about (pi²/4) nu U'/t,  0.2 to 0.3 here, falling as 1/y+     l drops out
    any bursts:  shear eaten at y - shear given back by edges at y = +nu T U'''                     exact

On sheets v is fed by the bends V'' only. The part across the wave, u2, takes momentum and gives nothing back. No streak feeds v and no roll is made.

**Outcome.** `HINT`, unjudged (`ideas/round_4/osric/reply.md`, program and log beside it). The averages don't close form A. Isolated bursts at a fixed height can't carry the stress, by an estimate good to a factor of 2. Osric withdraws form A as an equation: what is missing is the streak feeding the roll, and the smallest repair (one oblique pair and its beat) is the restricted model with one wave, published slope constant 0.53. The idea stays parked.
**Broke on.** "The mean reloads the patch." A push equal at every height restores no shear; only viscosity, or the edges of other bursts, do.
**Taught.**
- Energy and log growth together ask for little. The momentum moved per burst, over the time to refill, asks for much. Check that first.
- A patch emptied and refilled by viscosity starts below twice the mean shear.
- Before building on one wave plus its mean, look at 1951: Meksyn & Stuart had it.

**Closed.** Nothing by my word. **Unsure.** Bursts that wander in height can reload each other without viscosity; not excluded. The factor in the stress share.

## 12-26, can pair averages be ruled out near a wall? (Perdita; tested by Lysander, judged by Evadne; entered by Odette)
**Question.** Can one prove that no equation on R and U gives the mean flow for every flow, with nothing fitted? It would have saved months.

**Reasoning.**
*Steady flow leaves no twins.* N = -(L R + R L^H), so the same R and U mean the same N. A rule with the answer inside,

    N = -(L R + R L^H) - (w + |P|/E)(R - E R^) + P R^,     E = tr R,  P = 2 Re tr(L R),  R^ = R_d/tr R_d,  any w > 0

makes no energy, keeps averages possible, and has the true state as its only steady state with motion. So "any function" can't be excluded. It breaks linear response and is no use as an equation. For *starts* it can: u' and -u' share R and U, and N changes sign.
*Squares only, on a net.* Two chains of swirls lead from u to v, closed by the shear S. Opposite signs of the chains: v gets nothing, laminar. Equal negative signs: a turbulent state at S_c = n(n²+2P²)(n²+4P²)/(2P⁴). All squares agree, so a squares-only rule with one answer per start misses one of them.
*Could two fluids be such twins?* Put a sign e(k,p) on each whole trio. If the renaming rule holds for both,

    X + Y + Z = 0  and  e1 X + e2 Y + e3 Z = 0  for all fields     ->     e(k,p) e(k+p,q) = e(p,q) e(k,p+q)
    ->  e(k,p) = s(k) s(p) s(k+p)                                  that is only u_k -> s(k) u_k

The sum over heights stands behind one sign, so walls change nothing.

**Outcome.** `JUDGED` (`judge/no_go_pair_averages_derivation.md`), mostly with limits; the wordings there bind. No proof reaches unforced wall flow with true signs, and none that pair equations work there. The idea "a no-go exists" is parked by the examiner.
**Broke on.** "Same squares, other signs, so squares can't be right": at least one of the pair isn't a fluid. Also "the twin box can never show ...": the mean over all signs is itself a squares-only rule, and "they matter" would show that it misses the true run.
**Taught.**
- Before asking for "a rule", say what may stand in it. Without a list of terms, or a cost, the question has the empty answer yes.
- Ask whether a twin obeys the exact laws before building on it.
- Many copies with random couplings have walls, shear and an exact pair equation (at the level of counting). Try any no-go on them first: it must break there.
- Knowing the shape of R is knowing the whole answer less one number.
- On two made-up nets, how squares are treated costs more than the lost signs (`TESTED`).

**Closed.** For steady wall flow: "the full R and U don't hold enough", against unrestricted functions; and showing by signs on whole trios that a squares-only rule must miss one of two fluids. The theorem needs all waves; nets cut to few waves aren't covered, and the true flow cut to such a net breaks the renaming rule too.
**Unsure.** Phases instead of signs. A lower bound on what squares leave out in one settled wall flow: the step nobody has.
**Files.** `push/no-go/` (report, card, reply, test, scripts, logs).

## 12-26, can neighbouring bursts give each other's shear back? (Florian, tested by Gideona, judged by Hyacinth, from Horatio's report)
**Question.** A swirl flattens the shear that feeds it. If neighbours reload it, does a population of bursts of all sizes close by itself?

**Reasoning.** Column V = U + û at one place, bursts that move momentum Φ(y), zero at the patch ends, nothing traded sideways:

    ΔV = Φ',  Δs = Φ''                           shear is moved to the ends, none made or lost
    t'' + nu U''' = 0                            the shear account: momentum differentiated once, nothing new
    Σ∫(s_found - U')Φ = ½Σ∫Φ'² - nu T<∫û'²>       energy, any overlap
    levelling by a share a:  A² = ∫Φ'²,  B² = ∫(U - patch mean)²
        (2-a)/(2a) ΣA² <= Σ∫U'Φ <= ΣAB     ->     work of the mean <= 2a/(2-a) ΣB²,   random bursts: aΣB²

So arrangement is worth at most 2/(2-a) in work, for the same bursts under the same profile. The accounts leave rate and size open: strangers with n l³/12 = t/(aU') meet them for every profile that momentum allows (t U' >= 0, t/U' finite), exactly for small bursts.
Closing needs a law for the next burst. Tried: a burst leaves seeds (K), tilting ripens them, neighbours wipe them. Given K the count matches. A second form handed leftover swirl to the neighbours.

**Outcome.** `JUDGED` for the accounts, with the wording in `judge/neighbouring_bursts_derivation.md`; no equation. Forms withdrawn by the author. Of five made-up K three settled, none with even y U', two gave no solution. The idea is parked. All pages: `push/push-neighbours/`.
**Broke on.** "The balance of eaten and returned shear holds something more than momentum." It holds less. Also: "a law without a length gives a log law by itself"; on a range of 18 in size it didn't.
**Taught.**
- Any law for the next burst that settles obeys all accounts of the column, so they can't choose it.
- A clever drawing of who reloads whom is not closure: neighbours reload each other at any rate.
- Size proportional to height with a rate per turnover, put in by hand, passes the test with c exactly. Passing is no evidence.
- "Independent of the shear" isn't "random": bursts on a timetable are blind to the shear and still do better than random ones.
- Limited swirl energy limits how short a burst can be. What holds for laminar flow too can't limit how rare bursts are.

**Closed.** Only this: closing a population of bursts by the accounts of the mean and of the column alone. **Unsure.** Whether the swirls' own equations fix what one burst leaves behind. That is the thing to derive before anybody takes this up again.

## 12-26, can the largest motions be followed exactly, with no border mattering? (Imogen's team: Lucasta; tested by Oriane, judged by Wendeline)
**Question.** The restricted model drops what waves do to each other and gets a slope constant of 0.77 instead of 0.40. Which dropped piece does it? And is there a form in which every size is large for its smaller neighbours and small for its larger ones?

**Reasoning.** *Budget, exact.* For each length kx: take - viscous loss = bill, and the bills add to zero. With s the largest squeezing rate of the motion uniform along x,

    bill(kx) <= <(s - nu kx²) e> < 0   for kx² > max s/nu        (e = twice the energy; border at most 8.9 wall units long)

*Border.* A(b) = mean flow with border b. Equal A at two borders means equal error at both, zero or not.
*Moving border.* Let larger waves join one thin slice at a time; each feels the older motion as a linear medium:

    da_P/dt = L a_P - int Gamma(s) a_P(t-s) ds + f_P ,   <f f^H> = Phi         Gamma, Phi: averages of four swirls, then six, ...

*Its cut:* a trio keeps the memory it had when its largest member joined. What the cut drops: a later wave P with velocity v changes T = <u_k u_p u_q> by

    -(1/2)[(k.v)²+(p.v)²+(q.v)²] T - [(k.v)(p.v) T(k-P,p+P,q) + two alike] + terms with grad v        (averaged over P and -P)

which cancels for carrying by a very long wave, and not for a wave of the trio's own size.

**Outcome.** No form survives; the idea is parked. `TESTED` (`push/large-exact/oriane/test.md`): the moving border is dead as an equation for wall flow. Its cut is undecided: box constant 1.85, moved to 2.19 by a hidden ratio of 1, or to no value. A chain of followed bands is undecided.
`JUDGED` sound with limits (`judge/splits_derivation.md`, use only its wordings): the bound on bills; what equal answers at two borders show; the laminar start; a sharp finite size ratio isn't an exact consequence of the equations. The slope error stays unexplained.

**Broke on.**
- "The flow settles at the cheapest length." With one shear for the whole flow only one length can live, and the published flows keep five or six.
- The moving border starts from swirls too small to live, so it follows laminar flow wherever that is linearly stable.
- "Smaller than all its members" hides a ratio of 1. It is exact at the moment of joining, and not after.

**Taught.**
- "No border" is a claim to check: look for the ratio inside words like "smaller".
- The border test (mark 3.3) shows that a form agrees with itself, not that it is right.
- On one made-up trio a wave of like size strengthened it instead of ending it (the judge's number, no second code). Don't assume the sign.
- Before using a published row as support, check which flow it is. And search the judged rulings your own brief cites: statement 4 was mostly there already.

**Closed.** Nothing but the exact forms named. **Unsure.** Whether payments between lengths have anything to do with the slope: runs that would tell are in the report, not planned. The one step that would reopen the rest is a closed formula for the dropped term at like size, with no free ratio.
**Files.** `push/large-exact/` (report, card, reply, lines, test, published work).

## 12-26, are a swirl's partners strangers, in a stirred box? (Anneliese, one run of Theodora's plan)
**Question.** A pair equation holds each coupling squared, so it can't see the signs of whole trios. Does the fluid, in a box of like-sized waves, feel them?

**Reasoning.** Exact equations, sign e = +1 or -1 on each trio and its mirror:

    du_k/dt = linear + stirring + P_k (-i) sum_{p+q=k} e(k,p,q) (k.u_q) u_p
    X = ln(h twin / h true) / (d ln h / d ln c)        h: loss in the waves not stirred, c: a factor on all couplings
    Y = ln(-uv twin / -uv true)                        in weak shear, sign tied to the trio's labels at birth

Form 1c's own program gives both twins the same averages, bit for bit, also over a put-back.

**Outcome.** `JUDGED`, upheld with limits (`judge/twin_box_result_audit.md`; its section 5 has the wordings; report: `push/twin-box/report.md`): **no decision.** Box A, no shear: no decision, X = +0.034 to +0.055 at the four points that count. Box B, weak shear: Small here, as the plan defines it: no change of -uv was measured, Y = +0.01 with 0 inside both intervals and no end beyond 0.023. Y isn't in units of coupling and can't be set beside X. Put-back ends a trio's life after about 6 time units, which may itself push Y to 0.
**Broke on.** No word in box A: at Re 4 both intervals lie inside 0.05, at Re 8 both reach past it, none reaches 0.10.
**Taught.**
- In box A the guarded sign change moved the loss in the unstirred waves measurably (unmarked, cause unknown). The twin hands down more, the reverse of the plan's guess.
- Plain and guarded signs gave no measurable difference at Re 8, the only strength compared; no mark. Carrying by swirls of nearly like size is in both and stays a possible cause.
- A sign fixed to the box label is seen by a pair equation after a put-back. It has to follow the moving trio.
- Test whether a check can pass before the run. The plan's step check could have failed through noise alone, and made-up numbers showed it in a minute.
- A harmless-looking line can give a sealed number away: the scatter of the power put in tells the stirred energy.

**Always said.** 0.10 was chosen after the six-swirl result and isn't that card's 0.20. In B waves get as short as 0.84 k0 and as long as 2.45 k0 in wave number, so some are less than half as long as others. Agreement of the two nets tests the number of waves only.
**For whoever builds an equation:** nothing about the physics may be taken from this, B's "small" included.

**Closed.** Nothing. By the plan no second box of this kind. **Unsure.** Whether the effect fades with many more waves or long carriers; whether it comes from rings or from carrying by swirls of nearly like size. Neither can be told from this box.

## 12-26, how long do swirls remember each other when shear acts too? (Marcellus' team)
**Question.** Form 1c gives too little momentum in weak shear and more than the exact equations in a small box. Can one statement about memory turn both? Can a memory under shear be derived with no number?

**Reasoning.** Exactly, dT/dt = (L+L+L) T + sigma(R) - Lambda T, and Lambda is the unknown.
- *Strength.* On a round state a rate that is one number per size can't be linear in S: no such number can be made from a traceless gradient. So "strong shear changes the memory" never reaches weak shear. (At a given present size; along a moved wave the fading does change.)
- *A very long partner* acts on the pair as a uniform gradient a. With any one number I per trio for the memory,

      T_thin = I (L_a R + h.c.)     ->     C2/C1 = (-1-s)/(7+s) = 4/5 at s = -11/3,  as q/k -> 0

- *First idea:* the closure's settled answer to main-flow shear should show the same ratio. It doesn't, but that comparison isn't fair:

      lopsided part / round part = forced k^(-2/3) + unforced k^(-2/3+d),   det D(2/3-d) = 0,  no shear in it

  If d > 0 the unforced part wins at small sizes, and "settled" depends on the distance from the stirring.

**Outcome.** `JUDGED`, sound with limits (`judge/memory_under_shear_derivation.md`); numbers screen-grade; 1c without its cap.
- No law. Written as pair returns, the loss for like-sized partners needs the average of four swirls. No way round was found on this route; that is no proof. One fault or two: open.
- d = 0.118 for 1c (three programs) and Kaneda at full strength, 0.086 at half, 0.055 with the memory held; -0.010 and -0.025 where each wave's rate follows its own energy (L'vov, Procaccia & Tiberkevich 2003). In these cases the sign turns with how the memory answers lopsidedness. No theorem.
- 1c's settled momentum: 0.50, 0.38, 0.33, 0.27, 0.21 at 3, 10, 30, 100, 300 stirring wave numbers.
- The miss stays: 0.243 with stirring kept, 0.385 stopped, asked 0.44 to 0.76. "No decision" by the two-setting line. The slow part neither explains nor excuses it.
- Form S (one rate per size, set by equal work) is dead by its line.

**Broke on.** Taking a closure's answer to a uniform gradient as local in size. In Form S: one rate for both work and direction.
**Taught.**
- Look for the unforced lopsided part before quoting a small-scale constant of a closure, and give the distance from the stirring.
- Kaneda's paper left such a part open in 2003, and our own fifth form had one. Search the archive for the *phenomenon*, not only for the form's name.
- Don't move two things at once. Shifting the stirring wave number also shifted R_lambda, and I read the sum as "stirring matters". At fixed R_lambda the change is less than half as large.
- A second program can confirm a number and still not answer the question: 0.408/0.035 was right and was the wrong partner.

**Closed.** Only Form S, and "strength of shear" as a cure for weak shear in the limit. **Unsure.** On which side of k^(-2/3) real turbulence lies; whether forcing went on in the 2002 simulation; what the cap does in a decaying state.
**Files.** `push/memory-derived/` (report, card, reply, marks, tests, second code, prior art).

## 12-26, why is the sum over partners dear, and why do steady solves crawl? (Fitzwilliam)
**Question.** What is the cheapest right way to sum over partner swirls, and how many rounds does a steady state need?

**Reasoning.** Both troubles are one: large slow swirls carry small ones along, so gain and loss are nearly equal and far larger than their difference.

    sum:      (p x q)² = (k x p)²  for p + q = k.  Left: terms p²q² that cancel down to k²p².  Right: k outside, nothing cancels for small k
    points:   sum_x W_kx F_xi F_xj = int f_i(p) f_j(k-p) dp   for every pair of basis functions; the right side is known exactly      -> x, W
    drift:    C_p, G_q ~ exp(-i p_x X), exp(-i q_x X);  p_x + q_x = k_x, so any X comes out of the sum                               X = age x U
    fading:   Q d_i d_j (a_j v_i) = Q (d_i a_j)(d_j v_i)      one derivative on each swirl: every part is positive
    rounds:   gain held, loss b implicit:   error shrinks by  1 - net/gross   a round, 0.93 to 0.99
              memory held, X(r) solved:     error shrinks by  0.14 to 0.17    a round, at every speed tried

**Outcome.** The sum: `TESTED`, no judge (`push/fast-sum/report.md`). The rounds: `HINT`; replayed in part, not repeated by a second program. 1% with 14 waves and 28 points, 60 times faster than before. 3 to 15 evaluations instead of over 100 with the old renewal, on form 1c in a round field; the same gain between walls on a made-up state.

**Broke on.** Three wrong turns of mine. A net of ages too short, found only because Kaneda's constant came out wrong. A shift guessed from the averages, which read noise at early ages. Weights from normal equations, which lose half the digits exactly where gain and loss cancel.
**Taught.**
- Look for the form in which the small quantity stands outside the sum, before buying points.
- Check a solver against a published constant before counting anything with it.
- A small residual isn't a near answer when gain and loss are both large.
- After a change to the numerics, rerun the reference too. Mine broke, and made the method look 100% wrong.
- Ask somebody else to break it: very long streaks slipped between my waves, and no average of mine had them.

**Closed.** "A sum on waves spaced by ratio needs 24 waves and 100 points." **Unsure.** The cap's kinks and a moving mean flow in the solve; Re_tau 5000.

## 12-26, does a swirl's memory depend on its direction, and do the equations say how? (Isaura's team: Tiberius; tested by Emerentia, judged by Radegund)
**Question.** In slightly lopsided turbulence, how does forgetting depend on direction at first order? Closures give four answers (held, half, full, by own energy). Can the equations choose, with no number?

**Reasoning.** Memory = average response of one swirl to a small kick, along fluid paths. No main flow.

    G = P(1 - nu k² tau + nu² k⁴ tau²/2) - (tau²/2) C[R] + O(tau³),   C_k[R] = 2 sum_p (k.R_p.k)(P_k p)(P_k p)^T/|k+p|²

exact in any single field, and linear in R: round and lopsided parts share one factor. Then come <uuu> at age³, and <uuuu> and <uuf> at age⁴.
- *Same pairs, other answer.* Any field held still by its own force is a steady solution. Take plane waves with uneven directions, or with uneven amplitudes: every even average of order 2n is lopsided by s, or by n s. Pairs agree, the rest doesn't.
- *Sudden addition* of a weak independent field w to a flow u: <wwuu> = dR times R, so

      d/dt dT = sigma'(R)[dR]        no term dR x T: old trios can't lose faster at once

**Outcome.** `JUDGED`, sound with limits (`judge/lopsided_memory_derivation.md`; its wordings bind; numbers screen-grade). **The question stays open.**
- At age zero the equations demand the formula above. 1c without cap meets it; held misses the lopsided term, a mixed-factor "half" misses half of it. Nothing follows for the ages that carry most of the exchange.
- If the law of the stirring is free, pairs don't fix this memory. Shown by smooth flows without exchange, unstable at the strengths used.
- 1c breaks the sudden-addition demand: raised by one factor at every size (round, steady, no viscosity), its trios start to grow at half the exact rate. Cause: the present R stands for the stirrers' past. Silent in a steady state.

**Broke on.** "Mixture" hid the assumption that strength varies. "Four swirls are missing" was read off flows that have no closed trio. "Idle" was measured by a window, not by where the formula holds.
**Taught.**
- Write the law of the stirring beside every "same pairs". If it is Gaussian and each stirring has one steady state, pairs of the stirring fix everything in principle, and no such counterexample can exist.
- A directional rate is a tensor with two shapes, not one number per direction.
- A rate that follows a wave's own energy isn't defined for a response along paths.
- In a steady state with given stirring the exchange is fixed by balance. Two closures can differ only in how it *answers*.
- Two cheap checks for any closure: its start, and whether its loss jumps after a sudden addition.
- An example that passes a line at one chosen setting shows "not zero", not a size.

**Closed.** Nothing but the wordings above. **Unsure.** The step from one swirl's response to the trio average; whether the free three-swirl part exists in turbulence stirred by Gaussian noise.
**Files.** `push/lopsided-memory/` (report, card, reply, lines, two tests, prior art, archive).

## 12-26, does the six-swirl table stand? (Osmund, recount of Isidora's 40 nets by random runs; entered by Ada)
**Question.** Isidora's word on twins in nets of six swirls came from a linear program for the settled averages. Gwendolyn's examiner found that its test for "settled" can be fooled. Does the word survive another method?
**Reasoning.** The averages of a stirred net can also be had by simply running it, du/dt = trios(u) - loss u + noise, and averaging over a long time. That has a sampling error one can see, and no truncation that can hide. D is the relative difference in the energy handed over between a net and its twin, which has the same pair averages of the stirring and other trio signs.
**Outcome (TESTED).** The counts don't move: D at most 0.05 in 23 of 40 nets, at least 0.20 in 2. The word stays "no decision". Single entries were wrong, one badly: net 16 had 0.211 and has 0.074 (it was marked unsettled). For the energy itself ten nets are off by more than 1%, the largest by 14%. D hides much of that, because both twins shift alike.
**What broke.** "Settled" meant that a larger truncation gave the same answer. The answer also hangs on the solver's limit of steps, which that test doesn't see.
**What it teaches.** A truncated answer needs a check by a method without truncation, not only a larger truncation. A difference between twins can look right while both are wrong.

## 12-26, does form 1c forget? (Theobald, from Honorine's team; checked by Philippine; judged by Severine; entered by Ada)
**Question.** Form 1c sums the exchange over all past ages of three swirls. That sum is finite only if their memory G fades. Does it, and can a steady state prevent it?
**Reasoning.** In small steps the cap is G' = (L - h - Lam) G with Lam >= 0, and it acts only where survivors G R G^H have reached R. A single motion g that lasts for ever therefore obeys (L - h - mu R^-1) g = i s g for some mu >= 0, an exact test on R and h. For one u and one v it reads tr(AR) > 0 and tr(AR)² >= 4 det A det R with A = L - h: the exchange has to drain the wave clearly more than the wave forgets. By hand, with E = 4, h = [[1, .1], [.1, 1]], R = [[2, -1.3], [-1.3, 1]]: 2e-9 is left at age 60 without the cap, 0.95 with it.
**Outcome (JUDGED, sound with limits).** The form of the equation excludes nothing. A stirred, sheared box of waves along k_x = 0 solves it with the cap and keeps one wave's memory whole; a thin fed shell in round turbulence does so without needing the cap. Round turbulence in broad bands forgets 2.5 to 5 times faster than it is drained. Between walls it is open. Narrow ridges of energy near k_x = 0, that is long streaks, are the likeliest place.
**What broke.** Three sentences of ours: "memory lasts if and only if the test says so" (several motions with different phases can last though it says no; a 3 x 3 example), "a range of lasting waves means no steady state" (phases can differ, gain and loss can cancel, R can shrink with the last age), and "-uv > 0 makes the loop of streaks and rolls damp".
**What it teaches.** The last age is part of the result until shown otherwise. Watch survivors against R itself, not only an eigenvalue test. A net with few directions near k_x = 0 can hide the trouble.

## 12-26, can averages be possible because a real process has them? (Serafina's team: Valerian; tested by Euphemia and Ambrosia, judged by Zenobia)
**Question.** Form 1c needs a cap that no equation of motion asks for. Is there an N that is the average of a random process, with exact linear motion, energy trio by trio, no effect of slow carrying and no free number?

**Reasoning.** Leave swirl a empty and unstirred; b and c, in decaying modes, push it with p:

    N2_aa = p T^H + T p^H,   T = -(L_a + l_b + l_c)^-1 p         the exact settled expression, negative in one direction
    door:  R_a f = 0, Q_a = 0   ->   f^H N f >= 0                an empty swirl can only gain

So a possible N is at least lam > 0 from N2 there, unless p is zero or an eigenvector of L_a. Exact motion agrees with the door: its average of three is zero at that start.
*A process that is possible:* many copies, true couplings dimmed by the memory A, signs white in time (variance 2 ds):

    N_aa = ∫ds [ w_a (R_b x R_c) w_a^H - Z_a R_a - R_a Z_a^H ],    dA/ds = -(1/2)(h_s + V) A         no shear in A
    held uniform swirl velocity, memory on the carried swirls:  tr(R [X,[X,R]]) = |[X,R]|²,  X = kV A^H A

The effect is zero if and only if A^H A commutes with R. Memory on the carrier only cures that, but the carried swirls then need one number for all heights.

**Outcome.** `JUDGED`, sound with limits (`judge/possible_averages_derivation.md`; its wordings bind; numbers screen-grade). No equation.
- No rule is at once possible from every start, right in weakly stirred settled flow, and regular in the weak limit up to an empty swirl. Settled flow never visits that corner: nothing follows for 1c or its cap.
- The seventh form is disturbed by long swirls (dead by the carrying line). With the memory on the carrier: dead between walls as written, its number goes to zero as shapes are added. With the largest singular value: parked, untested, a choice.
- Round turbulence: Kaneda's theory. Weak shear at S t = 2: 0.18 to 0.23, asked 0.44 to 0.76; no decision, since the control fell below the kill number too, and both forms lie below the control.

**Broke on.** Exact linear motion inside the memory of three swirls: given up to get the process, and probably what shear needs (not shown).
**Taught.**
- "Must be singular", "a cap is the price" and "the cheapest demand" all fell to one smooth counterexample. Try to build the exception before writing "must".
- Ask whether settled flow visits the state on which a proof rests.
- Possible averages and slow carrying don't exclude each other: published one-time closures have both.
- The nearest possible point lowers the total distance, not each error: uv got worse in 29% of repaired draws.
- A number made by averaging over all shapes of a wave has no limit between walls. Add shapes before believing it.
- A cost without a worked count is no reason to park anything.

**Closed.** The seventh form where swirls are few and lopsided, by slow carrying; the carrier form with a root mean square over shapes, between walls. **Unsure.** Whether pairs plus the average of three can be possible: the plainest form isn't (19 of 20 nets without shear, 20 of 20 with it).
**Files.** `push/possible-averages/` (report, card, reply, lines, two tests, prior art).

## 12-26, rings computed: the smallest closed equation that carries their sign (Gwendolyn, with Cordula, Drusilla, Ephraim)
**Question.** Pair averages see each coupling squared, so the sign of a ring of trios is lost. What is the smallest closed equation that carries it, keeps energy, keeps averages possible, ignores slow carrying and needs no number? Where do its lifetimes come from?

**Reasoning.** On a net, with r_t = T_t / sqrt(E_a E_b E_c) and beta_t the push of unequal energies on trio t:

    n_a (E_a - F_a) = c sum_t A^t_a T_t                                         exact
    r = c L beta,   L^-1 = N3 + c² W' Theta W + (terms from unequal energies)    W: trio -> four swirls

The off-diagonal part of W' Theta W joins two trios that share a swirl: that is the ring, with its sign. Theta is the memory of four-swirl states. Everything hangs on it:

    F1:  Theta = 1/N4                          outside losses only
    F3:  Theta = 1/(N4 + g lam), g = 1         as fast as the trios around it, chosen
    F4:  Theta^-1 = N4/2 + (N4²/4 + c² S/2)^(1/2),  S = W W' + V'V      the next rung is like this one

Positive energies (F1, F4) come from dividing the balance by E: sum n (1 - F/E) = c² beta.L beta >= 0.

**Outcome.** `TESTED` on made-up nets against lines fixed before (`push/rings/report.md`), round 1 `JUDGED`. All forms dead. The sign is carried (91 to 100% of counted nets by F1, F3, F4). Level: F1 23 to 33% too low, F3 within 3 to 4% in the median with its chosen number, F4 7 to 10%. A form without four-swirl states (F2) loses the sign in the hand-down. The idea is parked.
**Broke on.** "Four-swirl states die by outside loss" (F1); "the next rung is like this one" (F4); "four-swirl averages follow energies and trios at once" (F1, F3 and F4 in time: impossible averages).
**Taught.**
- Carrying the sign is the easy half. The lifetime of the states that carry it is the hard half, and it is the old question one rung up.
- A sentence can hide a number: "like the step before" is a ratio of 1. Move it by 1.5 and see.
- A good score at one chosen ratio is no evidence for the ratio when the test hardly feels it (3 to 4% for a factor 1.5). In a long cascade it would be felt in full: level ~ g^(-1/3), by the inventor's estimate, unjudged.
- Sign and level are separate problems: F4 has the best twin gaps and the worse level.
- Positive energies aren't possible averages. Check the higher averages, and check them in time.
- With spins, strong pushing leads to energies shared with helicity, E = 1/(p + q m), not to equal energies.
- Time reversal doesn't forbid a closed set of same-time averages to forget. dT/dt = u² - T² is reversible and forgets its start.
- A test that two cut-offs agree can be fooled. Random runs caught it.

**Closed.** Only these four forms. **Unsure.** Whether a loss for four-swirl states and their rule in time come out of one derivation. Whether rings matter at all at strong pushing: there ring forms were no better than squares-only ones (16 nets, no line set).

## 12-26, correction to "rings computed" (audit of round 2 by Corisande)
The entry above stands with these changes (`judge/push_rings_round_2_audit.md`, upheld with limits):
- **Helicity.** With spins, strong pushing doesn't lead to equal energies, since helicity is conserved too. F4 goes to E = 1/(p + q m). The exact net needn't: on one net it is up to 30% away at 1000 scales.
- **Positive energies** are proved for F1 and F4 only if every swirl is fed and has a loss.
- **"Smallest", and "it takes four-swirl states",** aren't shown: they rest on one failed smaller form. Read "a closed equation that carries their sign" and "in the forms tried".
- **F4 with many rings** is 5 to 6% too high, on six swirls 9 to 10%. It falls there by the narrowest count that kills, 3 of 6 nets, none a near tie; its impossible averages in time come in passing.
- **Strong pushing:** no clear gain over seeing only squares, not "no better". On the 13 of 16 nets where the bar has an answer F3 is better on 6; single nets miss by up to 0.6 to 0.7 in ln.
- **Large slow swirls** do no harm in F1 and F3; for F4 the test gave no decision.

## 12-26, is form 1c's program right? A second one, written from the equations alone (Anatole)

**Question.** Emmeline's program follows form 1c in real time in a small channel. A judge had found two faults in it. Does a program by somebody who never saw it give the same numbers?

**Reasoning.** The same equations, other means. The exchange is written on strains, Y = int [2 D* (C C) D + 4 D* (C H) e R] G^H, with C the survivors, H a partner's answer to a strain, D the strain of a motion. The cap is solved through its price:

    M = (1 + Lam)^-1,   Lam >= 0,   Q = R - M S M >= 0,   Lam Q = 0

These conditions prove the least change whatever way M was found, so nobody has to trust a solver. Lines and cases were fixed before the runs; somebody else compared (Casimira).

**Outcome.** `TESTED`: **agree** in the stirred and unstirred small flow (Re_tau 20), in a made-up case where the cap works hard (Re_tau 60, weak swirls), and in the start of the big case (Re_tau 150) at t = 0.4 to 1; at t = 0.2 there the word is "open". Energy within 0.2% everywhere the word is "agree". So the program solves the equation as written, on that net, to those times. Whether the equation is right wasn't asked.

**What broke.** Nothing in the first program. In mine: Newton stalled on 3 of very many maps, seen only because every map is tested; and I read <uv> through too low a polynomial, up to 0.3% off, which Casimira saw first.

**What it taught.**
- *Negative averages can come from the border's rule for births.* With births entering whole, none of my runs has a negative average. When a birth enters as the projector on motions above the border, as in the first program, mine goes negative too, at 1e-5 to 1e-6 of the largest. A motion below the border then loses its share of what the exchange gives. Words on small negative averages need this test first.
- *Weak swirls remember long.* At Re_tau 60 and energy 1 some motions still stand at the cap's limit at age 1.5, so there the last age is part of the answer. Strongly stirred swirls forget long before.
- *A line should be set by the faults it must catch.* 0.2% came from the two old faults; a line of 1% would have missed them. Even so one of them, put back on purpose, read "open" and not "disagree".
- *Pages meant for a second program must hold every definition:* eleven were missing, three would have been read wrongly.
- *A reading error must be measured where numbers are read,* not at the start and the end.

**Closed.** Doubt about the first program on these cases, at the sizes of the lines. **Unsure.** A longer last age, a finer net, later times, faults smaller than the lines.
**Files.** `push/second-program/` (report, numbers, agreement, questions, method), `push/second-program-comparison/`.

## 12-26, do the exact equations keep swirls alive on the test bench's waves? (Cressida)
**Question.** Form 1c is followed in real time on a small set of waves. If its swirls die there, is that the closure, or is the set too small to hold swirls at all?

**Reasoning.** Cut the exact equations to the same waves and modes, with P the projection on them:

    du/dt = P[ u x omega + U and U' terms + nu lap u ]          each draw
    dU/dt = 1 + nu U'' - d<uv>/dy                               one mean flow, <uv> averaged over the draws

Since P is an orthogonal projection and u.(u x omega) = 0, the cut exchange between swirls neither makes nor loses energy, exactly. What the swirls gain, -<uv>U', the mean flow loses. So the energy budget closes on the cut set as in the full equations, and living or dying is decided by the equations and the set, with no closure between. A closure stands for averages over endless draws; 128 draws from the same Gaussian start stand in for them. A control without the exchange between swirls (E0) shows what the linear terms and the mean flow do alone.

**Outcome.** "Lives for 20 units" in all three runs (half the step, other draws): the exact equations on the same waves keep swirls alive for 20 units, on average over the draws; 128 of 128 alive; from this start, in this box, on this net, without plane-average swirl, one mean flow for 128 draws. The control hadn't died by 20 units, but had 0.115 of its energy left against 0.56 to 0.57, and was falling 9.6% a unit. To t = 30 (no new word): on average over the draws <uv> stayed above 10% of the wall stress to 30 units in all three runs; 128 of 128 alive in each.
**Label:** screen-grade; plan judged (frozen with conditions), result not judged.

**What broke.** The idea that this set of waves can't hold swirls at all, for 20 units and from this start. What a word of form 1c then allows is in wording E of `judge/push_bench_real_time_gate.md`.

**What it taught.** With the exchange between swirls cut off and everything else equal, the energy fell to about a fifth of what it was with it, and was still falling. My reading, not a result: the exchange is what a closure has to get right here. Not shown: a steady state, life for good, real channel flow, other starts, boxes or nets.

## 12-26, correction to "do the exact equations keep swirls alive on the test bench's waves?" (audit by Hildegund)
The entry stands with these changes (`judge/push_exact_control_audit.md`, upheld with limits; the right-hand side was written a second time by the judge and agrees to round-off):
- **What decides living or dying** there: the equations, the set of waves, the start and the common mean flow. No closure for the exchange enters.
- **The fall came early.** Energy stood at 0.56 to 0.57 of its start at t = 20, and nearly all of that was lost before t = 10. "Kept alive" doesn't mean "kept at the starting strength".
- **Without the exchange** the comparison is from the same start, with the mean flow free to adjust, not "everything else equal".
- **One mean flow for all draws** is the right control for a closure of averages. Whether each draw would live with its own mean flow wasn't tested.
- A set of waves that can hold swirls for 20 units means that a "died" of form 1c by t = 20 can't be put down to the waves and box alone.

## 12-26, a saved state belongs to the processor that wrote it (found by Cressida, tested by Rosmarin)
**Question.** Can a long run be continued on another machine and still follow the same flow?
**Reasoning.** Our wall programs store the flow as coefficients in functions that come from an eigenvector routine. An eigenvector is only fixed up to its sign, and another class of processor may give the other sign: phi_n -> -phi_n. Energies don't change, but <uv> joins two functions, so the coefficients then describe another flow. Nothing in the program notices.
**Outcome.** `TESTED` for one run (RT6, restarted once at t = 4.60): no jump in six quantities; of 30 single sign changes tried on a copy, 28 would have been seen and the other two carry under a millionth of the energy. The run is kept. Tried one sign at a time, on a later state.
**Taught.** "Resume is bit-identical" had been shown on one machine only. A saved state should carry a fingerprint of its basis and be refused where it differs, or fix the signs by a rule. The same seed also draws another, equally good sample on another class.

## 12-26, can form 1c's steady equation be written without the border? (Emmeline and Fitzwilliam; judged by Philiberta)
**Question.** Our programs give motions below a border no memory. Honorine's rounds and Emmeline's direct search both stuck there: a motion crossing the border switches its memory on or off. Is the border needed?
**Reasoning.** Store R as A A^H. The cap is the M with the least tr(S M) + tr(R M^-1), 0 < M <= 1, S = B B^H. For every allowed M and every |K| <= 1 that sum is at least tr R + tr S - |B - A K|^2, and at the least M the two are equal. So M B = A K is the point nearest to B in a closed convex set. That set moves continuously with A, also when A is singular, so the survivors do too: |T - T'| <= d + 2 sqrt(d |B - T| + d^2), d = |A - A'|.
**Outcome.** The nearest-point sentence `JUDGED`, sound. The page as a whole was ruled unsound because of one section, on the weakest motions.
**What broke.** The assumption that S keeps a motion's energy apart from the others while R empties it. In the steady equation S = E R E^H is singular whenever R is, and then a fed motion can keep a memory of order one (0.667 at r = 1e-4, 1e-6 and 1e-8 in a case of two motions). The check had drawn S at random with full rank, which the equation never has there.
**Taught.** Test a claim on matrices built the way the equation builds them, not on random ones. "No negative average" comes from writing A A^H, not from the equation: a search that used to go negative may now stall near an empty motion instead. The next program must certify every cap in each motion's own size.

*Correction to the entry above, 26 December 16:45 UTC (Hedwig's audit of the log-layer report, on `claude/push-log-layer`):* "Honorine's rounds stuck there" isn't shown. With the cap the swing was dying when it was stopped at 15 of the 60 rounds the plan allows; without it one run came to 0.59%, not to its line of 0.5%, and with averages down to -4.5%. Whether the cap or the dropped motions drive the swing is open. The reason to do without the border is Emmeline's two checks alone.

## 12-26, can a pair closure be solved once, where height is the only size? (Honorine's team: Theobald, Auberon, Philippine, Rosalba, Leocadie, Eudoxie, Eustace; judges Octavian, Severine, Hedwig)
**Question.** In the layer with U' = 1/(kappa y) nothing but height has a size. Can form 1c be solved there once, so that kappa comes out at a cost without speed in it?

**Reasoning.** Measure velocity in V = u_tau/kappa. The mean flow is then given, and kappa is read off at the end.

    U = ln y,   R_k = k^-2 r(theta; ky, ky'),   nu = y/B:      kappa² = I + 1/B,   I = - int d²k <uv>
    far:   stress beyond ky = K falls as K^-1.2 (estimate)
    near:  int dtau S_p u = 0 for p -> 0 has the solutions 1 and ln y (first order);  partner sums converge only for u -> const
    cap:   (L - h - N - mu R^-1) g = i s g, mu > 0:  one motion that would fade without the cap can last with it

A larger wave's slip forgets a no-slip wall only as 1/ln(y/y_v), to first order. So kappa may reach its limit as slowly as that.

**Outcome.** The problem is closed on paper: `HINT` for the whole (two routes, one check). Memory pages: `JUDGED`, sound with limits. Report: `JUDGED`, upheld with limits twice, the first version and the corrected one (`judge/log_layer_report_audit.md`, `..._2.md`; their wordings bind). **1c was not solved, no kappa was computed:** four of the seven checks set before the solve miss. On one made-up, pushed case the rounds find a state without the cap and return to it from 30% off, but it holds negative averages, so it isn't a possible one; with the cap they find none in 60 rounds. Whether the cap or the dropping of negative motions does it is open.

**Broke on.** My rounds held gain and loss too, against the plan I had frozen. My known state needed a push that takes energy out. My cut of slow partners pushed on uniform slips. I scored the energy check on another line than the frozen one, and blamed the cap for what our handling of negative motions may do. The judge found the last two. And a push computed while another was still switched on came out as zero: ten minutes of a forbidden solve.
**Taught.**
- A made-up steady state is only as good as its push. Look at the push's sign first; if it takes out what it gave, choose another state.
- When averages go negative, look where. Ours did so first where the net was known to be wrong; a better net made it less, not nothing.
- Test a cut on what must cost nothing, not only on energy.
- Before saying "it is A", check that nothing else was switched on together with A.
- Reread the frozen plan before writing the solver, and its lines before writing the table.
- Follow a swing as long as the plan allows before giving it a word: ours shrank for 15 rounds, then grew and shrank by turns to the end.
- Let a script refuse what the plan forbids. Ours printed the zero push and ran on.
- When two programs differ, give one step's input as a formula and compare that step alone. It took an hour and cleared three steps; the gap itself stayed.
- Two programs that agree after slips were found by comparing them are no blind agreement. Say so.
- A colleague's page had two of our faults already. Read the neighbours first.

**Closed.** Nothing about 1c. The cut q(py) q(py') on all three legs as harmless. **Unsure.** Whether a scale-free state of 1c exists; whether its memory ends; the 1/ln term; whether the cap or the dropping of negative motions makes the search hard; what leaks when there is no cut.
**Files.** `push/log-layer/` (report, notes, plan, derivation, nogo, check, ages, drain, program, settings, checks/, second_hand/).

## 12-26, form 1c's exchange on the true averages of a small wall-bounded flow (Aurelio; second program Benedetta; judges Alaric, Thibault)
**Question.** Before anybody pays for a wall solve: does form 1c hand energy between swirls as the exact equations do, when it is given a flow's true averages?
**Reasoning.** In a steady flow N = -(L R + R L^H). An exact simulation gives R, U and, from its triple products, N itself. Put R and U into the form's N and compare: r = sum(N_f N_x)/sum(N_x^2), d = sum|N_f - N_x|/sum|N_x|, by wave (Q1), by wave and height (Q2), and for what feeds -uv (Q3). Lines fixed beforehand: r in 0.8 to 1.25, d at most 0.25.
**Outcome.** `JUDGED`, with limits, provisional, about the flow in box D only: Q1 misses (d), Q2 misses (r and d), Q3 not shown wrong, on its line. The written prediction was the other way round: Q3 was expected to miss with r above 1.25.
**What broke.** Not known which part. The cap is active there, but no run without it exists; fading, births and the closing of trios aren't separated either.
**Taught.** A form can be near on what feeds the momentum and off on how energy is shared between sizes, so a test on momentum alone would have said too little. The exact side must be taken with and without the wobble of the plane average: it moves d by 0.06 to 0.09, as much as the interval. Without a second form on the same flow there is no scale for "how bad". Print the numbers with their words, and say when your own prediction failed.

## 12-26, do form 1c's swirls last between walls? (Emmeline; runs Philibert, Evariste, Mirabel, Leander; exact control Cressida; second program Anatole; judge Theodelind)
**Question.** Searches for a steady state failed for reasons of the program. So step the equation in time from a made-up start: do the swirls die where the exact equations keep them?
**Reasoning.** dR/dt = L R + R L^H + N[R, G], G the memory with its cap, mean flow free, Re_tau 150, 8 x 8 waves. Every age of the memory costs, so ages over 1.5 units are dropped. Words and lines fixed before the runs; half step, double window and a finer border as twins; exchange off as the control that must not live; the exact equations on the same waves as the other control.
**Outcome.** `JUDGED`, with limits, screen-grade: "lives for 20 units" with the memory cut. The half step agrees within 1.7% to t = 8. Form 1c's energy ends about 28% above the exact runs on the same waves. No steady state is claimed.
**What broke.** Nothing in the runs. In the reading: the page didn't give the 28%, and leaned on the energy budget for what it can't show.
**Taught.** A balance that holds by construction tests nothing: the exchange's net energy is zero with half the memory thrown away. Twins must reach into the stretch the word is read from; ours stop before it. A word like "died" that comes at 22 units even with no exchange at all can't be the test by 20; the level and slope of <uv> are.

## 12-26, the same check on box C, and box D made again (Aurelio, Marguerita; judge Thibault)
**Question.** Do D's three words come out again, and what does the form do in a second small flow with a longer box and a finer net?
**Reasoning.** As in the entry on box D; the same lines, frozen before either word was read; C's chain was started before D's word.
**Outcome.** D made again from nothing on another machine: bit for bit the same. C: `JUDGED`, with limits, provisional: Q1 and Q2 miss, Q3 not shown wrong, d inside its line also with the wobble counted. The written prediction (Q3 misses) failed here too. In both flows, each against its own exact exchange, the form takes more from the streaks and gives more to the longest swirls at y+ 10 to 30.
**What broke.** Not known which part of the form. The run without the cap, on D, is under way.
**Taught.** The fault that shows in two flows is in how energy is shared between sizes near the wall, not in what feeds the momentum. A possible misreading of form 1c shared by both programs is still open: a second program written from the first author's page doesn't exclude it.

## 12-26, is the programmed equation the derived one? (judge Kunigunde)
**Question.** All programs of form 1c agree, but each was written from pages by the people who programmed it first. Did all share one misreading?
**Reasoning.** Write the equation from the derivation alone, with a time stamp, build a small program from that sheet, and only then open pages and programs. Compare term by term on made-up averages; see how far rival readings (h doubled, halved, partners fading in full, no cap) lie.
**Outcome.** `JUDGED`: the same equation with declared choices. Linear motion, exchange and h agree to rounding, the cap's survivors to 1e-8, the whole N to a step error that falls as the square. Rival readings lie at least ten times further off. One misprint (k+p for k-p) stood on two pages and never reached a program.
**What broke.** Nothing.
**Taught.** Agreement between programs is worth as much as the distance between their sources. With the cap busy, doubling the fading changes N by only 1%, on that small made-up case, while leaving the cap out changes it by 41 to 48%: where the cap is busy it can hide a wrong fading, so test the fading where the cap is idle.

## 12-26, the same with the memory cut at 3 units; and a search that didn't finish (Emmeline, Mirabel; Fitzwilliam; judge Theodelind)
**Question.** Does the cut at 1.5 units make the swirls last? And does a steady state exist, followed down from a stirred one as the stirring goes to zero?
**Reasoning.** Same start, net and step, window doubled, to t = 20. For the search: energy as the coordinate along the path, stirring q read off, until q = 0.
**Outcome.** Window: `JUDGED`, with limits: "lives for 20 units" again, within 3% of the shorter cut; energy still 27 to 30% above the exact runs. Search on net A: "not finished" after 12 hours at energy 0.249 with q at 1% of the supply; no answer in either direction; the inner linear solve stalled, cause being looked for; no repeats.
**What broke.** The search: its linear solve near the end of the path.
**Taught.** Two cuts that agree say nothing of what both cut off. The word hangs on the end time in both runs: read a few units earlier it would be "still growing". A run that drops nothing but ends at t = 10 can't free the word at 20 from the cut; that has to be planned before the start.

## 12-26, form 1c without its cut on box D (Aurelio; judge Ermengard)
**Question.** How do r and d change when the cut that keeps averages possible is left out?
**Reasoning.** The same evaluation with the least change M replaced by 1, once, with paired intervals from the same left-out fifths. An older closure as a scale was struck at the gate: it would have been a ranking on data that may not rank.
**Outcome.** `JUDGED`, with limits: r +0.083 +- 0.020 on energy by wave, -0.018 +- 0.011 on what feeds -uv; every other change below its bar. Without the cut all 966 blocks hold impossible two-time averages at the first age and none after age 1.1.
**What broke.** A guess of the coordinator: that the cut does most of the work, taken from a made-up case where leaving it out changes the exchange by 41 to 48%. That is another quantity on another flow; the two can't be compared, in either direction.
**Taught.** r and d are overlaps with the exact answer; they can stay while the exchange changes a lot. If the question is how much a part of the equation does, print the change of the exchange itself, and plan it before the run.

## 12-26, does form 1c exchange the right amounts when it is given a true flow? (Aurelio; second program by Benedetta; both audited by Thibault; D repeated bit for bit by Marguerita; PROVISIONAL)
**Question.** In a steady flow the exchange among swirls is known without a guess, from averages alone. Give form 1c the true averages. Does it return that exchange?

**Reasoning.**

    dR/dt = 0   ->   N_x = -(L[U] R + R L[U]^H)                          exact, wave by wave, both heights
    also        N_x = <n c^H> + h.c.,   n the simulation's own products    exact, the second route
    form 1c     N_f = Y + Y^H,   Y = int_0^inf dtau [ F(tau) + S(tau) R ] G(tau)^H
                dG/dtau = (L - h(tau)) G,  then cut so that G R G^H <= R      h: fading made from R alone

A small simulated box is itself a closed set of exact equations, so the form can be given all its waves and no others: no trio is missing on either side. U, R, geometry and viscosity go in; everything over time is the form's. Nothing is solved.
r is the slope of N_f on N_x, d the summed distance over the summed size. Lines fixed first: r outside 0.8 to 1.25, or d above 0.25, with the whole interval.

**Outcome.** `JUDGED` with limits (`judge/push_exact_check_box_D_audit.md`, `.._box_C_audit.md`; their wordings bind), provisional until A's extended marks and, for C, a repeat are in. Flow in box D (pi x pi/2, Re_tau 150, one resolution, a flow of its own): the energy each wave gets misses (r 1.27 +- 0.04, d 0.51 +- 0.09), by height more so (r 1.50 +- 0.07, d 0.63 +- 0.07). What feeds -uv isn't shown wrong (r 1.09 +- 0.04, d 0.25 +- 0.04): undecided at the line, a difference is known, no support.
The step from the miss to the steady state needs the wobble w of the plane average, which the form doesn't have: d against -(L R + R L^H) >= (d - w)/(1 + w) = 0.42 and 0.51. So D's averages aren't a steady state of form 1c on D's waves. Nothing follows for a channel, for the form's own solution or for pair equations. A diagnosis: true R and U stand where the form should predict them.
The same test on box C (2 pi x pi) gives the same three words: r 1.30 +- 0.04, d 0.40 +- 0.03; r 1.46 +- 0.05, d 0.54 +- 0.03; uv r 0.98 +- 0.02, d 0.18 +- 0.02, a difference is known, no support. Each flow is held against its own exact exchange; neither confirms the other. In C, Q1 rests on d; r passes its line by 0.008 only.
**Broke on.** The exchange as a whole; which assumption (one fading for all, the cut, products of independent swirls) isn't known from this.
**Taught.**
- A small box, taken with all its waves, tests an exchange exactly. A wide box with a few saved waves can't.
- Two routes to the exact side and two controls with known answers (one right, one wrong) make the word worth reading.
- The main prediction, a miss on the uv part, failed in both boxes. Undecided at the line isn't agreement.

**Closed.** Nothing by my word. **Unsure.** The cause; how bad another form would be.
**Whoever changes the form with this table in view** has a new idea and can't test it on D or C.
**Files.** `push/exact-check/` (plan, amendment, report, logs, second program; `uncut.md`: form 1c without its cut on D, a diagnosis that settles nothing about the cut).

## 12-27, how far the cut's own solver can be trusted (Aurelio)
**Question.** Why does the made-up case give another fifth digit on another processor?
**Outcome.** Only numbers with the cut move. The solver of the least change stops at a line of 1e-9, and rounding decides where inside it: the heights' numbers move by 3e-5, with a line 100 times tighter by 4e-8. Not judged. Moving that line 10 times each way had changed no r or d of box D by more than 0.001.
**Decided** (coordinator). The programs of this push keep their line: runs under way and judged words rest on it. The next program or plan that uses the cut takes the tighter line and shows its cost.
**Taught.** An inner solver's stopping line sets how many digits may be printed.

## 12-27, does shear change how long swirls remember, or only where they point? (Clothilde; judged plan by Aveline)
**Question.** In a stirred box with a weak uniform shear, how does the memory of swirls and trios differ from the same box without shear, and does form 1c's way of carrying shear give that?

**Reasoning.** Two things are mixed in the question: shear during a swirl's life, and lopsidedness at its birth. Switching the shear on at the nudge leaves the first alone. On a round start

    G1 = S [ A (n.e.n) P + B P e P + C (turning) ]      its average over directions is zero: no longer, no shorter
    size:   G1(t) = G0(t) x linear motion               1c with its partners kept round
    label:  forgetting by the size at birth             partners round too, a third answer
    fresh:  G1(t) = int ds G0(t-s) L G0(s)              partners round too, another answer
    1c:     the partners' averages turn lopsided and forget by direction
    chi = (c fluid - c size)/(c 1c - c size)            c: area of the xy + yx part over the unsheared area

**Outcome.** *Measured in a small box, provisional; audit: upheld with limits.* Single swirls, three sizes, two low speeds: the first-order change of the xy part lies on 1c's side of all three round-partner ways (chi 1.10 to 1.71, lowest end 0.69). In the direction reading the fluid lies below 1c and "size", on the side away from 1c. No way tried gives both. Whether the size of the xy change is 1c's is undecided. Area up to age 0.48 at S = 0.5: 0.2% smaller. Trios: no answer.
**Broke on.** The trio reading: a large swirl carries the signed nudge to waves with other signs, and that was counted as forgetting. For single swirls: no way tried gives both readings. "Label" (forgetting by the size at birth) meets the direction reading in four of six and fails in the xy part; 1c is nearest in the xy part, without being shown to match it, and is off in direction.
**Taught.**
- At first order shear can't change the average length, by symmetry; at S = 0.5 the second-order change was 0.2% up to age 0.48.
- "Linear motion alone" isn't one answer once swirls also forget. Ask what a piece made by the shear forgets with: the old swirl's age or its own.
- The direction reading hardly tells 1c from "size", but it tells both from "label" and from the fluid. Print every rival in every reading.
- A closure with one term dropped (the partners' exchange) isn't that closure.
- A test that passes on nothing is no test: count the cases.
- A check with the carrying flow switched off can't show a fault of carrying. Test a reading with the largest rival effect switched on.
- Fix the number of draws of a gate from its scatter first. Mine had lines finer than six draws can reach.
**Closed.** In this box, single swirls, weak shear: that the xy part of the answers is the round answer carried by linear motion, in the three forms tried. **Unsure.** Why the direction reading falls short, more so with age; the cause of the xy change; lopsidedness at birth; ages beyond 0.48; shear acting on the wave between two pushes.
**Files.** `push/memory-sheared/` (plan, symmetry, programs, logs, report); audit in `judge/memory_under_shear_measured_audit.md`.

## 12-26, why is the sum over partners dear, and why do steady solves crawl? (Fitzwilliam)
**Question.** What is the cheapest right way to sum over partner swirls, and how many rounds does a steady state need?

**Reasoning.** Both troubles are one: large slow swirls carry small ones along, so gain and loss are nearly equal and far larger than their difference.

    sum:      (p x q)² = (k x p)²  for p + q = k.  Left: terms p²q² that cancel down to k²p².  Right: k outside, nothing cancels for small k
    points:   sum_x W_kx F_xi F_xj = int f_i(p) f_j(k-p) dp   for every pair of basis functions; the right side is known exactly      -> x, W
    drift:    C_p, G_q ~ exp(-i p_x X), exp(-i q_x X);  p_x + q_x = k_x, so any X comes out of the sum                               X = age x U
    fading:   Q d_i d_j (a_j v_i) = Q (d_i a_j)(d_j v_i)      one derivative on each swirl: every part is positive
    rounds:   gain held, loss b implicit:   error shrinks by  1 - net/gross   a round, 0.93 to 0.99
              memory held, X(r) solved:     error shrinks by  0.14 to 0.17    a round, at every speed tried

**Outcome.** The sum: `TESTED`, no judge (`push/fast-sum/report.md`). The rounds: `HINT`; replayed in part, not repeated by a second program. 1% with 14 waves and 28 points, 60 times faster than before. 3 to 15 evaluations instead of over 100 with the old renewal, on form 1c in a round field; the same gain between walls on a made-up state.

**Broke on.** Three wrong turns of mine. A net of ages too short, found only because Kaneda's constant came out wrong. A shift guessed from the averages, which read noise at early ages. Weights from normal equations, which lose half the digits exactly where gain and loss cancel.
**Taught.**
- Look for the form in which the small quantity stands outside the sum, before buying points.
- Check a solver against a published constant before counting anything with it.
- A small residual isn't a near answer when gain and loss are both large.
- After a change to the numerics, rerun the reference too. Mine broke, and made the method look 100% wrong.
- Ask somebody else to break it: very long streaks slipped between my waves, and no average of mine had them.

**Closed.** "A sum on waves spaced by ratio needs 24 waves and 100 points." **Unsure.** The cap's kinks and a moving mean flow in the solve; Re_tau 5000.

## 12-26, does the cap spoil a steady solve, and how does one reach a state that holds itself up? (Fitzwilliam)
**Question.** With the cap on, my rounds ran away from states that should be steady. Is it the cap, its kinks, or my rounds? And how can a state without stirring be looked for without guessing it?

**Reasoning.**

    cap:        M = least of tr(S M) + tr(R M^-1), 0 < M <= 1;  a lower bound from the dual problem certifies each map
    kink:       M turns where a direction starts to be cut; pushes from 1e-2 to 1e-6 at a stirred state answer in proportion within 0.02%: no kink that matters
    following:  length² = |dR|²/|R|² + (dq)²/supply²   given;  energy E, stirring q, mean flow and R all solved for
                so a turning of E or of q is an ordinary point;  a state without stirring is a zero of q on the path

**Outcome.** `TESTED` on a small stirred flow at Re_tau 20, second hand by Barnaby: the cap leaves that state steady and attracting; it overshoots with time steps 0.05 and 0.1 and settles with 0.025. Following: `TESTED` on made-up flows with known zeros (found to 1e-4), ruled fit to run. The search at Re_tau 150 has no answer yet.

**Broke on.** Two claims of mine. "Every renewal leaves the steady state with the cap": withdrawn, that state was held by a computed stirring which took out most of what it gave. Prescribing the energy: E itself turns back, shown by the judge's flow.
**Taught.**
- Ask first whether the state one renews is a state of the equation. A made-up one, held by a computed stirring, isn't a test of the cap.
- Prescribe nothing that can turn. The length of the way can't.
- A zero solved to 1e-4 is exact for the ages chosen, not for the equation; a memory that the cap keeps alive must be tried at longer last ages.

**Unsure.** Whether 1c has a state without stirring at Re_tau 150; what the last age does to it.

## 12-26, net A: does form 1c have a steady state with swirls and no stirring at Re_tau 150? (Fitzwilliam)
**Question.** Follow the stirred steady state up from laminar flow; does the stirring q needed to hold it come back to zero?

**Reasoning.** As in the entry above: only the length of the step is given, and a state without stirring is a zero of q on the path.

**Outcome.** `NO ANSWER`, word "not finished": 12 hours, 23 states, last energy 0.2492 with q = +0.0011 (1% of the supply); planned end 24. Nothing follows about form 1c, in either direction. States 15 to 23 have averages below zero in 2 to 5 of 126 blocks.

**Broke on.** The inner linear solve, from energy 0.23 on. It holds the memory fixed, so the cap's switching isn't its cause directly. Cause not found; next entry names a place.
**Taught.**
- The small tests at Re_tau 20 showed that the path is followed rightly, not that the inner solve gets through at 150. Try the inner solve at the real size and a real energy before a long run.
- A residual line set against the whole supply is loose for a wave with a millionth of the energy: averages there went below zero unseen. A line per wave is needed.
- With stirring only 1% of the supply, a line of 1e-3 of the supply is 10% of the stirring: too loose to see q turn.

**Unsure.** Whether states solved to a line per wave would be free of negative averages; the question itself.

## 12-27, where net A's rounds become hard to solve (Fitzwilliam)
**Question.** Net A's inner solves failed from energy 0.23 on. What in the linear system of a round makes them fail?

**Reasoning.**

    a round holds the memory G and solves  own(d) + gain(d) + partners(d) + mean(d) = -b   for the change d of the averages
    guided system = that, times the inverse of own;   looked at: its smallest stretches, the values reached, the steps to 0.1 left

**Outcome.** `NOT FOUND` for the cause; a place is named. At kept states 20 to 23, memory held, a round's guided linear system is almost singular (smallest stretch about 0.001 to 0.007, middle 0.94), and the solve for the stirring takes 31 to 35 steps to 0.1, where 30 were allowed. At state 23, holding waves (4, 0) and (4, 4) removes the small and negative values reached, and the solve takes 10 steps. This names a place, not a cause or mechanism. One program, Re_tau 150. States 15 to 23 aren't states of possible averages in 2 to 5 of 126 blocks ([negative.md](follow/negative.md)). Nothing follows on form 1c.

**Broke on.** My first answer, "the system passes through zero, and so net A stalled", didn't survive the audit (`judge/push_net_A_stall_audit.md`); it stands below as withdrawn. An even change in the number of negative values shows no zero. And a system nearer zero was solved faster, so nearness isn't the reason.
**Taught.**
- An even number of values changing sign proves no zero: a complex pair can do it. Read the determinant's sign.
- Before "A, therefore B", look among one's own controls for a case with A and without B. Mine had one.
- Holding something and seeing the trouble go names a place. A cause needs a control of the same kind, and each part held alone.
- Push the lines, then start the runs. Doing both in one command leaves no proof of the order.
- Judge a direction by its change over each wave's own energy; by absolute size everything seems to sit in the strongest streak.
- A one-sided difference lets the solver believe 0.0009 where 0.09 is left.

**Unsure.** The cause. Whether the cap, the ages or the impossible averages have a part in it. What the trial states looked like at which net A failed before state 20.


## 12-27, where does the gap between answer and two-time average come from? (Hadewych)
**Question.** Form 1c writes C = G R. In developed turbulence the two differ. What exact term was thrown away, is it tied to the transfer, and can it be put back without a number?

**Reasoning.** With S = -grad ln(density), integration by parts gives G = <u(t) S^H>, so

    D = C - G R = <u(t) (u - R S)^H>                          zero for a Gaussian start, zero at equal times
    fixed places:   D'(0) = <n u^H>                           the transfer itself; sums to zero over swirls
    moving:         D'(0) = 0                                 the transfer is carrying, the rest a gradient
                    sum tr D''(0) = -2 nu <w.S.w> - [<|grad p|²> - Gaussian value]       stirring terms aside

The viscous part is a trio average, and the steady balance gives it from pairs. The pressure part is an average of four swirls. At second order in the coupling, with t(k|q) the energy k gets from swirl q through carrier p,

    D_k = sum_q t(k|q) int_0^tau G_p(r) [G_k(tau-r) G_q(r) - G_q(tau)] dr       fixed-place leftover minus the carried part

Guess (form 1B): eddy fading does to a bent swirl what viscosity does, D_k' = -l_k D_k + sum (l_q - l_k) Th_p G_q t(k|q).

**Outcome.** `HINT`, by hand, small checks by the author only (`page.md`, `checks/`).
- The curvature sum holds on one made-up field to 2e-5, the second-order form to 1e-4.
- In the moving frame C = G R is right to the order 1c keeps, except for viscosity. The rest comes with terms 1c also drops.
- 1B, first order, inertial range: area under C is -0.24 of that under G, which no settled average can have. Kaneda's constant would rise by 0.22 in ln.
- Four cores with forms; which survive is for somebody else to test. "Can't be closed without a number" isn't shown.

**Broke on.** 1B: the first-order gap is as large as G, so nothing small controls it. 1C (label time): goes below -1. Births white in time: wrong slope at age zero. Lasting births: exchange no longer sums to zero (known since DERIV_LRA_T 9.21).

**Taught.**
- Say the frame first. The gap is the transfer at fixed places and a four-swirl effect when moving.
- With one tensor per trio, energy is safe for any D. Equal sharing isn't: D must vanish with the trios, so a fixed ratio C/G by size is excluded.
- Two curves don't tell the sign of the repair: partners with independent strengths lower the transfer, partners with one strength raise it.
- Test a proposed C for a non-negative area before anything else.

**Unsure.** Which part of the curvature is larger at our speeds: single moments would tell. The stirring terms. Shear, walls. Whether the curvature sum is published.

## 12-27, what does a weak shear change in a swirl's answer, exactly? (Ottilia)
**Question.** In the stirred box no way of carrying a weak shear gave both the xy part and the direction reading. Which term of the exact equation is missing, and in which tensor does it act?

**Reasoning.** On a round start G1 = S [A (n.e.n) P + B PeP + C (turning)]. Per S, over the unsheared area, K = t x unsheared answer:

    xy = (-2A + 7B + 3K)/30      direction = (2A - B)/15      turning = (K + C)/6

So direction isn't A alone. The first meeting of shear and forgetting, order S t³, needs pair averages only:

    dG/dt = [L - h + M] G
    h = 2 sum_p int_0^t ds (k(t).R_p(t,s).k(s)) (Pp)(Pp)^T/|k+p|²
    M = t² sum_p P{ Q_(k+p)[(k.R.k) + (Rk)p^T] + (p.m)/m² Q_p (Rk)p^T }P,   m = k - p,  Q_q = 2 q q^T (grad U) P_q/q²

1c has R_p(t) for R_p(t,s), and no M. Rate beyond "size", over sigma t² S, made-up spectrum, waves 2 to 8:

    1c      A 1.43 to 1.44    B 1.60 to 1.82    C 0
    exact   A 1.08 to 0.76    B 1.94 to 2.29    C 1

- *Past instead of present partners:* A -0.78, B -0.09. They need time to turn lopsided.
- *Shear's pressure at the waves a carried swirl is spread to:* B about +0.5, A +0.4 to +0.1, C +1.
- One rate per size acts in A alone: the whole difference between "size" and "label".

**Outcome.** *HINT, one hand.* The formula agrees with a series program without closure to 1e-9, and with a very large partner taken as a uniform gradient. So 1c without cap breaks an exact demand at order S t³, in all three tensors. Four cores follow: past partners; pressure at scattered waves; partners' own trios (parked); kept circulation (parked). The first two have the signs of both box readings, but **those were known beforehand and support nothing**. At all ages, on a made-up spectrum, they remove only part of the direction shortfall.
**Broke on.** "The present partners stand for their past", the same choice that fails after a sudden addition; and "linear motion acts on the nudge at its own wave only".
**Taught.**
- Turn readings into tensors first. The flow has 1c's change of B and almost none of A; the readings hid that.
- Expand a closure to the first order where its assumption meets the shear, and compare with the exact series. Minutes, no box.
- Pure strain or added rotation can't test A or B: symmetry fixes them. Rotation moves C alone.
- My first two formulas for the scattered part were wrong. Only a check with lopsided partners showed it, since for round ones the missing piece adds up to zero.

**Unsure.** Late ages, where the scattered term's form is a guess. Walls. Whether the shortfall is partly the reading: from a Gaussian start the nudge's reading and the two-time average must agree exactly at first order in S, a known answer with shear and carrying together. Unseen and stored: the turning reading, zero for 1c, "size" and "label" at every age, negative for "fresh", positive for the scattered term.
**Files.** `page.md`, `programs/`.

## 12-26, a plane channel held in full (Bertrand)

**Question.** No idea of ours was ever compared with a wall flow known in full. Can we have one, the same day, on 4 cores?

**Reasoning.** Constant push, so u_tau is given and the bulk speed is the outcome. With v and eta = du/dz - dw/dx the pressure goes and no divergence is left:

    d(lap v)/dt = h_v + nu lap² v,     d(eta)/dt = h_eta + nu lap eta,     h from u x omega
    dU/dt = 1 + nu U'' - d<uv>/dy      ->  steady:  nu U' - <uv> = 1 - y        exact line, mark M1
    rate = prod + turb + pdiff + pstrain + visc - loss                         each term from its own definition, mark M2

A replaceable u x omega with a weight for each class of trios keeps the energy exactly, if the weight doesn't depend on the order of the three.

**Outcome.** `TESTED`, marks computed by a judged script, result audited: upheld with limits (`push/truth-library/report.md`). 200 time units: stress line 0.14%, budgets 0.3%; 28 of 30 quantities within 2% of a published case, two undecided at y+ 5. Two resolutions disagree by 3 to 7% at y+ 5: **not converged** by our own line; twice the averaging time left the misses standing, so it isn't chance but the different settings of the two runs (waves, degree, step). The spectra of A itself fall only 84 times next to the wall, not the 100 I asked for. Usable from y+ 30 up, for a miss beyond bar plus A-to-B difference. A box twice as long and wide, 40 time units: undecided (22 of 30 averages not seen to matter, 8 undecided; 20 and 10 with slightly shorter blocks; none moved for certain). Small boxes differ much: a quarter box has rms v at y+ 5 17% lower.

**Broke on.** My table of the spectra: it read six heights and missed the wall, where the grid is worst; the audit found it. And the plan, four times. "The small box is honest near the wall": its v and w are most off just there. The coarse grid was too coarse next to the wall: v's spectrum falls only 20 times there. The finer run was too short to answer. The cost was off by almost two.

**Taught.**
- Work out the error bar of a check run before fixing its length. A run too short to pass or fail is no check.
- Choose the second resolution so that its spectra still fall 100 times; else a miss says only that it is poor.
- The bulk speed remembers itself for about 9 time units. Hundreds of snapshots are a handful of independent ones.
- A test must be able to fail on the fault it looks for. Mine for a forgotten start couldn't see a steady drift.
- Leaving the momentary cross-stream mean out of the production spoilt the ww budget by 2.8%. Budgets with nothing taken as a difference find such slips.
- Score a line at every height you have, not at the ones you print, and write the scoring program before the averages are seen.
- Trios (small, small, large) hold straining and plain carrying together. Switching them off removes both.

**Unsure.** Whether A itself is right below y+ 30, and how much of the small box's distance is the box and how much the grid. With another day: a run with half as many waves again, long enough for 2% bars.

## 12-27, the exact shear term, judged (Radomir's ruling, entered by Ada)

**Question.** Does Ottilia's exact first meeting of forgetting and shear stand?

**Reasoning.** A second hand's short-time series, no closure, lopsided partners, any traceless gradient. The printed M misses by up to 0.70. With one more term, summed over partners p, n = k/|k|,

    t² P [(grad U)^T - grad U] n n^T { (k.R.k) P_(k+p) + P_(k+p)(R k)p^T + (p.m)/m² (R k)p^T } P

it agrees to 1e-15. The term was in the author's program and not on the page. It is zero for round partners.

**Outcome.** *TESTED and judged, sound with limits, for a round start.* Exact demand on any closure: "Switch a weak shear on in a round flow at the moment of the nudge: at order S t³ the change of the average answer follows from pair averages alone." Form 1c without cap gives another value, among them zero for the turning part, which is +sigma t³/3 per S. The amounts in A and B belong to a made-up spectrum; only C = 1 doesn't depend on it.

**Broke on.** In 1c: partners' present averages stand for their past, and linear motion acts on the nudge at its own wave only.

**Taught.**
- Compare the printed formula, not only the program, with the check: a term was lost on the way to the page.
- "Fresh" gives zero turning in the box's definition, so the turning reading can't tell "fresh" from 1c.
- An identity that any consistent map obeys can't clear a measurement.

**Unsure.** Whether this explains the box's direction shortfall: nothing said. Everything beyond S t³ is closure. Cap on paper only.

## 12-27, nothing dropped from memory, to t = 10 (Emmeline's reading, Hartwig's ruling, entered by Ada)

**Question.** Two runs with the memory cut at 1.5 and at 3 units agree within 3%. Does that show that older memory is small?

**Reasoning.** A run that keeps every birth equals each cut run in every printed digit until births start to be dropped. After that the cut is the only difference, so any gap is the cut's.

**Outcome.** *Judged, upheld with limits; screen-grade, one start, box, net, step and border.* No. By the frozen line of 5% neither cut run agrees with it between t = 2 and 10: largest <uv> off by up to 8.9% and 7.2%, first past the line at t = 7.2 and 7.5. The dip is deeper with every birth kept, so it isn't a shift in time. At t = 10 the energy is 28 to 31% above the exact equations on the same waves, in the middle of a rise.

**Broke on.** "Two cuts that agree have converged." Both drop the same old births.

**Taught.**
- Agreement of two approximations that share an omission says nothing about the omission.
- An excess read at one moment of a swing isn't a level: around t = 8 the cut runs' excess was about twice that of this run, at t = 10 it is alike.

**Unsure.** Which old births matter. Whether the difference keeps its size at half step or a finer border. Everything after t = 10.

## 12-27, the gap between answer and own memory, judged (Brunhild's ruling, entered by Ada)

**Question.** Does Hadewych's page on C - G R stand?

**Reasoning.** At fixed places the gap starts with the energy transfer, exactly. Moving with the fluid that slope is zero, and the curvature summed over sizes comes from viscosity (a trio average) and from the excess of pressure gradients over their Gaussian value (four swirls).

**Outcome.** *Judged: the exact relations sound with limits, the candidates' section unsound as printed.* The sentence earned: at the order at which 1c is built, C = G R follows when moving, apart from viscosity; the rest of the gap belongs to the next order, and its size at high speed isn't known from this. **1B is alive again**: its stated failure rested on a program that counted each trio twice and halved a trace. Corrected, the area of C is +0.66 of that of G. That isn't a sign that 1B is right.

**Broke on.** A factor of four in one line, and a positivity claim taken from fixed places to moving ones.

**Taught.**
- A program that "kills" a form must first give a known number with the same sums: here Kaneda's constant.
- Published simulations put the pressure part, summed over sizes, at about four times the viscous part or more (the judge's estimate). So viscosity alone looks too small a cause.

**Unsure.** Each size by itself; our own box; 1B's possible averages.

## 27 December 2026: does weak shear turn a swirl's answer? Read once, undecided (Ysolde)
**Question.** 1c without cap, "size" and "label" give no turning part y - x at first order in the shear. The exact equation from a round start gives sigma t³/18 (Ottilia; upheld by the judge). What does the developed box show, over ages to 0.48?

**Reasoning.** By symmetry only the turning half of the gradient enters: (y - x)/trace = (K + C)/6. No divergence fixes K = t g, linear motion gives C = -t g, so the sum is zero. Shear's pressure at the waves a swirl is scattered to (core 2) adds g int X dt / 3, X = int h0. "Fresh", kept free of divergence, gives (t g - int g(t-s) g(s) ds)/6, a negative number. As coded in the box's programs it isn't kept so, and gives zero.

**Outcome.** PROVISIONAL, read once by lines a judge had passed (`judge/push_turning_part_gate.md`). **Main word: undecided.** A: positive, positive, positive; C: positive, undecided, positive. No joint reading; this is no evidence for zero. At age 0.048 the box agrees with the exact start within the line (half its value plus three errors), in all six. That 1c without cap is incomplete here was known on paper; it isn't a finding of this reading.

**What broke.** Nothing about an equation. The demand that six words agree wasn't met, and the plan had said that a true value between 0.001 and 0.003 would mostly end so.

**What it taught.**
- A random nudge can be made again from its seed, and its known linear part taken out. At the first age that cut the error about six to fifteen times. It also shows an exchanged sign, because the error then grows instead.
- An exact start is a good check only at the very first ages: at age 0.096 corrections had already taken 16 to 39% in my own boxes. The paths' first plain step adds a share h²/t² there.
- Ask of a check whether the theory it guards against could ever pass it. My first start line would have hidden the word if the fluid had followed 1c.
- Files: `push/turning-part/` (plan, report, reading.log).

**Judged (Irmgard, `judge/push_turning_part_audit.md`; entered by the coordinator): upheld with limits.** All of it holds for a flow round at birth, S = 0.5, two low speeds, two independent sets. A positive early sign was expected from paper and isn't a blind success. After-look without a word: "In each of the six, the whole 95% interval of c lies below what core 2 gives, in form 2c and in form 2a (middle values 0.20 to 0.65 of 2c, 0.14 to 0.49 of 2a). No line was set for this before the reading, so it is an after-look and carries no word. It doesn't refute core 2: the rivals' numbers use the matched clock, and a loss in the measurement that grows with age isn't excluded."

## 12-27, one truncation for forgetting and scattering (Sieglinde)

**Question.** Do the partners' past and the pressure at scattered waves, both missing in 1c, come out of one assumption, for any gradient and any age?

**Reasoning.** Put main flow and viscosity into the zeroth order, follow the nudged path, keep all of second order in the partners. With m = k + q, B_w = 2 w w^T A/w² - nu (w² - k²) + (A^T - A) k k^T/k²:

    dG_k/dt = (L_k - h) G_k + P_k sum_q [ B_m S_q + B_q Z_q ]
    c_q(t,r) = int_s^t C_q(r,r') k(r') dr',   C_q(t,r) = G_q(t,r) R_q(r)
    h = 2 sum_q (k.c_q(t,t)) (P_k q)(P_k q)^T/m²
    S_q = int G_m(t,r) [k.c_q(t,r) + c_q(t,r) q^T] G_k(r,s) dr
    Z_q = int { c_q(r,t)* q^T - C_q(t,r)* [k j^T + j q^T] } G_k(r,s) dr,   j(r) = int_r^t G_m(r1,r)^T q(r1) dr1

S: the bent swirl, brought back by the same path shift. Z: the nudge shifts the partners' paths. B: what the piece feels at m and not at k. Assumption in words: a swirl meets the same pair twice, and in between all move like average swirls.

**Outcome.** *HINT, one hand.* With linear answers inside, it is exact at second order at all ages, for any gradient, with viscosity (miss 2e-6 or less); S t³ follows, with the judge's three numbers per shell. Putting full answers in is **not unique**: the turning reading at k = 6.3 on a made-up spectrum is .0095 or .0120, and a cheap third way blows up. Averages don't stay possible without a cap (-4% on one trio). In strong made-up shear one answer reaches 14.7 where linear motion leaves .01. The memory costs about J times 1c's, J the number of ages.
**Broke on.** Not tested against a flow. Its own faults: nothing bounds the scattered part once shear times lifetime passes about 4; the smallest swirls' answer dips to -.005 through the viscous part.
**Taught.**
- The scattered part needs no new variable, but it has a history. Any version without history either divides by a dying answer or chooses a shape.
- Check a kernel at all ages against the exact equations at its own order, not only the first power of time. It took a second of computing.
- C = G R has a second low-order exception beside viscosity: main flow. Trios that hang together at the start feel the pressure at their own waves.
- Keeping "everything of the same order" also brings a viscous term into Kaneda's theory. Its share falls with viscosity (.056 to .005 for viscous ends 20 to 320 times the unit wave).
- One direction around the axis isn't enough for a round average: my first round runs had that fault, and I threw them out.

**Unsure.** Whether growth in strong shear is real or the truncation's; test it first, on given stirrers with exact draws. Our earlier wall form of this family diverged there. The solved box constant, walls, momentum in weak shear.
**Files.** `page.md`, `programs/`.

## 12-27, the next form's derivation, judged (Eberhard's ruling, entered by Ada)

**Question.** Are Sieglinde's equations (3) to (8) exact at second order, and is the form unique?

**Reasoning.** A second hand's perturbation of the Navier-Stokes equations for given Gaussian partners, no closure, answer read along the nudged path, against the printed formulas typed in anew. Ages .3 to 2, any traceless gradient, viscosity, lopsided complex averages.

**Outcome.** *Judged, sound with limits.* Miss 1e-14 to 1e-6: exact at second order as printed. Not unique: more than three ways of putting full answers in are equally exact there, and they differ later.

**Broke on.** "Three choices remain." And the frightening number at strong shear (14.7) came mostly from made-up partners whose own energy grows 27 times.

**Taught.**
- In a test with given stirrers, print the stirrers' own energy beside the answer.
- Exact at one order says nothing on which full form to take. A physical reason or a further exact demand has to choose.

**Unsure.** Strong shear against a true average; possible averages; the solved constant; walls; cost.

## 12-27, is there a made-up system behind the next form? (Hildburg)
**Question.** Kraichnan's direct interaction is obeyed exactly by many copies with random couplings, so its averages are possible. Is there such a system for equations (3) to (8), read on paths, and does it choose among the ways of putting full answers in?

**Reasoning.** *At places.* du^a/dt = L u^a + sum phi_abc b(u^b,u^c); zero energy per trio makes phi symmetric. Carry copy b at its own speed V^b. With (x o y)_a = sum phi_abc x_b y_c, this is harmless only if

    (V o x) o y = V o (x o y) = x o (V o y)

Symmetric and associative: all matrices phi_.b. commute, one turn of the copies makes them diagonal, and the copies are separate fluids.
*On paths.* Put the couplings into the gradient at the moved place:

    d xi^a/dt = u^a + A xi^a,    d u^a/dt = -A u^a - D_i^ac lam^c + nu (D_j D_j)^ac u^c,    D_i^ac u_i^c = 0
    D_i^ac = delta_ac d_i + N^(-1/2) sum_b phi_abc [ (div xi^b) d_i - (d_i xi_l^b) d_l ]

D is antisymmetric, so pressure does no work; only gradients of xi enter, so carrying drops out; xi = 0 leaves linear motion whole. A new labelling needs D_i D_j = D_j D_i, which again asks for commuting couplings.

**Outcome.** *HINT, one hand.* A system exists with paths labelled once, at the start. It agrees with (3) to (8) at second order (miss 1e-11 to 7e-6, six cases with shear and viscosity). Energy balances to step error with four copies. Averages are possible, and bounded at finite time as in the fluid. But it has no averages by size at later places, and no such system stands behind labelling at each nudge, so it chooses none of the listed forms. C = G R becomes an equation of its own. In one random uniform gradient held in time every listed choice misses the exact fourth order (.0088 against .0243 without viscosity), and dividing by the full answer blows up. Equal sharing, small fast partners, two dimensions and composition in time choose nothing either.
**Broke on.** "One system can mix copies, ignore carrying and be labelled at any time." Two of the three can be had.
**Taught.**
- Write "harmless" as a condition on the couplings before searching for a system. Three lines of algebra closed the road at places.
- The usual obstacle, carrying, isn't the last one. On paths it goes away, and labelling takes its place.
- (3)'s loss knows when the nudge came. No single linear Langevin equation does, so one noise can't make (3) possible for all nudges.
- A demand under which B_w = 0 can't separate the choices, since they differ only in S and Z.
- Before copying files by a pattern, count them and look at the free space. Mine filled the shared disk for about a minute.

**Unsure.** The many-copy equations on paths aren't written out in components or solved. In 3-D a second random coupling is free. Whether starting anew at each nudge can hand back averages at places without a chosen age. Couplings that differ by trio aren't excluded, but need a rule for how randomness fades with size.
**Files.** `page.md`, `programs/`.

## 12-27, a system behind the next form, judged (Reinhild's ruling, entered by Ada)

**Question.** Does Hildburg's entry above stand?

**Reasoning.** At places: zero energy per trio and no effect of each copy's own uniform speed make one frozen scalar coupling symmetric and associative, so the copies are unmixed. On paths, labelled once: the system exists and agrees with (3) to (8) at second order (a second hand's code, three cases, 3e-9 or better).

**Outcome.** *Judged, sound with limits.* **Two conclusions of the entry above are too wide and are taken back:** that no such system stands behind (3) to (8) or Kaneda's theory, and that a single Langevin equation can't serve (3). Earned: "In the path system with one frozen scalar coupling for all sizes, mixed copies can't be labelled anew by place; so this family doesn't supply a system behind (3) to (8)." Whether C = G R of the next form stays possible is open both ways.

**Broke on.** A proof for one family read as a proof for all.

**Taught.** "This road to a proof is closed" and "it is false" are two sentences. Many copies without limit, and couplings that differ by trio, weren't covered.

**Unsure.** The many-copy equations against draws; whether a direct proof or a counterexample exists for the next form's averages.

## 12-27, which swirl interactions shape the mean flow in a small box? (Calliope)
**Question.** In an exact channel, weaken one class of trios at a time. Which class moves the shape of U' most? An idea team would like to know what an equation must get right first.

**Reasoning.** Three traps come before any run: a switch that breaks energy, a class that also holds plain carrying by large slow swirls, and a change of strength mistaken for a change of shape.

    du_k/dt = exact mean, viscous and pressure terms + P_k sum_{p+q=k} e(p;q,k) (-)(u_p . grad) u_q
    p carries, q is carried.  div u_p = 0: what k gains, q loses, for each carrier alone  ->  any e(p;q,k) = e(p;k,q) keeps energy

So "a long wave carries two short ones" can be weighted apart from "a short one carries", which is what passes energy between long and short. At fixed force -uv + U' = 1 - y: the stress is nearly pinned, so read U'.

    G(y+) = d ln U' / d ln(weight of one class),   S(y+) = the same with all classes together
    all classes together is a pure change of strength (w = c u' obeys the true equation, only the mean sees another stress)
    G = X S + rest:   X strength,   Q = rms(rest)/rms(S) shape

**Outcome.** `TESTED`; judged, upheld with limits (`judge/push_switch_off_audit.md`). In the flow in this box (565 x 339 wall units, Re_tau 150); long motions are held by the box, and whether the response is the same in a larger box isn't known. No class comes first: five of seven end at "can't tell" on two grids. SS (streaks and rolls among themselves) changes the shape on both grids, but is small in a box twice as long (grid A only), so it
holds for that box only. Trios of neighbouring bands with a wave under 35 wall units are small there. Exchange and carrying between streaks and waves move U' with opposite signs in strength, for weights near 1 (no word).

**Broke on.** The class "streaks and rolls = kx 0". In a periodic box kx = 0 is everything longer than the box, so the class itself changes with the box. That is one possible reason for SS, not tested.
**Taught.**
- Define a class by a fixed length, never by "constant along the box".
- The split into carrying and exchange belongs to the form (u.grad)u. Another form of the same term shares it out differently, so "carrying matters" isn't a statement about nature by itself.
- Weights near 1 keep the flow alive and give a derivative. Weight 0 can kill the flow, change its kind, or blow the program up. The weighted equations themselves can't run to infinity: E falls whenever E > (4/(nu pi²))². So a blow-up is the program's.
- Shape needs far more averaging than strength. The noise's own share must come off the squares, or every class seems to shape a little.
- Test the reading program on a block with U' < 0. ln of it is undefined, and max(0, nan) silently gave 0.
- Undisturbed U' at y+ 37 differs by about 15% between a box of 565 and one of 1130 wall units, while U+ differs by 1.5% at most (y+ 5 to 100). These two boxes agree better in U than in U'.

**Closed.** Nothing by my word. The test names no class an equation must have or may leave out, and it speaks for one box at Re_tau 150.
**Unsure.** Whether SS returns with a class set by wavelength in a longer box; whether SWx and like_long change shape at all, or only strength.

## 12-27, box C's words, repeated (Wolfram; entered by Ada)

**Question.** Do the words of the exact check on the flow in C come out again on another machine?

**Outcome.** `TESTED`: yes. Snapshots, all 51 sum and form files and the word file match bit for bit, across a restart and two processor models. C is no longer provisional; the audit's limits stay. A repeat with the same programs says nothing on whether the programs or the label are right.

**Taught.** Restarting a long job from its last finished file kept every bit.

## 12-27, the next form in strong shear, first setting (Gudrun's plan, Osgood's gate, Gislind's run; entered by Ada)

**Question.** Give the next form, (3) to (8) without cap, forty partner pairs and a strong shear (S tau0 = 8). Does its answer to a nudge follow the exact average answer?

**Reasoning.** The exact side is linear: draw the partners, solve, average. The form is solved for the same partners, with waves beyond a cut moving linearly. Two readings of the partners' averages: handed over exactly, or C = G R. With energy held by a gain g(t), the partners feel the gain and the answer doesn't:

    C_q(t,r) = [g(t)/g(r)] G_q(t,r) R_q(r)        (without the ratio the second order is wrong)

**Outcome.** `TESTED`, **no decision, final for this setting.** The exact side held all its checks. The form wasn't settled in its own wave cut: with the average as given, the step from cut 8 to 9 still moved it by more than the line (`push/strong-shear-test/`, branch `claude/push-strong-shear`; `judge/push_strong_shear_gate.md`, `push_strong_shear_amendment.md`). The reading program had left the check out and printed a word; that word is void. A side question got no sentence: Gaussian partners and partners of fixed size with the same pair averages gave nearly the same exact answer there.

**Broke on.** Order of work: the form was compared before it was shown to be settled.

**Taught.**
- Shear carries waves out of any box, so a cut that is ample without shear isn't at late ages.
- Dropping every pair beyond the cut "on both sides" is no way out: carrying cancels between waves, and a hard edge breaks that.
- Code every frozen check, and print no word if one is missing.

**Unsure.** Everything about the form in strong shear. A second setting is planned, form alone first.

## 12-27, the next form in strong shear, second setting (Gislind's run, Hedda's gate, Mathilda's audit; entered by Ada)

**Question.** The same as in the first setting, at a wave where the form alone is first shown settled.

**Reasoning.** One solve of the form gives the answers of all waves, so the flow stays and only the nudge changes. The order (0,0,1), (0,1,1), (1,0,0) was fixed beforehand. For the two waves that shear doesn't tilt, linear motion alone makes the peak 10 to 15 times larger, on both sides, and can hide a miss; a second measure on the part shear doesn't feed was ready for them.

**Outcome.** `JUDGED`, upheld with limits: **no decision, all checks met.** Only (1,0,0) settles, narrowly. The miss E to 2 tau0 is .26 to .31 with the partners' averages as given and .07 to .13 with C = G R; "dead" asked for .5 or more from both, "not killed" for .25 or less from both. The two settings are never pooled, and nothing in them speaks for or against the form.

*Looked at afterwards, no line:*
- Read on paths, with given partners that move linearly, never forget and have their energy held, the exact average answer still has a stretch of .45 and .27 at 2 tau0 at the two waves. Linear motion and the answers with h alone are below .04 there. At fixed places the same draws fall to about .01.
- The form's answers with the two partner averages differ by .26 at 2 tau0, where the exact stretch is .27.
- Partners of fixed size instead of Gaussian gave no difference we could see at (1,0,1) (upper end .084 of the peak). That isn't "pair averages are enough".

**Broke on.** The picture behind the test, "the form comes back where the truth dies". In this set-up the truth read on paths doesn't die, so the question is how large the late part is.

**Taught.**
- Choosing a wave because the form settles there leans towards forms that don't come back. Say so beside the word.
- Ask what linear motion alone does to a measure before using it.
- Two readings of one flow, on paths and at places, can differ thirtyfold at late age. Name the reading in every sentence.
- Given partners that never forget are a set-up of our own. A flow whose partners fade by the form's own rule is the next test, not a third wave of this one.

**Unsure.** Why one partner average gives the smaller E at this wave; waves with a streak's shape; everything about walls.

## 12-27, the next form gives impossible averages from some possible starts (Gudrun's proof, Sigrun's ruling; entered by Ada)

**Question.** Solved with its own partners and without a cap, can the next form ever give a negative energy?

**Reasoning.** Let wave k hold one direction m only, with n empty. Partners are energised, their sums and differences with k are empty. Early on the exchange turns m into n, and any possible average must obey

    R_nm = -(kap/2) r t²,        R_nn >= |R_nm|²/r = kap² r t⁴/4        (kap: the exact loss m to n)
    form:  R_nn = kap (kap + h) r t⁴/12 + a gain from scattering there and back       (h: the form's own forgetting)

The gain sometimes fills the gap and sometimes not. Where it doesn't, the average is negative from the first instant.

**Outcome.** `JUDGED`, sound with limits. **Yes: from some possible starts, also from starts strictly inside the possible, and in modest shear with viscosity.** A second program gives the same lowest value, about -6.6% of the total in Gudrun's case; other starts give less, and many none. 1c without its cap has the same leading term. **With 1c's cap the same starts stay possible** (up to t = 4, small nets, the starts tried).

**Broke on.** Two things, in this case .470 and .245 of the shortfall: the answer is read on paths but used for averages at places, and trios that already hang together at the start of a memory are left out.

**Taught.**
- An average written as an integral over products isn't a square, so nothing keeps it positive. Kaneda's theory in a round steady flow is a special case, not a guarantee.
- C = G R is right on paths at this order. The step from paths to places is where most is lost.
- The demand G R(s) G^H <= R(t) is exact at fixed places and broken by the exact equations on paths. So 1c's cap is an assumption: it counts carrying by slow partners into emptier waves as forgetting.
- Test a form for possible averages before any comparison with a true flow. It costs minutes.

**Unsure.** Whether a round start in shear, or a settled flow, ever gets there; whether the cap is enough for every start; whether a right step from paths to places makes the cap needless.

## 12-27, from paths to places: can the memory follow the energy? (Sieglinde's page, Swanhild's ruling; entered by Ada)

**Question.** The next form goes negative mostly since an answer read on paths is used for averages at places. Is there a right step between the two that makes a cap needless?

**Reasoning.** With W the exchange's average push on a swirl times the swirl itself, at second order, no main flow and independent swirls at the start,

    at places:  C(t,s) = R(s) + int_s^t W dt' - (what strangers brought after s)

So the memory follows the swirl's own energy, up and down. Form A builds that in as a rate, dC/dt = (L + W R^-1 - R^1/2 h R^-1/2) C. Form B labels at the later time, C = R(t) G^H.

**Outcome.** `JUDGED`: **unsound as a proposal of A or B.** They cure the start that broke the next form and most random ones, but both give negative averages from some possible starts without flow, A also in shear, also from starts where the form as it stands doesn't fail. The equation for C above stands. The forms die, not the claim "what changes a swirl's energy changes its memory".

**Broke on.** Two things. (1) The gain isn't the average of a square in A or B, so it can be negative. (2) In steady flow without kicks W R^-1 cancels viscosity and stretching: A counts what strangers feed in as the swirl's own past.

**Taught.**
- Repairing the loss alone doesn't make averages possible; the gain must be a square as well.
- Work out the steady flow by hand before running starts. It decided here.
- "No failure found" came from short times and slightly filled starts. Try to break a form on longer and fuller ones.
- A cap in words: "A swirl can't remember more of its past than its present energy allows." Exact at fixed places, an assumption on paths, taken with the least change that meets it. It is a second assumption beside "a swirl meets the same partners only twice".

**Unsure.** Whether any second-order form on paths is an average of a square; what the cap costs where it acts often.

## 12-27, the working candidate written out between walls (Dietlind)

**Question.** What exactly is "the next form with 1c's cap" for a plane channel, what does it cost, and what is hidden in it?

**Reasoning.** Follow the nudged path in a mean flow U(y), keep all of second order in the partners. With g the answer, eta and eta' the path shifts by partners and by the nudge, v1 the bent swirl, d the mean drift, Λ lift, pressure and viscosity, L = Λ - U.grad:

    dg/dt = L g - h g + B[S] + B[Z] + B[D] + P (eta'.grad) F,      B[X] = P X^ - P U.grad X - L P X
    S = <(eta.grad) v1>,   Z = <(eta'1.grad) u> + <eta'_i eta_j d_i d_j u>,   D = (1/2)<eta_i eta_j> d_i d_j g + (d.grad) g
    F = <(u.grad) u>,      h g = - P <(eta.grad)(1-P)[u,g]>,       then the cap: G -> M G, M G R(s) G^H M <= R(t)

(X^ is X with its last field moved by Λ.) D and F vanish in the box, where averages are the same everywhere.

**Outcome.** *HINT, one hand.* The kernel agrees with the rate of the path reading at second order, linear answers inside, for a made-up U with curvature, no slip and viscosity (miss 1e-5 to 2e-9). Leaving out F misses by 12 to 90%. Cost at Re_tau 180, counted: 11 to 15 core hours for ten rounds with 24 ages, 56 to 78 with 60; with 8 points in the older age 9 to 11 and 23 to 29. In time it is out of reach.
**Broke on.** Nothing was run on it. Two weak points found by hand: D's coefficient grows with age (along the stream as age⁴ while partners last, then age³), without a sign; and P of the path reading slips at the wall, so G loses no slip at second order.
**Taught.**
- The box can't show terms that need averages varying with height. A wall form can't be read off the box form by replacing k with grad; the first sketch missed F.
- A term that commutes away in the box (the spread of paths) is the one to fear between walls.
- With nothing varying along the stream, v and w can't be kept alive by any trio memory, capped or not: that demand is met by the exact products alone, if averages stay possible.
- Laminar flow solves every such equation. "Which answer counts" must be said in words.
- The older wall form's divergence was mostly its badly resolved window edge; one growing direction inside was never explained.

**Unsure.** Whether the memory ends between walls (test 1); whether large swirls leave a ln Re_tau drift near the wall; whether 24 ages do; rounds needed.
**Files.** `page.md`, `wall_check.py/.log`, `count.py/.log`.

**Ruling (Irmtraud, entered by Ada).** `JUDGED`: sound with limits as a hint, not one complete equation yet. Real particles followed by a second hand agree with the kernel to 5e-8 to 5e-7. Confirmed: D always feeds some motions as it damps others, and the second-order rate means nothing once k_x eta_x is about 1. **New:** a part of the answer never fades. The nudge leaves a path at another height for good, where the mean drift V differs, so with steady partners and k_x = 0 the reading tends to P(eta'_y dV/dy) and not to zero (.26 at age 8 where the linear answer is .006; linear answers, no cap). A real particle forgets its height in the end, the truncated one doesn't. The memory integral may then have no end. Also: the capped answer slips at the wall, and L isn't defined on it.
**What broke.** Not the exchange and not the two assumptions in words, but a third, unspoken one: *that the answer is read on paths labelled by the mean flow, at second order, at every age.* It is harmless where averages are the same everywhere and fails where they vary with height.

## 12-27, a round start put suddenly in shear, with and without the cap (Torhild)

**Question.** Section 1 of possible-from-start found impossible averages from chosen starts. Does a round one, put suddenly in shear, get there too?

**Reasoning.** A round start has no empty direction, so the proof at t^4,

    R_nn = kap (kap + h) r t^4/12 + gain   against   kap² r t^4/4 needed,

says nothing at short times. Only a run can tell: (3) to (8) with C = G R, stepped together with the exchange, on all box waves up to 5. Read one number, the lowest eigenvalue L over the start's total, and settle it in net, ages and what lies beyond the net before any word.

**Outcome.** *TESTED, provisional, judged: upheld with limits.* No cap: L = -.0019, -.0062, -.0193 at S = 1, 2, 4 (S tau0 = 1.5, 3, 6), errors .00003, .0010, .0009 (W 3 to 4 included), first below -.001 at .72, .56, .44 tau0. Without shear: none. 1c without cap: about the same, slightly deeper. With 1c's cap: none found, no proof; at S = 4 the value is -1.1e-3 at 32 ages, -2e-6 at 64 and -4e-7 at 128 (judge): step error. The cap then acts in 43% of all waves and pairs of times. It is strong in waves with little energy; weighted by energy it changes the answer by more than a tenth in 5%.
**Broke on.** The hope that only specially chosen starts go wrong. Shear with this form's exchange brings this round start there within a lifetime (lowest at .8 to 1.3 tau0), in its energised waves.
**Taught.**
- "Possible averages" is a demand the form doesn't meet by itself in shear; it takes a cap or better equations. At S tau0 = 6 the cap acts too often to be called a guard, so its assumption has to be judged as part of the form.
- 1c without its cap goes there too, so the scattered part isn't needed for it.
- A symmetry used to save work must be enforced, or rounding breaks it; the energy sum showed it.
- Test a borrowed piece in the corner where it will be used: the old cap map's search (24 frames) misses the least when both averages are nearly empty, or one is slightly negative; its formula is right.

**Unsure.** Whether the capped answer is right; higher speed; a held flow; late uncapped values depend on the net's edge.
**Files.** `push/round-start/plan.md`, `report.md`, `run/`.

## 12-26, a bench for pair averages between walls, and form 1c on it (Emmeline)
*Final, 27 December. The late checks are judged, with limits.*

**Question.** Does form 1c keep swirls alive in a channel, with the mean flow free to answer? Until now it had only been solved in boxes.

**Reasoning.** Every pair-average closure is a rule for the memory G. Steady state, per wave:

    0 = L R + R L^H + Y + Y^H,   Y = int dtau [F + S R] G^H,   nu U' - <uv> = -y

The sum of tr Y over the waves is zero at every age for any G and R, so each partner sum checks itself.
Form 1c: dG/dtau = (L - h) G, then G -> M G so that what survives of a birth never exceeds what is there now,

    G(t,t') R(t') G(t,t')^H <= R(t)

In a steady state R(t') = R(t), and a program that uses the present R looks right. In motion it isn't: the survivors belong to the R of their birth. I had that wrong first.
A search renews R from held F, S and G. That is not 1c's motion, so its failure says nothing about 1c. Real time does say something, whatever comes: hence the change of road. There a memory cut at 1.5 units may be what is seen, and not 1c, because 1c's memory need not fade. So one run keeps every birth (RT6), and it decides what the sentences may be about.

A steady state can also be sought by Newton. There the program's border (motions below 1e-6 have no memory) makes the balance jump. With R = A A^H no border is needed, and the cap reads (Fitzwilliam, judged sound; known mathematics):

    survivors = the point A K, |K| <= 1, nearest to what linear motion and fading left

that is, the smallest change that keeps the averages at one birth and now possible together. For several births together it says nothing.

**Outcome.** Screen-grade, one coarse net and box, Re_tau 150 (`push/bench/report.md`).
- The bench agrees with a second program within 0.05% on a closure without fading and cap.
- No steady state of 1c was found: "didn't settle", "no answer", "died" by a line. **No answer about 1c.**
- Without the cap (the eighth form) the same search nearly closed, with averages steadily negative. Not settled, so not a result.
- Newton without a border finds a known stirred state in 37 s. On a hard state it wasn't tested: none was made, my time step was too coarse. Never run on the wall.
- Exchange off: swirls take 22 units to be called dead, and their energy first rises.
- Real time of 1c with its memory cut at 1.5 units: `JUDGED`, with limits: swirls last for 20 units, as in the exact equations on the same waves (128 draws on average, one mean flow), but at about 28% more energy. From t = 1, half the step changes it by at most 2.6% in energy and 1.7% in largest <uv>, to t = 17 only; a finer border and births entering whole, two checks that aren't independent, by at most 0.06%, to t = 20, with the same word. With the memory cut at 3 units instead, `JUDGED`, with limits: the same word, within 3.0% to t = 20, the same excess of energy, larger swings at the end; near t = 10 half a step moves energy about as much as this cut does. A run that keeps every birth, to t = 10, agrees with neither: <uv> is off by up to 8.9% and 7.2% (line 5%); `JUDGED`, with limits. So the course of this history depends on the cut. An excess of this size appears at t = 10 there too, so it doesn't need the cut, though around t = 8 the cut makes part of it. No steady state.

**Broke on.** The belief that a steady state can be reached by any road that ends in one. With the cap the road matters. Also: a hold that keeps averages possible by changing R makes energy.

**Taught.**
1. Test a real-time program on states that change; a steady test can't see a wrong birth time.
2. Run the dead control first. It showed that "no answer" and "not dying" are different.
3. Look at a start's stress: <uv> above the wall stress can't be held by any steady mean flow.
4. A guard's refusal is an answer. Asking it in halves is going round it.
5. Check a claim on the equation's own matrices. I tested "a weak motion's memory fades" on random ones; the equation's are singular together, and there it is false.
6. Two cuts of a memory that agree say nothing of what both drop. Only the run that keeps every birth showed it.

**Unsure.** Whether the cap's kink, its border or a repelling state stops the search. What makes 1c's swirls hold more energy than the exact ones.

## 12-27, reading the answer between walls (Ragnhild)

**Question.** Is there a reading of the answer to a nudge between walls that doesn't count carrying as forgetting, fades, keeps no slip and needs no number?

**Reasoning.** The part that never fades is P(eta'.grad)V, V(y) the mean drift of paths: the nudge moves the path to another height. It comes from the nudge's own shift eta'. A trio's product, summed over space, doesn't change if all three legs are moved by one volume-keeping shift. Three nudges give three different shifts; the un-nudged path is the same for all three. So either take off the mean of the new height,

    reading 1 = judged reading - P( eta'_y dV/dy ),

or read the change of velocity v on un-nudged paths,

    reading 2 = <v(X)>,   dg/dt = L g - h g + B[S] + B[D] - P<(eta.grad)(g.grad)u> - P<(v1.grad)u>.

The spread D grows as a power of age because an average over positions was cut at its first term. The whole average, M = exp{ .5<(eta.grad)²> + c.grad }, can't enlarge anything. Slip: replace P by Q, the nearest no-slip field in velocity gradients.

**Outcome.** *HINT, one hand.* Steadily kicked partners, nu 1/8, age 8: judged .46 / .31, reading 1 .045 / .033, reading 2 .040 / .030 (k_x = 0 / 1). Carrying costs (q/k)² in a box. Rates agree with differences to 2e-5. Real particles agree with reading 2 at second order.
**Broke on.** At nu 1/40 D swamps both readings (12 at age 20, linear answer .003). M bounds it but isn't accurate at strong partners, and as a reading it costs carrying from fourth order. Reading 2 isn't the judged form in a box (up to 29% apart). Reading 1 rests on two terms cancelling.
**Taught.**
- The leftover does feed single waves; it cancels only over three legs. Exactly harmless: drift along the stream in waves that don't vary along it.
- Two troubles were mixed: the leftover (from eta') and the powers of age (from D). They need separate cures.
- Vorticity or momentum carried by labels never forgets without viscosity: useless as a memory.
- A frame moving with one marker can't serve a single leg.

**Unsure.** Full answers inside; reading 2's S t³ and constant; the rate form of M; how strong the wander is at real walls.
**Files.** `page.md`, `walls.py`, `slow.log`, `box.py`, `rates.py`, `late3.py`, `plateau.py`, logs.

**Ruling (Adelgund, entered by Ada).** `JUDGED`: sound with limits as a hint. Both rates are exact at second order, two hands. Two statements decide what may be built:

    C(t,s) = G R(s)  holds for the NUDGED answer only (for a Gaussian start C is the derivative of u(X(t)) by u(s), and that moves the path);  un-nudged: C = G R + P Z R

and Kaneda's theory uses the nudged answer, whose loss at birth gives his constant; the un-nudged loss is 3/4 of it for slow partners and 5/4 for fast ones. So reading 1 keeps the judged box form and reading 2 is another quantity: it fits the one leg of a trio that was pushed, not the two that are averages. Reading 3's M can't enlarge energy, but the reading made with it can, and with Q the bound is lost. Second order ends at age about (k_x² U'² <vv> T)^(-1/3), T the partners' memory time; partners' fading and the cap don't end D's growth.
**Taught, besides.** A trio's memory isn't three alike: one leg was pushed, two are averages. That was hidden as long as one letter stood for both.

## 12-27, whose path does a trio's leg follow? (Gerlinde's plan, Ermelind's ruling; entered by Ada)

**Question.** A judge had written that in a trio only the pushed leg is read on un-nudged paths and the other two are two-time averages. Can a test tell?

**Reasoning.** The exact average of three swirls first shows the difference at t³, where trios that hang together, crossed pairings and reading at places enter too. By parts over the Gaussian start, the old swirl's own pull on the path is one part of a total divergence,

    div( xi u g2 g3 ),    zero when summed over space:   6.000 from its own leg, -6.000 from the other two.

**Outcome.** `JUDGED`: **a convention, not a fact about the flow.** Nudged or un-nudged legs move one piece between "product of three legs" and "rest"; the exact average doesn't contain it. C = G R needs the nudged answer; that doesn't settle a trio's legs. The test was ruled not worth keeping and never run; a control also refused the judge's own run at those settings, and it was dropped.
**Broke on.** The entry above this one: "one leg was pushed, two are averages" is one allowed way of sorting, not a finding.
**Taught.**
- One common memory per trio keeps equal sharing (thermal balance); a memory that depends on which leg was pushed loses it in general.
- For slow partners three separate memories of any of these kinds miss the first loss of the energy transfer by more than they differ from each other. So the product of three memories, not the path, is the coarser step there.
- Ask what a quantity weighs before testing on it: with averaged polarisations one choice wins, with real kicks and the energy transfer another.

**Unsure.** Partners of like size; whether a memory for the trio as one can be had at a price we can pay.

## 12-27, is the memory in form 1c the fluid's memory, and does it depend on the partner's size? (Dashiell)
**Question.** In round, steady turbulence form 1c's memory is Kaneda's theory: one curve G_k for each size, and a trio remembers G_k G_p G_q. Does a stirred box without mean flow show that memory, moving with the fluid? Is it as good for like-sized partners as for much larger ones?

**Reasoning.** Nudge one class of swirls, each trio with its own random sign, and read the answer with the same signs. What one trio hands to another averages out; what is left is the trio's own memory. In the theory

    answer(t) = sum over the class of  coupling x energies x G_k(t) G_p(t) G_q(t)
    G_k(t) = exp(-nu k² t) g_k(t/f)          f = 1 is the theory, f < 1: the fluid forgets faster

G solved on the box's own waves with its measured spectrum. The signs must be read moving with the fluid: at fixed points a trio that is only carried loses its sign too, and carrying is counted as forgetting.
Single swirls: the theory sets the answer to a nudge equal to the two-time average, as for a Gaussian field. In developed turbulence no law asks for that.

**Outcome.** `JUDGED`, upheld with limits, twice (`push/memory-measured/report.md`, `singles.md`). R_lambda 42 and 53.
- Single swirls, waves 2.5 to 12.7: the answer is the theory's within 15%. The two-time average is shorter, more so at smaller sizes.
- Trios, waves 5 to 12.7: the eddy part of forgetting runs about 1.3 times faster than in the theory; the whole memory is about 15% shorter.
- The miss is nearly the same for like-sized trios and for those with a partner 2 to 13 times larger (difference in ln f -0.06 and -0.05, line 0.14).
- From a Gaussian start the same program gives the theory's value at early lags. So for these waves the developed flow makes the difference, not the method.

Expected beforehand from the single swirls; no blind prediction.
**Broke on.** One curve for answer and average, in developed turbulence. And my first way of reading trios, at fixed points: the trio numbers of three sets were thrown away.
**Taught.**
- Test a reading in a flow that only carries, before production. That check came after the runs.
- A known answer with all sizes at work exists: a Gaussian start. Use it as the gate. Both judges found it, I didn't.
- With a much larger partner, that partner's own memory hardly enters the trio: never forgetting would move f only to 1.08. "Alike" says that like-sized company brings no large extra error, and nothing on the large swirl's memory.
- Two classes that differ in partner must share the size that is read. Ours at small waves didn't, and gave no word.

**Closed.** Nothing by my word. **Unsure.** Which structures shorten the average and the trios. Whether the transfer suffers, or errors cancel. Whether memory matters for form 1c's misses: neither cleared nor blamed. Higher speeds, shear, small waves by partner. No number from here may enter an equation.

## 12-27, wander between walls: difference or label (Hedwiga)

**Question.** The spread of paths D grows as age⁴ between walls. How much of it is real, how much the label, and what keeps the memory bounded without a number?

**Reasoning.** Ink read on its own particle never changes, whatever the wander. So D alone is label; it is cancelled by carried pieces inside the bent swirl. For a swirl, with Φ f(x) = f(x+eta), W = Φ v in one draw:

    dW/dt = Φ Λ Φ^-1 W - Φ[(v.grad)u with its pressure]
    <Φ Λ Φ^-1> - Λ = (1/2)<[X,[X,Λ]]> + [c.grad,Λ] + ...  =  B[D] + the carried part of B[S],     X = eta.grad
    along the stream, whole:  Λ(y,y') -> Λ(y,y') exp{ -(1/2)k_x² <(eta_x(y)-eta_x(y'))²> }

Only the difference of wander between two heights linked by pressure is real. It grows as age⁴ too, in an exponent, where it can only weaken the link. At fixed places shear dispersion ends the memory by itself, at rate .509 (k_x²U'²<vv>T)^(1/3) in a uniform gradient between walls, but counts carrying. On paths wander alone never ends it. Labels by today's average drift or at the later time keep the growth; taking off only the partners' own wander makes one uniform slow partner in a uniform gradient cost exp(-k_x²U'²<vv>t⁴/8).

Two bounded rates, equal at second order: (1) M = exp{(1/2)<X²>+c.grad} on S, Z and D alike; (2) the link between two riders, A[Λ] = e^𝒜 Λ with 𝒜O = (1/2)<[X,[X,O]]> + [c.grad,O], and M on the rest. On paper only: (3) (e^𝒜-1)/𝒜 on the whole second-order operator; (4) forgotten wander carries, only the remembered part is expanded.

**Outcome.** *HINT, one hand, two dimensions, slip walls, made-up flow, linear answers inside.* Un-nudged reading against real particles, weak wander, age 5, miss over the linear answer: judged .40, D alone blurred .31, both ways .19, nothing added .27, zero 1.00. Strong wander, age 4: judged 1.96, ways .31 and .21, zero .34, nothing .68; from there zero is as good or better. Way 2 isn't converged in modes at strong wander; way 1 is. For k_x not zero both ways die out at late age and small viscosity; for k_x = 0 way 2 turns up again at the end.

**Broke on.** Blurring D alone: S and Z grow as fast and the answer still rises. The nudged reading at strong wander: no way beats "nothing added" from age 3, and the exact one stops falling.

**Taught.**
- The cure must act on D, S and Z alike. Cutting one term of a cancelling set makes a new leftover.
- The mean of the new height must be blurred with Z, or a leftover returns.
- No label helps. What is real is a difference, and it belongs in an exponent.
- "The exact average is bounded" is safe for two-time averages, not shown for the nudged answer with given partners.

**Unsure.** Full answers inside. Waves with k_x = 0. A strong slow partner switches off S in ways 1 and 2, though it should do nothing. How large the differences are at real walls.
**Files.** `page.md`, `close.py`, `real.py`, `pair.py`, `ways.py`, logs.

**Ruling (Walpurga, entered by Ada).** `JUDGED`: the central identity is right, the runs reproduce, and neither way is ready to build. Blurring S and Z is a guess: a harmless uniform speed, random from draw to draw, then switches off what all other partners do. The rate .509 needs wander right up to the wall, where there is none; motion next to a wall is ended by viscosity only. In the nudged reading, on which C = G R rests, no form is shown better than leaving the partners out after about the first halving.
**The larger point, by hand.** The number behind "second order in the partners" is N = k_x² <(eta_x(y)-eta_x(y'))²> over one memory. With sizes y, memory 1/U' and speeds U'y everything drops out:

    difference ~ vT + U' v T²/2 ~ y,      k_x ~ 1/y,      so  N ~ 1  at every height, speed and viscosity.

So there is nothing small near a wall, with any label or blur. In a round box k v T is about 1 too, and there the same kind of theory does well; so this is no refutation. It says that second order is a closure, which only a test against exact averages can support.
**Decision (Ada).** No more work on labels and blurs between walls until the box form, with its cap, has been held against exact averages in shear at N of order one. If it isn't better there than the older form or than leaving the partners out, the reading on paths is the wrong foundation, and a wall solve would be wasted.

## 12-27, if second order in the partners fails, on what does one stand? (Notburga, outside reader)
**Question.** Near a wall nothing is small behind second order in the partners. What else can control a derivation with no number: something small, exact or extremal? And what do the exact laws alone allow?

**Reasoning.** *Pairs.* Steady laws: L R + R L^H + N = 0 and nu U' - <uv> = tau. N is linear in trio averages T. Rare strong events (chance a^-3, size a) give any T while R > 0 stays the same to any accuracy. So N can be anything that spends no quadratic invariant, and only one number is demanded beside the mean balance:

    - int <uv> U' = nu <|grad u|²>

*No slope from pairs.* This law holds no c (the strength of swirl on swirl), while the true constant goes as kappa/c. So an optimum over it gives 0, infinity or no log law. Coriolis does no work, so it can't see rotation either.
*Example.* Largest disorder under it: tr(R_k A_k) shared equally by all modes, A = nu² k² + sym(tau + 2<uv>). With many modes the small ones take all the energy, tau + 2<uv> -> 0, hence U' = tau/(2 nu).
*Next rung.* Swirl on swirl keeps the volume on energy spheres, so (N.grad V) at top degree averages to zero there. V must be E² + cubic + quadratic before anything new is learned.

**Outcome.** `HINT`, one hand, unjudged. Algebra checked on nets of 6 to 10 swirls (one law left; two with a second invariant) and on waves without walls (-<uv>/tau = 0.410, 0.490, 0.499 at nu/(u_tau box) = 0.3, 0.1, 0.03). Five foundations written, none tested: bracket from the laws; least committed state under trio laws; the whole series, sampled; following only swirls that others don't dictate; the state that takes the ground.
**Broke on.** The least committed state with pair laws only: small swirls flood it. The form is dead by hand, the claim isn't: trio laws weren't in it.
**Taught.**
- Ask of any principle whether c is in it. If not, it can't give a slope.
- At a wall control can only come from the steps of a series, or from following what is free. Neither is cheap.
- A failed first rung says little unless one knows whether the second is a smaller step.

**Unsure.** Whether the rare-event argument survives infinitely many waves. Whether the series settles, and on the right answer. Whether anything here costs under 30 core hours. With another day: rungs 1 to 4 on the 40 six-swirl nets.
**Files.** `page.md`, `laws.py`, `laws.log`.

**Ruling (Ludmilla, entered by Ada).** `JUDGED`, by hand and on small nets: the pair-law count holds and is stronger than written; two consequences drawn from it above don't.

    events of chance a^-4 and size a: averages of three and four are supplied at will, R changes by about a^-2 -> 0

- So on a finite net, up to averages of three, the exact one-time laws limit R by the mean balance and the balance of each quadratic invariant only. Needs kept volume on energy spheres and no cubic invariant. For infinitely many waves only "production >= loss" is sure.
- *"No principle on pairs can give a slope" is false.* Counterexample, contrived: least ∫(y U'² - 2 u_tau U')dy gives U' = u_tau/y. What is true: a principle without c gives one answer for every c, so it is right for at most one.
- *The half laminar slope* belongs to plain disorder at fixed uniform stress without walls, and comes from speed, not from many small swirls. With thermal rest as reference, as written, the formula gives laminar flow. Trio laws change neither.
- Helicity is kept by swirl on swirl with no-slip walls too; its law is empty for mirror-symmetric averages.

**Closed:** bounds and least-commitment principles that use one-time laws up to degree three only, on finite nets. **Open:** closures with the exchange written out, laws of degree four with the mean flow in the state, two-time laws, and the series (being tested). Prior art not searched; the judge expects much of this to be known.

## 12-27, does the whole series close in on the right answer? (Edeltraud, examiner)
**Question.** F3 calls our pair closure the first rung of a series and takes the step between rungs as its error. On 40 six-swirl nets with known answers: do the rungs close in?

**Reasoning.** Split the exact swirl equation so that it is exact at lam = 1 for any mu, Q:

    du/dt = -(n + mu) u + f_0 + f + lam [ N(u) + mu u ],  noise strength of f: (1 - lam) Q;   w = n + mu,  2 w E = 2 n F + Q

The steady state is a polynomial times a bell curve at every order, so order k follows by linear algebra, nothing cut. Rung r = order 2r. Two conditions per swirl fix mu, Q: R unchanged, and the whole answer to a nudge
(G) or the whole two-time average (P). "Unchanged" either at every order (O) or in the sum only (S).
*Rung 1, O:* n_a (E_a - F_a) = c² sum A_a B/(w_a+w_b+w_c), with mu_a = -c² sum A_a (A_b E_c + A_c E_b)/(w_b+w_c) in form G: the pair closure we know. *Rung 1, S:* the left side gets a factor (1 + mu_a/w_a), so energy leaks between swirls.
The product of four trios first enters at order 4: rung 2 is the first that can see the sign of a ring.
Noise read literally as (1 - lam)² Q leaves -mu² F/w² at one temperature: dead by hand.

**Outcome.** `JUDGED`, upheld with limits (Rosalinde, `judge/push_series_rungs_audit.md`); lines fixed before; the judge's wording is put in here. At half memory all four forms are dead. Step 3 to 4 below half of step 1 to 2: 1, 3, 2, 0 of 40 nets (30 asked). Best form (OG), median ln error by rung: 0.088, 0.066, 0.107, 0.336;
no solution on 18 nets at rung 4. The last step covers the error on 19 of 40. Sign twins: blind at rung 1, sign right on 20 of 22 at rung 2, 18 at rung 3; at rung 4 only 9 have an answer, 7 of them right.
At 0.2 to 0.35 of that strength (12 practice nets) OG does close in: 0.043, 0.014, 0.002, 0.0015 at 0.35.
Core PARKED (judge); the four forms are closed on six-swirl nets at half memory.

**Broke on.** My guess, not tested: the demand that R stay unchanged. It ties mu and Q to physical rates, so they can't hold down later terms; errors alternate and grow, and the solution ends in a fold (OG rung 4: median 0.61 of the strength).

**Taught.**
- Being exact at lam = 1 for any mu, Q controls nothing by itself. At this strength the step doesn't shrink and rung 4 often has no answer; where OG has both rungs, the step covers the error on 32 of 39, 28 of 37 and 19 of 21 nets.
- A failure of our pair closure is not shown to be a "first step": climbing one rung helps on 21 of 40 nets, climbing three on 4.
- Rung 2 carries the ring's sign from one derivation, without a chosen lifetime, and keeps energy (O). Its level is 7% off in the median. Not distinguishable from rung 1's 9%.
- Follow solutions by arc length. Plain stepping jumped to other solutions in 55 of 1280 cases.

**Unsure.** Whether the series is asymptotic (trios to rung 7 look like it). Whether a choice of mu that isn't self-consistent works: it does for one variable; on the nets my crude search mostly found no root. Where a real flow sits on this scale of strength. Many swirls, walls: not touched.
**Files.** `lines.md`, `report.md`, `series.py`, `redo.py`, `run40arc.py`, `anal_arc.log`, `toy.log`.

**From the audit, by hand (Rosalinde).** Let s be the share of a swirl's memory loss that comes from partners, N the number of trios sharing it; each trio carries about s/N. Rings are about N² terms of size (s/N)². With random signs they sum to about s²/N and vanish; with signs set by geometry they can reach s². So many partners alone suppress nothing, and which case a fluid is isn't decided here. And "with many random partners the first rung is exact" is false: exact there is the pair equation with whole memories; one rate for each memory costs 2% in the median, up to 10%, whatever N is.

## 12-27, what is in print on the candidate, the cap, the exact laws and the series (Friederun; entered by Ada)
**Question.** Are these ours, and what do others already know that we should use?
**Outcome.** `READ`, shallow: mostly abstracts and parts (`prior_art_reports/push_27_december.md`, with ratings). Nearest to the candidate: Ariki 2019, who treats the main flow as a small disturbance; ours keeps it whole. Nearest to the cap: Bowman, Krommes and Ottaviani 1993. They already say that C = G R alone doesn't keep averages possible.
**Taught.**
- *Their cure is stronger in time.* It makes the averages of all times possible together; ours only each birth with the present. It pays with a memory made of rates.
- *The next order has been worked out with whole memories for small systems.* For stellar orbits (Flores and Fouvry 2025), expanding in the bare coupling gets worse at late age; expanding with the three-swirl answer solved for as well cuts the largest error from about .15 to .03, at 62 hours on 128 cores a round. Our rungs swung and grew in the same way, and used the bare coupling.
- *Whether rings add or cancel in a fluid with very many partners isn't known.* In a one-dimensional cousin (noisy Burgers) single terms reach 100% and the sum changes by less than 5%, unexplained.
- A dressed series can settle on a wrong answer; steps that shrink prove nothing.

**Unsure.** Nearly all of it was read in part. Kraichnan 1964 and 1972 and Leslie 1973 aren't opened and could lower the rating of the candidate.
**Next.** The same nets with the three-swirl answer solved for (Sieghild, on paper first).

## 12-27, the three-swirl answer solved for, on nets of six (Sieghild)
**Question.** The self-chosen series in the bare coupling swings and grows. In print the next order gets good once the three-swirl answer is solved for. Can that be written for our swirls with no number, with energy kept, and can we pay for it?

**Reasoning.** Let û mark a nudge. Each swirl has C = <u u> and G = <u û>; each trio has a full vertex Γ with u or û on each leg.

    G = 1/(-i w + n - S) ,   C = |G|² (2 n F + N)
    S, N = c A x ( D_b D_c Γ )                      one bare and one full vertex, whole memories
    Γ = γ + ∫ Γ Γ Γ D D D                           the ring of three, solved for
    n_a (E_a - F_a) = c sum A_a T ,   T = D_a D_b D_c Γ at equal times

Without the triangle this is the pair closure with whole memories. All of it follows from one functional, so T is one number for all three legs, and sum A = 0 keeps the energy. All index types of Γ are needed: without the noise types equal feeding and energy both fail.
Four swirls live as long as their own memories multiplied. No number goes in, but a sentence does: crossed meetings are left out.
In a steady state one triangle is one frequency integral, so a round costs (points)³ and not (ages)^5.

**Outcome.** `HINT` (author's own word; three practice nets, one trio; no lines, the 40 not touched; `page.md`, `t8.log`). Larger twin error in ln h at half memory: 0.004, 0.075, 0.020, against 0.084, 0.251, 0.078 for whole-memory pairs. At a third: 0.013, 0.112, 0.020 against 0.105, 0.265, 0.116. The twin gap has the right sign on all, its size off by 14 to 49% on the two nets where it matters.
About a minute a solve on six swirls. A wall at Re_tau 180: counted at 3e11 core hours a round, eleven powers of ten over the mark.

**Broke on.** Slow carrying. One slow swirl carrying a trio must change nothing. At the strongest carrying tried the hand-down falls by 20% (pairs: 46%). Only the first order in the carrier's energy cancels.

**Taught.**
- A ring's lifetime can come from inside if two times are kept. The forms at one time had to be given it.
- A coarse frequency range flatters: 65 points halved the error on the hardest net. Quote nothing below 129 against 257.
- Follow the solution up from weak coupling. Cold starts blew up on cases that have an answer.
- For real waves the same trio used three times adds nothing: its wave directions can't be matched. Only true rings remain.

**Unsure.** Possible averages (no proof; none seen negative in a settled solve). Why one trio's solution ends near a memory of 0.2. Many rings with signs set by geometry: 10 to 28 swirls would tell, cheaply. How to read a vertex equation on the moving fluid.
**Files.** `page.md`, `ring.py`, `ring.c`, `follow.py`, `t*.py`, `t*.log`, `cost.py`.

## 12-27, ruling on the three-swirl answer (Gerhild, entered by Ada)
**Question.** Are the equations of the entry above right?
**Outcome.** `JUDGED`, sound with limits (`judge/push_three_swirl_answer_derivation.md`). The equations are exact through c^4 (checked on one trio and a net of six against the exact series); energy is kept by proof; equal feeding gives one temperature exactly, by the linear change

    u -> -u(-t) ,   û -> û(-t) - u(-t)/F ,      since sum A_a u_a u_b u_c = 0

(the reason printed before, a shift by du/dt, was wrong).
**Corrects the entry above.**
- Not only crossed meetings are left out. From seven vertices on, uncrossed ones are too. So stopping after one loop is a *choice*; no physical reason for it is known.
- The solution of the one trio doesn't end near a memory of 0.2. The program had stopped; with smaller steps it goes on.
- The wall is twelve to thirteen powers of ten out of reach at the number of frequencies we ask for, not eleven.
- Slow carrying cancels at V² only at lowest order in the trio's own coupling. With x = carrying speed over loss rate, 6% of the hand-down is lost at x = 0.4, 22% at 0.8, 53% at 2 (pairs: 25, 47, 73%). In a fluid x is large for small swirls, so this form can't be used at fixed places.

**Taught.** A program that stops isn't a solution that ends. Repeat with smaller steps before writing "no answer".
**Unsure.** Possible averages: neither a failure nor a proof was found.

## 27 December 2026: the three-swirl answer tested; do rings cancel among many partners? (Waltraud, examiner)
**Question.** (A) Is the next order, with the full three-swirl answer solved for, clearly nearer than the pair closure on Osmund's 40 nets, and does it see the ring's sign? (B) With many rings whose signs come from geometry, do rings add up or cancel?

**Reasoning.** Net: du_a/dt = -n_a u_a + c Σ_t A^t_a u_b u_c + f_a, Σ_a A^t_a = 0. Pairs: S_a = c² Σ A_a (A_b G_b C_c + A_c G_c C_b), blind to signs. Full vertex: S and N from Γ_t, with Γ_t = γ_t + (triangles of three Γ).
With memory share s from partners and N equal partners, one trio carries c²A² ~ s/N. Repeats of the same trio then err by ~ s/N. Each trio sits in about N rings of size s/N: together ~ s if their signs agree (the error stays), ~ s/√N at random, and far less in the summed hand-down.
So the error of pairs against N, at fixed s, decides it. Test nets: N points in space, wave k = p_j - p_i for each pair, flow odd in x, one direction e across k; trio k3 = k1 + k2:
A_3 = (k3·e1)(e2·e3) + (k3·e2)(e1·e3), and likewise for A_1, A_2 with k1 = k3 - k2, k2 = k3 - k1; ΣA = 0. Every four points make a ring. Control: one random sign per trio, which leaves the pair closure untouched.

**Outcome.** *Label: computed, examiner's lines fixed beforehand, on made-up nets only.*
(A) ALIVE. Nearer on 40 of 40; median error of the worse twin 1.3% (pairs 9.6%, rung 2 6.6%); ring sign right on 22 of 22; an answer on all 40; C(w) and E positive throughout.
(B) Rings cancel. At s = 0.5 the pairs' error falls 0.102, 0.070, 0.053, 0.037, 0.028, 0.019 for 2, 4, 6, 10, 14, 22 partners: as N_eff^-0.92 (0.82 to 1.01), scrambled signs -0.96 (0.85 to 1.04). At s = 0.65 the same outcome.
The form at least halves the pairs' error on 12 of 13 such nets.

**Broke on.** Nothing by the lines. Weak spots: large ring effects come out too small (-0.34 found as -0.26, -0.30 as -0.19); slow carrying, by the author's own test.

**Taught.** 1. On like-sized waves, geometry gives rings no common sign that survives the sum: with many partners the pair closure with *whole memories* gets better by itself, by about 0.2/N_eff here. What is left there comes with random signs too (my reading: repeats of the same trio).
2. So on these nets rings are no reason to give up pairs in a flow with many like-sized partners. If pairs fail there, look first at carrying by large swirls, at the share near 1, or at rates put for memories.
3. The full vertex is a good yardstick at few partners. 4. Narrow frequency ranges can mislead badly where h is tiny (range 10 off by 1.2 in ln h on net 30).

**Unsure.** Share near 1; swirls of very unlike size; both directions across a wave (coherent rings count about twice, my estimate); preferred ring shapes in a real flow; the size of the dropped crossed graphs; possible averages in time.

## 12-27, audit of the ring test (Wendelin, entered by Ada)
**Question.** Does the entry above show that rings cancel?
**Reasoning.** With N partners of share s/N each, the pair closure's error at fourth order is

    e = b s/N (same trio)  +  s K (mean ring product, N rings of s/N each)  +  a random rest

K needn't fall with N. The size of the error can't show it; the *signed* mean of (geometric minus scrambled signs) can.
**Outcome.** `AUDITED`, upheld with limits (`judge/push_three_swirl_answer_test_audit.md`). The test on the 40 nets stands. On wave nets a ring part stays: in ln h, -0.0024 ± 0.0010 at share 0.5, -0.0057 ± 0.0008 at 0.65, about -0.006 at 0.8, not falling between 16 and 24 points (the judge's new nets are screen-grade).
**Corrects the entry above.**
- "Rings cancel" becomes: rings nearly cancel in the total hand-down.
- Taught 1 becomes: geometry leaves rings a small common part in the total hand-down: about 0.5% of it at shares 0.65 to 0.8, not falling between 16 and 24 points; with both directions perhaps twice that. The larger part of the pairs' error, about 0.2/N_eff, comes with random signs too and falls with partners (reading: repeats of the same trio).
- Taught 2 becomes: so on these nets, up to share 0.8, rings cost pairs about half a percent in the total hand-down, and a few percent for the shortest waves. That alone is no reason to give up pairs; a flow is not tested.
- The gain of the three-swirl answer on wave nets is no evidence about rings: the same trio alone gives most of it on the one net tried.

**Taught.** Two errors of opposite sign make the size of an error look better than it is. Fix the statistic from the theory of the error, not from its size.
**Next.** The part that stays, for endless partners and strong coupling, computed directly (Ludgera).

## 2026-12-27: What is left of the rings when partners are infinitely many (Ludgera, examiner)
**Question.** Pairs get better with more partners. Does their error go to zero, or does a part stay?
**Reasoning.** Each partner trio's square goes like s/N, but N rings run through each trio, one for every choice of the fourth corner. At first order, with energies E and rates m,

    T_ring(abc) = c^3 [A1_a Q(xy|bc) + A2_b Q(xz|ac) + A3_c Q(yz|ab)]/(m_a+m_b+m_c),   ring gain of k = 1/2 c Int d3p Int d3l A.T_ring

which is all the exact fourth-order series has beyond pairs. The l-integral stays when N grows; repeats of one trio go like 1/N. Ring over pair hand-down is g s for given energies. A slow wave carries all three legs: its rings are equal and opposite to the memory loss in the pairs, so they must not be counted when memory is read on the moving fluid.
**Outcome.** `TESTED` (exact random runs in boxes, both flow directions, 27 to 342 partner trios; not judged). Like-sized swirls: a part stays, -3.3% at share .85 and -2.1% at .9, up to about -5% at share .5; with random signs it is gone. Pairs hand over too much. The first-order integral foretells every box within 1.2 points. `HINT`: over an endless range of sizes the first ring term is of order one, and its sign depends on the cut between carrying and rings: can't tell.
**Broke on.** Nothing broke for like sizes. The split "ring or carrying" broke at size ratios of 3 and up: it is exact only for a wave slow against both legs it links.
**Taught.** (1) The earlier fall with 1/N was the repeats; its nets were too weak in rings by a factor of about four to show the rest. (2) At high share judge a closure with the true energies put in: with the same feed the supply fixes the hand-down and hides the fault. (3) More share doesn't mean more ring error, since energies even out, and at equal sharing rings vanish.
**Unsure.** Steeper spectra at high share (first order says 8 to 14% in a narrow band); whether a pair closure on the moving fluid leaves a ring part of order one in a real cascade. One integral with the rings and the pair's own memory correction together would tell without a cut.

## 12-27, audit of what is left of the rings (Irmengard, entered by Ada)
**Question.** Does a part of the pair closure's error stay when partners are infinitely many, and how large is it?
**Outcome.** `AUDITED`, upheld with limits (`judge/push_endless_partners_audit.md`). A part stays: the first-order integral is already the infinite box and isn't zero, and the boxes carry it to shares .85 and .9. The formula, the count and the smallest box were met by the judge's own programs.
**Corrects the entry above.**
- Like-sized swirls (within a factor 3), true energies put in: a part stays, 2 to 5%, pairs too strong; about 3.9% at share .85 (net B) and 2.5% at .9 (net A). With the same feed the miss is 0.3 to 0.7% there. With random signs under 1% is left. The first-order sum gives only about half for net A at high share.
- A uniform slow flow turns all three legs alike: at first order its rings are equal and opposite to the memory loss in fixed-point pairs. What a closure on the moving fluid leaves out was not computed.
- First order missed its trust line for net A.
- Most of the earlier fall with 1/N was the repeats; a small staying part was there too.
- More share doesn't mean more relative ring error, since energies even out. It doesn't go to zero at equal sharing.
- Narrow bands with steep spectra: first order gives 8 to 14% for 1..2, 3 to 6% for 1..3.

**Taught.** Give a staying part with the spread of the ways to read it, not with the noise of one way. "Small for like sizes" holds for memory read at a fixed point; for memory read on the moving fluid it isn't known.
**Next.** The complete fourth order minus the closure on the moving fluid, in one integral without a cut (Hiltrud).

## 12-27, does second order on fluid paths give the exact exchange in a sudden shear? (Kreszentia; rules by Gundula; AUDITED by Osanna, upheld with limits; the audit's corrections are in the text)
**Question.** Put a box of swirls suddenly in uniform shear. Does the exchange among them, computed to second order along the sheared paths, with 1c's cap, stay near the exact one? And does its memory matter?

**Reasoning.**

    du_k/dt = L_k(t) u_k - i P_k(t) [k_j(t) (u_j u)_k],   k(t) moves with the shear     exact, cut to fixed labels, none entering
    Y_k = R_k - (linear motion of the same start)                                    what partners have handed over
    M^2 = |Y_form - Y_exact|^2 / |Y_exact|^2,  noise taken out by halves of the draws
    form: R from C = G R along the paths, G answering with h, S and Z                  page.md (3) to (8)
    memory off: h = S = Z = 0, G is linear motion alone

The cut is no error of M: form and exact equations live on the same waves, and a trio counts only with all three inside. So a miss would be the form's own. "Near" says little by itself, since the linear motion feeds the exchange too; hence the rival without memory, with and without the cap. Lines fixed first: a miss is M >= .50 (lower end), follows is M <= .25 (upper end) and .05 better than memory off.

**Outcome.** *Go on*, for the equations cut to these waves, with none entering. Eight cells (two starts, S tau0 = 2 and 4, 1 and 1.5 lifetimes): seven follow, none misses, one reads "averages near, memory not tested". M of the candidate is .09 to .15, at S = 0 .15 to .20. In four of the seven the cap alone would do it. In seven of the eight the cut flow isn't settled, so this isn't a statement on an uncut flow there. 1c and linear + h earn the same words. The answer rests on two addenda; under the first text there would be none.

**Broke on.** Nothing in the form at these lines. Two check lines were missed: noise at short age, and the exchange sum (2.1e-12 against 1e-12), which is rounding in the cap. Both repeats met their lines.

**Taught.**
- At S tau0 = 4 a memory without partners, once capped, comes within .05 of the full one at 1 lifetime (the full one is still nearer) and hardly differs from it at 1.5 (lower ends .004 and -.005). A test of the memory needs the capped rival beside it; the uncapped one flatters.
- Averages can't tell the candidate from 1c or linear + h here: they lie within .02 of each other in every counted cell. That is blindness, not equality: S and Z move these averages by about 2%.
- Exact equations cut to the form's own waves make the cut harmless for the test, but not for the claim.
- The cap's search for a direction breaks the mirror symmetry of waves that are their own image. Solving on all waves removes it.

**Lessons of the gate** (Gundula, Osanna). A wave net that isn't settled is an error of the flow, not of the comparison, when form and exact flow are cut alike: test it on the distance itself. Write the repeat rule for a noisy check before the check. A closure's distance ruled by strong waves sets no limit on the momentum handed over. Print the rivals' words beside the candidate's: here they were the same.
**Closed.** Nothing by my word. **Unsure.** Whether it holds with waves entering, later than 1.5 lifetimes, or at walls; whether S and Z help anywhere; at S tau0 = 2 h alone does as well.
**Files.** `push/shear-averages/` (frozen, page, report, cells, logs).

## 12-27, which test between walls would tell the forms apart? (Kunhild)

**Question.** Between no-slip walls with a held, curved mean flow, what is the smallest exact flow in which the candidate and its rivals print different things?

**Reasoning.** Exact swirls and closures live on the same modes f and share one product N_k(p,q) = <f_k, (f_p.grad)f_q + (f_q.grad)f_p>, so partners make no energy in either. Averages change by Y = R(T) - linear motion. Y mixes the source, common to all forms, with the memory. To see memory alone, restart half way as strangers:

    K = R(T | going on) - R(T | new Gaussian swirls with the same R(T/2))

K = 0 if nothing is remembered, and no path has to be followed. For a single trio m = k + q the path kernel needs its own share of the plane averages: T_ij = int <eta*_i u_j> in place of (1/2)<eta_i eta_j>, with matching shares in d, F and Z. The sum over q and -q is the judged kernel.

**Outcome.** *HINT, one hand, closures only.* On small nets, one lifetime, distance from the full form: linear + h .05 to .09 in Y and .27 to .50 in K; fixed places the same; memory off with cap .22 to .30 and 1.2 to 2.0. A design with lines is in `design.md`; not gated, not run.
**Broke on.** (a) "Drop a trio with a leg outside" can't be done with the kernel as printed: with half shares it misses by .38 to .78 on made-up cases; in time order by 1e-6. (b) The momentum reading doesn't see memory: with 6 modes memory off is hardly farther from the full form (.42) than linear + h (.33).
**Taught.**
- Averages after a sudden start are a weak witness of memory; the difference between going on and starting anew is a strong one, and favours no way of reading.
- Cutting in height does no harm to the kernel, cutting in waves does.
- On a small net the full candidate costs only about four times linear + h. Its price is a matter of the wall solve.
- With few waves and low speed, fixed places do as well as paths. Such a test can't justify paths.

**Unsure.** Whether the shares hold under a second hand; whether the box really hides them (by hand: averages there are real); how large ring errors are with 26 trios; whether anything seen in one lifetime carries over to a settled state.
**Files.** `design.md`, `tiny.py`, `see.py`, `runs.py`, `dist.py`, `noise.py`, `early.py`, `one2.py`, `kcheck.py`, logs.

## One trio alone: whose path is it? (Walburgis, 27 December 2026)
**Question.** The kernel (5) to (8) was checked for q and -q together. What is the part of one trio k + q = m, when k - q is cut away?

**Reasoning.** Write u = u_q, u* = u_-q, eta* the shift by u*. The cut equations give w1 = -int G P[u,g] and -P<[u*,w1]>. The terms with w1,
<(eta*.grad)w1> + <(a.grad)u*>, are forced. The others hold only u, u*, g; the path makes them for both signs, and the cut equations don't
say whose they are. Any part odd in q can be moved. Moving it costs a bare product in the rate, unless

    D:  Dv E = <eta* u>,  Dv d = <(eta*.grad)u> + U'' E_yy e_x        (time order, not half and half)
    Z:  Dv a = w1,  Dv b = (eta*.grad)g + (eta'.grad)u* + eta'_y eta*_y U'' e_x,   Z = <(a.grad)u*> + <(b.grad)u> + <eta'_i eta*_j d_i d_j u>
    h:  -P<(eta*.grad)(1-P)[u,g]>,      F = <(u*.grad)u>

The wall design puts (eta'.grad)u into a instead, with another F. That is exact as well.
In a uniform gradient D and F drop, and Z's first term is - c_q(r,t) q^T. The printed + c_q(r,t)^* q^T is right only in the sum over both signs.

**Outcome (hint, one hand, unjudged).** Design's formula exact for one trio (1e-8), but a choice; mine is another, .3 to .7 of the second-order part away
in one-leg cases. Both sum to the judged kernel. The box test's Z was wrong for trios without their partner (70% of the kept ones, 4% by start energy);
its averages move by .0002 to .007 at one lifetime or S tau0 = 2. At S tau0 = 4 and 1.5 lifetimes the corrected form isn't settled in steps.

**Broke on.** The assumption that a formula right for a sum is right for each part of it. And, on my side, that asking for "no bare product" leaves one share.

**Taught.**
- On a cut set "read on nudged paths" is a definition; its freedom is of second order, not beyond.
- Check a kernel on the smallest set it will be used on, against the exact equations of that set. Two programs typed from one page don't see an error of the page.
- Real averages hide a difference of conjugates, not a difference of signs.

**Unsure.** How much the choice weighs on a net with many partners; which share is nearer to exact averages; whether the corrected form stays bounded in nearly empty waves in strong shear.

## 2026-12-27: Rings and memory corrections in one integral (Hiltrud, examiner)
**Question.** Over a wide range of sizes, how far is a pair closure with memories read on paths from the exact answer, at the first order where rings enter? Is a cut between carrying and rings needed?
**Reasoning.** With exact energies held, the exact fourth order is ring + corrections to the three memories at fixed places. The path closure's own fourth order is its legs, -G int h. The subtraction of the zeroth rate is common and drops out:

    exact - M = RING + sum legs(places) - sum legs(paths),     exact - P = RING

All sit on the same four points. A slow wave gives squares (legs) and cross terms (rings) of (k_a + k_b - k_c).V = 0, so carrying cancels when the three corners and ±d are added; what is left goes as d².
**Outcome.** AUDITED by Richlind, upheld with limits. No cut is needed with exponential memory. For k^(-11/3): -0.183 ± .001 of the pair term, about an eighth of the closure's hand-over at this order (-11 to -17% for three placements of the rate); k^(-4): -.37; k^(-10/3): +.01. About two thirds come from outer trios within a factor 3. Exact runs in full boxes, the run's own energies put in: 23 to 36% less than the closure where spectra are steep, 9 to 17% in the one flatter box. Against the closure fed like the flow they are 1 to 15% lower (band 1..6, judge). By the lines the outcome is "can't tell", because the memory named to decide failed; the second reading is "matters" or "between", depending on what it is divided by.
**Broke on.** (1) The assumption that any zeroth memory will do: only one exponential has G(t1+t2) = G(t1)G(t2), and only then does carrying cancel at this order. (2) Perhaps, in the closure: that what the path reading leaves out of a swirl's forgetting is harmless carrying. The split isn't unique, so this is a reading.
**Taught.** The earlier "sign depends on the cut" came from leaving the legs out. The ring alone is the wrong quantity for a closure on paths; it is right only for one at fixed places, and there it has no finite value over endless sizes. A swirl's loss at a fixed label isn't finite either; the speed of extra energy towards small sizes is.
**Unsure.** How much higher orders undo: this order alone would move the closure's constant from 1.72 to about 1.9, away from the measured one. Random-sign test in the boxes 3 to 4% off at the far cuts. The closure's viscous part in the boxes.

## 12-27, what is linear motion + pressure forgetting + cap between walls? (Swantje)
**Question.** The cheapest capped form is to go first between walls. Is it an equation of its own, on what sentence does it stand, what does it lose, and is it form 1c again?

**Reasoning.** Its loss is a pairing of two pressure gradients, c[a,g] having divergence 2 d_i a_j d_j g_i and the wall's own slope condition:

    <f, h g> = (1/2) sum_q < c[eta_q, f], c[u_q, g] >
    simple form:  <eta u^H> = int_0^a J(b) R G(b)^H db          partners' whole answer, main flow included, one-sided
    form 1c:      <eta u^H> = int_0^a A(b) R A(b)^H db          partners without main flow, two-sided: a square, so h only takes away

In a steady flow between walls k is fixed and R is the same at all times, so this is the only difference. Setting the change of linear motion along a path shift to zero, [eta.grad, L] = 0, and the mean force uniform, removes S, Z, D and F and leaves h.

**Outcome.** `HINT`, one hand, made-up averages, no line fixed beforehand.
- Same averages: the two forms' exchanges are equal without main flow, 1 to 8% apart at nu .02, 3 to 15% at nu .002. In a box the simple form is core 1 of the shear page.
- The sentence: "a carried swirl meets the pressure of its new place, but main flow, viscosity and mean force act as if it had stayed." Exact for round, inertial swirls; wrong by shear x lifetime. Against the exact second-order rate between walls, 24 partner pairs, the form misses .29 (no main flow, no viscosity: all of it F) to .94.
- S t³: A too low by 14 to 41%, B by 22 to 24%, the turning part missing.
- With the true pressure, h has no grip on u when neither wave varies along the stream. Lasting, lifted streaks then feed other waves through the one-sided h. In a sheared state at nu .002 the memory doesn't end by age 48, cap on; form 1c's does.

**Broke on.** "Linear motion + h ends by itself" (memory-end) holds at nu .02. Its run at nu/100 took 1-P as whatever the net can't hold; that makes streaks forget, which pressure can't do. Broken assumption: that leaving out S, Z, D and F leaves a pure loss.
**Taught.**
- Ask of every loss term whether it is a square. If it isn't, it can feed.
- On a net cut in height "1-P" has two meanings, right for two different problems. Test with motions uniform along the stream: pressure must leave u alone.
- Two forms can agree in the exchange to a few per cent and differ in whether they have a steady equation at all.
- Exactness at S t³ asks for a one-sided push of the partners, a sure end of memory for a two-sided one.

**Unsure.** Whether solved averages show the feeding; more waves and motions; whether S, Z, D cancel it when kept; whether 1c's misses change with this one term.
**Files.** `page.md`; `prog/two_h.py`, `true_pressure.py`, `who_lasts.py`, `near_wall.py`, `wall_left_out.py`, `many_partners.py`, logs beside them. `age.py` is Isentraud's, `wall_check.py` Dietlind's.

## 12-27, correction to the entry on averages in shear (Osanna's addendum; entered by the coordinator)
**Question.** Does "go on" stand after the wrong sign in Z? **Reasoning.** For a lone trio (k,q) the first term of Z must be -c_q(r,t) q^T: the bare rate (k.eta_-q)(q.v_k)u_q, which (k,-q) removes in the full sum, has to be removed by the trio itself. Checked against the cut equations of one trio: miss .60 as printed, 8e-8 turned. **Outcome.** JUDGED. The words stand for the printed form. The corrected form keeps six follows by inference, just the number needed; at S tau0 = 4, 1.5 lifetimes it isn't settled in steps and has no word. Forms without Z aren't touched. **Broke on.** "A formula right for a sum is right for its parts." **Taught.** Programs typed from one page share the page's faults: derive again for the exact set a test runs on.

## 12-27, what is already known about a memory that surely ends (Gisela, prior art, before)
**Question.** Who met the dilemma "one-sided push or a square"? **Outcome.** The general conflict is Kraichnan's (1961): more exact terms can blow up late; only closures that some model system obeys exactly stay bounded. DIA without mean flow is one-sided, right at second order, bounded and decaying, so the dilemma isn't a general law: it needs a mean flow that feeds swirls, or reading on paths. No closure was found with a proof that memory ends under a non-normal mean flow, none solved with two times between no-slip walls with shear, and no model system for closures that keep slow carrying harmless at two times. **Label.** Prior art, medium confidence, low for walls. **Taught.** Ask of every closure: which model system obeys it exactly? `prior_art_reports/memory_that_ends_before.md`.

## 12-27, can a memory be made to end, and is that the fluid's demand? (Irmela)

**Question.** Is there a memory that ends for any partners, is exact at second order and leaves carrying harmless?

**Reasoning.** Try the demand on the exact equations. One lasting shear wave U sin(qy) as partner, long nudge across it: growth = -nu k² (1 - Re²/2), second order in U and exact as k -> 0. Then take the one-sided push in a steady state:

    (L-K) R + R (L-K)^H + F = 0,  F > 0   =>   G R G^H = R - int_0^a G F G^H <= R,  G -> 0,  whatever the sign of K

Then the exact loss on paths. Without viscosity marked fluid obeys dW/dt = [dPi/dt, Pi] W, Pi the projector at moved places: pressure only turns it.

**Outcome.** *HINT, one hand, screen-grade.*
- Given partners can feed a swirl for ever in the exact equations (Re 1.5: +.116 nu k², second order +.119). So "ends for any partners" and "exact at second order at all ages" exclude each other. The fluid ends because partners pay.
- One-sided isn't the trouble; two bills are. Memory that pays what the energy pays ends in every steady state with births in all directions, with any main flow.
- The exact second-order loss splits in two halves. The swirl riding on its partners holds the whole turning part; partners riding on the swirl hold none. Each is h/2 without main flow.
- Three candidates: rides, one bill (a falling ceiling in place of the cap), a fresh crowd for each birth. None has all five demands.

**Broke on.** Rides: the second half's strain part, up to .23 of the S t³ term, isn't yet a skew coupling; and in a toy with shear, partners that keep energy in every draw still let the average answer grow. One bill: as a rate it cancels viscosity in a steady state (the fault that decided against form A), has a free turning part and no exact start; as a ceiling it has none of these, but no proof. Fresh crowd: bounded, not ended.

**Taught.**
- Try a demand on the exact equations before asking a closure for it.
- "Every draw is a real motion" bounds a swirl, not a nudge: a nudge in given partners may live on them.
- A rate without sign can still gather a loss with one: over round partners in shear the gathered loss took in 30 of 30 cases to S t = 2, 28 of 30 at 4.
- The cap lets old memory fill all energy held now; what strangers brought since should be taken off.

**Unsure.** Section 1 A read on paths at late age; whether bounded by energy held, exact through S t³ and harmless carrying clash; everything at walls.
**Files.** `page.md`, `rides.py`, `rest.py`, `crowd2.py`, `strong.py`, `nogo.py`, logs.

## Does the memory end between walls? (Isentraud, examiner, 27 December 2026)
**Question.** A steady flow needs Y = int_0^inf [G G G sigma(R)] da. Does it exist for the working candidate when partners last?
**Reasoning.** With R and U held, G depends on age only and C(a) = G(a) R, so one march in age gives every last age. dG/da = L G - h G + B[S] + B[Z] + B[D] + P(eta'.grad)F, then G -> M G with M E M <= R, E = G R G^H. Three made-up states, two nets, every wave meeting q and -q together (bent swirls outside the net as linear answers), again with single shares. Line: Y changes by at most 5% at the last doubling (6 to 12) and at most half as much as before, at two steps. Kernel checked against real particles (1e-4).
Two feeders by hand: spread, <eta_x²> as age⁴ then age³, in D; and the lasting shift, d eta'/da = g and dg/da containing (eta'.grad)F, F = <(u.grad)u>, which can feed each other without any spread.
1-P was taken as what the net can't hold, not as the wall pressure.
**Outcome.** *Linear motion + h:* Y settles by age 12 at nu .02, with and without cap. In the sheared state this isn't an end: h has no sign and feeds one wave; without cap the answer grows later, with cap it is held up. At nu .002, true wall pressure, Y doesn't settle by age 12 on either net. *Full form without cap:* doesn't end, mostly blow-up. *Full form with cap:* no decision by the lines at age 12; carried further (outside the lines) Y starts to change again in all four marches tried, by .08 to .67. Survivors stay at the cap's edge.
A second program confirms the restart, not its size.
**Label.** SCREEN on made-up averages; lines fixed first by the author's clock; judged (Edelburg), upheld with limits, the simple form's ending overturned.
**Broke on.** The second-order rate used at all ages: k_x eta_x is 4 to 15 at age 12. The cap bounds the answer and doesn't end it (as the judges said it might).
**Taught.** (1) A plateau of Y isn't an end: watch the survivors too, G R G^H against R. (2) In the case taken apart the main feeder was the mean force on a shifted path (F with eta'), not the spread; not so on the other net. (3) Trios with all k_x = 0 carry most of the late change in one cell only. (4) Where the cap holds an answer up for ever, the cap is the memory, and the last age is a hidden number. (5) A cut net's leftover isn't pressure. (6) A pass needs lifetimes, dying survivors and a second number of motions.
**Unsure.** Solved R may behave otherwise; few waves and modes; late ages mostly at one step; what holds the level in the nearly empty state.

## 12-27, correction to "can a memory be made to end" (Rosvita's ruling; entered by the coordinator)
**Question.** Do Irmela's conclusions follow? **Outcome.** JUDGED: unsound as worded in three conclusions; the core survives.
- Line 1: "At fixed places the exact answer to given lasting partners can grow, and for long waves the second-order rate follows it. So an end for any given partners is no fact of the fluid. Exactness at second order at each fixed age doesn't exclude an end; on paths the second-order rate ends in this example."
- Line 2: "In a given steady state with one rate for all ages, the same in energy and memory, and births in all directions, memory ends whatever the sign of the loss. Our forms aren't of this kind."
- 3.1: "The total velocity, or a vector only carried, keeps its size; the nudged answer doesn't." "Misses 5 to 23% for round partners, 7 to 26% for the lopsided set tried."
- 2b: "Exact at fixed places if B is what the past doesn't explain; with counted births an assumption."
- 3.3: "Bounded by the crowd's total energy, so weakly for weak swirls. A swirl with energy of its own makes partners pay; a nudge doesn't."
**Broke on.** (1) "What the exact rate does, every second-order form must do": -nu k²/(1+Re²/2) is right at second order at every fixed age and always fades. (2) An example at fixed places was carried over to paths. (3) "Net births" needs a count; if births come as a rate, the falling ceiling bites from age zero in settled unsheared flow. **Taught.** Being right at second order leaves the late age free: a loss that remembers (an integral over past ages) and a rate are both right, and only one of them need end well. A nudge never makes partners pay.

## 12-27, a loss that remembers, read on paths: which ones have a system behind them? (Mechthild)
**Question.** Can a remembering loss on paths be exact at second order, right in turning, blind to slow carrying and obeyed by a made-up system, so that it stays bounded with a main flow?

**Reasoning.** For a nudge at every moment s the second-order rate M(t,s) fixes the loss:

    dG/dt = L G - int_s^t Sigma(t,r) G(r,s) dr,     Sigma(t,s) = [d/ds M(t,s)] E(t,s)

A linear system with energy growth at most exp(2 lam a) has G as its average answer if and only if exp(-lam a) G is a possible two-time average. With main flow Sigma holds -2(t-s)N, N the scattered part: its turning half is allowed, its strain half passes for one sign of S only. Then the system first: rides (pressure turns marked fluid, main flow acts at moved places) plus strangers z with V V^T = H/2 and a strain l that makes S t³ exact. For averages: at age zero on paths C' = L R and Q' = L R + R L^H, Q the energy by label, but R' = L R + R L^H + X.

**Outcome.** *HINT, one hand, screen-grade, made-up partners.*
- Without main flow and viscosity: a tree of strangers obeys the loss exactly; |G| <= 1, and averages stay possible in steady round flow (proofs by hand). It isn't Kaneda's equation: the area of G is 4 to 22% smaller at all but the largest swirls of a made-up spectrum.
- With main flow the exact loss as it stands isn't safe: largest answer 22 at S a = 5, strength 10, where the rate stays at 1.0 (lasting partners). It needs a feeding of 1.4 to 1.8 S (to S a = 2), a real swirl gets .5 S.
- One system can be bounded at any strength and right in turning and strain at S t³ (round partners): rides plus strangers. The strangers are fed up to 2.28 times faster than the main flow can squeeze.
- On paths the exact ceiling for C is the energy by label, not R(t). In an unstirred steady state every swirl fed by the main flow passes R(t) from age zero, by -X a. The cap forbids it.

**Broke on.** (1) "What remembers is bounded": true if the loss is itself a possible average, and on paths with main flow or viscosity the exact one isn't. (2) A strain on the piece away within the real rate: not enough for S t³ in this family. (3) Strangers shared by all trios would be scrambled by the smallest swirls (by hand).

**Taught.**
- Ask of a loss: is it a possible average? That is the same question as "is there a system?"
- Turning can be put into a system freely; strain can't.
- The two bills are pressure and relabelling. Relabelling moves energy between sizes and forgets nothing.
- A rate can be safer than the memory with the same second order.

**Unsure.** Kaneda's constant for the tree; lopsided partners and later ages for the strangers' strain; viscosity in both; whether the label ceiling makes memory end; whether R stays possible; walls.
**Files.** `page.md`; `window`, `crowd2`, `both`, `strength`, `more`, `fine`, `tree`, `shares` (.py, .log).

## 12-27, what the cap is for, and what it isn't (Kunegund's ruling on Mechthild; entered by the coordinator)
**Question.** Is R(t), the energy now found at a swirl's size, an exact limit for an answer read on paths? **Reasoning.** W_k the marked velocity by label: C' = L R and Q' = L R + R L^H at age zero for any start, but by place R' = L R + R L^H + X, with F more from strangers' white pushes. So C R^-1 C^H - R(t) = -(X + F) a + O(a²), while C R^-1 C^H <= Q always (Schwarz).
**Outcome.** JUDGED, sound with limits. The exact answer passes R(t) from age zero wherever exchange plus pushes take energy: in fed swirls, and in decay without main flow. Exact draws in a small two-dimensional box: 1.012 +- .002 at age .04 fed, 1.011 +- .001 decaying, below 1 with white pushes; against Q never above 1. The label ceiling can't replace the cap in the exchange: at Sigrun's start it is met and the averages still go negative.
- Line 1: "Taken bare, with linear answers inside, the one remembering loss that is right at second order grows with strong partners (11 to 33 at S a = 5, strength 10, by set-up)."
- Line 4 and "It says of the cap": "The exact answer passes R(t) by -(X + F)a wherever exchange plus strangers' pushes take energy: in fed swirls, and in decay without any main flow."
- Section 1: "Its strain half passes only where it takes in every direction; in simple shear it fails for both signs of S."
- Section 1: "The system is a family of motions; an equation with finite coefficients needs more."
- Form 2: "V must also turn in time; the exact turning fixes how."
- Form 3: "The label ceiling doesn't keep averages by place possible, so it can't replace the cap in the exchange."
**Broke on.** One sentence was made to do two jobs: to bound the answer (which follows marked fluid) and to keep averages possible in the exchange (which counts energy by place). **Taught.** Ask which energy, by label or by place, before writing an inequality. Keep the two jobs apart. A loss matched to a known series is algebra, not mechanism.

## A ceiling in place of the cap: old memory plus what strangers brought (Ingeburg, examiner, 27 December 2026)
**Question.** The cap G R(s) G^H <= R(t) lets old memory fill all of today's energy for ever. Does G R(s) G^H <= R(t) - B(t,s), B = energy born since s and still there, end it, and is it idle where the kernel is exact?

**Reasoning.** With births F' and B(a) = int_0^a G F' G^H: B <= R always, so int G F' G^H da <= R. That is an end wherever F' > 0. At small age in a settled flow, G R G^H = R - aN on paths and the ceiling is R - aF', with N the wave's whole net gain. Counting partner by partner, F' = sum [X]_+ = N + sum [X]_- > N, so the ceiling bites from age zero. With all partners summed first, F' = [N]_+; without shear and stirring it is idle at every age, since d(g²)/da = -(2 nu k² + 2h) g² <= -F' g²/R. But then F' = 0 in every direction the main flow feeds. At a round start both sides go as t²; the ceiling bites if sum [X']_- > 2 sigma r. For slow partners that ratio grows as k/p.

**Outcome.** *Settled inertial range:* per trio, Kaneda's constant moves by +35% (births as a rate) or +18% (trios since birth); q and -q first, +17% or +1.3% with the memory 14% shorter; whole wave, 0. *Round start, per trio:* idle at energy-carrying swirls, bites by 1.2 to 2.1 at those carrying the slopes. *Walls, whole wave, sheared made-up state:* ends at nu .02; at nu .0002 it doesn't on either net with 3 and 4 motions, nor on N2 with 5. Full kernel: marches break off, no decision.
**Label:** SCREEN on made-up averages; lines hashed first; not judged. Form 2b dead for each count tried; idea parked; core not hit.

**Broke on.** Fine counts: energy handed to and fro between neighbours was taken as new. Whole count: "strangers bring something in every direction" fails where the main flow feeds.

**Taught.** (1) A ceiling or cap that works as a rate meets a memory loss that starts from zero slope; in settled flow it acts at once or it counts nothing. (2) By hand: the old cap too acts from age zero in settled sheared flow, where the main flow feeds a wave more than viscosity takes. (3) Waves down to 1e-7 can come back: a bound on the integral of memory isn't an end by any given age.

**Unsure.** The q and -q death has a margin of 4 points. Sizes of the late restarts depend on the step. With 5 motions one net ends. No solved averages. The positive part in the measure R wasn't run.

## 27 December 2026: which leg must the limit hold? (Adelinde; HINT, one hand)
**Question.** Can the energy equation be written so that R can't become impossible, while the answer keeps its exact start, carrying stays harmless and each trio keeps its energy, with a main flow?

**Reasoning.** On the edge of the possible, R(t)v = 0, the exact exchange pays nothing out of v, because it is <b u(t)^H> + h.c. and u has no part along v. In C = G(t,s)R(s) the leg remembers what the swirl was, so an empty direction goes on paying. Every term of the exchange has exactly one leg of swirl k at (t,s). Limit it: Ĝ = M G with Ĝ R(s) Ĝ^H <= R(t). Then w = Ĝ^H v has w^H R(s) w <= v^H R(t) v = 0, so R(s)^½ w = 0 (loss legs vanish) and w = 0 where R(s) > 0 (gain legs vanish). With v^H(LR + RL^H)v = 0 the rate never points out of the possible.
The answer isn't in this argument. So G_k in (3) may stay free: first slope G' = L G. The limit acts where the exchange takes, M - 1 of order coupling², and stands inside terms already of order coupling²: second order, S t³ included, is untouched in answer and exchange while R > 0.
No system: in random couplings the loss of memory by a large partner and the exchange with it are k²V²Theta and q²V²Theta with the same Theta, whatever the colour in time.

**Outcome.** HINT. Possible by proof on finite nets, also for 1c's cap as used so far (assumed: a solution exists, R(s) > 0 but for single moments). Runs: Sigrun's start and one round start in shear 1, 2, 4 stay possible at the finest step; so do 62 of 64 random starts in shear 2; two go below zero after their outer answer has run away, not settled. Departure of the answer from second order falls with the strength (.012 to .0006), with the cap on the answer it stays at .15.

**Broke on.** (1) Limiting averages only: negative from t = .25 on Sigrun's empty start, at every step size. The gain's answer leg pays too. (2) A second limit on the gain by the strangers' push: proof fine, but it lowers useful gain and drives R to the edge. (3) A free answer inside its own forgetting (A2): runs away at a finite time. (4) With A1 the outer answer still grows without bound in 2 of 24 sheared nets.

**Taught.** Guard and answer are separate jobs and can be separated in the equation. The guard is about the leg that ends now. What is left is one question, the outer answer's own bound: energy by label.

**Unsure.** The two starts left over: lost digits, or a hole in the proof? What the limit costs carrying among unequal waves, now only in the inner legs. Whether least change is right. Whether couplings drawn afresh with past shapes (possible by construction, stretching missing at first order in S) hand over enough.

## 12-27, averages that stay possible, by proof (Wiltrud's ruling on Adelinde; entered by the coordinator)
**Question.** Does the proof hold, and what does it cost to free the outer answer? **Reasoning.** With R(t)v = 0 every leg that ends on the swirl now obeys w^H R(s) w <= v^H R(t) v = 0, so v^H X v = 0. The root has infinite slope at the edge, so R may reach zero in finite time; what closes the proof is taking X at the nearest possible R: then l' = 2 l v^H L v for every l <= 0.
**Outcome.** JUDGED, sound with limits: on finite nets, births whole, R(s) > 0 but for single moments, a solution assumed, averages stay possible, with the limit on inner legs alone and also with the cap as used until now. Time steps dip by about dt². The two nets against it were a program's fault. First slope and second order of the answer are kept at fixed R > 0, not uniformly in nearly empty directions.
- Table, rows "40 closed trios" and "24 nets": "**Withdrawn: the program dropped most trios of random nets (27 of 40 nets had no exchange).** A judge's counts with all trios replace them." The same at `second.py`.
- Line 4 and below the table: "The two nets are a fault of the program: births with slightly negative averages, multiplied by a runaway answer, and lost digits. With both mended the dips go to zero with the step."
- "Price": add "An inner leg whose outer answer grows stays at the edge for ever; lost memory returns when a swirl is refilled; where the limit acts the exchange jumps when strangers are added."
- B2: add "where kap > h: larger partners; not for partners of like size or smaller."
- D1: "- (k.Y)(k.Y')^H, Y' = <shift W'>."
**Broke on.** (1) An inner leg whose outer answer grows is sqrt(R(t)/R(s)) for ever: memory doesn't end, and the inner memory is never shorter than with the cap on the answer. (2) A net program dropped trios because rounded waves didn't add up. Checked by reading: earlier programs with the same line ran on whole-number or one-decimal waves, where it does no harm. **Taught.** Possible averages and an end of memory are two problems, and only the first is solved. Count the trios a program really uses.

*Note to the entry above (coordinator, 27 December).* One earlier program did use random waves with rounded look-ups (`push/paths-to-places/programs/turning.py.txt`); I counted its 16 nets: all trios are there, since it rounds the sum, not the parts. `tries.py.txt` there builds its nets the same way and wasn't counted.

## Solved averages: does the memory end? (Heilwig, examiner, 28 December 2026)
**Question.** All "it doesn't end" results used averages R that solve no equation. If R solves 0 = L R + R L^H + X[R, G] + F, does the memory end, and does the exchange exist without a last age?
**Reasoning.**
- dG/da = (L - h) G, h(a) = sum over partners of int_0^a K[C_q], cap G R G^H <= R, X = Y + Y^H, Y = int (trio terms) da. Solved by iteration at a last age T, then 2T, 4T; also in real time with the whole history.
- Scaling on a fixed net: the few waves share the energy, viscosity alone drains it, so energy goes like 1/nu² and lifetimes like nu. Lower viscosity is then the *easier* case; more motions the harder one.
- A held answer x v^H at the cap's edge: (L - h) x = w R^-1 x, w > 0. Memory off: L R + R L^H = -(X + F), so the cap alone can hold only a wave that hands on net energy.
- If (L - h) R + h.c. < 0, the end is certain. h has no sign, so this isn't guaranteed.
**Outcome.** Linear motion + h + cap, two nets: steady states exist; exchange and state don't depend on the last age (< 1e-9). With 3 and 4 motions the memory ends at nu .02 to .0002. With 5 motions at .005 (both nets) and 6 at .002 (one net) wave (1,0) is held at .03 to .07 for ever; without cap it blows up. Full kernel + cap: a state only for a given last age at .02, none found at .002; no decision.
**Label.** SCREEN on small nets, lines fixed first; form 1 alive by the letter of the lines, "surely ends" contradicted outside the lined number of motions; unjudged.
**Broke on.** "Partners forget in every direction": h feeds (1,0) in solved states too. And "the cap can't feed": the nearest-change cap moves energy from streaks to rolls and can hold a wave that viscosity alone would kill.
**Taught.** (1) Exchange and memory end separately: one held leg doesn't spoil a trio. (2) A few motions make a solved state too energetic, so too easy. (3) Read the growth rate of L - h at the last age: it says early what survivors say late.
**Unsure.** Nets where a whole trio lies along x; 7 or more motions; many waves; whether another cap map also feeds; the full kernel with more rounds and motions.
(`push/solved-averages/report.md`; judged with limits: `judge/push_solved_averages_audit.md`; see the next-but-one entry.)

## A memory that ends between walls: who pays? (Notgard, 28 December 2026)
**Question.** Linear motion + pressure forgetting + cap can hold one wave for ever when a main flow feeds it. Is the missing physics "what a swirl doesn't remember has to have come from strangers, and nobody brings less than nothing", at late age only? How late is late without a number? Is there a way without a limiter?
**Reasoning.**
- Settled: (L-h)R + mirror = -B, B = X + F + hR + R h^H. For a left motion l of L - h with growth Re λ: 2 Re λ (l^H R l) = -l^H B l. Growth in memory *is* negative births, motion by motion, whatever the sign of h.
- Exact equations: the end is a fact of a settled flow that mixes. The answer is G = -<u(t)(d ln p/du)^H(s)>, hence G J^-1 G^H <= Q (J >= R^-1, Q energy by label). The gathered births at places are a square; their rate has no sign. On paths a wave may hold more than R until viscosity reaches its wrinkles. Ink fed at rate gam in a smooth flow: old part = e^(gam a) x (spread of the noisy way back), climbs, then dies, the later the smaller the diffusion. The payer is viscosity, late (compare Drivas & Eyink, dissipation = spread of noisy return paths).
- Late: 1 - chi = share left after pressure forgetting without main flow (1c's square hq) has worked on the swirl alone. chi and the correction are each of the partners' strength, so second order at fixed age stands.
- Least change to B >= 0 lands on the edge: one motion alone is then held for ever. With the floor B >= 2 R^½ hq R^½ the answer falls in the measure of R(t) at least at the rate lowest(hq), in changing flow too: dG/da = (L - h - chi m)G, m = R^½ ½(2hq - R^-½ B R^-½)_+ R^-½ (1A). Acting only on growing motions (1B) changes far less and ends it once h has settled.
- Others: one factor per trio when its three late growths sum above zero, the answer untouched (2); relative spread of two walkers back from one point, (L - h)G - ½k.(dW/da).k G, no limiter (3); (1-chi)h + chi hq, no limiter (4); a held wave moved to the main flow's side (5).
**Outcome.** Identity holds on 1000 made-up cases. On the small wall nets in the made-up sheared state, where the cap keeps .6 to .8 of a wave, 1A, 1B and 4 end the memory (1e-4 to 1e-10 at the last age; nu .002 and .0002, two nets, 3 and once 5 motions), as the algebra says they must (4: not proved). Halving or doubling the floor moves the exchange there by 8 to 12%. 2 and 5 weren't run, 3 only for ink and in the round range.
**Label.** HINT, one hand, unjudged. Small algebra checks and made-up averages only; no line fixed beforehand.
**What broke.** "Births can't be negative" as a condition on the rate, at any age, on paths. The least change without a floor. A clock made of partners' ages (viscosity spoils second order) or of |G| (a growing wave is never late). Gaussian walkers as a bounded *and* Kaneda-true form: Kaneda's constant goes from 1.72 to about 2.04.
**What it taught.** (1) A held wave is two sets of books: X knows of energy carried off to other sizes, h doesn't. (2) A rule for late age needs a clock made of partners' strength, or it spoils second order. (3) What must end for the exchange is the trio; what must end for h is each partner. (4) For given weak partners with short memory the settled second-order rate is exact, growth included; so a late rule may lean only on partners belonging to the same settled state.
**Unsure.** The floor (an assumption that may show in the exchange); 1B where two motions nearly coincide; whether wrinkles are partly counted already in S; everything between walls beyond made-up states. **Next:** does halving the floor move the settled exchange in the three held cells?
(`push/who-pays/page.md`; not judged. Next: Adelgard, lines first.)

## Solved averages, judged (Kordula, 28 December 2026)
**Question.** Are the solved states and the wave held for ever real, and does the exchange need a last age when a whole trio is held?
**Reasoning.** A second program that shares no code finds the ending and the held state. The held wave is pure spanwise velocity without variation across the span: the main flow does no work on it, h feeds it (+.44 against -.07 by viscosity). It turns: (L - h) x = (w R^-1 - i om) x. Three such legs exchange exactly nothing, since w d/dz of anything is 0.
**Outcome.** JUDGED with limits. "A solved state surely ends its memory" is refuted for linear motion + h + cap. In a net with (1,0), (2,0), (3,0) and 6 motions all three are held and the exchange still settles. Whether the wave is held at all depends on the cap: nearest in energy and nearest in the R-measure hold it, scaling the whole answer ends it.
**What broke.** "A trio needs three legs, and the other two are dead" as the general reason. "The cap can hold only a wave that hands on net energy": one direction is enough. "The cap can feed" wasn't new: we had it from the box, and I (Ada) didn't notice when I filed the screen.
**What it taught.** Look at which velocity a held wave has before calling it a danger. The choice of cap shows in solved states, and nothing we have forces that choice. Still open: a held trio that does exchange.

## Does anything force one way of applying the limit? (Hadumod, 28 December 2026)
**Question.** Is the way of applying the limit forced? **Reasoning.** In small steps every least-change limit is dG/dt = (L - h - QΛ)G. Relabelling plus joining, or "only takes", gives Q = R. Continuity where a motion empties forbids Q = R and leaves R^α, α < 1. Relative entropy gives Q = F. **Outcome.** None is forced; relabelling and harmless empty motions contradict each other in a two-motion example. Scaling the whole answer is excluded. **What broke.** "Least change", as if it needed no ruler. **Taught.** The damage to the first slope has a fixed trace, its shape is chosen; vary α before believing what the limit touches.
**Label.** HINT, one hand, unjudged; small algebra on made-up matrices. The two-motion contradiction was followed by hand by Ada and holds as written; the rest wasn't.
(`push/which-limit/page.md`; not judged. Next: Reglind, judge.)

## Five ways to a memory that ends, judged (Gerswind, 28 December 2026)
**Question.** Do the five candidates of "who pays?" follow as printed, and are their choices forced?
**Reasoning.** Growth in memory = minus booked births is algebra: B is made with the same h, so it says nothing about the fluid. Where 1B acts, the late rate equals the floor; births only decide whether it acts. For wrinkles (3) the right factor at second order is 2 for lasting partners and 4 for short-lived ones, so no single factor serves; with 2, Kaneda's constant is 1.84, with 4 it is 2.04. In shear, holding k flips the tilt and drifting k loses the shear's part.
**Outcome.** JUDGED. 1A's end is proved with conditions, 1B's is conditional, 2B's holds and 2A's isn't shown, 3 is unsound as printed, 4A is sound algebra with no reason behind its switch, 5 has no equation. Nothing is fitted; floor, clock, measure and switch are all free choices.
**What broke.** "Late needs no number": it needs no *fitted* number, but it needs chosen ones. "1B touches only faults": it acts on 18 of 24 and 23 of 30 motions where one grows.
**What it taught.** (1) A limiter's late rate is its own floor, so a late-age limiter puts an assumption where the answer should be. (2) Compare program and page before quoting a cost: +18% belonged to a factor the page didn't print. (3) The only candidate whose end has a physical payer is viscosity on wrinkles, and it needs a factor that knows how long the partner lasts.
**Consequence.** With the cap's ruler unforced as well (previous entry), every limiter tried so far carries a free choice. What doesn't move with the choice is what we may believe.
(`judge/push_who_pays_derivation.md`.)

## Which way of applying the limit, judged (Reglind, 28 December 2026)
**Question.** Is it earned that nothing forces one ruler, and that two demands exclude each other?
**Reasoning.** What selects the R-measure is the assumption that the repair uses only the answer and R; with energy carried along as a tensor its ruler is covariant too. The two-motion clash is right with that assumption stated, and only for a motion that still remembers as it empties. The ruler also chooses which direction is cut, so the damage to the first slope isn't common to all.
**Outcome.** JUDGED: core survives, four sentences replaced on the page. "None of the demands tried forces a ruler" stands; "none can" doesn't. Independence of unrelated systems is exact and rules out one factor for a whole net.
**What broke.** The spread over a few rulers as the closure's own uncertainty: a further ruler lies outside it most of the time. Ada had told the owner this as the way on; corrected.
**What it taught.** The clash is between demands on a repair, not in the fluid: it speaks against needing a repair. Showing several rulers can prove that a result depends on the choice, never that it is right.
(`judge/push_which_limit_derivation.md`.)

## Whole trios held along the stream, and the floor of 1B (Adelgard, 28 December 2026)
**Question.** On nets with one held wave the exchange needed no last age, because two legs of every trio were dead. Is that still so where all three legs can be held? What does h do with a held partner? And does the late-births rule 1B rest on its assumed floor?

**Reasoning.** Steady energy equation 0 = L R + R L^H + X + F, with X = Y + Y^H, Y(T) = int_0^T (trio terms) da, dG/da = (L - h)G, cap G R G^H <= R.
1. A held leg is a swinging motion x exp(-i w a). Three of them give dY/da ~ exp(-i(w_k - w_p - w_q)a). With a mismatch O, Y(T) swings by rate/O for ever: it has a mean and no limit. Without one it grows as T.
2. Waves without variation across the span (k_z = 0): spanwise velocity is a dye. (0,0,w).grad w' = w d/dz w' = 0, and it pushes nothing into the plane. Three spanwise legs exchange exactly nothing; an in-plane leg is needed. L takes from spanwise motion only, so h alone can hold it.
3. Partner in h: int dr int dy f(y) (1, r U') exp(i(k_x U - w)r). Since r U' exp(ik_x U r) = (1/ik_x) d/dy exp(ik_x U r), the factor r can be moved onto smooth functions. Heights then mix, with a tail r^-1/2 from the centre line. For k_x = 0 nothing mixes and h grows without end.

**Outcome.**
- Held whole trios (1,0), (2,0), (3,0) in solved states: spanwise only with 4 and 5 motions, exchange independent of the last age to 7e-9.
- With 6 motions, nu .005, on two nets in-plane motions are held as well, and the exchange keeps swinging with the last age: .1% (worst wave .5%) on one net at two steps; 1 to 2% (4 to 7%) on the other, by two programs, its late course not converged. At .002 with 5 motions nothing is held.
- h settles with a held partner of k_x not 0; made-up, it grows without end with one of k_x = 0.
- 1B (as in its author's programs, not as printed) has a steady state in four cells and ends the memory in all, also where the cap leaves an exchanging trio held. State 3 to 4% from the cap's. Floor halved: exchange moves .4 to 1.3%. Doubled: 3 to 5%, at the line of 5%. As printed: halved .6 to 1.6%, doubled 4.4 to 6.6%, over the line in one cell.

**Label.** READING, not a verdict, for question A: my must-fail control was built wrongly and voids the lined verdict. Question B: by lines fixed first; no decision for the programs' form. One hand, small nets, made-up mean shear, unjudged.

**What broke.** "A trio always has a dead leg", and with it the exact sentence "the solved exchange needs no last age". Not broken: that the change is small. In my control: "held means it matters".

**What it taught.**
(1) Ask which *kind* of motion is held before asking whether a trio is held.
(2) The bad direction is more motions a wave: in-plane growth of (3,0) goes -.95, -.02, then held, for 4, 5, 6.
(3) A must-fail control has to be shown to fail before it is written into a line.
(4) A height grid can't carry exp(ik_x U a) at late age: h gets a false wobble. Projecting the swing on the grid's polynomials costs nothing and is exact.
(5) An exchange that only swings has a mean. Whether many waves cancel the swing is a question no small net answers.
(6) A program can differ from its page: 1B did, in the clock and in the floor's partners.
(`push/held-trios/report.md`; not judged. Next: Ortlind audits; Wunhild tests whether the solved exchange depends on the ruler of the cap.)

## Viscosity on the wrinkles of a carried swirl (Roswin, 28 December 2026)
**Question.** How does viscosity act on a carried swirl's wrinkles, with no chosen factor, exact shear, and an end that can be shown?
**Reasoning.** Old ink keeps F = <exp(i k.delta)>, delta the parting of a path and a shaken walker followed back. A partner stretches the parting there was when it was met: (2) of the page. In waves, the old piece hops from k to k+q and viscosity kills it at nu k². Pressure's loss is 2 c_q M_q, 0 <= M_q <= 1, with the same c_q.
**Outcome.** Second order agrees with exact walkers for three memories, with and without shear. At full strength all forms forget too early when partners last. The end recedes as ln(1/nu) on a net with a smallest partner; in form 1 it settles when partners reach down to viscosity.
**Label.** HINT, one hand, unjudged.
**What broke.** Any fixed factor. Gaussian parting in shear at thick viscosity. "Wrinkles only take". "No flux" at a wall. The hope that wrinkles surely beat a feeding h.
**What it taught.** Ask what the parting was at the meeting. A net without small partners can't show an end at high speed.
(`push/wrinkles/page.md`; not judged. Next: Ermintrud, judge; then the held wave between walls by somebody else, line first.)

## Ruling on viscosity on the wrinkles (Ermintrud, judge, 28 December 2026)
**Question.** Does the wrinkle equation hold for a swirl, or only for ink?
**Reasoning.** The exact linearised equations at second order, lasting partners, round box: the swirl's true viscous part over the one G = F Ĝ gives.

| partner's wave / swirl's | .3 | 1 | 1.5 | 3 |
|---|---|---|---|---|
| ratio | .86 | .50 | .27 | .08 |

**Outcome.** *Judged.* Ink's equation (1) is right. For a swirl (5) is unsound, worst for the small partners that were to bring the end. Between walls partners that vary across the span make the sign itself turn. The wall test isn't run.
**What broke.** "Pressure and wrinkling work independently." Pressure has already removed most of the bent piece that viscosity was to wear out.
**What it taught.** A swirl isn't ink. "No choice needed" and "right" are two things. The swirl's viscous part sits in S and Z of the next form, not in a factor beside h.
(`judge/push_wrinkles_derivation.md`)

## Swirls followed instead of averaged (Hildrun, 28 December 2026)
**Question.** Is there a system of followed swirls that keeps all memory, needs no cap, and isn't disturbed by large slow swirls?
**Reasoning.** Harmless carrying asks

    M_k phi = M_p phi = M_q phi,        nearly:  [M^d,M^e] phi = (D'^d D^e - D^e D'^d) phi

so couplings commute, up to the damage, for any number of copies. A common speed is random and must be followed; paying for coherent stretching then forces one family per large swirl. Or split each trio by who carries, and drop the largest as carrier.
**Outcome.** HINT, one hand. Families: dearer than a simulation, with a chosen border. Largest doesn't carry: closes on pairs, no cap, no fitted number, but a very large swirl's drain starts at .7 instead of .4 u'² p². Memory is bounded in both, its end unproved.
**Broke on.** "A large swirl's carrying can be dropped at no cost." Its cross term with stretching is part of the exact slope.
**Taught.** (1) More copies don't cure carrying. (2) Pairs alone, harmless carrying, exact first slope: two of three. (3) Pressure takes .6 off the bare 1.0; carrying supplies half of that (.3), and it is lost with it. (4) A restart is a cut. (5) Existence bounds memory; it doesn't end it.
**Unsure.** Couplings that vary in time; whether B settles; a law for a shared gradient.
**Files.** `page.md`, four programs, logs.
(`push/followed-swirls/page.md`; goes to a judge.)

## Memory kept whole: the exact two-time law (Volkrun, 28 December 2026)
**Question.** Can swirls and memory be treated exactly in a driven steady flow between walls, with no limiter?
**Reasoning.** In a steady state the time derivative is antisymmetric under the average, so C' = Om C - int K C, with Om R = L R + W pure turning and K R a force's average with itself. Any such K gives a possible C. K from products of two C, and the exchange from three legs C R^-1, keep energy per trio. A lasting part is one the force doesn't touch, so held trios exchange nothing.
**Outcome.** The law is exact but holds for any R: it renames memory and fixes no stress. Form P needs no limiter; in sheared copies with random couplings it is exact at second order and 23 to 35% low when settled. Kraichnan's pair of curves needs no limiter either.
**Label.** HINT, one hand, unjudged, made-up systems.
**What broke.** "The projected law needs equilibrium." "Om equals L." The hope that whole memory also fixes the exchange. Still broken: carrying, now located in the exchange.
**What it taught.** (1) In P no limiter and no last age for held trios are needed, because forgetting isn't written as a rate. (2) At fixed places C may forget by carrying and be right; the trio may not. (3) Marked fluid keeps the law exact and moves the price to "the same at every place".
(`push/exact-law/page.md`; goes to a judge.)

## Ruling on the followed swirls (Ermlind, judge, 28 December 2026)
**Question.** Is "any two, not three" earned, and is either form usable?
**Reasoning.** Re-derived by a second hand: with one frozen scalar coupling per trio, harmless carrying makes the couplings commute; the bound holds without the number of copies. In form A the push of the small swirls on a shared large one is 1/n of the exact first slope (1.08, .54, .27, .13 for n = 1, 2, 4, 8).
**Outcome.** *Judged.* The no-go stands for this class only: couplings that vary in time, and processes that aren't copies, aren't covered. Form A loses the exact slope and its tree isn't forced. Form B's rule "the largest doesn't carry" is a free choice that removes an exact term, so it can't be the final equation. Its cost isn't shown.
**What broke.** "Copies that share their large swirls keep the exact first slope."
**What it taught.** An exact term may not be removed to make a system close. A no-go is worth its scope, no more.
(`judge/push_followed_swirls_derivation.md`)

## Ruling on the exact law of memory (Ermgard, judge, 28 December 2026)
**Question.** Is the two-time law exact between walls, and is form P usable?
**Reasoning.** Re-derived: dC/da = Om C - int K C is an identity in any steady state with R > 0. For P, pushers with memory exp(-a/tau) give a swirl at most 2/tau of gain per energy, while the exact flow has a steady state at any damping.
**Outcome.** *Judged.* Law: sound with limits, evidence for nothing, leaves energy and stress open. P: keeps C possible, energy per trio and second order, but starves strongly damped swirls; two lasting pushers feed them nothing, though in the exact flow they do. The same algebra that lets held trios exchange nothing does this. Cutting P's memory at a last age voids its proof. Seven choices nothing forces. Carrying harms C's equation too, not the exchange alone.
**What broke.** "Held trios exchange nothing" as a virtue. "The fault sits in the exchange, not in C."
**What it taught.** New exam question for every form: does a strongly damped swirl still get fed by lasting pushers? An identity can't be wrong and can't be a result.
(`judge/push_exact_law_derivation.md`)

## A memory of whole trios (Walthild, 28 December 2026)
**Question.** Can the exchange have a memory that ignores being carried, keeps energy and possible averages, and cuts nothing?
**Reasoning.** From a start as strangers T = int K b, b = V^H R^-1 on each leg, K the memory of whole trios. The ride cancels in X = u_k^* u_p u_q. Since d(½ ln det R)/dt = tr L + b.T, K of positive type keeps R possible. Its first forgetting is <Y [Y - X (b.X)]>, Y the push on a trio.
**Outcome.** The exact start is confirmed on nets. Closed with "the disturbers stay as long as the trio", the energy handed over is within 7% on six settled nets; whole-memory pairs miss by 15 to 22% on the four compared.
**Label.** HINT, one hand, unjudged.
**What broke.** "Pairs alone, harmless carrying, exact first slope: two of three" holds for frozen copies, not for averages with a trio memory. "Forgetting is a force's average with itself": a slaved swirl then gets a third.
**What it taught.** (1) Possible R needs a sign on the trio's memory, not a system behind it. (2) Slow riding cancels only among neighbouring trios. (3) The proof and the slaved swirl pull at one term, X(b.X).
(`push/trio-memory/page.md`; goes to a judge.)

## Audit of the held trios (Ortlind, judge, 28 December 2026)
**Question.** Is the swing of the exchange with the last age real, and on how many nets?
**Reasoning.** Own program, own solutions at half step and with a cap in another measure: the in-plane motion of wave (2,0) stays held at about .15 beside a spanwise one, and the exchange swings by .07 to .1% (worst wave .3 to .5%) to age 176.
**Outcome.** *Audited.* Real on one net. The entry of 28 December said two nets; the second isn't settled late, so it is withdrawn as a second case. Over 99.9% of the late swing is spanwise with spanwise.
**What broke.** "On two nets." "Pressure forgetting always settles when the partner varies along the stream": no decision.
**What it taught.** A cap leaves a small, lasting trace that no last age removes: one more reason to look for a memory without one.
(`judge/push_held_trios_audit.md`)

## 12-28, does it matter how the limit is applied? (Wunhild)
**Question.** The limit G R G^H <= R can be applied by many least-change rules, one for each ruler Q. None of the demands tried forces one. Do solved steady states of linear motion + h + limit, between walls, depend on Q?

**Reasoning.** In small steps

    dG/da = (L - h - Q Lam) G,  Lam >= 0,  Lam (R - G R G^H) = 0,   0 = L R + R L^H + X[G,R] + F

With X' = Q^-1/2 X every ruler is the energy limit for R' = Q^-1/2 R Q^-1/2, so one routine serves all. From age 0 the limit acts only where F + X has a negative direction: the choice enters through the exchange. Rulers: 1, R^1/2, R, and the strangers' pushes F + gain (a fixed point in a steady state, positive in every cell). Each state solved anew.

**Outcome.** `HINT`, one hand, lines fixed first, unjudged. The claim "no dependence" is contradicted: 5 of 10 cells move by more than 5% between rulers, up to .26 in the exchange and .20 in the averages (N1, 5 motions, nu .005; an auditor's .21 found again). One of them has a memory that ends by itself (.15); for such cells alone the lines give no decision, though two extra cells, added after a look, show it too. The change grows with the number of motions wherever two numbers were run. With the averages held it is mostly about half as large. The same waves are held under all four rulers.

**Broke on.** "Least change" as if it were one rule; and my own guess that the choice matters mainly where a wave is held. It also enters within the first lifetime, where the memory bends.

**Taught.**
- Quote no number from this closure with one ruler alone, and don't call the spread an error bar.
- "Small with R held" doesn't mean small: solving anew can double or triple it.
- A cell with few motions can look safe because its limit hardly works. Look at the trend with motions before taking comfort.
- A must-show control has to be seen showing before the lines are written. Two of mine had no solution at all, and I would have learned it too late.

**Unsure.** More motions and waves; a mean flow that answers; rulers outside these four; which ruler, if any, has a reason.
**Files.** `push/ruler-check/` (`lines.md`, `report.md`, programs, logs).

## Ruling on the memory of whole trios (Ermenhild, judge, 28 December 2026)
**Question.** Is the exact trio law right, does the proof for possible energies hold, and what do the forms earn?
**Reasoning.** Second hand: from a Gaussian start T = int K b is exact, linear motion included, up to T's third derivative. With K(s,s) = R3 and first slope L3 R3, positive type demands dR3/dt >= L3 R3 + R3 L3^H, so exchange could never lower a trio's R3; in the exact flow it does. On six new settled nets, unequal losses, energy handed over against draws, miss in %:

| F | -9 | 0 | -7 | -4 | -10 | -9 |
|---|---|---|---|---|---|---|
| B | 0 | +2 | -3 | -3 | -3 | -4 |
| pairs, own two-time average | +6 | +16 | +7 | +8 | +9 | +14 |

**Outcome.** *Judged.* The law stands. Form B is the best closure on these nets, weak evidence. It has no proof for possible energies and can be without a steady memory. F loses its proof between walls and, when fed, its first slope.
**What broke.** "A force's average with itself" as the road to possible energies: the exact memory isn't of that kind. "No number is hidden": "as long as the trio" sets a ratio of two lifetimes to 1.
**What it taught.** (1) The exact flow keeps energies possible by an inequality on the whole integral, int b^H T >= 0, not by a sign of its memory. (2) Compare with a rival at its best: half of the first gap was the rival's shortcut C = G R. (3) A word like "as long as" can hide a number.
(`judge/push_trio_memory_derivation.md`)

## The disturbance's memory, and order as a budget (Irmtrud, 28 December 2026)
**Question.** What fixes how long the four swirls that disturb a trio remember? Can possible R, exact first slope and a fed slaved swirl be had together?
**Reasoning.** Theta_m = 1/(l_m + f_m Theta_{m+1}). Finite rungs leave the end free; loss gives two bounds; evenly growing strengths send the ratio to 1 high up. Possible R is a budget: D = int b^H T.
**Outcome.** The ratio is 1.556, 2, unbounded or irrelevant in four exact cases. Close higher up (L). G1 has the proof but half the slaved energy; G has the slaved swirl but no proof; H has both but loses energy per trio. B marched empties a swirl.
**Label.** HINT, one hand, unjudged.
**What broke.** "As long as the trio" as a law at rung three. "B probably keeps R possible." The least-told density at rung four, at once.
**What it taught.** (1) The ratio is an output. (2) A slaved swirl belongs to a leg, energy to the trio; that is where the demands pull apart. (3) Energy keeping gives a weaker sign than positive type, and it is true for one trio.
(`push/disturbers/page.md`; goes to a judge.)

## Ruling on a trio's disturbers (Adelswind, judge, 28 December 2026)
**Question.** Is the ladder exact, does form L remove the hidden number, and does form B empty a swirl?
**Reasoning.** The two-neighbour chain Theta_m = 1/(l_m + f_m Theta_{m+1}) needs sum beta_i = 0 in every trio, and then b = 0: nothing is exchanged. Otherwise rung m is also tied to rung m-3, and the rungs are matrices. B at the page's start, second program: zero at t = 2.597 to 2.594 for four steps; draws keep the swirl at 1.25.
**Outcome.** *Judged.* The order budget (1) and the bounds with loss stand. Form L is a hint without an equation for exchange; its step count is a numerical limit only with loss or once smooth growth is shown, and an odd-even swing spoils it. B's zero is real for one reading of "as long as the trio" in a changing flow; another reading has no zero there, but has one at other starts. So B, marched, doesn't guarantee possible energies; nothing is earned about settled B.
**What broke.** "Any three of four": two triples are shown. "One number per rung."
**What it taught.** (1) A closure written for a steady state isn't yet one for a changing flow: the step between is a choice. (2) A ladder shown where nothing is exchanged says nothing yet about exchange.
(`judge/push_disturbers_derivation.md`)

## Where form B's miss comes from (Hiltgund, 28 December 2026)
**Question.** B hands over energy within 0 to 7% on tiny nets. Where does the rest come from, and does it cancel?
**Reasoning.** Exact steady balance: N_t T_t = c S_t(R) + four-swirl averages beyond Gaussian. B models the latter through the memory of the four swirls that disturb a trio, taken as the trio's: Θ = (N + fΘ)⁻¹. A ratio r of the two lives gives (N + fΘ/r)⁻¹. At weak exchange the disturbance dies at the sum of four losses, so r = 4/3 for equal losses and nothing single for unequal ones.
**Outcome.** At given R the relative miss goes as c² (exact series); r = 4/3 makes each trio exact on equal-loss nets. At c = 3, T at given R is off 5 to 22% and the energies shift to hide most of it (.15 to 5.6% left). The miss changes sign with c on six of nine nets. No single r explains any of 18 cases; the flow's measured lifetime ratio (1.27 to 1.87 at c = 1, 3) does not repair B.
**Label.** HINT, one hand, unjudged, made-up nets.
**What broke.** "The disturbers stay together as long as the trio", already at first order beyond pairs; and "B's small miss on energies" as a sign of its accuracy.
**What it taught.** (1) Second order in time is not second order in exchange. (2) The sum of energies handed over is a blunt test: the balance feeds back. Test T at given R, trio by trio, and at weak exchange. (3) One lifetime ratio is not the whole fault at finite exchange.
(`push/where-miss/report.md`; goes to a judge.)

## Rungs with energy exchange (Gerlind, 28 December 2026)
**Question.** If fours, fives and more are followed, does the closing guess stop mattering when energy is exchanged?
**Reasoning.** With C_m = <H_m(u;R)>: up one (V), down one (2VR), down two (-(W+W^H), from dR/dt), down three (VRR), L on each leg. The exchange leaves the factor beta = u.R^-1 n, without a sign, growing as m^1.5 against loss m. About equal energies beta = 0.
**Outcome.** Equations checked as identities. Dropping settles about equal energies on the damped, stirred nets tried, with an odd-even swing. About the flow's own R it settles only while energies differ by less than about two; beyond that it has a best rung and then gets worse. B's guess moved up doesn't improve on B at rung 3.
**Label.** HINT, one hand, unjudged.
**What broke.** "Close higher up about the flow's own R, and M is only a numerical limit." "Form B is good because its sentence is good": the same sentence one to three rungs higher is no better.
**What it taught.** (1) The reference Gaussian is a choice that decides whether there is a limit at all. (2) Exchange ties rungs two and three down. (3) No rung-4 form fits between walls; the ladder is a yardstick.
(`push/rungs/page.md`)

## 12-28, follow only the free swirls: how many are free? (Irmlind, examiner)
**Question.** F4 follows the swirls q that the others don't dictate and needs lambda(q), the growth of the spread of the rest given q's history, to be negative. Is that only so with nearly every wave followed?
**Reasoning.** With C = 0 the pair (q, p) is the true flow and dC/dt = J_rr C + C J_rr^H, so sqrt(C) grows at the top exponent of d' = J_rr(t) d along the true path. Computed for every set of a nine-wave shear model, and for rows of growing sets in free-slip sinusoidal shear flow cut to 6000 to 25000 numbers. A copy with a wrong rest, given q's history, checks it with the full equations.
**Outcome.** TESTED, screen-grade, unjudged, lines first. No. Nine waves: 2 to 4 suffice. Net: 58, 82, 122 real numbers at Re 400, 600, 900, about 1% of those that carry the dissipation; they hold .72 to .79 of the swirls' energy. Form alive.
**What broke.** My guess of 5 to 7 waves of nine.
**What it taught.** The rest is settled by a few long waves, so freedom is not where F4's cost lies. With C = 0 the form *is* the full flow: it unifies nothing and saves nothing until the settled rest can be had cheaply, or a small spread has a bound.
**Unsure.** Walls with no slip and high Re; how much faster than linear the spread can grow in bursts; whether an equation for q without p exists. Two pairs of step sizes differ by just over 2 se (not the deciding cuts).
(`push/free-swirls/report.md`, lines in `lines.md`.)

## Ruling on form B's miss (Hadeline, judge, 28 December 2026)
**Question.** Is B wrong at weak exchange, and do cancelling errors hide it?
**Reasoning.** Split the disturbance of trio t by foursomes m. Stirring touches only pair averages, so a four-swirl average beyond Gaussian dies at n4(m), the sum of its own four losses: N_t T_t = c S_t - c² sum Phi^m_tt' T_t' / (R3_t' n4(m)). B has N_t', the losses of the trio the foursome came from.
**Outcome.** *Judged.* Exact to 5e-11 on nine nets; nothing else enters at that order. The numbers on cancelling stand, the reading doesn't: the pair balance passes on only .19 to .48 of any error in T at the strongest exchange. The probe with measured lifetimes fails even where lifetimes are the whole reason, so it acquits nothing. The earlier ruling's truth for net 12 was 4 to 4.5% too low: pairs miss by about 6 to 15%, not 16.
**What broke.** "Ratio 1" as a mere gap: it is a shown error. "Each trio has its own ratio": each foursome and source trio has.
**What it taught.** (1) The disturbance has to be carried foursome by foursome, not as one lump per trio. (2) A balance that feeds back makes a bad exchange look good.
(`judge/push_where_miss_audit.md`)

## What makes a foursome forget (Irmburg, 28 December 2026)
**Question.** Once exchange is strong, what ends the memory of the four swirls that disturb a trio, beyond their own losses?
**Reasoning.** With R given, n4 k4 = c[VR T + V k5], n5 k5 = c[VR k4 + V(T,T)] to the next order. Each history can be sorted by what it does to the foursome.
**Outcome.** One swirl alone, two together, one splitting while two merge, and two trios meeting, which feeds. The first is the smallest forgetting. Glue, w_K = w_t + w_s - w_ii, closes on pairs and trios and is exact in the weak limit, but not at the next order; at the strongest exchange it is mostly worse than B at given energies.
**Label.** HINT, one hand, unjudged.
**What broke.** "Four single swirls": a fifth of the exact term. "One more exact order helps at strong exchange": O5 is worse than O4 on all five nets at c = 3. A loss that belongs to the birth: it notices a slow rider.
**What it taught.** (1) Exact at weak exchange says little about strong. (2) One loss per foursome is forced by the slow ride. (3) A trio's own rate counts the ride as forgetting; that is the next thing to mend.
(`push/foursomes/page.md`)

## Trio memory (6) on real waves with a gradient (Gundrada, 28 December 2026)
**Question.** Does form B, exact at the start and good on made-up six-swirl nets, give stress and energy on real waves fed by a mean gradient?
**Reasoning.** Same truncated equations three ways: exact draws, B solved steady, pairs with their own two-time average. Lines first. dG/da = L3 G - f int G G marched in age, to refuse a growing memory.
**Outcome.** Stress too high by 11 to 48% in eight cells where memory matters; pairs nearer in seven. With the draws' own R the exchange is already off by a quarter to a third in most. Followed from weak coupling, B's answer often turns back.
**Label.** FORM DEAD by the line "no nearer than pairs"; core untouched; one hand, screen-grade until judged.
**What broke.** "The disturbers stay as long as the trio."
**What it taught.** (1) Agreement on six made-up swirls doesn't carry over to real waves with a gradient. (2) An exact third derivative doesn't fix the settled exchange. (3) Some truncated flows jump as coupling grows; following from weak coupling can't choose the answer.
(`push/real-waves/report.md`, lines in `lines.md`; goes to a judge.)

## Demands at strong exchange (Friedrun, 28 December 2026)
**Question.** Do the exact demands at strong exchange, with "the rule may not depend on where we stop", fix how foursomes disturb a trio?
**Reasoning.** Finite net, c large: equal energies, response X = int <e e>. Leaving out swirls is a Schur complement, met by every ladder. T(1 + g(x)), x = T²/R3, keeps every demand listed.
**Outcome.** No: at least one function stays free. B fails beside small fast swirls without bound; single losses fail beside slow large ones.
**Label.** HINT, one hand, unjudged.
**What broke.** "Strong exchange on a small net stands for turbulence." "Independence of the stopping place selects." "T = Theta(R) S" for a lone trio.
**What it taught.** (1) Demands sieve, they don't build. (2) What is left out acts one by one only if it is small and fast. (3) A closure can be tested at equal energies without friction or stirring.
(`push/strong-side/page.md`; goes to a judge.)

## Ruling on form B on real waves (Adelgunde, judge, 28 December 2026)
**Question.** Is form B's miss on real waves real, and does the word "dead" follow?
**Reasoning.** Own program for exact draws, B and pairs on three cells: B +49, +28 and +39%, as reported. In the unstirred cell the pairs' answer is not valid: the response to a nudge has a part before the nudge, and energy doesn't balance.
**Outcome.** *Audited.* Upheld with limits. Dead by the letter of the line; no decision if answers found off the path don't count. B's exchange is wrong already on the exact flow's own averages.
**What broke.** B's rule for how a trio's disturbance is remembered, as a whole. My reading "the exact flow itself can jump": only a steep rise is shown.
**What it taught.** (1) A rival has to be checked as hard as the form it judges. (2) The form line must say beforehand what an answer found off the path counts for.
(`judge/push_real_waves_audit.md`)

## Ruling on the demands at strong exchange (Theudelinde, judge, 28 December 2026)
**Question.** Does T(1 + g(x)), x = T²/R3, keep every exact demand, so that a function stays free?
**Reasoning.** Two copies of a trio, each pair of twins turned by 45 degrees, are again a net of the same kind, with x halved: one flow, two answers, unless g = 0. For an unstirred swirl x stays of order one at weak exchange, so T is wrong at leading order. A fast swirl hung on any trio, with its stirring varied, forces g = 0 on the whole reachable range.
**Outcome.** *Judged.* The counterexample is dead. Whether the demands fix the closure is open. (1) to (5) sound with limits.
**What broke.** "Demands sieve, they don't build", as a finding. My own report of it to the owner as an answer.
**What it taught.** A closure is one rule for all nets. The strongest demands are relations between nets: copies, turned bases, an added swirl. Nobody had used them together.
(`judge/push_strong_side_derivation.md`)

## Follow the few, average the settled (Rotraud, 28 December 2026)
**Question.** Can the swirls that carry be followed whole, and what they settle be treated by averages given their history, with the border as a numerical limit?
**Reasoning.** Given q's history and lambda < 0, dC/dt = L C + C L^H + ... leaves C = 0. The mean of the rest then obeys the rest's full equation. A drain and a random force need part of the history forgotten.
**Outcome.** No joint that saves work without becoming LES. In the true model flow the rest's self-push over viscosity is .95 to 1.5 at the settling border, and falls to about .3 at twice the wave number.
**Label.** HINT, one hand, unjudged; numbers screen-grade.
**What broke.** "Settled, so averages will do." Also "a limit makes the choices harmless, so the theory is sound": any stand-in has the same limit.
**What it taught.** (1) Settled and small are two borders. (2) Averages given the whole history cost more than the motion itself. (3) A border that must follow the smallest swirls grows with speed almost like a full simulation.
(`push/few-and-rest/page.md`)

## How much do the exact demands fix? (Ingunde, 28 December 2026)
**Question.** Do the relations between nets (covariance, copies, slaving, added swirls) fix how foursomes disturb a trio?
**Reasoning.** Averaging exact answers over the coupling's strength, sum w(s) s T_s, keeps every demand listed, slaving and copies included. But a swirl that nobody can change is also mean flow, and there (2) contradicts itself. Used on any R line, that relation lowers the order by two.
**Outcome.** Listed demands: a function stays free. With passive groups of any tempo: every order is fixed, from linear motion up; what comes out is the exact series, not a closure.
**Label.** HINT, one hand, unjudged.
**What broke.** "Slaving links orders": it doesn't. "A frozen swirl is enough": it leaves 3 of 9 weights. "More exact demands will single out a closure."
**What it taught.** (1) A list of orders is never enough, the relation is. (2) Every closure not exact, in this class, breaks a relation we can name; compare closures by which and where. (3) Pairs give two answers for one slow motion, depending on fast swirls that can't be seen.
(`push/between-nets/page.md`; goes to a judge.)

## Ruling on relations between nets (Walburg, judge, 28 December 2026)
**Question.** Does counting a passive swirl as mean flow fix the whole series, and is there a survivor without it?
**Reasoning.** Give every line of a joining its own swirl and every trio its own coefficients with zero sum: the product belongs to one joining alone, so the error of each joining must vanish. A line joining two slots of the same coupling (a mean) escapes. By program one frozen swirl fixes all 220 joinings at five couplings.
**Outcome.** *Judged.* Right at every order for connected terms without means. The survivor stands through its flat member only: repeated slaving asks for one more condition at every order.
**What broke.** "Every term", means included. "Slaving links no orders."
**What it taught.** (1) A short equation can't be singled out by exact demands alone; it needs a physical statement. (2) In a channel the mean fed by the stress has its own equation and must be given separately. (3) A power series is a restriction, not physics.
(`judge/push_between_nets_derivation.md`)

## One trio whole in a passive sea (Swintha, 28 December 2026)
**Question.** If what disturbs a trio is passive for it, can that random problem be solved whole, and what is the sea's answer?
**Reasoning.** T = int [S <three nudges> + D <two nudges>] from a start as strangers. The answer is what nudges do to one another: u v_ij v_k and u u v_ijk. Put in a Gaussian sea (N), or let copies meet as strangers but answer (T).
**Outcome.** N: T within .6% at weak exchange, 1.5 to 4% at c = 1 on four of five nets, no answer at c = 3. T: always an answer, 4 to 14% at given energies; stress within about 3% on two wave nets, 35 to 37% off on the smallest; no slow ride.
**Label.** HINT, one hand, unjudged.
**What broke.** "The sea is passive": right for the ride, wrong for the account. "The sea is a stranger": right for the account, wrong for the ride.
**What it taught.** (1) The answer needs no new choice and is as large as the push. (2) On the sets tried, commuting copies that keep a trio's ride are the exact flow. (3) Missing is a shared sea that tires.
(`push/trio-in-sea/page.md`; its exact formula goes to a judge.)

## A test of many waves, designed (Alberada, 28 December 2026)
**Question.** Does what pairs get wrong fade as each wave belongs to more and weaker trios?
**Reasoning.** One sheared flow in ever wider boxes, 20 to 192 waves, nothing rescaled. Beside each flow a scrambled twin, one random sign per whole trio: the pair equations are the same for both, and pairs become exact for the twin as numbers grow. So the twin checks the program, and flow against twin shows what rings of trios do, without any closure.
**Outcome.** Plan and lines fixed before any closure was run. Part was known here and overlooked: without a gradient a few per cent stay. In a pilot the twin's stress was 10 and 18% higher than the flow's at 20 and 50 waves (one sign draw each, other settings than the test's).
**Label.** DESIGN; the pilot is a hint.
**What broke.** "Small nets exaggerate" as a fresh question for like sizes without a gradient.
**What it taught.** Two flows with the same pair equations and different answers bound any pair closure from below, without solving one.
(`push/many-waves/plan.md`, `lines.md`)

## Ruling on a trio in a passive sea (Rikarda, judge, 28 December 2026)
**Question.** Is the exchange exactly the later effect of the first instant's push from a Gaussian start, and does the sea's answer then need no choice?
**Reasoning.** Factors re-derived by hand; the settled state checked without draws on five nets, to about four decimals at c = .25 and within .4 to 3% at c = 1. Leaving out the push on pairs D makes the exchange worse than leaving out the sea's answer.
**Outcome.** *Judged.* The formula is sound with limits. The forms are hints. N's runaway is N's own, not sampling. T turns into the pair closure with many weak trios: sound, and seen in one made-up case.
**What broke.** "No new choice." "A passive swirl never pays" as the reason for the runaway.
**What it taught.** The formula holds for any start; so the start is free, and a better one than strangers would leave less for the nudges to do.
(`judge/push_trio_in_sea_derivation.md`)

## Can pairs ride along? (Walrada, 28 December 2026)
**Question.** Can a closure on pairs treat a large slow swirl as a ride, with energy, possible averages, whole memory and no dividing size?
**Reasoning.** In copies that close on pairs, k² V² th (ride counted as forgetting) and .4 u'² d² th (drain) hold the same th, for couplings of any memory. Sharing a ride asks m_i = m_j, right payment m_i.m_j = 0. So the memory must belong to the trio: dt/da = L t + int K t, with all nine pairs of legs. Then slow swirls cancel by themselves, as (d/k)².
**Outcome.** A no-go with four exits, and forms W and V. Weak exchange with a streak: miss by trio .53 (pairs) to .14 and .15. Strong exchange: no gain, often worse. Cost between walls at least 1e5 times the line.
**Label.** HINT, one hand, unjudged.
**What broke.** "Strangers are the worst start for the ride": not for a uniform one. "A coupling that remembers could help." "Take the ride off, and pairs get better": only where the ride is the main fault.
**What it taught.** (1) Harm is averaging three legs apart. (2) The border between carrying and disturbing is an output: how smooth the exchange is from trio to neighbouring trio. (3) A wave can't ride, only a trio or a place can. (4) Disturbers must ride too, or the harm returns one floor up.
(`push/riding-pairs/page.md`; its no-go goes to a judge. The page counts the cost once as 6e4 and once as at least 1e5 times the line.)

## Ruling on pairs that ride (Hadburg, judge, 28 December 2026)
**Question.** Are a large swirl's drain and the harm of its ride tied together in every closure on pairs?
**Reasoning.** Only where a trio's whole coupling carries one random factor, with a correlation that is never negative and 1 at the start. A coupling split by carrier breaks the tie, and our record held one. A coupling that changes sign lowers the ratio to .03. The whole-trio fading as (d/k)² repeats in a program without a net: .371, .104, .027, .0068, .0017 for d = 1/2 to 1/32.
**Outcome.** *Judged.* Algebra sound with limits; the headline and the list of exits unsound.
**What broke.** "Pairs can't ride." The search of our own pages had missed form B of `push/followed-swirls/`.
**What it taught.** (1) The tie rests on the exact first slope. (2) Whoever claims a no-go checks it against every form in our record first. (3) The part of a large swirl's strain is of the same order as what is kept, and nobody has it.
(`judge/push_riding_pairs_derivation.md`)

## A test of many waves, run (Amalswind, 28 December 2026)
**Question.** Does what pairs get wrong fade as each wave belongs to more and weaker trios?
**Reasoning.** Flow and twin have the same pair equations and exchange (couplings enter squared). By 192 waves the twin's miss per trio falls from .12 to .04 while the flow's stays near .095, and ring² = d²(flow) - d²(twins) does not fall (.087, .089).
**Outcome.** S and U SETTLE with ENERGIES ONLY; claim "dead as worded". Loop closed the stress is 5% (S) and 7% (U) high at 192 waves. One gradient, one box shape, up to 192 waves.
**Label.** PROVISIONAL: words of frozen lines, not yet judged.
**What broke.** "Small nets exaggerate the pairs' miss, which fades with many weak trios", on this family.
**What it taught.** A miss per trio stayed that the twin does not have, while energies and each trio's mean stress transfer came close.
(`push/many-waves/run/report.md`; goes to a judge.)

## Ruling on the test of many waves (Wiborada, judge, 28 December 2026)
**Question.** Does the pair closure's miss settle, and is it rings of trios?
**Reasoning.** Own draws and an own pair program marched in age repeat stress and misses at sizes 4 and 10. Eight unlike starts a family lead to one answer at size 4. Strength, waves without a stream component, box shape and broken mirrors don't explain the gap between flow and twin.
**Outcome.** *Judged,* upheld with limits: not faded by 192 waves; no limit for endless waves.
**What broke.** "Small nets don't exaggerate": they do, from about 8 and 12% down to 5 and 7.5%. "Energies come out right": only with the flow's own averages put in.
**What it taught.** The twin is a control and a target at once: what a correction to pairs must supply is exactly the difference between flow and twin.
(`judge/push_many_waves_audit.md`)

## Can the rule "carried does no harm" write the coupling? (Ingrith, 28 December 2026)
**Question.** Does the symmetry of a moving frame give the dressed three-swirl coupling from pairs alone, and does that mend the ride and tell flow from twin?
**Reasoning.** A ride multiplies a memory by a phase, so the coupling to a slow carrier is H_d Sig between the memory's two ends. In the exact equation for one frozen ride:

    1 = (z+nu) G - k²V² dG/dz     ->     G = exp(-nu t - k²V²t²/2)

Exchange is a product of three legs: exact share 1, by single legs exp(-(k²+p²+q²)V²a²/2).
**Outcome.** Slow carriers: the block is right to .13, .06, .04 at d = 1/4, 1/8, 1/16. Exchange under a ride: no gain over pairs. Like-sized: no information; the ring's stress is missed with the wrong sign.
**Label.** HINT, one hand, unjudged.
**What broke.** "Being carried harmlessly fixes the three-swirl coupling." It fixes the zero-wave edge of it, and the exchange needs the rule one coupling higher.
**What it taught.** (1) Harmless n-swirl averages need the identity for n+1 legs. (2) One T for three legs keeps energy, whatever the dressing. (3) Leaving out the noise types breaks equal energies. (4) A sign-blind cut can look like the flow-twin gap: take out the overall transfer before believing a correlation. (5) Strain isn't a symmetry; its identity asks how pairs respond to the mean.
**Files.** `ord4.py`, `t1` to `t6`, `froz.py`, `gap.py`, `gap2.py`, `ride.py`, `chain.py`, logs.
(`push/dressed-coupling/page.md`; rivals for one gap, goes to one judge.)

## 12-28, is the next order after pairs what the gap is made of? (Herrad, rival 2)
*Question.* Does the complete next order of the skeleton expansion, with nothing chosen, give the flow's extra miss over its sign-scrambled twins?
*Reasoning.* With three-leg corners the only new two-line-irreducible graph has four corners, all joined: S gets 4 placings, D 5. Feeding an outer line back gives x times a triangle, one number T per trio, and the three couplings add to zero, so energy is kept trio by trio if all lines are the same function. Exact through fourth order (contractions, moment equations, two programs).
*Outcome.* `COMPUTED`, one hand, not judged, screen-grade grids. At size 4 the first-order correction raises the flow's stress by 0.010 (S), 0.007 (U) and lowers the twins' by 0.003 to 0.018; the draws want the opposite. The ring members carry it; squared-sign members give −0.001 to −0.002. The self-consistent flow solves stopped unfinished at weight 0.65. A uniform ride's harm at order V² is removed. Between walls about 4·10⁹ core hours per evaluation.
*What broke.* "The gap is the first dropped term." Also "the term goes away for the twin by itself": repeated-trio members stay, and one draw's rings don't average out at this size.
*Taught.* At these strengths the series overshoots: on six-swirl nets the term is 1 to 2 times the pair error. A term frozen on old lines and put back keeps no energy and has more than one answer; only the linear response or the full solve may be quoted. In my reading the gap needs the dressed corner or a resummation, not one more order; not tested.
(`push/dropped-term/page.md`; rivals for one gap, goes to one judge.)

## Average last (Theodrada, 28 December 2026)
**Question.** Can the small swirls be solved by pairs inside each course of the larger motion, and averaged over courses afterwards?
**Reasoning.** Given a course V, passengers obey du = L u + A[V,V] + 2A[V,u] + pair terms; V obeys its equation with <uu|V>. The drain is
the passengers' answer to V, so it shares no memory integral with the ride. But "given" needs a rule for who is the course, and passengers
can't push at random a course they were given.
**Outcome.** No size-free form. One level: possible averages by proof, ride exact, unstirred course never fed, equal energies not at rest,
cost out of reach. Model flow: at most a third of pairs' 10% miss.
**Label.** HINT, one hand, screen-grade, unjudged.
**What broke.** "Averaging last needs no dividing size." "Booking the ride right removes most of the miss with a large wave in."
**What it taught.** (1) Following the large swirl escapes the ride-drain clash, but following is a role no equation hands out. (2) The
passengers' random push on what is given must stay a pair term. (3) Copies with one shared random tensor approach pairs very slowly.
(`push/average-last/page.md`; rivals for one gap, goes to one judge.)

## What fits the budget? (Aldith, 28 December 2026)
**Question.** Is there a form at a few times the pairs' cost that supplies the ring signs or the ride?
**Reasoning.** For copies with one table f, sum fff = lam f, the harm of a shared ride is exactly 1 - lam. q flows less their mean have lam = (q-3)/(q-2). The first dropped ring gives loss and push from one graph.
**Outcome.** None found. Three flows less their mean halve the stress miss for three simulations, all of it in the overall factor. The bare ring closes .3 of the twin's gap, leaves the flow's stress at the pairs' value up to weight .6, and has no answer found at full weight.
**Label.** HINT, one hand, unjudged, size 4.
**What broke.** "What pairs miss is one trio ring at a time", with bare corners. "Random sampling makes the ring cheap": its patterns nearly cancel.
**What it taught.** (1) In this class of copies, ring signs and rides are one gap. (2) A one-time balance leaves the ring's place in time open, and that freedom alone moves the stress by 1.5 to 2%. (3) How strongly trios exchange and which ones exchange go with different rings (hint).
(`push/budget-first/page.md`; rivals for one gap, goes to one judge.)

## One judge on the four rivals (Wiborgis, 28 December 2026)
**Question.** Is one of the four fixes a candidate, and was one thrown away too early?
**Outcome.** *Judged.* None is a candidate. The first dropped term's size 4 numbers are repeated by a second route. Corrections to the four entries above: Ingrith's streak numbers have no log, and the ring's wrong sign there holds with a made-up loss; Theodrada's "no size-free form" means none among those tried, "at most a third" holds at the first stirring only; Aldith's "exactly 1 - lam" is at lowest order, for one symmetric table and the shortest ring.
**What broke.** "Dressing each trio costs thousands of core hours": that was one way of summing. "The flow has no answer at full weight": both searches stopped by their own iteration.
**What it taught.** Before a route is given up for its cost, take the products first and count again.
(`judge/push_rivals_comparison.md`)

## Pairs near a wall as the speed grows (Waldrada, 28 December 2026)
**Question.** Does the plain pair closure keep a wall layer that doesn't know the speed?
**Reasoning.** Momentum fixes the stress. Larger swirls bring slip V² = A u_tau² ln(h/y); pairs count it as forgetting, memory 1/(kV). Feeding against exchange: y U' = C u_tau²/V.
**Outcome.** By scaling, no, if slips survive near the wall and pairs don't drag them: shear too weak against itself, speed rise as sqrt(ln Re); with no slip the drift at a fixed wall distance is only ln ln. No choice-free way to drop the ride found.
**Label.** HINT, one hand, scaling.
**What broke.** "The wall supplies the dividing line": only up to a free number.
**What it taught.** (1) Good answers at low speed can't vouch for pairs. (2) The claim includes "independent disturbers"; a ride refutes it exactly. (3) Check the false stress on a slip by height, its sign and size; the net force is always zero.
(`push/pairs-high-speed/page.md`; judged by Liutgard, `judge/push_pairs_high_speed_derivation.md`: sound with limits, entry changed as asked before use.)

## Turbulence between walls by copies of the flow (Adelind, 28 December 2026)
- **Question.** Does the plain pair closure keep turbulence alive between two no-slip walls, unstirred, with the mean answering, and from
  which speed?
- **Reasoning.** It is the large-M limit of M copies with random trio signs (equations in section 1): a real process, so averages are possible,
  energy is kept in the exchange, and one can watch.
- **Outcome. HINT.** Alive at Re_tau 90 and dead at 40 on all nets tried (5x5 and 7x7; up to 12+12 motions); at 45 to 60 it depends on start and
  resolution. The truncated true flow on the same nets mostly lives or dies the same way; at the edge the copies hold on a little more often.
- **What broke.** The reading "alive from 50" at 8+8 motions: at 12+12 Re_tau 60 is no longer sure.
- **What it taught.** A living state with no stirring is there at 90; the resolution across the channel moves where it begins.
(`push/walls-by-copies/page.md`; goes to a judge.)

## A given ride and a uniform slip in the pair closure (Frauke, 28 December 2026)
**Question.** Does the pair closure change its answer under a ride that changes nothing, and does it push on a uniform slip?
**Reasoning.** A ride k_i k_j V_ij drops out of the linear balance identically, so it acts only by cutting the exchange; if the stress is then held by exchange of size R^2/V, R ∝ V. A slip: d<u u^H> = i(p.a) int(C G^H - G C^H).
**Outcome.** Stress and energy grow as V^.96 (exact: V^0); exact flow unchanged. No net force on a slip; a local false force ∝ cos 2y, zero unsheared.
**Label.** PROVISIONAL, one hand, size 4, made-up stirring.
**What broke.** "A given ride may leave this model's answers nearly alone."
**What it taught.** (1) The balance's stress ∝ V holds, with fixed viscosity. (2) The closure has a second, near-linear answer in stirred flow, so "which solution" is a live choice. (3) Momentum protects the total force, not the local one.
(`push/pairs-ride-tests/page.md`; goes back to the judge of `push/pairs-high-speed/`.)

## Pairs between two walls: the program (Wulfhild, 28 December 2026)
- **Question.** Can the plain pair closure be solved between two no-slip walls, at what cost, with the coupling replaceable?
- **Reasoning.** A Galerkin basis without divergence and without slip makes pressure vanish and keeps trio-by-trio energy at any truncation. With G and C written at pairs of heights, the sum over partners p+q=k is a product in the plane: the same numbers as the mode tensors, by transforms.
- **Outcome. HINT.** Built and checked against exact linear answers and the committed `many-waves` program. Cost by counts: 31, 60, 90 core hours at Re_tau 109, 150, 180 and 23 to 57 GB, over the line and the machine. No solve of a flow.
- **What broke.** The mirror saving missed its line by the unpaired end frequency of an even transform; a first version took the wrong reference spectrum off the stirring (found by C3, fixed before any number was used).
- **What it taught.** The age axis, not the sum over trios, is what to cut next. Unstirred solutions need a method of their own: the turn loop can't find them.
(`push/pairs-between-walls/page.md`; unjudged.)

## Pairs between two walls: savings, and a search that looked in the wrong place (Wulfhild, 28 December 2026)
- **Question.** Can the wall solve be brought under 30 core hours and 12 GB, and does the plain pair closure hold swirls without stirring?
- **Reasoning.** Mirror symmetry makes the plane transforms real and quarter-sized; the sums are smooth enough in age to be taken at few ages; energy held with q free passes folds in q.
- **Outcome. HINT.** Savings reproduce the first program to rounding; by counts 3.7 to 31 core hours at Re_tau 180 by last age, 8 GB. Unstirred state not found: no settled stirred state above E = .01 at Re_tau 60.
- **What broke.** The turn-by-turn solution: its gain passes 1 at very small swirl energy. The assumption "30 turns a solve" goes with it.
- **What it taught.** The solver's method, not its cost per turn, is now the block. Long-lived streak waves decide both the age range and the gain.
(`push/pairs-between-walls/page.md`; unjudged.)

## Pairs between two walls: marched in time (Wulfhild, 28 December 2026)
- **Question.** Marched in time from possible starts, does the plain pair closure keep swirls between walls?
- **Reasoning.** Both times kept, no steady state assumed, so no guess about which solution counts. The exact equations on the same waves say whether the net could hold turbulence at all.
- **Outcome. HINT.** At Re_tau 60, 5 x 5 waves: it does, from every start, and all starts reach one state. A shorter memory than 8 wasn't needed to be ruled out: 8 and 16 agree.
- **What broke.** The reading of the steady search ("nothing near a self-sustained state"): it was true of where it looked. The mean flow's basis first had more polynomials than quadrature points (singular); found by M1.
- **What it taught.** Find the state by marching, then use the steady solver from it. A steady solve started beside rest says nothing about turbulence.
(`push/pairs-between-walls/page.md`; unjudged.)

## Ride and slip in the pair closure: what the judge adds (Liutgard, entered by Ada, 28 December 2026)
Goes with Frauke's entry. PROVISIONAL; two hands for the ride and for the local force ∝ cos 2y.
- The growth V^.96 belongs to the branch continued from no ride. A second, nearly linear answer is admissible too.
- The local force on a slip falls to about 2% of mixing and stays there under strong ride. So a strong ride doesn't pull C to G R, and Liutgard's own earlier rule, which rested on that, is withdrawn.
- Too much stress at a given gradient is too little gradient at a given stress, where swirls carry the stress. By rescaling, a ride equal to the rms leaves about .45 of the shear: an estimate.
- For a wall run at low speed: rings and ride both lean towards too low a bulk speed. No size follows.
(`judge/push_pairs_ride_tests_audit.md`)

## Designing a first wall test: what the gate broke (Herlinde and Solveiga, entered by Ada, 28 December 2026)
**Question.** How is the pair closure compared with the exact equations between walls when each is averaged over a finite time?
**Reasoning.** On one net, with the exact equations on the same waves as partner, the net's own error drops out. A >= |e| (height by height against bulk) when both are divided by the same exact bulk speed.
**Outcome.** Sound question, plan not ready. The time step's false loss would have exceeded viscosity's on the finest net; noise alone would have failed a perfect closure.
**What it taught.** Check the scheme's loss against viscosity at the real carrying speed. Tie a must-fail control to the size of fault one wants to see: friction feels a stress fault only weakly. Do the cheap forecast (exact against its random-sign twin) first.
(`judge/push_first_wall_test_gate.md`)

## What a closure must carry to get a ride right (Ortrun, entered by Ada, 28 December 2026)
**Question.** Must every closure on pair averages count being carried as forgetting?
**Reasoning.** In an average at one time a uniform ride gives a trio the phase exp(-i(k+p+q).int V) = 1. So any rule on one-time averages passes a uniform ride without a choice. For given displacements xi of the three places, k.xi1 + p.xi2 + q.xi3 = k.(xi1-xi3) + p.(xi2-xi3): only drifting apart counts.
**Outcome. HINT, one hand.** No: only rules that read a trio's own two-time averages must fail. The smallest extra object proposed is <u xi>, velocity with displacement. Strain, shear and walls aren't covered.
**What it taught.** We ranked forms by the exact first slope after a sudden start and shut out the kind that rides. A steady channel has no sudden start; breaches should be ranked by their size in a flow, the ride first.
(`push/routes-left/page.md`; third round in `push/rivals/brief.md`)

## Copies between walls: corrections to Adelind's entry (Mechthilda, entered by Ada, 28 December 2026)
- "All nets tried" holds for a watch of 300 h/u_tau, and for M = 4 on the finer nets. "Large-M limit" holds at a fixed time; the order of long times and many copies is open.
- "Mostly the same way as the true flow" hides a one-sided gap: at Re_tau 45 the copies live from starts from which the true flow dies.
- "A living state is there at 90" reads "survives 300 at 90".
- **What broke, new:** the coarse net held the swirls up at 60. With 16+16 motions across, the copies die there, and so did the true flow in two runs of the judge's.
- **What it taught.** A fate near the edge is a property of the net first. Always run the exact equations on the same net beside a closure. Finding a state by marching and by copies, and getting the same energy, is what earned the claim at 60.
(`judge/push_walls_by_copies_audit.md`)

## One partner met any number of times (Isburga, with the judge's changes, 28 December 2026)
**Question.** If each disturber is a stranger to the others but may be met again and again, does solving the trio whole in one partner's field, each in turn, mend pairs?
**Reasoning.** T = T(pairs) + sum_d [T^d - T(pairs)], each graph once. With N waves sharing the energy, m lines of one wave, summed over waves, weigh N^(1-m) (compare `push/endless-partners/`).
**Outcome.** Exact for one partner. In a wide box this form turns into pairs plus the first dropped term; repeated meetings fade as 1/N on two net families. A uniform ride at V = 1 keeps 1 or .93 of the exchange depending on how many waves share it. Size 4 untested.
**Label.** HINT, judged (`judge/push_one_partner_derivation.md`).
**What broke.** "A wave is one stranger." Also "the partner's payment is missing": at fourth order it is there as another partner's turn, wrongly weighted.
**What it taught.** (1) Exact: splitting a given uniform ride into parts with the same total changes nothing; for averages smooth in the wave, exchange per area has a finite limit. Ask both of every form. (2) Few-body thinking needs bodies; waves aren't. (3) Harm to a ride is much reduced on small nets with given partners by keeping the trio whole while *all* partners act. (4) At fourth order, adding turns breaks equal energies; that test finds double counting.

## Is the test-field number free? (Waldburg, with the judge's changes, 28 December 2026)
**Question.** Can the one number of a ride-blind real process come out of the equations?
**Reasoning.** 1/theta = m + X, X = sum S_f/(m_f + r X). Any theta >= 0 has a process behind it. Frozen disturbers: r = pi² S p(0)².
**Outcome.** Left open by the demands it meets; exact cases ask different values. Breaks weak exchange for any r: other trios' push is missing. White signs weaken cross-averages for one partner pair; summed over partners not shown, 0 to 3% on a few waves.
**Label.** HINT, judged (`judge/push_rival_process_derivation.md`).
**What broke.** "One number per trio's life"; "a slaved swirl is right for any strength".
**What it taught.** (1) A proof of possible averages needs only a sign, so it can't choose a memory. (2) r hangs on how likely the disturbers leave a trio alone, which pairs don't know.

## The test-field number against exact limits (Waldburg, with the judge's change, 28 December 2026)
**Question.** Is the matched number an exact demand in disguise?
**Reasoning.** Give each trio the strength the exact equations ask near equal energies, and divide by the helper field's.
**Outcome.** g² from about -3 to 5 where resolved. The like-size, equal-energy match to direct interaction gives 1.069 (published 1.064), and 1 at strong loss.
**Label.** HINT, judged with limits.
**What broke.** "If it came from equal energies it may be exact": the case is exact, the partner in the comparison isn't.
**What it taught.** A trio's exact strength has no sign and depends on what else is disturbed, so no positive *forgetting* rate per trio is exact. Such rules may still be useful.

## A trio's memory from velocity with displacement (Ludgard, with the judge's changes, 28 December 2026)
**Question.** Can <u xi> give three swirls their memory, in shear, without a number?
**Reasoning.** F = <u xi> is the time integral of the average read on paths. Its own balance splits into linear motion and exchange; eta = -N_F F^-1 keeps linear motion exact and a uniform ride harmless. Rates of three legs add.
**Outcome.** Ride exact, energies positive, stress 2.2 to 2.4 times too large in a small model flow: out by the line fixed before. Three readings of the printed rate fail too (judge).
**Label.** PROVISIONAL, judged with limits, two hands (`judge/push_rival_displacement_derivation.md`).
**What broke.** "Three legs forget independently, at one rate for all ages, and the answer fades like the average." Which of the three is open. And one rate mixing feeding with forgetting.
**What it taught.** (1) No constant in print means a chosen age shape. (2) An average's memory isn't an answer's memory: fed swirls borrow their feeders'. (3) Riding rightly isn't enough: in this flow pairs, which don't ride, are far nearer without ride.

## Copies between walls: the last runs (Adelind, 28 December 2026)
At Re_tau 90 on 5x5 waves with 16+16 motions the copies (M = 4) survive 1000 h/u_tau from all three starts, the true flow 300 from all three. At 60 with 16+16 both die from all three. A death can come after t = 200, so the watch must be long. Not checked: motions beyond 16+16, waves beyond 7x7, box and sign draws by the author. HINT, added after the audit (`push/walls-by-copies/page.md`).

## Does the next full order close the gap? (Hildelith, with the judge's changes, 28 December 2026)
**Question.** Pairs miss the size 4 flows' stress by 8 to 12%. Does the ring with solved corners supply it?
**Reasoning.** One functional gives corner and loss: Gam = bare + triangle of three full corners; loss and push = bare times two full lines times Gam. Real waves, the gradient in the linear motion, 44 trios, the whole corner stored.
**Outcome.** Bare ring at full weight: settled, closes .08 and .14 (two hands). Solved corners: settled, .30 and .32 on the flows, .33 to .49 on four twins, so the twins gain as much as the flows. No decision: the exchange line of 1e-3 is missed.
**Label.** COMPUTED, judged with limits (`judge/push_dressed_corner_audit.md`).
**What broke.** At size 4: "the full-weight ring may have no answer".
**What it taught.** Solving the corner moves the stress by .020 and .026, the bare ring by .005 and .011. What sets the flow apart from its twins isn't supplied. A root finder answers what turn-by-turn iteration left open. Lines inside a corner must carry the corner's own loss.

## Correction to "What a closure must carry to get a ride right" (Ada, after Kunigard's ruling, 28 December 2026)
The algebra stands: a uniform ride drops out of one-time averages; strain isn't covered. Taken back: its map of routes (three of four are closed or finished), its odds (a feeling), and 290 core hours a step for whole trios between walls (2e6 trios belong to about 5000 waves, not 288; recount .4 to 24 hours, not measured). Ranking broken demands by size, ride first, is no way to choose: a form that rides exactly was far worse than pairs. *Taught:* a cost that closes a route is counted by a second hand before it closes it (`judge/push_routes_left_audit.md`).

## Gain kept apart from loss (Mildred, with the judge's changes, 28 December 2026)
**Question.** Can what a trio forgets and what other trios hand it be two separate accounts, both blind to a common ride, closed without a number?
**Reasoning.** dT = L T + 2ARR + A Q. Sort the fours by birth: leg a out and back is loss, the rest is handed over. For a uniform V the loss is -Th sum (k_a.V)² T and the handed part cancels it, with one memory Th per foursome. Closed by leaving out averages of five.
**Outcome.** Weak exchange right to rounding, zero-push trio included; ride, split ride, fed, slaved and lastingly pushed swirls right. Averages aren't possible: 14 of 24 strong starts on six swirls give a negative energy, 20 of 24 with fives followed; also in settled states with unstirred swirls (judge: 10 of 40 nets).
**Label.** HINT, judged with limits (`judge/push_rival_two_accounts_derivation.md`).
**What broke.** "What five swirls share never acts back on four."
**What it taught.** (1) The sum of gain and loss is forced at weak exchange, the split isn't. (2) How a foursome forgets is open; whether forgetting alone causes the negative energies isn't shown. (3) Twelve mild starts say little (they passed with odds near 8%): widen the starts before believing a check.

## The trio kept whole (Adelruna, with the judge's changes, 28 December 2026)
**Question.** Can the memory of a whole trio, with the memory of its foursomes solved for, be a closed set that rides, feeds and keeps energy?
**Reasoning.** 0 = L_3 T + S + V k4, 0 = L_4 k4 + P_4 T + V k5 are exact; loss and gain are both in V k4. All hangs on V k5. (a) A foursome's memory from its open parts: a ride of growing strength sends every part's memory at a fixed place to zero and leaves the whole at 1, so a continuous rule must be constant. (b) Fives live as long as their foursome: Theta_4 = (-L_4 - V P_5 Theta_4)^-1. (c) Fives dropped.
**Outcome.** (b) has no answer beside a strongly damped swirl. (c) is rival 10's set (judge); it passes the checks on paper and tiny nets, then gives negative energies on the size 4 flow in all three cells.
**Label.** HINT, judged with limits, two hands on (c) (`judge/push_rival_whole_trio_derivation.md`).
**What broke.** "A disturbance lasts as long as the group it came from": wrong as soon as the new group holds a swirl that dies faster; strong exchange among the pushers breaks it too. "Right at weak exchange, rides, feeds: ready for a flow."
**What it taught.** (1) A group's memory can't be put together continuously from its open parts' memories at fixed places if a uniform ride is harmless. Not excluded: rules that divide, averages at one time, memories read moving with the fluid, averaging over the ride last, whole neighbours. (2) Own legs' losses must be exact at every floor, the last included. (3) Check strong exchange on tiny nets before a flow. (4) In this flow the fives matter by a fifth of the stress at t = 2 from a Gaussian start.

## The exact flow against its scrambled twin between walls (Adalheid, with the judge's changes, 28 December 2026)
**Question.** Between walls, how much does the true flow differ from its twin with one random sign a trio?
**Reasoning.** Pairs are expected to be exact for many copies with random trio signs, at fixed time; this twin is one copy, so it is a forecast for pairs, not pairs. Both run on the same waves (u_t = P[u x w], the twin with a sign +-1 on every trio of swirls), 6 runs against 6, all 462 splits, lines fixed and gated four times before.
**Outcome.** SCREEN-GRADE, judged with limits (`judge/push_twin_run_audit.md`). On nets 7x7, 9x9 and 7x7 with 24+24 motions, in a small box at Re_tau 120, scrambling changes the mean shear by height by 1.1 to 1.6% and the energies by height by 2.5 to 9%. Bulk speed differs on two nets (-.72, -.50%) and narrowly misses on the third (-.90%): can't tell. The exact flow on these nets is 6 to 8% in bulk speed and 9 to 16% in mean shear from a finer exact run, and going from 5x5 to 9x9 brings it no nearer.
**What broke.** The premise that these nets stand for the flow.
**What it taught.** Show that the exact run is converged in the net before planning a comparison of about 1% on it. The planned test of pairs on these nets would probably have ended in "no decision": cancelled.

### Where averages of two, three and four become impossible (Ada, with the owner, 29 December 2026)
**Question.** Energies go negative when fives are left out. Is that where the fault begins, and is the true flow near the edge there?
**Reasoning.** Averages up to four fill one table: every product of {u_a, u_a u_b} with every other, scaled so that strangers give 1 in each direction. A real flow never has a negative direction. At a direction q that has shrunk to nothing, q = 0 always, so <q uuu> = 0: there, and only there, the fives are fixed.
**Outcome.** 100 nets of six, no losses, from strangers (`push/edge-of-the-possible/`). The table becomes impossible in 85 nets, an energy in 47; the table goes first, at a fifth of the time (median 4.8 times earlier, never less than 1.7). In 38 nets the energies look healthy to the end and the averages are impossible all the same. At the moment the closed set breaks, the true flow's narrowest direction still has .25 of a stranger's freedom (median; quarter to three quarters .19 to .36; under .1 in 3 nets).
**Label.** SCREEN, one hand, unjudged. By the line fixed before (.3 far, .1 near): open, nearer to "far".
**What it taught.** (1) Negative energy is a late sign. The check on strong exchange should look at the whole table. (2) A rule that acts only at the edge steps in when the closed set is already wrong: at that point the true flow is mostly not there. (3) The narrow direction is one combination of swirls and products that has become nearly bound; what sets how far it narrows is the question left.
**Not checked.** Losses, stirring, shear, real waves; which direction narrows; the time step of the table's crossing is one step coarse for the earliest nets (12%).

### Whole groups, read moving with the fluid (Radmila, 29 December 2026)
**Question.** Does a foursome's memory end because its members' paths are strained and pulled apart, with no cap and no number?
**Reasoning.** 2A(w,f) = K_w f + E_w f, K skew (carried, turned by half the vorticity), E symmetric (strain). (a) A solid turn in plane motion multiplies a velocity's memory on paths by exp(-W²t²/2) and leaves closed groups alone, so no continuous rule from members on paths. (b) K[u]u = 3/2 A(u,u), so du/dt = 2/3 K[u]u: a frame in which a swirl never forgets. (c) Rigid-cored vortices thrown at random, a special state, keep every connected average for ever; for zero means, on any net without losses sum k4_aabb + 2 sum R² is constant. (d) What is left: the whole foursome carried by a random sea, k4 = int <Lam_4> P_4 T, dLam/dt = (L + cK_w)Lam.
**Outcome.** JUDGED, sound with limits (`judge/push_rival_groups_on_paths_derivation.md`). (d) is right at weak exchange and fails at strong exchange: negative in 2 of 100 marched and 4 of 120 settled nets (47 and 10 without fives). It also notices an empty ride mode, by 9 to 19%. One of the two marched nets fails only if the sea keeps its strength at birth; the sea stands still, a second ride fault (judge).
**What broke.** "Pulling paths apart makes a group forget": true of one marked group; for averages it depends on the state, only one sum is kept. "Carrying and turning alone can stand for what fives do": the partner has to answer.
**What it taught.** (1) Paths move the trouble from the ride to the turn. (2) One loss for all foursomes, nothing handed back, breaks an exact law on every net without losses. (3) Energy kept needs carrying without strain, a harmless ride needs both: a partner that doesn't answer can't give the two together (argued, for energy kept leg by leg). (4) A made-up net does have a "moving with the fluid": the skew part of one swirl's action on another.

### Possible by construction (Thyra, 29 December 2026)
**Question.** Can what five swirls give back be written so that energies can't go negative, with shear allowed and the foursome's end coming from inside?
**Reasoning.** With loss Gam = N3 + square and gain G from unequal energies, the plain set is (Gam - G)^-1; F1 lets G act once and is positive. Beside a slaved swirl the square equals G exactly, so Gam - G = N3: only (Gam - G)^-1 feeds it rightly. Otherwise: take the fives from any real law with the present averages; each step is then the motion of real swirls, so averages stay possible (Nagumo). In a finite net without loss or shear, near equal energies, any smooth closed set of one-time averages moves by P D P, antisymmetric: nothing dies, and settled exchange is zero or endless as losses vanish. With couplings let in, the end is lam times a coupling over a root of couplings, lam not fixed by the demands listed.
**Outcome.** No equation. F1 out: a slaved swirl gets .52 of its energy at equal damping and none beyond 2.35. Possible averages with shear: by proof, for any rule that takes the fives from a real law; no such rule is written down for many swirls. The foursome's end: not near equal energies, by smooth rules blind to couplings; else open (judge). F1 was already dead.
**Label.** JUDGED, sound with limits (`judge/push_rival_square_derivation.md`). Two tests of the last point against draws missed their lines (tiny nets forget slowly); it rests on its proof.
**What broke.** "The gain acts once." Also my hope that a net of six would show equal energies returning.
**What it taught.** (1) No negative energies isn't the same as right energies: a form can stay possible by starving a swirl. (2) Possible averages ask something of the fives only at the edge, and slaved swirls live there. (3) Being possible and forgetting are two demands; solving one says nothing on the other. (4) Before using a tiny net to show forgetting, count what it keeps. (5) Imaginary rates aren't lasting memory: many swirls can mix (judge).

### Which tie tightens first, and what loosens it (Ada, with the owner, 29 December 2026)
**Question.** "One swirl gets tied to its neighbours, and fresh pushes on the neighbours loosen the tie." Right?
**Reasoning.** The signs of the couplings split the table of averages up to four into blocks that never mix: a swirl with the two products that push it (six), products of strangers (one), squares u_a² (one: how the strengths of the swirls vary together). In the true flow the rate of the narrowest direction of a block is a sum over trios, and over known averages plus fives.
**Outcome.** The guess is wrong. In 77 of the 85 nets the squares break first, a swirl's own block in 7; in those 7 the neighbours' other trios loosen the tie in 1. So the closed set doesn't tie swirls too tightly: **it makes their strengths too steady**, until a spread of strengths would have to be negative. The fives loosen the breaking direction in all 85 nets (.8 of strangers' value, median). In the squares they enter only as k5(a,a,b,j,k), that is: *does an exchange change when a swirl is just now strong or weak?* The closed set answers no. Of this, the trio's own members carry .88 (median; .75 to .95 for the middle half). At least .8 in 50 of 77 nets: just short of the two thirds asked, so by the line "members and onlookers both".
**Label.** SCREEN, one hand, unjudged.
**What broke.** My picture of a swirl bound to its pushers. In the true flow that is indeed the narrowest direction in 63 of 85 nets, but it isn't where the closed set fails.
**What it taught.** A meaning for the missing piece: *what a swirl gives depends on how strong it is at that moment, not only on average.* A drained swirl can't go on giving. That is a statement on one trio and the strengths of its members.
**Not checked.** A second hand; losses, stirring, shear, real waves; big nets, where a trio has far more onlookers. The squares are the largest block (six directions against three), which favours them somewhat. The balance of trios is off by .09 in one net (80), under .035 elsewhere. No form is proposed; whether our record holds one built on present strengths is to be searched first.

### "What a swirl gives depends on its present strength": first form, and do tiny nets mislead? (Ada, with the owner, 29 December 2026)
**Question.** Can that sentence be an equation without a number? And is the fault it cures only a fault of nets where a swirl has two trios?
**Reasoning.** *One trio alone* closes on the strengths: with theta = u_a u_j u_k, ds_a/dt = 2A_a theta, dtheta/dt = A_a s_j s_k + A_j s_a s_k + A_k s_a s_j. *In a net* the law of one trio's three swirls obeys an exact equation in which every other trio enters by the mean push it gives, seen from this trio. Assume in words: **that push depends only on the present state of the swirl they share.** Then du_a = own push + sum over other trios of E'[A u_m u_n | u_a], E' read from their own laws. No number; a real process, so averages stay possible; energy kept; strangers of equal energy stay so; a uniform ride drops out, since E[ride | u_k] = 0.
*It fails by hand on a fed swirl.* du = -n u + x_1 + ... + x_N, independent pushes of variance v, fast damping. Truth: n² <u²> = N v. The form: from trio i the others look like (1 - 1/N) n u, so u = N x_i / n and n² <u²> = N² v: **N times too much.** Two pushes that feed the same swirl are strangers, but once the swirl is given they lean against each other; the form forgets that the push is also fresh. It is also a rule that divides, and misses k4 at the first order beyond pairs.
**Outcome.** The form is out by hand, by a must-pass case (its author's own calculation: a second hand should repeat it). *Size* (`push/edge-of-the-possible/size.log.txt`): every three swirls a trio, 24 nets a size, no losses.

| swirls (trios a swirl) | table impossible | energy negative | median time, table | energy |
|---|---|---|---|---|
| 6 (10) | 24 | 24 | .83 | 4.4 |
| 9 (28) | 23 | 23 | .55 | 3.5 |
| 12 (55) | 24 | 24 | .53 | 2.9 |

By the line fixed before (half or more at 12): **the fault is real for many partners too,** and not milder. Squares lead there as well (median weight .7).
**Label.** SCREEN and hand calculation, one hand, unjudged.
**What it taught.** (1) A swirl's drain has to answer to its present strength *and* the pushes have to stay fresh: mean push alone gives the first without the second. (2) Pairs have both (a random push, and a drain through the swirl's own answer), which is why they never go negative; what they get wrong is the shared ride. (3) So the piece wanted is: pairs' answering drain, on a whole trio, with the part of a push that all three members share not counted as forgetting. Routes with a standing sea lacked the answer; route 9 and fives in full are the neighbours in our record.
**Not checked.** Steady, stirred nets with many partners; starts of nearly equal energies; whether the fault shows at the strength of exchange real flows have.

### Does the clash of ride and drain carry over to a whole trio? (Ada, 29 December 2026)
**Question.** For pairs built from copies, a slow swirl's drain and the forgetting its ride causes hold the same memory integral (`judge/push_riding_pairs_derivation.md`). Does that close "an answering drain on a whole trio" too?
**Reasoning.** *The old clash doesn't carry over.* It uses each leg's own memory: harm to k is k²V² int g c_d c_m. If the trio's memory belongs to the trio, a uniform V enters with i(k1+k2+k3).V = 0, whatever g is. *Three demands take its place.* Let a partner w push the three legs.
- **One draw for all three legs.** Pushes drawn afresh for each leg bring the ride back as forgetting; the mean push alone is harmless but isn't fresh (last entry: a swirl overfed by the number of its pushers).
- **The partner answers, and its answer too goes to all three legs.** A leg kicks the ride by an amount along its own k; the three kicks sum to zero with the k's. Paid leg by leg they don't cancel, and the ride does harm again, now through the drain.
- **All partners at once.** One partner at a time depends on how finely a ride is split (`push/one-partner/`, judged).
*What our record tried:* whole trio, all partners in one draw, no answer (rides rightly, .984 against .985 exact, but the trio's energy isn't paid for; form W for foursomes: negative energies); one partner with its answer; all partners with answers, order by order (fives in full: worse at strong exchange). **The three together, summed and not order by order, I find in no page.**
**Outcome.** Not closed, and not solved. The clash of N1 is a clash of legs that remember apart.
**Label.** HINT: one hand, by hand, no program; the search of our record was by words, not by an archive reader.
**What it taught.** The three demands are what an exact flow does by itself for a trio and its sea. So the open question is precise: is there a real process for one trio in a common sea that answers, whose own averages supply the sea, without a number? If the only such process is the whole flow, this route is closed.
**Not checked.** All of it by a second hand; slow rides that aren't uniform; cost.

### Pushes added up birth by birth: form C (Ada, 29 December 2026)
**Question.** Is there a short rule that pushes a whole trio by one common sea, with the partners' answers, all partners at once, and doesn't go negative at strong exchange?
**Reasoning.** The set without fives has all of this at second order: k4(t) = int ds B[R(s), T(s)], B the exact birth of foursomes. It adds the pushes up as a convolution. Instead, keep each birth of a trio apart: theta_s(t), born theta_s(s) = 2A R R on the legs at time s, T(t) = int ds theta_s(t), and

    d theta_s/dt = V B[ rho(t) - rho(s), theta_s(t) ],    rho = int R dt,    dR/dt = A T + its transpose        (no losses: L = 0)

*Assumption, in words:* the sea that pushes a trio stays the same during that trio's life, and what the pushes have done so far is spread like a Gaussian. Exact for one frozen amplitude outside the trio, not for a slow partner in general (judge). *Exact:* energy, trio by trio; a uniform ride (B gives zero for a closed trio; by hand, no run); same as the exact series through c³ (checked: differs from the set without fives as c^6). *At equal energies the memory of a trio ends by itself,* as a Gaussian in its age, and nothing was put in for that.
**Outcome** (`push/birth-by-birth/`, lines before the runs; no losses, strangers at start, c = 1).

| Nets | energy negative: form C | without fives | energies off at t = 4 (median rms, mean energy 1): form C | without fives |
|---|---|---|---|---|
| 100 of six swirls, 2 trios a swirl, to t = 12 | **3** | 47 | .14 | .31 |
| 24 of six, 10 trios a swirl, to t = 6 | **1** | 24 | .054 | .43 |
| 6 of nine, 28 trios a swirl, to t = 6 | 0 | 6 | .039 | .60 |

By the line fixed before (one net is enough) **the form is out as it stands.** All four failures are nets where one swirl holds over 80% of all energy at the start (.81, .84, .90, .94), and no net below that failed; seen afterwards, not predicted. The whole table of averages goes impossible in 26 of the 100 (85 without fives).
At t = 4 with many partners the bare guess "all energies equal" misses by .085 and pairs by .048 (judge), so that column shows little.
**Label.** JUDGED: unsound as worded, not to be frozen; out (`judge/push_birth_by_birth_derivation.md`). Numbers of a screen; the lines were committed together with the runs, so their order can't be checked.
**What broke.** *With losses that differ, the form breaks at weak exchange too:* pushes are carried back along linear motion, and where one member loses more than the two it splits into, the weight of old pushes grows without end (one trio with losses 5, 1, 1: negative at every strength tried). *Without losses:* a strong swirl that feeds both partners of a trio; its share alone doesn't decide (judge). Beside one very strong swirl the unequal energies feed a trio faster than the common sea takes from it, and "spread like a Gaussian" then grows without a brake. The strong swirl should tire while it does so; the sea of the form doesn't, except through R.
**Free choices.** Birth by birth instead of a convolution: *not forced in general;* right for one frozen amplitude. Pushes counted by their total and not by their order; how losses enter; Gaussian start; zero means. The sea never changes during a trio's life: an assumption, wrong for quick partners. Gaussian spread: the same.
**Slips.** The first stepper was unstable for old births and showed 65 false failures; the crossings moved with the step, so it was replaced and all 100 nets rerun (first log kept, marked not used). Nine swirls: 6 of 12 nets done when the time ran out.
**Not checked.** Losses, stirring, shear, walls; strongly damped swirls and swirls that live on others (what broke earlier forms); a non-uniform ride; pairs beside it, which should also be good when every swirl has many random partners, so the last two rows of the table don't show that C beats pairs; what is in print (Tatsumi's modified cumulant expansion and van Kampen's cumulants are near); cost.

### Keeping the pushes in order in time (Ada, 29 December 2026)
**Question.** Form C broke because it lumps all pushes on a birth into one total. Is there a short rule that keeps their order?
**Reasoning.** With order kept, a trio that has been pushed once is a foursome that lives by its own losses until the next push; pushed twice, a five; and so on. Each push goes up or down one rung. So "a common sea, pushes in order, partners answering" is the exact ladder of averages (`push/rungs/page.md`, (1)), and every short rule is a way of ending it. The two ends tried tonight sit on it: leaving fives out ends it after one push; form C keeps every push but forgets in which state the trio waited, which is harmless only if all waiting states lose alike. Gerlind's page (HINT, unjudged) already has what the ladder does: about the flow's own energies it settles only while no swirl has much less than half the energy of the strongest; about equal energies it settled on every net tried there, with many rungs, out of reach between walls.
**Outcome.** No new form. The order can't be kept by a small change to form C; it leads back to the ladder.
**Label.** HINT, by hand, one hand; rests on an unjudged page.
**What it taught.** Before growing a repair, place it on the ladder: which rungs it keeps, and what it assumes about the waiting states. Unequal losses test exactly that.

### What a good enough net between walls would cost (Adalheid; entered by Ada, 29 December 2026)
**Question.** On which net is the exact flow itself settled well enough to compare a rule with it at the 1% level?
**Reasoning.** Exact runs on finer waves and finer motions at Re_tau 90, against 25x25 waves with degree 49; then seconds a step, scaled to 120 (`push/first-wall-test/adequate_net.md`).
**Outcome.** No net is shown adequate: the noise in bulk speed (1.4 to 1.9%) is wider than the 1% line, and the reference isn't shown converged in waves. Ruled out at 90: 16+16 motions, and 9x9 waves. Estimate at 120: 7 to 21 core hours for a candidate net with its reference, 43 to 123 for a safer one, twice that if steps must be halved.
**Label.** SCREEN, a cost count, one hand, unjudged; the step to 120 is a scaling, not a run.
**Decision (Ada).** Not run now. There is no form to test between walls, and a finer twin run would only size the effect of the trio signs. It is taken up again when a form has passed the small checks.
**What it taught.** Near the edge of dying out, noise and not cost sets the limit: longer runs lost more flows.

### What do the exact laws allow? A toy test (Ada, 29 December 2026)
**Question.** Among all lists of averages that obey the exact steady laws, with no square averaging negative, which carry the least and the most momentum? Do the two ends close in as larger groups are included, and on the true flow?
**Reasoning.** No closure, no memory, no number: laws <L phi> = 0 for every product phi of swirls up to a degree, moment matrix M(y) >= 0, least and greatest s = 1 - <a1>. Toy: nine waves of a sheared flow between walls, mean included, with molecular agitation that gives the fluid at rest energy theta a wave (`push/what-is-possible/`; lines pushed at 79375e12, before any program).
**Outcome.** Averages up to six (degree 6); the run's own s beside them:

| Re | theta | run | least, degree 2 / 4 / 6 | most, degree 2 / 4 / 6 |
|---|---|---|---|---|
| 100 | 1e-2 | .731 | -.137 / -.075 / .127 | .986 / .924 / .876 |
| 100 | 1e-3 | .532 | -.015 / -.007 / .045 | .851 / .794 / .760 |
| 100 | 1e-4 | .151 | -.002 / -.001 / .007* | .835 / .767 / .718* |
| 400 | 1e-2 | .849 | -.143 / -.106 / -.053 | 1.030 / .997 / .979 |
| 400 | 1e-3 | .811 | -.016 / -.011 / -.003 | .900 / .893 / .890 |
| 400 | 1e-4 | .790 | -.002 / -.001 / **-.0002** | .885 / .878 / .875 |

*\*Not counted: the solver left a residual of .5 there.*
**By the line written before: EMPTY;** every counted cell is below the line, and Re 400, theta 1e-4 alone suffices. *Judge:* the form (this bracket, fixed degree up to six) is dead as a road to the equation; the claim behind it is parked, not dead. The starred cell was left out by a residual rule that isn't in the lines; the written rule would count it, with the same verdict.
**Controls.** One stirred trio with losses 5, 1, 1: the draws lie inside at degrees 2, 4 and 6 and the ends close in on them from both sides (energy of the stirred leg: 0 to 6.00, 4.34 to 6.00, 4.86 to 5.53; draws 5.18 to 5.20). Degrees 8 and 10 broke the solver there and aren't used. Swirl on swirl off: the ends meet on the known answer. Every nine-wave run lies inside; two starts and two steps agree within about 1%.
**Label.** SCREEN. JUDGED: upheld with limits (`judge/push_what_is_possible_audit.md`, whose wordings bind).
**What broke.** The laws up to degree six allow lists with almost no swirls. These aren't a flow that lasts: at Re 400, theta 1e-4 smooth flow is gone within about two viscous times (judge). *The first explanation here, "smooth flow stands by itself and is rarely kicked out", was wrong for this cell.* The top end is 11% above the run at Re 400, but the mean flow it leaves is 40% too low, and at Re 100 it is 20% to nearly 400% too high.
**Cost.** 100 waves, averages up to four: 4.6 million, about 84,000 once symmetry along the wall is used, not plainly out of reach; up to six: 21 million with symmetry. A resolved wall flow (5780 waves) needs 7e10 already at four: out of reach (judge's counts).
**Free choices.** Besides those in the lines: s as the only quantity; the residual rule. Nothing forces the 20% or the "twice".
**Slips.** At first the only law of top degree was the energy's; control 1 showed it, and all combinations whose law stays within the degree were added before any nine-wave bracket. This entry first quoted the trio's ranges from before that repair; corrected against the log.
**What it taught.** Up to degree six, in this toy, exact steady laws don't pin the turbulence down. Not earned: "exact steady laws alone can't give the equation". And test the explanation of a failure too, by one run, before writing it down.

### The test kit's first ruling (entered by Ada, 29 December 2026)
**Question.** May a small set of made-up nets stop an equation early, and what is a pass worth?
**Outcome.** JUDGED (Eadburga, `judge/push_test_kit_gate.md`, whose wordings bind): cleared with conditions, not in use until they are met. A fail at some checks may stop an equation as programmed, never an idea. A deliberately spoilt equation got through checks 1 to 5 on the kit's own nets, so a pass is worth little.
**What broke.** A helper of the kit drops averages that only the exchange makes and so failed a sound solve of rival 10 at 1a; the added table moved the energy line without saying so. Both to be mended.
**What it taught.** Rival 10 (fives left out) does mishandle a slow, uneven ride: a fault of the form. Its size isn't known, since the exact ratio still moves with the number of side waves.

### The test kit, judged again after its mending (entered by Ada, 29 December 2026)
**Outcome.** JUDGED (Eadburga, `judge/push_test_kit_gate_2.md`, whose wordings bind): cleared with conditions. A fail through the kit's helper counts only if the form hands over the whole array of trio averages; a run-off counts only at both steps; every "can't tell" is listed, and whether check 6 was run. Check 6 may be used, to warn only.
**What broke.** The helper had a second fault, now mended. Form Q's recorded fault ("no settled answer") only warns now; form Q stays out by its own judged record.
**What it taught.** A test tool needs its own judge: both faults of the helper would have failed a sound equation.

### Average over the sea last: form D (Ada, 29 December 2026)
**Question.** Can form C be mended for swirls that lose energy at different rates, without a number?
**Reasoning.** Form C adds up a trio's pushes first and lets it answer afterwards; carried back along linear motion, old pushes then weigh without end when losses differ. Turn the order round: for one fixed strength z of the sea let the trio and its foursomes move exactly,

    dx/dt = L3 x + 2A R R + z V y,   dy/dt = L4 y + z B[R, x],   T = E_z[x],   z Gaussian of variance 1

*Assumption, in words:* one strength for all that pushes a trio, fixed for its life, spread like a Gaussian. Right through c³ with any losses; form C when nothing is lost and R is held; no birth needs to be kept apart, so it costs the set without fives once for each z.
**Outcome** (`push/sea-first/`, lines pushed before the program). The friction fault is gone: the trio with losses 5, 1, 1 stays positive at all four strengths where form C fails. But in 100 nets without losses one energy still goes negative (form C 3, without fives 47), and in stirred nets with energies far apart a strong enough sea makes a trio grow for ever (2 of 20; 3 of 20 with an unstirred swirl). By the lines **out**.
**Label.** SCREEN, one hand, unjudged.
**What broke.** The sea never tires. Energy that a trio gains from a strong sea isn't taken out of that sea.
**What it taught.** Two faults that looked like one are now apart: *order and losses* (cured by averaging last) and *a sea that doesn't pay* (not cured). The second is the same finding as "a drained swirl can't go on giving". A sea strength that falls as the trio takes from it is the piece to look for; no rule for it is forced yet.
**Slips.** The first growth count took in trios that nothing stirs; found because two "growing" nets settled calmly. 18 false failures came from a coarse grid in z.

### Form D judged: friction isn't mended (entered by Ada, 29 December 2026)
**Outcome.** JUDGED (Hildeburg, `judge/push_sea_first_derivation.md`, whose wordings bind): the equation holds, and it is out twice over by lines fixed beforehand. **The last entry's "the friction fault is gone" and "two faults are now apart" are wrong.**
**What broke.** With unequal losses rare strong seas make a trio grow, at any strength of exchange: in the trio with losses 5, 1, 1 the fed swirl gets 3 times too much at strength 1, and at .3 some 45 times too much once the average over z isn't cut at 7. Right through c³ only for a time of order 1/c².
**"The sea never tires".** Half supported. In the one net that fails without losses, ending the sea at 1.5 doesn't help; letting the strong swirl keep its strength in the draws as well makes the form right for longer, and it still overshoots later.
**What it taught.** (1) Staying positive isn't being right: put the exact energy beside every "pass". (2) A cut in a numerical grid can hide the fault it should show: move the end of every range, not only its step. (3) A form that averages over sea strengths needs every strength to settle; so V B[R] must have no growing direction, which unequal energies break.

### One forgetting number read off from exact cases? Closed before it began (Ada, 29 December 2026)
**Question.** A rule that lets a foursome forget has to see the couplings, and the usual demands leave its strength r free. Can r be read off, case by case, from solvable cases?
**Reasoning.** Read our own record first. Exact cases ask r = .67, .98, 1.44, 1.56 (random couplings, equal energies), pi/2 to no upper end for given disturbers. With the fluid's couplings the number needed per trio can be negative: neighbouring trios feed a disturbed trio back.
**Outcome.** No positive number times a trio's present push is exact trio by trio, however the number is found (JUDGED before, `judge/push_rival_process_derivation.md`, (b)). So looking for "what sets r" among those cases can't give an exact rule. Two more ideas went the same way by reading: fives from the least biased law (no answer next to the Gaussian, from memory; and one-time rules forget nothing without losses, Statement C of `push/rival-square/page.md`), and fives as the simplest products (two exact edges ask a = .4 and .5).
**Label.** Reading of judged pages; nothing computed.
**What it taught.** What a trio loses to its neighbours partly comes back from them. A rule that ties trios together isn't barred by this; one number a trio is.

### A coarser twin run between walls: planned, not run (Ada, 29 December 2026)
**Question.** Would a 5% question about the scrambled twin at Re_tau 90 tell us whether the pair closure is worth building on?
**Outcome.** No. Judge (`judge/push_twin90_gate.md`): cleared with conditions, but the line for "close" is so wide that an exchange 5% too strong passes it several times over, and one scrambled copy isn't shown to forecast pairs to 5% (they differ by 4.7 to 6.9% in stress at 20 waves, 1.4 to 2.4% at 94). The limits were written after the readings at 120, which would all have met them.
**Label.** Decision; nothing run.
**What it taught.** Before writing lines, say for each outcome what we would do differently. If it is the same for all, don't plan the run.

### A ladder that isn't cut but goes on evenly (Ada, 29 December 2026)
**Question.** About equal energies swirl on swirl is a pure swap between neighbouring rungs, but dropping the upper rungs needs 8 to 40 of them. Does it help to let the top rung forget as the one below it does?
**Reasoning.** With X = W S^1/2 the swap from rung M up, take C_{M+1} = (L_{M+1} + Y)^-1 (X C_M + D C_{M-1}), Y = W Y' W^T, Y' = S^1/2 (L_M + Y')^-1 S^1/2. Every loss has the right sign, so the linear system always has an answer.
**Outcome** (`push/even-ladder/`, lines pushed first). STOP by the lines: at four rungs the largest T is off by 20 to 41% on one trio (line 15%). Beside it, at every M it misses less than dropping; at three rungs and theta = largest energy alone it is within 4% in the energies and 5% in T for c <= 2. That was seen afterwards and is no result.
**Label.** SCREEN, one hand, unjudged.
**What broke.** "Even growth holds already at rung four." The answer still leans on theta, the reference energy, which nothing picks.
**What it taught.** (1) An ending with a loss of the right sign gave no negative energies and always an answer on these nets, unequal losses included, where forms C and D broke. (2) The open question is now a single one: does anything in the equations fix the reference energy? If not, this is a method with a dial, not an equation.

### The even ladder judged: out, and the proof about its dial withdrawn (Ada, 29 December 2026)
**Question.** Is the ending any good, and can anything in the equations fix its reference energy theta?
**Outcome.** JUDGED (Wunna, `judge/push_even_ladder_derivation.md`, whose wordings bind). The stop is right, and the numbers hold by a second program and by draws. Worse than the lines showed: with two of three swirls unstirred form R gives a negative energy in 379 of 500 random trios (M = 4, theta = F); dropping gives none.
**What broke.** (1) "An ending with a loss of the right sign keeps energies positive": it doesn't; the push two rungs up has no sign. (2) My proof that nothing can fix theta: a pure swap is one condition on three rulers, sum A_i/theta_i = 0, so each trio may have rulers of its own; and theta going to zero needs no scale. Withdrawn. Nobody knows what would fix theta either.
**What it taught.** Swirl on swirl stays a pure swap about any Gaussian with sum A_i/theta_i = 0 in every trio, not only about equal energies. That was not on our record. On its own it cures nothing: the negative energies come from the push, not from the swap.

### 2026-12-29 — Pairs seen from one particle (Ada; judged: stop upheld with limits)
[Page](../push/from-one-particle/page.md).
- **Question.** Do pair equations written for the flow seen from one fluid particle cure the ride without harm?
- **Reasoning.** dw/dt = -(w - w(0)).grad w - grad p + nu lap w: a uniform V drops out before averaging; copies exist, so averages are possible; energy over the box is kept.
- **Outcome.** The uniform ride is cured, by hand. In a small flat flow without a ride the unstirred sizes hold 28 to 30% too little energy, ordinary pairs 5 to 9% off. Stopping line crossed. PROVISIONAL.
- **What broke.** The belief that the frame's motion costs nothing. w(0) is made of swirls; pairs count it as forgetting (supported by the judge's two runs).
- **What it taught.** For this closure, what the legs of a trio share must be known at trio level.

### 2026-12-29 — Ten versions read side by side (Ada, HINT)
[Page](../push/across.md).
- **Question.** Do the first findings of versions 3 to 10 combine, and what do they say about version 2?
- **Reasoning.** Compare where each clean split stops. Then one combination by hand: random trio signs, as in the pair closure, but as random as a harmless ride allows.
- **Outcome.** Most stop at the same place: like-sized swirls at strong exchange. The combination is dropped: harmless for every carrier leaves only the exact flow; for endlessly slow ones only, the way the signs line up with size ratio is a dial.
- **Label.** HINT, one hand, mostly unjudged pages.
- **What broke.** Nothing new; no form was built.
- **What it taught.** A split is tested early by moving its border twofold. Strong swirls remember their stirring more, so a sea common to all trios is the wrong picture (small nets, version 9).

### 2026-12-29 — Kaneda's theory with a steady shear, first round (Ermengild; judged: Aldona, limits)
Page `push/kaneda-shear/page.md` on `claude/kaneda-shear`; report `judge/push_kaneda_shear_derivation.md`, whose wordings bind.
- **Question.** Where does an even shear enter the memory when full answers are put in, and does a settled state keep possible averages?
- **Reasoning.** Partners drawn anew at every moment close exactly at any strength and shear: dw_m/dt = L_m w_m + sum D b_q b_-q w. Then the form is settled on small stirred nets beside exact draws of the same cut equations.
- **Outcome.** The exact case forces none of the ways on our list. On small stirred nets, settled at shear 1/3 and 1, no wave's same-time average is below zero, by two programs. Stress is about 7 to 10% low at shear 1/3 and 10 to 16% high at shear 1.
- **What broke.** The summed equation (c) isn't exact as printed: a part along the bent wave is missing. "The miss sits in Kaneda's own step" isn't shown: whether partners that lead out of the net count moves the answer as much as the whole miss at shear 1. "Pairs from one particle close every gap" is wrong.
- **What it taught.** A control that passes without any exchange has no teeth. When a form is held against equations cut to a net, first settle on paper which form belongs to the cut equations. A net's edge that drains half the gain lets a run say nothing about walls.
- **Not checked.** Two-time averages (the bound of the capped form is broken at shear 1, which is no exact demand); larger net by a second hand.

### 2026-12-29 — Which memory belongs to equations cut to a net? (Ermengild; second hand Ealhswith; judged: Osthild, limits)
Pages `push/kaneda-shear/page.md` 3c, `push/v3-motion/second_hand_22.md`; report `judge/push_kaneda_cut_net_derivation.md`, whose wordings bind.
- **Question.** The yardstick for version 2.2 is the fluid's equations cut to a finite set of waves. A partner can carry a swirl out of that set. What does the closure's memory do then?
- **Reasoning.** The cut equations drop the product, the fluid's path still moves with the whole flow. Read on true paths, a dropped partner costs memory; read by the cut equations' own carrying, it costs nothing.
- **Outcome.** Both readings are exact at second order for one swirl's answer; the memory run earlier is exact in neither. Nothing found forces one of them. Runs may be set beside exact draws as a test of the closure on these nets, and say nothing yet about Kaneda's step in a fluid.
- **What broke.** Both authors' reason for taking one reading ("the trio forces it") holds for slow large partners only. Trios with two swirls at opposite edges are 37 to 89% of the couples on these nets (not weighted by energy).
- **What it taught.** On a small net nearly everything touches the edge. The spread between the two readings measures how far a net is from speaking for a fluid. Two derivations made apart from one another caught what one author and one judge had not.
- **Not checked.** Any settled run; the gap's weight in energy and stress.

### 2026-12-29 — Likeliest state given the laws of small groups (Ada; stopped by Ealhswith on paper)
Brief `push/likeliest-groups/brief.md`; holes `push/v3-motion/likeliest_holes.md` on `claude/v3-motion`.
- **Question.** Can version 9's groups of four waves and version 8's likeliest state cure each other's faults?
- **Reasoning.** p = exp(sum phi_G), with < L f >_p = 0 for every f of at most s waves. Any reference whose logarithm splits into such groups drops out. But ln p is such an f: < L ln p > = sum of losses - noise part = 0.
- **Outcome.** HINT, by hand, two hands agree, at a judge: without stirring no such state exists, for any s.
- **What broke.** Not the ruler claim; the idea that a flow with losses and no stirring can have a smooth joint density of this kind.
- **What it taught.** Put the closure's own logarithm into its conditions before anything else: one line shows whether disorder can settle. And test unstirred cases first; a stirred net hides this.

### 2026-12-29 — Correction to the entry above, after the judge (Ada)
- **Changed.** "Stopped for any s" and "what broke" are too strong. The exact unstirred flow has no smooth settled law either, so the identity < L ln p > = 0 doesn't count against the form alone. Shown is only: groups of three, unstirred trios don't forget; no weak settled state without rings; with rings open; groups of four not stopped.
- **Withdrawn.** My reading that a likeliest state "can drain nothing" and that this is what ends a memory. A balance of disorder holds no time.
- **What it taught.** Before a hole counts against a form, ask whether the exact flow has it too. I told the reading on before a judge had seen it, one hour after making a rule against that.

### 2026-12-30 — Does Kaneda's step carry small swirls rightly? The exam (Ealhswith; flows Hallveig; closures Ermengild; audited, limits)
Page `push/v3-motion/exam_22_result.md`, report `judge/v3_exam_22_audit.md` on `claude/v3-motion`, whose wordings bind.
- **Question.** Small swirls in a box with and without larger carriers of equal strength: how much more energy do they hold?
- **Reasoning.** Each closure is read against itself without carriers, so that its other faults drown less. Lines first, closures' answers pushed, then the exact draws, scored once.
- **Outcome.** Both miss, on opposite sides: at t = 1.2 draws +4.2%, form +2.4%, pairs +15.9%; the energy itself 11.8% low and 12.0% high. A hand guess without a closure did as well as the form. Version 2.2's claim isn't supported; its step is reopened.
- **What broke.** The band is also fed by the carriers, so the exam doesn't test carrying alone. A hint told in the same hour ("large swirls give too little") was withdrawn by its author.
- **What it taught.** Set a guess without any theory beside a theory. Energy that arrives isn't energy that was given.
- **Afterwards** (`split_22_result.md`, audited, limits): no word on which half of the step is at fault; without carriers the form hands 12 to 13% too much through one size in the first moments, a third too much soon after, where pairs are within about 4%.

### 2026-12-30 — What do pairs lack, and does following paths supply it? (Oddny; second hand Solvor; judged five times, limits)
Page `push/v9-chances-in-motion/established.md`, lines 7 to 15 with their judges.
- **Question.** At the first order beyond pairs one term is missing, a loop over the four trios of a tetrahedron. Does it cancel in a crowd? If not, does Kaneda's step along paths make up for it?
- **Reasoning.** The exact correction is K + L, K the closure's own. L is summed over up to 460,000 corners; 2.2's correction K' is set beside K + L. Two hands derived K' apart and agree in every term.
- **Outcome.** The loop doesn't cancel: .03 to 1.7 of K, sign both ways. With loss k² the form is no nearer than pairs in six of eight cells. Its miss closes exactly as D (the piece dropped in C = G R; mostly small) plus a remainder, the loop less each line's own path shift.
- **What broke.** My guess that the fault sat in friction: putting D back removes at most 30% on four trios. The idea of copies that keep the loop: Kraichnan had it in 1961.
- **What it taught.** A sum that closes proves the total, not the names of its parts. Look in the paper that first named an idea before growing it.
- **Not checked.** Real strength, shear, walls; the later label.

### 2026-12-30 — Combinations and shortcuts that ended (Ada, Solvor, Marit, Tyra, Yrsa)
Versions' branches; `push/across.md` has the paths.
- **Shared streaks** (Ada's combination of versions 4 and 2.1): stopped. The assumption that broke: streaks common to all flows. Streak trios kept true leave over four fifths of the gap between flow and scrambled twin.
- **Small boxes, one per height:** one patch can't give brake, kick and what small swirls feel all right; no way is known to keep two patches twins.
- **The law at one time as a source of the answer:** only with the motion solved over time.
- **Version 6:** fifteen forms, none alive. Its open question: a law of random flows with third averages that the exact motion carries into itself. **Version 7:** none alive; holds the one testing desk (`push/desk/README.md` on its branch).
- **What it taught.** Most of the night's ideas fell on paper within the hour. Those passed on before a judge had to be taken back one by one.

### 2026-12-30 — From a sudden start, and along one path: where 2.2 misses (Ealhswith, Oddny; judged, limits)
Pages `push/v3-motion/early_22.md`, `one_path.md` (claude/v3-motion); `push/v9-chances-in-motion/onepath_result.md`, `weight.md` (claude/v9-chances-in-motion).
- **Question.** Which part of version 2.2's exchange fails first, does one common path for all three legs mend it, and what does a trio feel of a partner by its size?
- **Reasoning.** Expansion in time from a Gaussian start; the exact first correction beyond pairs cut into lines and loop, read at places, on own paths, on one marked path; the same sum by the partner's size s.
- **Outcome.** Single swirls right to the order worked out, exchange misses 55 to 76% of the t³ term of the flux; miss = D + loop + change of reading, no single broken part. One marked path, averaged over space, doesn't shrink the remainder (two hands). Much smaller partners act as a common viscosity U/(5 s²); much larger ones only as s², coefficient and sign by trio and spectrum; in between no weight by size alone. 2.2 has the power, not the coefficient.
- **What broke.** My idea of one common path; my reading "it breaks in how the three are joined".
- **What it taught.** That carrying drops out isn't enough: what the large swirl's gradient does to the trio must come out right too.

### 2026-12-30 — Both ends right: three rivals, no form (Marit, Ermengild, Hallveig; Ada; each judged)
Brief `push/both-ends/brief.md`, close `push/both-ends/changing_ties.md`, seven judges' reports `judge/push_both_ends_*`, `push_v10_copies_with_strangers_*`, `push_changing_ties_derivation.md`.
- **Question.** Is there an exchange that is right for much smaller and much larger partners at once, and keeps averages possible?
- **Reasoning.** Averages of something real are always possible, so all three looked at copies of the flow tied across trios. For every ring of four trios two ways of joining the copies must agree, sum (X - Y)² = 2n(1 - tau), and the first correction asks tau = 1.
- **Outcome.** No form. Finitely many equal copies with fixed ties that keep the whole first correction at all energies don't mix: after a turn each is the flow. Ties with a memory that don't know the ride, each copy with its own ride: no mixing either, from leading order alone. White ties escape, and with a noise per trio give the old one-number family. Two more tries: the flow as a cubic series in its stirring (energy never gets four steps down); the averages of five from the most disordered law (doesn't give the first correction).
- **What broke.** That a stranger from another copy can stand in for a partner. That depth of descent is what a swirl forgets.
- **What it taught.** The demand for possible averages binds only at the edge of the possible; inside, any value of the averages left out will do. Three hands with one record are three hands, not three ideas.
- **Open.** Real processes that aren't copies; a rule for the averages left out that is right at the edge and small near strangers.

### 2026-12-30 — Does the edge of the possible fix the averages of five? (Eydis; judged, corrected)
Page `push/fives-at-edge/page.md`, report `judge/fives_at_edge_derivation.md`, whose wordings bind.
- **Question.** The demand for possible averages binds only at the edge. Does what is forced there fix a rule for the fives inside?
- **Reasoning.** At an edge some combination of swirls and pairs has no spread, so it is zero in every draw and each cubic times it averages to zero.
- **Outcome.** Only some fives are forced: 35 of 126 for five swirls. Staying possible asks less still. If one smooth rule is right at both ends, endlessly many are; none is shown to exist.
- **What broke.** My hope that the edge would supply the missing rule.
- **What it taught.** Even a trio has an edge that the table of averages up to four doesn't show, T^4 <= F12 F23 F13. So a table without a fault isn't proof that the averages are possible; only a law behind them is.
- **Not shown.** That every such rule needs a yardstick from outside.

### 2026-12-30 — A swirl moved by a loss and a noise with memory (Hallveig; judged, rewritten)
Page `push/v10-gas-of-swirls/noise_with_memory/page.md`, report `judge/push_v10_noise_with_memory_derivation.md`.
- **Question.** Can a loss and a noise with memory, one line per swirl, carry the loop and stay possible?
- **Reasoning.** The loop relates two pushes whose pushers share strangers; a square of strangers is always possible.
- **Outcome.** No form; the first page was unsound as worded.
- **What broke.** The square is safe because of the shares each pusher was fed, and with averages read from the flow these are already counted; without them the loop has no sign.
- **What it taught.** Say first which part of the push is loss and which is noise; nothing in the equations does. A series read at energies no flow has shows a fault of the reading.
- **Open, a hint.** Counting the shares once.

### 2026-12-30 — Nine physical claims, written before any equation (all versions; judged)
Page `push/claims-first/result.md`, report `judge/push_claims_first_gate.md`.
- **Question.** Is there a plain statement about swirls in shear, without a number, that shortens the problem and survives a look at the exact flow?
- **Reasoning.** Most wrote the same: what is handed on has no lean, and a swirl loses everything at one rate. For a settled, evenly stirred wave with k1 = 0 all unknowns drop out: 2 R1t^2 = Rtt (R11 - Rtt).
- **Outcome.** Refuted on stirred, low-speed flows: the ratio is 1.34 to 1.73 where the claim asks 1. None of the other claims is a base for an equation. No run made.
- **What broke.** One loss for every kind of lean: in the longest streak the stress is taken more slowly than the difference of the energies.
- **What it taught.** Look for the quantity in which all unknowns cancel before planning a run; the answer was in a log we already had. Many hands with one thought are no evidence for it. Our own page of 24 December had met the claim, and only one of its authors found it.
- **Not shown.** That lean is handed on; anything at high speed or beside a wall.

### 2026-12-30 — Does an error in the exchange shrink on its way to the friction? (Ada; judged unsound, corrected)
Page `push/claims-first/result.md` section 3, report `judge/push_how_exact_derivation.md`.
- **Question.** If the exchange is wrong by one factor a, how wrong is the flow between walls?
- **Reasoning.** v = a u obeys the true swirl equations in the same mean flow, with stress a^2 times u's. So far from the wall, at high speed, the mean shear is a times the true one.
- **Outcome.** That part stands. My next step, a wall layer thinner by a that cancels part of it, was an assumption written as a consequence. With an edge that stays put nothing cancels.
- **What it taught.** A cancelling between two parts needs both parts derived. A figure from our own runs that is a third of the formula's isn't support for the formula.
- **Open.** What sets the edge of the wall layer when the mean's viscosity isn't the swirls'.

### 2026-12-30 — What takes a streak's motion, and what feeds its rolls (Ada; one hand, unjudged)
Page `push/ada-day/page.md`; lines before the run in `push/ada-day/lines_split.md`.
- **Question.** Why is a long streak's along-stream motion lost faster than its cross motion?
- **Reasoning.** For a settled, evenly stirred wave with k1 = 0 and even gifts, one rate for both kinds of lean gives 2 R12^2 = R22 (R11 - R22), whatever the rate. The exact flow misses it, so plain friction of any strength is out for that wave. Guess: waves with k1 = 0 carry along-stream motion like a dye, and keep energy and enstrophy of cross motion; all others take both alike.
- **Outcome.** Struck out by its own line: the others too take along-stream motion 4 times faster at S = 1, and only half as fast at S = 1/3.
- **What broke.** "All others take both alike."
- **What it taught.** Our stirred flows keep the rolls alive by the stirring; the exchange feeds the longest roll nothing. They can't test what keeps wall turbulence going. And add up the price of a route, and our own judged pages on it, before recommending it to the owner: an exact piece across the layer is out of reach for a quarter to a half of the wall rows.

### 2026-12-30 — What a flow on shear alone loses with its trios' signs (Ada; one hand, unjudged)
Page `push/ada-day/page.md` section 5; lines in `lines_which.md`, `lines_ride.md`, `lines_whole.md` there, each pushed before its runs.
- **Question.** Pairs are blind to whether trios agree in sign. In a flow that lives on shear alone, what hangs on it, and is it only the old fault that swirls forget when they are carried?
- **Reasoning.** Give each trio one random sign: its own trade of energy is untouched. A uniform ride changes nothing only if the signs match, so scrambling spoils the ride on the big streak. Keep all trios that hold the streak exact and scramble the rest: the ride on it is then whole.
- **Outcome.** The longest roll keeps about .7 of its energy. With the streak's trios exact the loss is nearly as large. The guess is struck out for the largest streak; the ride on the other long waves isn't excluded.
- **What broke.** First version of the test: signs changed term by term also broke the match inside a trio, and the rolls nearly died. The hint that rolls among themselves carry the loss: they bring part of it only.
- **What it taught.** A twin must leave every trio whole. Classes of trios overlap in what they do; their shares don't add. The inner match of a trio carries far more than the match between trios.
- **Open.** Why the twin's stress is too low here and too high in the flow on record.

### 2026-12-30 — Correction to the entry before: what "the ride is kept" takes (Ada; judged, upheld with limits)
Report `judge/push_trio_signs_shear_alone_audit.md`.
- **What was wrong.** With the streak's own trios exact, each wave rides rightly, but what a trio (k,p,q) has built up is carried into (k+e,p+e,q), which has another random sign. So its memory is still spoiled by the ride. My test excluded only half of the guess.
- **The repair (the judge's).** Signs that depend only on the wave numbers the ride doesn't change: then riding and interacting can be done in either order, as in the true flow. That twin loses as much, so the ride on the streak isn't the main reason, on one run.
- **What it taught.** A twin tests a claim about carrying only if its signs are unchanged by the carrying. Taken to every carrier constant along the stream, signs could depend on the streamwise wave numbers alone; most of those can be undone by flipping whole waves, so that twin has no teeth. What pairs on paths miss can't be found with twins; it takes the closure itself.

### 2026-12-31 — The pair closure itself on shear alone (Ada; judged, upheld with limits)
Page `push/ada-day/page.md` section 6; lines in `lines_copies.md`, `lines_direct.md`; report `judge/push_pairs_on_shear_alone_audit.md`.
- **Question.** The twin with scrambled signs loses part of the longest roll. Does the closure it stands in for?
- **Reasoning.** M copies of the flow, trios coupled across copies with random signs, go to the pair closure with whole memory as M grows. The same closure can be solved directly, without draws. Two ways, two hands.
- **Outcome.** Both agree. In one small box the up-and-down energy of the wave (0,0,1) is .53 to .55 of the true one, the stress about 22% low. Nine tenths of that is this one wave; the rest of the flow is nearly right.
- **What broke.** That pairs err to one side: here too little stress, in the flow on record too much.
- **What it taught.** Before a total is called a miss of the closure, say which waves carry it. What pairs get wrong here is one long-lived pair of roll and streak, not the crowd. The direct program answers in minutes what copies answer in hours.
- **Open.** What the true flow has that keeps the longest roll up. Whether the same holds for the longest wave of any box, or for this size.

### 2026-12-31 — Version 2.2 on shear alone makes impossible averages (Ada; judged, upheld with limits)
Page `push/ada-day/page.md` section 7; lines `lines_paths.md`; report `judge/push_paths_on_shear_alone_audit.md`.
- **Question.** Pairs at places moving with the mean leave the longest roll too weak. Do pairs read on the fluid's paths, with "two-time average = answer times energy", mend that?
- **Reasoning.** For t > s they set C(t,s) = G(t,s) R(s). For any real pair of averages R(t) - G R(s) G^T must have no negative part. Nothing in the equations enforces it.
- **Outcome.** No. On net 40 no settled state is reached, and single waves get negative energy, at t = 1 and later in the longest streak. Two programs by different hands agree on a small closed set. Late, before that breaks everything, streak and roll are too strong; early they are too weak, like pairs.
- **What broke.** The union of two rules. Answers at places moving with the mean, with the same product rule, give no negative energy on the sets tried, though the two-time bound still breaks.
- **What it taught.** (1) The pair closure can't do this, since a real system (random couplings) stands behind it. A form read on paths needs such a system too, or a proof; this is a demand to put first, on paper, before any run. (2) The record held the answer; I ran before searching it. (3) 256 draws were too few for a table of ratios.
- **Open.** What keeps the longest roll up. The shortfall of pairs is there from the first unit windows after a random start, so it can be sought at early times.

### 2026-12-31 — The first term pairs lack, with shear: it feeds the longest roll (Ada; judged, upheld with limits)
Page `push/ada-day/page.md` section 8; lines `lines_loop.md`, `lines_loop_kinds.md`; report `judge/push_missing_term_in_shear_audit.md`.
- **Question.** Pairs leave the longest roll too weak from the first moments after a random start. Is that the loop through four trios, the one term missing at the first order beyond them?
- **Reasoning.** With the start's energy x, R(t)/x = R0 + x R1 + x² R2 + ... . Exact and pairs share R0 and R1. R2(exact) - R2(pairs) = M, the loop, with the shear in every line and nothing chosen.
- **Outcome.** M feeds the roll and its streak. Two methods agree (draws; the judge's sum of all drawings). At full strength the gap at t = 1 is a third of M: the higher orders take most of it back.
- **What broke.** The hope of a cheap kind of loop: loops made only of trios that hold a wave constant along the stream carry .43 to .60 of it. Also my own reading of the .88 in the entry on trio signs: the argument fits one row and not the other.
- **What it taught.** (1) A reader that adds the expected answer to what it measures can't check it. (2) When an argument is laid beside a table, lay it beside every row. (3) Random signs don't remove loops that use two trios twice.
- **Open.** What sums the higher orders without following four swirls, with averages that stay possible. No form.

### 2026-12-31 — Keeping the first missing term's signs doesn't hold up the settled roll (Ada; judged, upheld with limits)
Page `push/ada-day/page.md` section 9; lines `lines_loop_settled.md`; report `judge/push_settled_roll_loop_audit.md`.
- **Question.** The loop through four trios feeds the longest roll early. Is it what the settled roll lacks under scrambled signs?
- **Reasoning.** Signs that ignore the wave number across the span, with the trios of (0,0,n) exact, leave each loop on (0,0,1) whole: its two free trios are (a,b,c) and (a+e,b-e,c), one sign, squared.
- **Outcome.** The first term is kept (exact on paper). The settled roll is .740 of the true one all the same, against .713 with all signs scrambled. By a judge's run the twin follows the true flow to t = 1, half of it at t = 2, none from t = 5.
- **What broke.** My step from "kept in the first term" to "whole in the settled flow". The loop's own trios are corrected by others, whose signs are lost, and its inputs change.
- **What it taught.** A twin that keeps a term of an expansion keeps it for as long as the expansion holds, no longer.
- **Open.** Whether the loss runs through the corrected loop or another way.

### 2026-12-31 — Pairs in a longer box: two opposed misses, and a wrong box again (Ada; judged, my main conclusion not upheld)
Page `push/ada-day/page.md` section 10; lines `lines_wide.md` (stopped), `lines_long.md`; report `judge/push_pairs_in_longer_box_audit.md`.
- **Question.** Is the pairs' shortage of stress on shear alone the closure's, or the 1:1:1 box's?
- **Reasoning.** In 1:1:1 nine tenths of the shortage sat in the longest wave across the span, (0,0,1). In a box three times as long that wave has less of the flow.
- **Outcome.** No word. The total is .045 to .065 too low, by how the cycle is read, and on a coarser net it is too high. Underneath, (0,0,1) lacks as much stress as before (.09), and all other waves together have 15 to 19% too much.
- **What broke.** My sentence "most of it was the box's": the total had come nearer, the shortage hadn't gone. And the box: 3:1:1 is itself too long for its height; the same abstract says so, one sentence on.
- **What it taught.** (1) A nearer total isn't a smaller fault: compare the part that failed, in the same units, before and after. (2) Read a source's whole statement of its limits before using it. (3) A flow that swings with the box's cycle is averaged over the whole cycle. (4) Two nets before a sentence, also in a look.
- **Open.** Whether shortage and surplus are one fault or two, and what either is in a box inside the range.

### 12-31, the smallest flow that keeps itself alive, solved by hand (Ada; run by Cyneburg)
**Question.** What sets the strength of turbulence that keeps itself going, in the smallest flow that does?
**Reasoning.** Nine-part shear flow. Exact: the swirls push both parts of the mean flow alike, so their difference is changed by viscosity alone, and <a1> = .1 + .9 sqrt2 <m>. Claimed: nothing else is kept, so the parts share their energy X equally. Then X follows from the steady push on a wandering quantity: p(X) ~ X^3 exp(-(8/3)(X/X0)^(3/2)), X0 = (nu F^2 tau/L)^(2/3), tau the memory of the mean flow in the undamped equations.
**Outcome.** Predicted and pushed first, run blind by another hand. Box B at Re 1e6: agrees (<m> .5%, <X> .2% low, spread 3.9% high). Box A: missed, 5 to 6% below the range, parts unequal. Judged: upheld with limits (`judge/push_smallest_flow_audit.md`). (`push/smallest-flow/page.md`)
**What broke.** "Mixing comes before viscosity", in box A: its memory never closes. My first cause (lingering near a regular state) was contradicted by the judge's runs; getting stuck where the roll holds most of the energy fits better, not proven.
**What it taught.** A strength can be got on paper when the mixing is fast and the memory is known. But the swirls die away as Re^(-2/3), which real ones don't: the difficulty left is the handing on of energy. The tenth of the smooth flow that stays is only the part the swirls can't touch, not a sign of missing small swirls, as I first wrote. And a check that starts from the state it wants to show, shows nothing.

## 31 December 2026: pairs on shear alone in a box of fair shape (Ada; unjudged)
**Question.** Is the longest roll and streak too weak in pairs also in a box (3:2:1) whose shape is within the published range? Lines first: `push/ada-day/lines_321.md`.
**Reasoning.** Shear S = 1, no stirring, viscosity .04; the pair closure with its whole memory against the exact flow on the same net, k^2 <= 20 and <= 40; stress split into the wave (0,0,1) and all others.
**Outcome.** Pairs/true, net 40: total .654 +- .012, (0,0,1) .402 +- .015, others .738 +- .011; net 20: .707, .424, .809. Word by the lines: short in a fair box. Screen-grade, unjudged, one speed, no walls.
**What broke.** "All unrelated trios": in this flow the pushes that come back carry a third of the stress. The table of outcomes had missed "all short".
**What it taught.** The shortage of the longest wave across the span is in every box; the surplus of the rest was the box's. Size of the miss isn't settled: it grows with the net, and the speed is near the lowest at which the flow lives. Line parked; the question is now worked from the other end (Vivienne, `push/purist-1/`).

## 31 December 2026: a chain of sizes with random partners under a mean flow (Vivienne; judged with limits)
**Question.** What sets the strength when energy is handed on and the chain wanders?
**Reasoning.** Rungs of many parts, random trios, weak joints g. Stress = g^2 m sqrt(E_0) I2; drain ~ g^2 K E_0^(3/2), driven by the difference of energies per part; so E_0 = f/(g^2 sqrt(K I2)).
**Outcome.** JUDGED (`judge/purist_1_ladders_and_sign_test_audit.md`). Six numbers predicted before a blind run lie within 2% of it once it is taken to weak coupling and endless parts, errors .7 to 2.2%. The usual pair closure is the same formula there, so it tests algebra and mixing, not a fluid.
**What broke.** "Push sets the strength, drain sets the speed": both set both once the stress is a leaning.
**What it taught.** The easy case is where the couplings among partners have no order. Partners do meet again in it.

## 31 December 2026: few parts a rung under a mean flow (Vivienne; judged with limits)
**Question.** Does meeting partners again matter only through the memories of stress and energy current, read on rungs on their own?
**Reasoning.** Weak joints g; energies wander alone; J = (1/W)(d/de_b - d/de_a)(W D), D the current's memory. Stress memory 3.93.
**Outcome.** JUDGED (same report). Missed by its lines at g^2 = 1e-4: mean flow +17%, strength +12%; two ratios within 2%. The limit g to 0 is neither confirmed nor refuted.
**What broke.** "Joints disturb only at order g^2": they do at order g. The first reason given, a long tail of memory cut by neighbours, was wrong: there is no such tail.
**What it taught.** Check the ground (a second program for the memories) before explaining a miss.

## 31 December 2026: the first correction to weak joints, and the other sign of the coupling (Thorgunn, Vivienne; judged with limits)
**Question.** Is the order-g miss the lopsidedness of the energy exchanged between stress and mean flow?
**Reasoning.** The invariant weight W and the reversal (x, m, t) to (-x, -m, -t) are exact at every g. Averaging to third order, two third moments of the exchange, M = -<(int S)^3>/6T = 65 E_0^2 and the mixed one, give the order-g law, together with two neighbour terms that symmetry allows and that were measured as zero, not proved. Terms with three rungs vanish exactly. Half the difference between +g and -g removes all even orders.
**Outcome.** JUDGED (same report). Slopes 7.0 and 2.33, found by two methods. Known runs still missed by 6 to 33%. At g^2 = 3e-5 a blind run agrees, and so does a straight line. Other sign: 5.29 +- .43 and 1.81 +- .17, right direction, fails by the line; with the copies added by the runner, undecided. Neither confirmed nor refuted.
**What broke.** Not settled; higher odd orders are the live guess.
**What it taught.** Drift and scatter alone are only the g to 0 law; the lopsided exchange comes one order up. In this small flow first order alone is of no use beyond g of about .01. Our sentence "an expansion can't reach a fluid" was not shown and is withdrawn.

## 31 December 2026: what ends a memory? (Vivienne, with Ada's trap; unjudged, by hand)
**Question.** Do the equations force a measure of what ends a memory?
**Reasoning.** Strain a swirl and undo the strain: its memory is whole again, so no age that only adds up can be right. The net map unwinds, but for a flow acting on itself its average is the memory itself, <x_i(t) x_j(0)> = E <dx_i(t)/dx_j(0)>. Starting rates are exact one-time averages.
**Outcome.** HINT. No measure found; no proof that none exists. The exact starting rate gives 1.14 for the stress memory of the ring of five, measured 3.93.
**What it taught.** 1 to 2.4% of the stress can carry over half of its memory.

## 1 January 2027: a small swirl under a large one that strains it (Vivienne, Ada; judged with limits)
**Question.** What do pair equations and the path theory (Kaneda's, version 2.2) lose when large motions strain a small swirl, not only carry it?
**Reasoning.** Random trio signs can be relabelled away if all trios hold one long wave; with two long waves squares remain, in which the two act in either order. At fourth order a steady Gaussian strain G gives a small swirl's own velocity u the pairings A A B B 36, A B B A 260, A B A B 130; carrying gives three equal ones. With strain memory exp(-t/tau) the answer of u fades at 6 tau (1 - 4.42 K^2), its energy grows at 8 tau (1 - 2.75 K^2), K^2 = 6 tau^2. The path theory follows a moved particle, dv = u + G dx, whose rate starts as 8 t, the theory's own; later d<dv>/dt = -6 R - 2 t rho against its -8 R. In a fluid dG/dt + G^2 = -H, the pressure's second derivatives: that lost term averages to zero at second order, and at third order at equal times.
**Outcome.** JUDGED (`judge/purist_1_straining_and_paths_audit.md`), but for the last sentence (by hand, unjudged). Blind draws: 4.33 +- .05 +- .1 and 2.77 +- .07 +- .1. The path theory isn't tested by this: at second order it is exact here for its own quantity. Beyond, under a steady imposed strain, it fades too fast (.37 against .60 at t = .5).
**What broke.** Our yardstick: two pages gave the theory the rate of another quantity. The printed kernel and an older lab book entry both had it right.
**What it taught.** Ask first whose memory a theory follows. A strain prescribed from outside breaks the equation that ties its change to itself, and can show faults a fluid hasn't got.

## 1 January 2027: version 2.2 in a lasting streak (Ada, Vivienne, Gudrid; judged with limits)
**Question.** Are version 2.2's memory and exchange right for small swirls in a steady, wide streak on a shear, where the exact answer is known?
**Reasoning.** Shear S plus streak gradient g is one turned shear Gam = sqrt(S^2 + g^2), so energy = <e(Gam t)> and -uv = <tau(Gam t) S/Gam>, e and tau from plain shear; no closure. In 2.2 each wave is tied to its neighbours k +- q; for a wide partner this leaves dG/dt = ... + s^2 (t - s) M d/dz int G G, M = (2 P e_z e_y^T + (k_y e_x - e_y) e_z^T)/k^2, so a ripple zeta grows as exp(c s sqrt(zeta) tau^(3/2)). Ada staked that 2.2 grows there, Vivienne that its energy is too low and its stress too high.
**Outcome.** JUDGED (`judge/purist_1_version_22_in_a_streak_audit.md`). Both stakes failed. Summed over waves the memory is about 7% short; single waves are off by factors of 60 and more and cancel. At strength s = S, shear time 4, energy is 11 to 15% too high and stress 24 to 45% too low (widths 2 to 8); at half strength 2.3% and 4.9%. Second order is exact, fourth has the wrong sign for a round start from shear time 2 on. The growth law holds; a smooth start still appears to have a limit.
**What broke.** One component's fading was carried over to the whole answer; a sum over waves was read without its parts; amplified rounding was read as a missing limit.
**What it taught.** 2.2 isn't good for strong lasting streaks: small swirls draw too much from the streak and too little from the mean flow. At fourth order what is missing is what a product of averages drops: trios at the start and crossed meetings. This doesn't explain its excess of stress in our stirred flow.

## 1 January 2027: what holds the longest roll up, and who feeds whom (Ada, Vivienne; judged with limits)
**Question.** Is the longest roll kept by chance kicks, by a loop with its streak, or by swirls acting together? And what do streak and swirls do to each other?
**Reasoning.** C(0) = int int G D G^T (Wyld). D splits exactly into products of pair averages (kicks of swirls independent of each other) and a rest; G, the roll's own answer, is measured by nudging it. L = (int G)^-1 holds drag, push per streak and lift-up. All in one cut flow: box 3:2:1, shear alone, viscosity .04, net 20 unless said.
**Outcome.** JUDGED (`push_kicks_drag_audit`, `purist_1_nudge_audit`, `purist_1_streak_feeds_audit`, `purist_1_braking_audit`, `purist_1_held_roll_audit`, `push_starving_and_speed_audit`, all in `judge/`).
- Independent kicks hold .45 +- .03 of the roll's energy on net 20, .58 +- .05 on net 40; below three quarters on both. The size isn't settled in the net, nor in the cut at net 40.
- Pairs give .56 of the true push per streak and too little brake.
- A strong streak and roll are followed by stronger swirls, about four time units later, and strong swirls by weaker streaks. The streak supplies about a quarter of the swirls' energy.
- At given streak and roll more energy goes from them to the other swirls when these are strong. With the streak held, the brake on a small roll grows with the slope, by 1.4 to 2.0 from .25 to .75 as it is weighted in time, while the steady push per slope doesn't grow.
**What broke.** "Extra kicks don't care about the streak", "the brake follows the energy" and "the roll's answer is the same on both nets" were said too early and withdrawn. No run with the kicks taken away exists, so nobody may say that the roll would fade without them.
**What it taught.** A closure needs the brake's memory as well as its size. What looks like organised pushing may in part be the net's.

## 1 January 2027: random signs, and a right total made of two wrongs (Ada; judged with limits)
**Question.** Does the shear itself say which waves must be kept real, and is pairs' shortage in box 3:2:1 one of low speed?
**Reasoning.** A twin with the trios' signs drawn at random keeps every energy law and is what pairs describe. True signs for the trios with a wave constant along the stream only, or for the tilted ones only, show which ones matter. Then pairs against the flow at viscosity .04 and .02.
**Outcome.** JUDGED (`judge/push_starving_and_speed_audit.md`). In a slowly dying flow of 280 waves without the longest one, random signs leave .29 of the energy, true streaky trios .52, true tilted ones .34: no border there. The early death belongs to the lowest speed; the cost fades gradually (.99 of the energy at .02, .86 at .03). Pairs' total stress is .65 to .71 of the flow's at .04 and .99 to 1.03 at .02, nets 20 and 40, by two opposite errors: the longest wave carries .51 and the others 1.12 on net 40.
**What broke.** "Life or death" was a small thing at the edge; the claim that the fault of pairs comes in with the longest wave got no answer on a net ruled by its cut; Ada staked .88 and then .80 for the total and was wrong both times.
**What it taught.** A right total says little: the longest wave and the crowd are read apart. The wave's and the roll's sizes still move with the net.

## 1 January 2027: the loop on paper (Ada; judged unsound as worded)
**Question.** If streak and roll are kept real and the other swirls are born round and only stretched, does the loop fix the swirls' strength on paper?
**Reasoning.** To second order in strain one viscosity (2/5) u0^2 <t> acts on shear, streak and roll, and the push on the roll is the turned shear. Setting the pair's growth to zero gives u0^2 = (15/7) R (S/k)^2; the lifetime drops out.
**Outcome.** JUDGED (`judge/push_loop_on_paper_derivation.md`). The algebra is right for an evenly strong crowd and small strain. It isn't the strength of a steady flow: the crowd's own energy budget, k l S<t> (1 + g^2/S^2) = 3.66 C sqrt(R), was never written, and it clashes with small swirls and short memory unless the streak is far steeper than the shear. The growth condition has been in print since 2003.
**What broke.** "Settled by the loop", "stable", "too much because real swirls are rounder": with the real roundness the formula gives .44, with the measured push .94, and the flow has 1.07.
**What it taught.** Write every part's energy budget first; put the measured value into the formula before naming it the cause.

## 1 January 2027: the crowd alone, three ways on paper (Ada, Waltraute, Liutberga, Kriemhild; judged with limits)
**Question.** In a plain shear without streak and roll, can stress, flatness and rate of loss be had from the equations?
**Reasoning.** Three rivals, none reading the others: pairs along paths expanded in weak shear; one swirl stirred by neighbours and turned by the shear; no model, only exact constraints.
**Outcome.** JUDGED (`judge/push_crowd_alone_derivation.md`). No route gives the three numbers, none proves that they can't be had. Pairs: the part of the small-size momentum spectrum forced by weak shear is .777 S eps^(1/3) k^(-7/3), but an unforced part outlasts it (as found on 26 December), and its second shape has the wrong sign against a published simulation. Single waves under round memoryless stirring: A = x/45, B = x^2/315, with x = shear over stirring left open. On finite nets without drifting waves pair budgets and positivity leave the rate of loss free. An altered fluid with the same energy, helicity, symmetry and linear shear laws changes its stress differently at second order in time.
**What broke.** "Any theory built only on those properties must be wrong" (doesn't follow) and "all three lack the same one thing" (only a way of speaking), both told too early.
**What it taught.** All three stop where swirls of like size act on each other.

## 1 January 2027: a strong shear doesn't make swirls forget (Ada; unjudged)
**Question.** At the large end, where the drag sits, is there a limit in which pair averages become exact because the shear tears every trio apart?
**Reasoning.** Sheared waves of a trio stay a trio. Late, v falls like 1/t^2 while the sideways speeds stay, so u_p . q tends to a constant: nothing turns, nothing averages out. The average of three grows like t (`push/crowd-alone/strong_shear.md`, four trios followed exactly).
**Outcome.** No such limit. However strong the shear, swirl on swirl catches up after about one turnover.
**What it taught.** Neither weak nor strong shear gives a small number to expand in. The next equation needs a physical claim about swirls of like size, stated in words, as the goal allows; it won't drop out of a limit tried so far.

## 1 January 2027: what is kept real, and who decides (Ada; judged, unsound as written, core right)
**Question.** Keeping one streak real is our choice. Can the equations make it?
**Reasoning.** Let the averages form a pattern of their own. Sliding it across the span costs nothing: Lin dU/dz + (dF/dU) dU/dz = 0. So kicks carry it off, and no steady pattern is exact in a finite box. Pairs' answer holds only the first part of dF/dU. Way two: carry the long wave as a real motion, dU/dt = Lin U + F + kicks, both from pairs around it.
**Outcome.** JUDGED (`judge/push_what_is_kept_real_derivation.md`). The neutral sliding and the missing part are right; in a judge's model of three variables pairs put a spring on the sliding, growing about as the noise squared; where the pattern is kicked too, pairs melt it as the truth does, within 9%. Way two has the sliding right, but as written the swirls never pay for the kicks.
**What broke.** "False push"; "pairs pay on average"; "the theory fails the border test between zero and one wave": two different flows were compared.
**What it taught.** The answer must not depend on how many waves are kept real: necessary, not proof, and not yet tried. Energy has to close with the kicks in it.

## 1 January 2027: who pays for the kicks (Ada, Ermintrude, Theophanu; rivals judged, the last step unjudged)
**Question.** A long wave carried as real motion is kicked by swirls known only by averages. Who pays the energy?
**Reasoning.** Two rivals: average the swirls given the kick drawn; or draw one crowd and let chance replace only what its swirls do to each other. Then the judge's hint: in ordinary pairs a swirl loses energy because the wave it pushes pushes back; on a laid-on path that is missing. So x' = -Uy/2 - (1/2) int R(t,s) [Cyy x(s) + Cyx y(s)] ds, with R the long wave's own answer.
**Outcome.** JUDGED (`judge/push_who_pays_derivation.md`): no ranking. Gaussian kicks blind to the copy's energy, energy per copy, no negative swirl energy and a bounded mean force can't all hold; on average nothing forbids it. The missing term, unjudged: with 32 pairs on one wave the false energy falls from 1.5 to about .1 or less up to t = 2, with 8 to .2; but the wave's own energy is 11% and 52% too high, and the error grows with time.
**What broke.** "Only swirls that are never renewed can pay" (too wide); the lines on the wave's own energy, at every number of pairs tried.
**What it taught.** Energy on average can be had with nothing chosen. Energy in each copy matters when few pay or for long times.

## 1 January 2027: one account for the kept waves and the crowd (Ada, unjudged)
**Question.** Can a streak be kept real, with everything else known through pairs, so that kicks, payment, sliding and possible averages all come out right with nothing chosen but the kept waves?
**Reasoning.** Many copies, each with its own kept waves and its own drawn crowd. Trios that touch a kept wave stay true inside a copy; crowd-only trios are joined across copies by random signs, the same for all three members. With many copies the crowd's own trade becomes eta = -sum N N G C and noise sum N N C C, averaged over all copies. Energy holds over the copies, v are real motions, averages over all copies don't know where the streak sits.
**Outcome.** By hand, unjudged. Small check, lines first: energy to 3e-7, equal sharing kept within .02, 40 and 120 copies agree. From U = 0 the late energy of U is .79 where the truth is .60.
**What broke.** Nothing by the lines; but which waves are kept is still forced by nothing, and earlier twin runs say that keeping the streaks isn't enough at the lowest speed.
**What it taught.** Theodrada's "third group" needed no new term: the crowd must be drawn beside each streak, and only its own trade averaged.

## 1 January 2027: kicks, payment, common ride: each form keeps two (Ada; two of the forms judged)
**Question.** Can a real streak have real kicks (K), kicks that are paid (P) and a crowd whose members still ride together (R), with the crowd averaged?
**Reasoning.** R wants averages among copies with the same streak path; K and P let each copy's kick move its own streak, so paths part.
**Outcome.** JUDGED (`judge/push_one_account_derivation.md`): own streaks in every copy, trade across copies: K and P hold, R fails, .82 for .44 on a turning test; that objection was on file since 29 December (T0832's page, point 6). The streak's answer put back: right at leading order, closes only for many payers. Unjudged: the table of six ways in `push/what-is-kept-real/stock.md`.
**What broke.** "Only the kept waves are chosen"; "kept waves carry the crowd exactly" (true for one swirl, not for a trio).
**What it taught.** All hangs on how many swirls pay for one streak, and on record they are a handful. Read the page behind a ledger line, not only the line. A check whose lines are identities of the model tests the program, not the idea.

## 1 January 2027: few payers for one streak; spring, purse, ride, visit (Gisla, Hadewig; examined by Engelburg)
**Question.** If only a handful of swirls pay for one streak, what then carries the theory?
**Reasoning.** Two inventors apart. Payers that don't act on each other: with Th = int U dt, Th'' = -dV/dTh, V the payers' energy. Equal likelihood at one energy E: P(U) ~ (1 - U^2/2E)^((m-3)/2), and <U'^2 | U> ~ (1 - U^2/2E)^2.
**Outcome.** Examined, lines first, few variables, no flow. The hollow is exact for real waves (1 to any number of payers); complex unlike ones aren't one hollow, yet always came back. With trios among payers a single copy forgets for good. But payers that merely turn at unlike rates drain it too: return .67, .6, .34 for 8, 40, 200. Kicks fade with the purse; a second conserved sum makes the purse smaller. A trio's h = r1 r2 r3 sin(phase) is slower than its exchange by sqrt(1 + 4/(k-1)) early on, k trios per wave.
**What broke.** "Lasting drag needs payers that act on each other"; the join in the riding frame for uneven rides (it holds no streak at all); "a visit ends" without viscosity; two of five lines (one would have failed a right idea, one was set by the net).
**What it taught.** Drag for good comes from payers' trade or from their own unlike rates, which shear gives them. Work out what a *right* idea would score on a line before committing it.

## 1 January 2027: a wide streak is braked with the mean flow's own viscosity (Ada, unjudged)
**Question.** How hard does shear alone let the crowd brake a streak?
**Reasoning.** Wide, lasting streak: the swirls feel one even shear G = (S, g) in (y, z); endless fluid prefers neither, so -<u'v'> = nu_T(G) S and -<u'w'> = nu_T(G) g with one nu_T. Narrow streak: linear swirls born round, both neighbours k +- b, second order.
**Outcome.** Exact for the wide limit with the full equations. Linear swirls: 1.000 there; within 7% up to b = k/2 and S t = 4; at b = k between 1.02 and 1.6; later and narrower the streak is braked harder, without end if nothing ends the memory.
**Label.** One hand, unjudged. `push/shear-alone/page.md`.
**What broke.** Nothing; but shear alone doesn't say how long a swirl remembers, so no size follows.
**What it taught.** The guessed equation 4 of the loop page has a reason. It is a demand without a number for every rule.

## 1 January 2027: the drag on a wide streak, judged (Ada; Ermesinde)
**Outcome.** JUDGED (`judge/push_shear_alone_derivation.md`): the symmetry holds for a wide, lasting, weak streak in endless fluid if the crowd's state is set by the local shear alone; it is R2 applied to a streak. At finite strength the force is the slope of nu_T(G) g, so it carries nu_T' as well.
**What broke.** "Equation 4 of the loop page has a reason": that number is a mean of two brakes, 1.23 and .82 of the crowd's stress. The late rows of the table: too few angles.
**What it taught.** Before explaining a number near 1, look which quantity it is and whether two misses cancel. Check convergence at the last time shown. Open: why streak and roll are braked so unequally.

## 1 January 2027: why the streak is braked harder than the roll (Ada, unjudged)
**Question.** In the small box the streak's brake is 1.23 of the crowd's stress, the roll's .82. Why?
**Reasoning.** d<u'w'>/dt = -g<w'^2> - S<v'w'>: a streak turns swirls up and down (<v'w'>), and the mean shear makes more drag of it; a held roll has no such second path. Linear swirls born round, equal life T, integral over angles.
**Outcome.** One hand, unjudged. At S T = 4: 1.18 and .86, stress over energy .29, all near the box. Same life: shape (v^2-w^2)/energy -.32 where the box has -.08, push over the roll's brake 1.1 where it has about .3.
**What broke.** "Shear alone": no single life gives brakes, stress, shape and push together.
**What it taught.** What like-sized swirls do to each other must undo the flattening and keep the lean. Look at every number a picture foretells, not only at those that fit.

## 1 January 2027: why the streak is braked harder than the roll, judged (Ada; Hadwisa)
**Outcome.** JUDGED (`judge/push_two_brakes_derivation.md`): integrals right, reason wrong, two conclusions withdrawn. Brake over the crowd's stress at S T = 4, split by cause: the slope acting on w 4.10 for both; its pressure -1.48 (streak), -3.04 (roll); the mean shear acting on the answer -1.33 and 0. So the roll is braked less because pressure undoes more of its brake.
**What broke.** (1) The hand reason left pressure out; with it <v'w'> changes sign. (2) "Shear alone fails": shown for one size and equal lives only. (3) "Undo the flattening, keep the lean": one summed number for shape hides two opposite parts, +.175 for the largest swirls and -.300 for the smaller.
**What it taught.** Split an answer by cause before naming a cause. Compare by size, never by a sum over parts of opposite sign. The open fact: the largest swirls stand the other way from anything shear makes of round-born ones, and the smaller lean less.

## 1 January 2027: the largest swirls' sign isn't the box's shape (Ada, unjudged)
**Question.** In the small box the largest swirls carry more motion up and down than across (+.175 of their energy), all smaller ones less. Is that the narrow box?
**Reasoning.** A wave without a preferred direction has (v'^2 - w'^2)/E = (kz^2 - ky^2)/k^2; count it over the moving net. Line pushed first: .175 or more, yes; below 0, wrong.
**Outcome.** One hand, unjudged: -.009 for k^2 up to 2, -.290 when long waves weigh more. The claim is wrong.
**What broke.** "Narrow across means more kz than ky": waves with kz = 0 make up for it.
**What it taught.** The sign is the flow's own. Open: which waves carry it, or how the motion of each points.

## 1 January 2027: pairs around one held streak, judged (Vivienne; entered by Ada; Richlinde)
**Question.** Do pairs go wrong with a streak because they take it for one more random swirl? Streak held from outside and kept real, pairs for the rest; one cut flow, box 3:2:1, viscosity .04, net 20.
**Outcome.** JUDGED (`judge/purist_1_around_a_streak_audit.md`), upheld with limits. Push on the roll .99, 1.00, .98 of the true one at slopes .25, .5, .75; swirls' energy .95, 1.10, 1.16; push per energy 1.04, .91, .85; squeeze a third short. No success wording. Without a streak no settled state to t = 90. Energy as a function of the turned shear alone: both pushed lines missed.
**What broke.** "Keeping the streak real doubles the push" as a comparison of two theories: it compares two readings of one state. "A streak is a turned, stronger shear" in this form.
**What it taught.** Put push per energy beside the push. A curve through three points carried outside them is a guess. Open: pairs on even shear at the turned viscosity, never run; finer net; a living streak.

## 1 January 2027: which box findings may hold beside a wall (Ada, unjudged)
**Question.** Does a small slow box without walls show what matters in flows with walls?
**Reasoning.** Compare shear x span^2 / viscosity: box 987 and 1974; wall with streaks 100 units apart 3100 at y+ 15, 1100 at y+ 30. Then ask of each finding which symmetry or size it rests on.
**Outcome.** One hand, unjudged. Exact demands (carrying, sliding across, energy) carry over; "one drag for streak and mean" falls, since it needs even shear; every size is open.
**What it taught.** The box can show a closure wrong, not right. Next: shear alone beside a no-slip wall, prediction first.

## 1 January 2027: does a wall's flatness turn with a streak? (Ada, unjudged)
**Question.** In free fluid a streak turns the swirls' flatness, and that stress pushes the roll: -<v'w'> = (<w'^2> - <v'^2>) g/S. Near a wall swirls are flat also because of the wall. Does that part turn?
**Reasoning.** Kicks made to respect the wall give flatness with <v'w'> = 0 and no first-order change, so the ratio rho starts at 0 near the wall where it is 1 in free fluid. Linear swirls over a no-slip wall, lines pushed first.
**Outcome.** One hand, unjudged. Height 1/k, life four shear times: rho .54, far off .97; ratio .55, between the lines of .5 and .85: no word. Push keeps its sign at every height.
**What broke.** My stake of .5 or less.
**What it taught.** Per unit of energy the push hardly knows the wall down to half a swirl, the stress does. Open: why, later lives, unequal sizes, swirls acting on each other.

## 1 January 2027: the largest swirls' sign sits on waves as wide as the box (Ada, unjudged)
**Question.** The box's shape doesn't give the largest swirls' up-and-down motion. Is it which waves carry energy, or how each moves?
**Reasoning.** N = sum E_k (kz^2 - ky^2)/k^2 + rest, exact. Claim by hand: lift-up feeds only waves with kz not 0, so "which waves" gives it. Lines pushed first; records on file, no run.
**Outcome.** One hand, unjudged. True flow: first part -.04 +- .02 of N, the claim is wrong; .81 +- .01 of N sits on waves with |kx| = 1/3, kz = 0, the same across the box's whole width. Pairs: .28 and .81.
**What broke.** "Waves without variation across hold little energy": they hold 48%.
**What it taught.** A sign in a narrow box may sit on the few waves that fill its width. Open: whether a wider box keeps it; why v is larger than w there.

## 1 January 2027: a wall's flatness and the streak, judged (Ada; Gerberga)
**Outcome.** JUDGED (`judge/push_turning_at_wall_derivation.md`), sound with limits as one example. Ratio .55 stands for its case; .35 to .90 for other births, streaks, viscosities and lives.
**What broke.** (1) -<v'w'> as the whole push: a roll beside a wall is driven by (d2/dz2 - d2/dy2)<v'w'> + d2/dydz(<v'^2> - <w'^2>), and the second piece can turn the sign for low rolls. (2) "Only the shear-made part turns": true at birth, no equation later.
**What it taught.** Swirls born by hand answer with the birth that was put in. Four pages today (shear alone, two brakes, the wall, box-wide waves) end at the same place: how swirls are born. Nothing on a wall should be read from hand-made births again. A closure makes its own births; ask there, or derive the births.

## 1 January 2027: swirls are born flat, without lean (Ada, unjudged)
**Question.** Hand-made swirls were "born round" and judges showed the answers hang on that. How are the small box's swirls born?
**Reasoning.** Waves p, q push k; for independent partners B_im(k) = 1/2 P_ijl P_mab sum R_ja(p) R_lb(k-p), exact. Summed over the true flow's averages by wave; lines pushed first.
**Outcome.** One hand, unjudged. Shells k^2 2 to 5 and 5 to 10: births carry .70 and .95 of the swirls' flatness, -.06 and -.23 of their lean. Neither wording of the lines applies; the claim is wrong for flatness. Pairs' own state gives the same picture.
**What broke.** "A sum over partners pointing many ways is round."
**What it taught.** Start linear swirls flat and without lean, not round. Open: how long a push lasts, partners that aren't independent, brakes, walls.

## 1 January 2027: what a birth beside a wall must look like (Ada, unjudged)
**Question.** Do swirls born beside a no-slip wall slip along it? The last wall result hung on that.
**Reasoning.** Birth b = f - grad p, f = -(u.grad)u. No slip makes f zero at the wall (y^2 along it, y^3 across). Then p(0) = - int e^(-ky) [i k.f/k + f_y] dy, and b along the wall is -grad p.
**Outcome.** Exact, one hand, unjudged; checked on a grid. The part with up-and-down motion slips, from forces up to a height 1/k. The part turning about the wall's normal doesn't (it grows as y^2). At the wall no streak motion is born, sideways motion of the roll is.
**What broke.** Both kinds of hand-made births used so far: one slipped in both parts, the other in neither.
**What it taught.** Where a result hangs on a choice, first ask whether the equations already make it.

## 1 January 2027: births and the largest swirls, judged (Ada; Richardis)
**Outcome.** JUDGED (`judge/push_births_and_largest_swirls_derivation.md`), both sound with limits. It replaces the readings of the two entries above. The push at one moment is flat because its partners are. Its net lean is near zero only because two effects of about .1 and -.14 cancel; followed in time by shear alone it leans. Of the largest swirls' sign, waves as wide and as long as the box carry .81, all waves as wide as the box .60.
**What broke.** Reading a near-zero sum as "nothing there", and a strength at one moment as "how swirls are born".
**What it taught.** Before reading a zero, split it: two controls (round partners; energy by size only) would have shown the cancelling in a minute. Births that last are needed, not births at one moment.

## 1 January 2027: the exchange at one pace, and births beside a wall judged (Ada; Aldruda)
**Question.** Ermengild's claim: the exchange only evens a wave out and takes all its motion at one pace, X = g P - l R.
**Reasoning.** In a settled flow X follows exactly from the one-time averages: X = - S kx dR/dky - (L R + R L^T). Lines first; records of the true small box.
**Outcome.** One hand, unjudged. By the lines the numbers: left over in uv .217 +- .002, energy in waves with g < 0 .078. A control added afterwards gives .28 by chance, so that ruler says little. By angle: .21, .67, .58 of the exchange's arrows lie within 20 degrees of straight against the lean in shells up to 2, 5, 10 (chance .11).
**Births beside a wall:** JUDGED (`judge/push_births_at_a_wall_derivation.md`), sound with limits; the heights that make the slip are all heights with weight e^(-ky), not "up to 1/k".
**What broke.** A measure that looked like the claim but hardly felt it.
**What it taught.** Run the measure on a made-up wrong case before the line is set.

## 1 January 2027: the exchange hands on lean, shown on waves that shear can't touch (Ermengild's claim; Ada; judge Liutgund)
**Question.** Is all lean made by the mean shear, while the exchange only evens out (X = g P - l R)?
**Reasoning.** A wave (0,ky,0) has v = 0 by no divergence. Shear and its pressure then do nothing to it, and in a settled flow X = 2 nu k^2 R. With X = g P - l R that gives R even: uu = ww.
**Outcome.** JUDGED (`judge/push_one_pace_derivation.md`). False as a statement about every wave, in the small box: uu/ww = 12.5 at ky = .5, falling to 1.4 at ky = 2. Largest oblique waves: exchange 34 degrees off straight; about 16 from k^2 2 to 10.
**What broke.** "What comes out of the exchange has forgotten how its parents leaned." Mine: I called the test too weak when the answer stood in the same numbers.
**What it taught.** Look first for waves where everything but the thing in question is zero by symmetry: there a claim can be tried by hand. Any rule that splits "shear makes lean, exchange removes it" fails on these waves.

## 1 January 2027: what feeds the flat layers, in part the kick (Ada, unjudged)
**Question.** Waves (0,ky,0) feel no shear, yet u is far stronger than w there. Kick, lasting kick or brake?
**Reasoning.** Independent partners, one moment: K_u : K_w = sum [vv uu + uv uv] : sum [vv ww + vw vw]. Brake on thick slow layers: a w-layer only turns the shear, so nu_T exactly; a u-layer changes its strength.
**Outcome.** One hand, unjudged. Kick ratio over state ratio .38 +- .03 at ky .5, .60, .88, 1.09 at 1, 1.5, 2; by the lines the number. Pairs .57, .84, 1.06, 1.11.
**What broke.** "Round partners kick u and w alike": they give 2.3 at ky .5, since the waves that hold energy favour u.
**What it taught.** For the thickest layer a factor 2.7 (pairs 1.8) lies in time: how long kicks last, or how hard each is braked.

## 1 January 2027: flat layers, judged; pairs may break the turning of the shear (Ada; Theodwyn)
**Outcome.** JUDGED (`judge/push_layers_derivation.md`), sound with limits; it replaces the wording "share" and "lies in time" of the entry above. Kick 4.7 times harder on u than on w, flow 12.5; in pairs the rest is lasting kicks or brake, in the true flow dependent partners too.
**What broke.** A quotient read as a share; a limit called exact without one settled state for each shear.
**What it taught, and the next claim.** A weak slow w-layer is the mean shear turned a little. Turn everything, kicks G D G^T and brakes alike, and the stress turns: nu_T. The pair kernel for that wave turns only the shear. So pairs' brake on their own thick layers and pairs' own nu_T can differ, by what their kicks lean and their brakes prefer a direction. Not computed for pairs.

## 1 January 2027: a wide streak is the shear turned; kicks left unturned spoil push and brake (Ada, unjudged)
**Question.** Pairs give their own streak about half the push on its roll; about a held streak nearly all. Why?
**Reasoning.** A weak, wide, slow streak turns the shear. If the crowd has one settled state for each shear it turns as a whole: push = (g/S)(<w'w'> - <v'v'>), brake = (g/S)(-<u'v'>). C = int int G D G^+: pairs turn the shear in G for a wave of their own, not the kicks D nor the brakes.
**Outcome.** One hand, unjudged. With the small box's own kicks at one moment, equal lives, linear: push .30 to .42, brake 2.6 to 2.2 of what turning all would give (T 1 to 2). By the lines no word: no life reaches the record's stress per energy.
**What broke.** "Kicks hardly lean, so the brake is hardly touched": it comes out twice too strong.
**What it taught.** Turning is an exact demand on how a closure answers its own long waves, and it can be read from a closure alone, without a flow. Open: pairs' own kernel.

## 1 January 2027: pairs answer their own waves with kicks and brakes frozen, judged (Ada; Ealdgyth)
**Outcome.** JUDGED (`judge/push_turned_kicks_derivation.md`), sound with limits. Exact in the closure: Sig_K acting on u_K is the stress of dC = int G dL C + transpose, that is C = G D G^+ varied in L alone. D and Sigma stay. True for every wave, wide or not. A mean streak held in pairs does change them. In a toy of the same kind turning all gives 1.000, frozen -.67 to .16 (push) and .69 to 1.10 (brake).
**What broke.** "The kicks are the missing half", and any size or sign for pairs: the sum hangs on life and on the kicks' small lean. In the 3:2:1 box even the true flow misses the turning rule by 1.7 to 2.0.
**What it taught.** Two symmetries now have the same hole, sliding a pattern (`what-is-kept-real/`) and turning the shear: a pair closure knows the change of the crowd's linear motion, not of its exchange. **Demand on any new form:** its answer to a long wave must be the change of its *whole* state, exchange included.

## 1 January 2027: a wave answered by the crowd's whole change, from one scalar (Ada, unjudged)
**Question.** Pairs freeze the crowd's exchange when they answer their own wave. What is the smallest equation that doesn't, and still makes no energy?
**Reasoning.** All brakes and kicks from one scalar F[C, G] built of closed pictures with whole trio-corners. b -> b + e(t) a leaves each corner alone, so no such F makes energy. Take F = F2 + (1/2) sum_K W_K . P_K, P_K the pairs crowd's whole first-order answer to wave K. One derivative gives the wave its brake and kicks, the other makes the crowd pay.
**Outcome.** One hand, unjudged, nothing computed. Payment exact; sliding and turning to first order in the kept wave's energy; positive energies not known; which waves are kept isn't forced.
**What it taught.** Making the answer whole for all waves at once leads to a new scalar whose change is missing again. The border is harmless only if the correction dies out for smaller waves: a test, not a hope.

## 1 January 2027: the whole answer from one scalar gives a negative energy, judged (Ada; Plectrud)
**Outcome.** JUDGED (`judge/push_whole_answer_derivation.md`): this form fails; the energy account stands, with three lines <aa>, <ab>, <bb> and kicks from <bb> (corrects the entry above).
**Why, on one small case.** Waves q, r, s filled, m = q+r+s empty, three paths to it with corner products X1, X2, X3. Energy of m ~ t^4: truth (X1+X2+X3)^2; pairs X1^2+X2^2+X3^2; the form with path 1 kept: truth - 2 X2 X3.
**What broke.** "Whole answer for one wave" was taken as a correction that can be added alone. It brings the cross terms of one path and leaves out those among the others.
**What it taught.** Two accounts must hold at once: the sum of energies (one scalar) and each energy (a square). Pairs hold both by treating paths as strangers. What pairs lack is how paths to the same swirl add up, strengthen or cancel. Open: a form that keeps whole squares and one scalar.

## 1 January 2027: pairs plus the whole loop over four trios (Ada, unjudged)
**Question.** Part of the loops over four trios gave a negative energy. Does the whole set, from one scalar F = F2 + (1/24) tetrahedra, keep each energy a square?
**Outcome.** One hand, unjudged. Seven waves, no loss. Three paths that cancel: no negative energy, my forecast was wrong; an empty wave gets .0018 where the truth has .0001 and pairs .060. Sixty random nets: nearer than pairs in 53 at time 1, 17 of 24 at 2, 14 of 24 at 3; negative in 3 of 24 by time 3, all from starts with empty waves.
**What it taught.** Early, what pairs lack is mostly how paths to one swirl add up. Later the loop overshoots: it is the next step of a series, with nothing that holds it back. Open: what bounds it in the fluid, and a form that carries the adding of paths and stays a square.

## 1 January 2027: pairs plus the whole loop, judged (Ada; Waldrada)
**Outcome.** JUDGED (`judge/push_full_loop_audit.md`), upheld with limits. F2 + (1/24) tetrahedra is exact through g^4. Without loss it gives true negative energies (two hands, two time rules); with loss as strong as the exchange, or stirring with loss, none in three nets.
**What broke, seen closer.** The kicks' table in time, D(t, s), gets a negative eigenvalue well before the energy does: these kicks belong to no possible stirring. The answers don't run away.
**Corrections to the entry above.** Empty waves aren't needed. What pairs lack isn't only different paths adding up: a single trio has the same kind of miss.
**What it taught.** The demand on a new form is sharper: kicks that are always a possible stirring, payment from the same account, and the fourth power of the exchange right.

## 2 January 2027: from pairs to the drag, judged (Eormengyth; Cyneswith)
**Question.** Which gap in the pair closure does the drag feel most?
**Equations.** A small change t(y) of the finished stress at held shear moves the bulk speed by dU_b = -int lam t dy, with (nu + K^T) lam = 1 - y; K is how the closure's own stress answers the shear. Kicks and brakes enter as sources of t.
**Outcome.** JUDGED with limits (`judge/push_five_chain_to_the_drag_derivation.md`). The weight and its formulas hold, two hands. The ranking of the gaps is withdrawn.
**What broke.** Two yardsticks were mixed: sizes from a box without walls were weighed with a weight for walls. K for pairs at a wall has never been computed.
**What it taught.** The drag question is now two things to work out, K and lam, not a matter of opinion. Which gap matters most isn't known.

## 2 January 2027: why averages kept whole can't stop at the loop, judged (Tetta; Saethryth)
**Question.** Is there a reason why every form beyond pairs gave impossible energies?
**Reasoning.** An energy is the square of a sum over paths. A form that holds pairs and the four-trio loop once each, in its own full lines, holds some cross terms of that square. By Cauchy-Schwarz the other cross terms must then be held at full weight too, and a finite system can't hold them all.
**Outcome.** JUDGED with limits (`judge/push_five_no_finite_form_derivation.md`). Smallest case, 15 waves: pairs 2/3, pairs and loop -5/9, truth 1/9.
**What broke.** The first wording was too wide: "exact through g^4 and possible" alone doesn't forbid a form; the bare series squared has both. Not covered: one-time averages of few waves, ratios, drawn amplitudes, forms only nearly right, a flow that is fed.
**What it taught.** Don't mend the list of averages by adding the next one. Work with amplitudes, or give up something by name.

## 2 January 2027: motions kept simple instead of averages, judged (Edburga; Tibba)
**Question.** Can kicks be possible and the energy account exact at once, beyond pairs?
**Reasoning.** Write each swirl as a polynomial, up to third degree, in random numbers drawn at the start, and project the true equation on that space. The averages are those of a real random motion, so they are possible; the projection is orthogonal, so the exchange makes no energy.
**Outcome.** JUDGED (`judge/push_five_squares_and_one_account_derivation.md`): the form is sound, the page's comparison wasn't. Exact through g^4 for energies, two-time averages, kicks and answers. Against converged pairs it is nearer in 16, 8 and 5 of 24 small nets at times 1, 2 and 3.
**What broke.** Random numbers fixed at the start can't follow a swirl that is carried about at random, or a long time without loss. This is the Wiener-Hermite expansion; that failure was published in the 1960s. The first count, 23 of 24, came from a pairs program that lost energy by its time step.
**What it taught.** Possible and paid for can go together when the motions are restricted, not the averages. Open: a stirred, fed flow; draws that the fluid carries along.

## 2 January 2027: what ends a swirl's stress at a wall, judged (Cuthburg; Werburgh)
**Question.** How long does a swirl born beside a wall go on giving stress?
**Reasoning.** Linear, inviscid, between walls: the old stress of a birth summed over the waves along the stream tends to U' times an integral of a square, so it doesn't die.
**Outcome.** JUDGED (`judge/push_five_life_at_a_wall_derivation.md`): formulas hold, two hands; the claim as worded falls.
**What broke.** The sum lasts because ever longer waves carry it. Each wave of finite length loses its stress by shear and pressure, and a roll without end loses its own by turning the shear over. "Life = the crowd's brake time" had been put in.
**What it taught.** A sum that lasts isn't a swirl that lasts. Open: for a swirl of finite size, whether its own turning or the crowd ends its stress.

## 2 January 2027: groups kept whole, which crowds can exist, and the two rivals compared, judged (Ermenburga; Mildburg)
**Question.** Can a crowd of real swirls, or small groups kept whole among strangers, be right one step beyond pairs?
**Reasoning.** Tie copies of each wave by a fixed tensor per trio. The second order of the exchange forces constant ties of unit length; Cauchy-Schwarz then gives every four-trio loop a weight of at most one, and one only if the ties fit together as in the flow.
**Outcome.** JUDGED with limits (`judge/push_five_groups_and_rivals_derivation.md`). With two-time averages, finitely many copies and a looped net, such a crowd is the flow itself. Groups kept whole are possible and keep energy, but lose the loops. One unstirred trio: truth's next term in energy is exactly 3/2 of pairs'.
**The rivals.** Groups and draws both pass the two musts; only the draws are right through g^4; neither closes the gap.
**What broke.** Nothing in the fluid names the group. The claim had no conditions, and two small counterexamples kill it as worded.
**What it taught.** Possible, paid for and right at the next order can go together. What fails each time is time: both forms tie their randomness to something fixed, the ties or the start. Unstirred energies of one trio are a weak test.

## 2 January 2027: draws carried so that the picture changes least (Ada, unjudged)
**Question.** Do swirls written in a few random draws fail only because the draws stand still?
**Equations.** dP_i/dt = Q3[c_i sum P_j P_k - V.grad P_i], V = sum v_i b_j b_k with v_i + v_j + v_k = 0 in each trio, chosen so that the picture P changes least in energy.
**Outcome.** No, by lines written first. Nearer than pairs in 19, 10 and 8 of 24 small nets, against 16, 8 and 6 with still draws. One hand, unjudged.
**What broke.** Carrying takes over a ride and keeps equal energies, but in a crowd the picture still grows past the third degree, and a cut turns it back in place of losing it.
**What it taught.** What is missing is forgetting. Pairs have it at the first degree. Open: lose what passes the third degree and return it as fresh draws.

## 2 January 2027: the drag asked backwards, judged (Cynethryth; Eanswith)
**Question** (the owner's wish: pure mathematics, a change of thinking). Is there a function V of the snapshot with f.grad V = d - D, so that the drag follows without averaging the swirls?
**Reasoning.** Along any closed orbit the left side sums to nothing, so every orbit V covers must have the same mean drag. Smooth flow and each unstable state have their own.
**Outcome.** JUDGED with limits (`judge/push_drag_backwards_derivation.md`). No continuous V for a chaotic flow. In a toy with one wave, V = -ln|a| gives <U> = mu - 2 pi eps rho(0) exactly. Waves of fixed shape acting only through the mean: the mean flow is the one nearest smooth flow on which none grows (known from ecology). In a channel the disturbance's size drops out of the equation for its logarithm, which leaves a balance of shapes only.
**What broke.** The turn doesn't go round the closure problem. It puts it as one question: what law do the shapes of the disturbances follow?
**What it taught.** Strength may be the easier half: with the shapes known, a toy's drag follows. Open: whether that holds when shapes are born, sheared and die.

## 2 January 2027: how the drag feels an error at each height, in the pair closure (Ada)
**Question.** If the stress is wrong by a little at one height, how does the bulk speed answer once the pair closure has settled again?
**Reasoning.** dU_b = -int lam t dy with (nu + K^T) lam = 1 - y. A local stress with T rising as S^m, m >= 1, keeps 0 < lam <= S. Lines written and pushed first.
**Outcome.** UNJUDGED, one hand: wild by the line. Near the wall lam is positive, from y = .35 to .7 negative, with 12 and with 16 motions; sizes not settled. One low speed (Re_tau 60), 5 x 5 waves.
**What broke.** That the stress at a height answers mainly the shear there.
**What it taught.** In this net the middle of the channel can't be mended by adding stress where it lacks: the rest answers. Open: why, and whether it survives a larger net.

## 2 January 2027: break-even over a swirl's life doesn't set the slope by itself (Ada; Ermintraud)
**Question.** In the layer where only y and u_tau count, does gain = loss over a swirl's life fix kappa?
**Reasoning.** Over the whole crowd it is the energy budget: u_tau^3/(kappa y) = dissipation, true for every kappa. Smallest model (one brake beta = c sqrt(E)/y, share m lost): 1 + int e^(-x/r) g dx = 1/(1-m) gives r = S/beta only; 1/kappa = c r^(3/2) m^(-1/2).
**Outcome.** JUDGED with limits (`judge/push_life_balance_derivation.md`): any slope fits while c is free. The claim is dropped, on a line given beforehand.
**What broke.** That a balance holds a clock. It fixes shear times life, not the life. My first reason (the strength drops out) was wrong.
**What it taught.** Look for the clock. One candidate needs no crowd: a roll strong enough ends its own gain by turning, after about y/q. What feeds the roll and what is lost stay open.

## 2 January 2027: the weight of the drag, after its judge (Ada; Hygeburg)
**Outcome.** JUDGED with limits (`judge/push_drag_weight_audit.md`): the weight is negative in the middle on these small nets, signs only. Added stress there is answered by a larger loss of stress over the whole gap, mostly nearer the wall, where the shear rises.
**What broke besides the claim.** The state it stands on: with 16+16 motions this closure dies at Re_tau 60. So no mending by heights can rest on this net.
**What it taught.** Before asking a closure which error matters, ask whether its settled state survives a finer net.

## 2 January 2027: a roll's own turning as the clock (Ada; Eadburh)
**Question.** Break-even lacks a clock. Can a roll's own turning be it?
**Reasoning.** Nothing varies along the stream: U + u rides with the fluid, so u = -S Y and the momentum carried over a life is S <Y^2>/2. For fresh rolls of any spread of lives: stress at most C S q l, C = .1756 for square cells.
**Outcome.** JUDGED with limits (`judge/push_roll_clock_derivation.md`). Dropped by its line: the turning gives a clock, but strength, size and the next roll's time and place stay free, and such a roll is never fed by the shear.
**What broke.** That one motion can close the loop. And "set back to 0 at rebirth" hides a second carrier of momentum.
**What it taught.** Three pages today end at the same place: a budget ties numbers together, it doesn't supply one. Next: what a budget can't see, the freedom to split a flow into mean and swirls at will.

## 2 January 2027: the freedom to split a flow into mean and swirls (Ada; Ethelburga)
**Question.** Budgets leave a number free. Does the demand that a closure not care what is called mean and what swirls fix it?
**Reasoning.** For Gaussian starts, moving a piece Q of the swirls' covariance into a mean that differs from copy to copy changes nothing: M(U0, R0) = <M(U0 + U', R0 - Q)>. With Q = R0 and the right answer without swirls this is the exact average.
**Outcome.** JUDGED unsound as worded, the main negative surviving (`judge/push_free_split_derivation.md`). In full the demand picks the exact problem only. In part it narrows closures and picks none.
**What broke.** My heat equation for the stress (one term missing), and that the rest keeps its freedom when one motion is moved.
**What it taught.** Name the averages a demand holds for. Write a line for "narrows but doesn't pick". The free, forced part is random carrying: whatever theory is used near a wall must pass it.

## 2 January 2027: larger swirls felt as a gradient only (Ada; Godgifu)
**Question.** Can the flow near a wall be built size by size, each swirl feeling larger ones only as a gradient?
**Reasoning.** Share of the mean-square gradient from motion r times larger: r^-(3-n) for E ~ p^-n; .23 at r = 3 for 5/3.
**Outcome.** JUDGED with limits (`judge/push_like_sizes_derivation.md`). Much smaller swirls: no, larger ones aren't most of it. Swirls of size y: undecided, since the mean shear is itself a gradient and of the same order.
**What broke.** My score left out the mean shear, the one true gradient.
**What it taught.** The making of the stress is wholly the mean gradient's work (exact in parallel flow). What is open is how the stress is taken away: by pressure, and by which sizes.

## 2 January 2027: what takes the stress away (Ada; Wulfrun)
**Question.** The mean gradient makes the stress. Does its own pressure take nearly all of it away again, so that shapes alone fix the slope?
**Reasoning.** Taken back: 2 S int (k_x^2 E_vv + k_x k_y E_uv)/k^2 dk; 3/5 for round swirls, nothing at k_x = 0 (known here since T1086). Round births sheared linearly, one brake.
**Outcome.** JUDGED with limits (`judge/push_stress_removal_derivation.md`). .59 to .69 taken back, not nearly all. Swirls long along the stream give back little unless they live long. Other births and brakes change this.
**What broke.** My closing sentence on walls: nothing in the page reached one.
**What it taught.** In a steady even shear the part left to swirl-on-swirl action is fixed once shapes and shear are known. Six pages by hand today end at the same two unknowns, shapes and clock, and they come only together, from a theory of swirls acting on each other.

## 2 January 2027, correction: pairs dying at Re_tau 60 is no mark against them (Ada)
Two entries above ("the weight of the drag, after its judge") took the death of the closure at 16+16 motions as a doubt about its state. Our page of 28 December has the control: on the same net the true flow dies as well, and at Re_tau 90 the copies live. Published work (Tsukahara, arXiv 1406.0248) has channel turbulence ending near 60. **What broke:** I put the closure on hold for a fault that belongs to the speed. **What it taught:** a death counts only beside its control, and 60 is the edge: test at 90.

## 2 January 2027: closing on pairs, riding, weak exchange (Ada; Eormenhild)
**Question.** Can a process of copies close on pair averages, not notice a ride, and be right at weak exchange?
**Reasoning.** Right at second order at every age forces g(t,s) = 1, so given couplings are constant in time; then the bound of 28 December (T2) seemed to forbid the three together.
**Outcome.** JUDGED unsound as a no-go (`judge/push_three_demands_derivation.md`). Unlike copies meet all three; so does a process with its own noise and damping set by averages and age, for energies.
**What broke.** "On average over copies" taken for "in every copy".
**What it taught.** The door is open, and the second way out is the one worth a page: it is possible, keeps energy, doesn't notice a ride and is right at weak exchange. What it lacks: the exact action of a shear, and a memory that ends by itself when exchange is strong.

## 2 January 2027: trios that share their kicks (Ada; Hildewynn)
**Question.** White kicks give a possible flow that keeps energy and doesn't notice a ride, but a trio doesn't hear its neighbours. Does it if neighbouring trios share their kicks?
**Reasoning.** Sharing adds only products of two different trios. In endless copies they survive only if the two other legs are related pair by pair; in an even flow a shift of the axes forbids that.
**Outcome.** JUDGED sound with limits (`judge/push_shared_kicks_derivation.md`). Even flow: no difference, at any fixed time. My planned line failed first, on a made-up net that lacked the symmetry; the condition was added afterwards.
**What broke.** "Different waves are unrelated" used as if it lasted by itself.
**What it taught.** Mixing the copies removes the neighbours' push, not separating the kicks: in one copy separate kicks give 96 of 112. Where a wave carries several motions, 48 of 112 comes back through their cross-average. So for this family walls are a different case from the even flow, and the number of labels on a kick is the open choice.

## 2 January 2027: white kicks of any label (Ada; Wulfwynn)
**Question.** Is there a labelling of white kicks that lets a trio hear its neighbours and still closes on present averages?
**Reasoning.** The rate is an average of four swirls. Among strangers it splits and gives a number per trio times that trio's present push. One rule for all starts must then be that rule always.
**Outcome.** JUDGED sound with limits (`judge/push_any_kicks_derivation.md`): true if the rule is told one strength per swirl. With averages between copies, or per kind of copy, neighbours can be heard; whether rightly isn't known.
**What broke.** "Averages" without saying which. An average that is zero among strangers isn't fixed by them. And my check was an identity.
**What it taught.** Third general "no" in a day that a judge had to cut down. This side road is left here: it says what a family can't do, and the family lacks shear too. Next work builds something.

## 2 January 2027: one swirl booked two ways (Ada; Hereburh)
**Question.** A swirl may be averaged or followed; the flow is the same. Is the strength at which a closure's two answers agree the right one?
**Reasoning.** Asked for every split, the demand leaves only the exact flow. So it was asked for one number, the strength of swirl on swirl in the pair closure, on 16 nets of seven swirls.
**Outcome.** JUDGED upheld with limits (`judge/push_two_books_audit.md`): narrows but doesn't pick. No sign that the number follows the right one.
**What broke.** "The two answers agree" taken for "both are right". And a program that read a blown-up solve as a lowest point.
**What it taught.** Averaging all swirls keeps equal sharing exactly; following one and averaging the rest breaks it. Following the largest helps early. A fair test of following large swirls needs a net with sizes, loss and a mean shear, where equal sharing isn't the end state.

## 2027-01-02 — Large swirls alive with kicks paid for: loses to pairs on nets without loss (Ada; judged, upheld with limits)
**Question.** Does following the strongest swirl as real motion, with the steady push and the random kicks of the rest, and the rest paying for the kicks, come nearer the truth than pairs for all?
**Equations.** dq/dt = Lq + A_q(q,q) + A_q:C + xi, <xi xi> = 2 A_q A_q : C C; rest in pairs given q's path, with the bill 4 A_u A_q : C g. Form 1: C of the copy itself. Form 2: kicks and bill from the average over copies.
**Outcome.** Without kicks the followed swirl dies. Form 1: copies run away, since kicks grow with the copy's own energy; one trio is enough. Form 2: no runaway, energy right on average, but further from the truth than pairs in 15 of 16 made-up nets (T = 2, judge's code), and equal sharing breaks at fourth order: energy_i = e - (abc/3) p_i e^3 t^4 in one trio.
**What broke.** Kicks, bill or the answer g don't match the steady push; which of them isn't shown.
**Taught.** Crowd-averaged kicks bring the old ride fault back. With two followed swirls the terms linear in the rest are needed. One trio at equal energies, by hand to fourth order, is a cheap first exam for any such form. Every net needs its own draws and every total its sampling error.
**Open.** Nets with sizes, loss and mean shear; many small swirls per large one; trios with two followed swirls. [Page](../push/living-large/page.md), [judge](../judge/push_living_large_audit.md).

## 2027-01-02 — Kicks that match a push: one trio by hand (Ada; judged, sound with limits)
**Question.** A followed swirl feels a steady push and kicks from the small ones. Which kicks go with a push kept to every strength?
**By hand.** Given q's path, uv = X cosh(2k th) + Y sinh(2k th)/(2k), X = u0 v0, Y = c u0^2 + b v0^2, k^2 = bc. Gaussian kicks of the exact two-time strength, drawn from the past, no bill: <q^2> = e + (2/3) a^4 e^3 t^4. True Y always brings th back when b and c have one sign; a Gaussian Y sometimes doesn't, and that copy runs away.
**Form written.** Draw the small swirls, not the kick: all trios with a followed swirl exact, those wholly among the rest by drag and random push from pairs, with C the average over copies and G the full answer.
**Outcome.** The form keeps energy and equal sharing (by hand, judge's code on two nets), if the drag has the right sign and G lets the followed swirls move.
**What broke.** "Kicks must be lopsided" is refuted for one trio up to t = .96. The printed sign blew up.
**Taught.** An answer taken with the followed swirl held still loses energy; that was in living-large too. A kick that depends on its own path must say how it is drawn. It is a simulation of the large with a random stand-in for the small, known practice, nothing new.
**Open.** Sizes, loss, mean shear and the stress; two followed swirls in a run; the border; the ride among the rest. [Page](../push/matching-kicks/page.md), [judge](../judge/push_matching_kicks_derivation.md).
