# Flow C: a weak sudden shear on decaying round swirls (plan, Hallveig, 29 December 2026)
**GATE (Steinvor, `../../../judge/push_v10_flow_C_gate.md`): cleared with conditions, for making the bed only; not for passing or failing a closure. What is built, and the changes, are in [build_C.md](build_C.md), which replaces the checks, the table of wrong memories and the costs below.**
**Why not flow B** (flat, in the plane of the shear), which came next on the page. By hand: for flat round swirls the first-order flux of a sudden weak shear is zero. With k_y' = -S k_x at fixed vorticity, d/dt sum k_x k_y |om|²/k⁴ = -S sum |om|² (k_x²/k⁴ - 4 k_x² k_y²/k⁶), and round averages give 1/2 - 4/8 = 0. So B is blind to the *initial* flux, and without viscosity to all of it at first order. (Corrected after the gate: with viscosity a flux appears later, at 1.6 about half the three-dimensional linear one.) C comes first because pressure, shear and stretching act there from the first moment. In three dimensions the first-order start is .4 S t <u'²>: production less three fifths taken by pressure.
**Flow.** Period 2 pi, round Gaussian start E(k) ~ k⁴ exp(-2 k²/9), |k| < 21, zero mean, <u'²> = 1 for each component over all draws; nu = .03; at t = 0 a uniform shear U = S y is switched on by moving waves and kept to t = 1.6 (S t < .5, no refolding). Navier-Stokes, 80³ points cut at |k| < 80/3.
**What is read.** The first-order answer to the shear, draw by draw from two runs with +S and -S:

    sigma(t) = [ F(+S) - F(-S) ] / 2S ,   F = -<uv> over the box ,   at t = .4, .8, 1.2, 1.6 ;  S = .3

Halving the difference takes out what a box has of <uv> without shear; in the pilot (64³, nu .02, 4 draws) scatter per draw falls to 7 to 14% of the mean. Also given: <u'²>(t) and E(k,t) without shear, sigma by size of wave, and, for S = 0, v now with v earlier on bare fluid paths and at fixed places at t = 1.6. The same runs **without swirl on swirl** stand beside all of it.
**What acts here and not in flow A:** pressure on u, shear on the swirls, stretching; carried fluid as before.

## Which wrong memory it exposes, and by how much
In the pilot swirl on swirl lowers sigma by 5, 20, 36 and 48% at the four times (+- 4 to 7); at nu = .03 it will be less. With 100 draws one standard error is about 1 to 1.5%.
| Wrong rule | Shift in sigma | Seen? |
|---|---|---|
| no swirl on swirl | +24% at .8, +55% at 1.2, +90% at 1.6 (pilot, nu .02) | far outside |
| momentum carried as a dye, no pressure | start 1.0 S t in place of .4 S t | far outside |
| swirls' effect too strong or weak by a share e | about .55 e at 1.2 and .9 e at 1.6 | e above about 8% at 1.2 and 5% at 1.6 (3 standard errors) |
| memory at fixed places | by a ride: the closure is solved again with a uniform random speed along the span, rms 1. The exact sigma is unchanged (identity, checked on 4 draws); a memory at places moves | line 2% |
**Two misses to be kept apart:** a closure also has to find <u'²>(t) by itself. So its own <u'²> and E(k) are set beside the draws first; sigma is read as it is *and* with the exact E(k,t) put in, if the closure allows that.
**What it can't show:** strong or lasting shear, a settled state, high speed, walls, the way back from u to v beyond first order.

## Checks before any closure is set beside it
1. 80³ against 96³, 8 draws: sigma at each time within .5%, <u'²> within .2%. The edge share (3% at 80³, rms, one draw) is reported; it decides nothing by itself.
2. Half the step, 4 draws: within .2%.
3. S = .15 against .3, 8 draws: sigma within 1% (first order).
4. Without swirl on swirl: sigma at t = .4 against the exact linear answer worked out wave by wave for the same start, within .1%.
5. Ride along the span, 4 draws: sigma unchanged within .1%.
6. 100 draws: one standard error of sigma below 2% at each time.
A failed check stops the use until its cause is shown. Then an audit.
**Cost:** 16 core seconds for one run to t = .8 at 80³ (timed), so about 1.1 core minutes a draw for both signs: 2 core hours for 100 draws, about 1.5 for the checks. Saved after every draw.

## Ada's three limits
1. *Sealed sheared-box simulation and small-box records:* not opened, neither settings nor results; this flow's settings come from the lines above: k_0 = 3 leaves about two swirls across the box, nu from the grid that resolves it, S t < .5 from first order, t from the pilot's size of effect. The judge is asked whether anything here could unseal them.
2. *No number from this flow enters, chooses or adjusts a memory rule.* It judges a rule that is finished; each rule is set beside it once, with its lines pushed first. Tried forms are counted.
3. Weak, sudden, short, resolved, on decaying flow: as asked.
**First customer:** Ermengild (2.2). Open, asked today: which averages the closure can give (sigma(t); by size; E(k,t); two-time averages on paths at S = 0), for this decaying start, on these waves or in an endless box.
**Choices nothing forces:** the start's shape and k_0; nu; S; the four times; decaying and not stirred; 100 draws; all lines. They belong to the bed.

**Note on blindness (added after the push, before the judge's ruling).** This page quotes the pilot's numbers, and Ermengild was sent its path. They were asked within minutes not to read that section and to say if they had. From here on, results of flow C stay out of this page; the final values are kept in a file of their own, named to a customer only after their answer is pushed.

## First customer's answer (Ermengild, 29 December, 18:50 UTC) and what it adds
*Read by them:* only "Flow" and "What is read"; the one pilot figure there is the scatter. So a first comparison can be blind.
*Can be asked for:* sigma(t), sigma by size, <u'²>(t), E(k,t), velocity now with velocity earlier on **bare** fluid paths (by C = G R at the earlier time, an assumption of the closure). *In an endless box;* there is no program for it yet. Not on this flow's waves. With the exact E(k,t) put in: yes, if it is given finely in t from 0.
**Added to the outputs:** E(k,t) at every step from 0 in shells one wave wide, for S = 0; sigma by the same shells; both without swirl on swirl too.
**Added check 7, the box.** The closure's box is endless, this one holds about two swirls across. The same flow (same spectrum in k, same nu, S, times) in a box twice as long each way, 160³ points, 8 to 12 draws: sigma and <u'²> are compared with the small box. The difference and its error are written beside every result as the bed's own uncertainty; a closure's miss smaller than that says nothing. If it is above 3% at any time, the larger box becomes the bed. Shells are compared as densities in k, since the two boxes hold different waves. *Cost:* about eight times a small draw, 10 draws in about 1.5 core hours.
**Order for a comparison:** customer's lines and answer pushed, with the program's own checks; then the values are named; one comparison a form.
(Written while the judge was reading commit 6b14ec0; it is passed to them for the ruling or, if late, needs a ruling of its own.)
