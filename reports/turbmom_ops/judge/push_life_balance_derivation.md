JUDGE REPORT  mode=DERIVATION  item=push life-balance, break-even over a swirl's life  commit=09f6dab5d4813712c489a10e1c0e8a3e004ae3be
Judge: Ermintraud. [O] my own algebra or run, [R] read in committed files, [M] from memory, unconfirmed.

**VERDICT: SOUND WITH LIMITS, as a negative about the one-brake model and about the energy budget taken alone. Nothing to freeze; no prediction.**
The main result survives: with the brake's speed c left free, break-even fits every slope. The reason the page gives for it is incomplete, section 1's "any way of doing so" is wrong as worded, and one of its two "what would kill this page" lines would not kill it.

| Claim | Ruling |
|---|---|
| 1. Summed over lives, break-even is the energy budget | **UPHELD WITH LIMITS**: true for the whole crowd; not "for any splitting" if each swirl has its own energy |
| 1b. "Carries no information on the slope" | **UPHELD only as** "one relation between slope and dissipation; does not fix the slope by itself" |
| 2. Equations (1)-(3); a curve (c, m) for every kappa | **UPHELD** within the model (even shear, round births, one brake, c free) |
| 3. "The strength drops out" as the reason | **NOT UPHELD as the reason**: true in the model, but not sufficient, and false for a swirl of finite strength |
| 4a. m = dissipation / brake loss is (2) again | **UPHELD** |
| 4b. c and m are what is missing | **UPHELD WITH LIMITS**: the model needs only one combination; the fluid needs more than these two |
| 4c. "Pair theory and Kaneda's supply both with no number" | **NOT SHOWN** for a layer beside a wall |
| 5. Stop line (b) | **MET** for break-even alone |
| 5. Stop line (a) | **NOT MET as worded, and not shown either way** |

## FINDINGS, most serious first
1. **DECIDES (3). Strength dropping out is not why the slope stays free.**
   - *Counterexample from the page itself (section 5).* With a fixed viscous loss (Malkus) the gain is also linear and the strength also drops out, yet there break-even does fix a shear. Strength dropping out is what makes the balance a condition on S times life. Whether that fixes S depends on whether the life is known.
   - *In the model the strength is not lost.* (2) returns it: E/u_tau^2 = r/m, a definite number once m is given. The speed u_tau is there. What is missing is the clock: how fast a crowd of that energy brakes, i.e. c (and m).
   - So "with it the only speed that could turn shear times life into a slope" is wrong. The ledger's "taught" line repeats it.
2. **DECIDES (3). "The gain is linear in the swirl" belongs to the model, not to the fluid. This is the way in that the page overlooks.**
   - A birth of speed q and size l in the full inviscid equations gains E0 F(S t, q/(S l)) by dimensions [O]. Linearity is the limit q/(S l) -> 0. In the model beta ~ sqrt(E)/y ~ S/r, so q/(S l) is of order one, not small.
   - The judged report on Cuthburg's page (finding 2) [R] has the case: a lone roll ends its own stress by turning after about y/q. That clock holds the strength and needs no crowd. A break-even written with it contains q/(S y); with -<uv> = u_tau^2 it could then bear on the slope.
   - I do not show that it does. Such a roll has no loss of its own in the inviscid equations, so the lost share is still missing, and shape and packing enter. But section 4's "**only** through a theory of the swirls' action on each other" is not shown, and the page doesn't name this exclusion. It cites Cuthburg's page as "judged with limits"; the verdict was UNSOUND as worded, formulas holding.
3. **DECIDES (1). "Any way of doing so" fails as worded.** Energy is quadratic. With u = sum u_n, the energies of the parts do not add up to E; the terms <u_n.u_m> are left over.
   - Example [O]: one field cut into two equal halves: energies of the halves sum to .748, energy of the field 1.496.
   - The sum is exact in two cases: births uncorrelated with each other, or swirl n given the share <u_n.u>/2. Shares add up for any splitting (1.496 in the example), but a share can be negative, and it isn't "the energy of a swirl". Production and viscous loss need the same rule.
   - "What one hands over another receives" holds only after summing, up to a flux across heights, and with these cross terms included.
   - The conclusion is untouched: the total is the budget because the total is the budget.
4. **LIMITS (1). Transport, pressure, swirls that leave.**
   - *Pressure:* not mentioned. It does no net work on the whole (incompressible) but carries energy across heights. It belongs in the transport term, and then the sum is right.
   - *Swirls born at one height and dying at another:* also only a flux. "All swirls born in the layer" and "all energy in the layer" are different sums; they agree only if the flux in and out agree.
   - *The page leaves transport open when its own premise settles it.* If only y and u_tau count, the energy flux is a number times u_tau^3, so its divergence is zero and production = dissipation at each height [O]. This assumes convergent statistics. Motions much larger than y, whose energy grows as the logarithm of the outer size [M], break "only y and u_tau" for E itself. The page doesn't say so.
   - *Viscous stress* is neglected in production (order 1/(kappa y+)). Not stated.
5. **LIMITS (1b). "No information" is too strong.** The budget says kappa = u_tau^3/(y x dissipation). That is information: any independent equation or inequality for the dissipation becomes one for the slope. Energy balance for a whole channel, with the mean equation, is the basis of rigorous upper bounds on drag (Howard, Busse, Doering and Constantin) [M]. Those I recall don't yield a log slope, so they don't rescue the claim, but they are information from the same balance.
6. **DECIDES (the page's own test). The second "what would kill this page" line does not work.** It says: births for which (1) has no root for a range of m would leave only some slopes. That is false. c is free in (0, infinity), so a single allowed m already gives every kappa, through c = m^(1/2) r^(-3/2)/kappa [O].
   - Checked with round births stripped of |k1|/k < .3: H stays below about 2.75, so m above about .64 is impossible. Every slope is still reached: at m = .05, slopes .1, .4, 2 need c = 4.74, 1.19, .237.
   - The same holds for the flat leaning births in the earlier judge's report (roots only for m below about .3) [R].
   - Only births with no allowed m at all, or a bound on c, would change the result. The first removes the layer, not some slopes.
7. **Section 2 re-derived: right, factors included [O].**
   - Renewal E = (1-m) beta E int e^(-beta t) e(St) dt gives (1) by parts, with e(0) = 1, de/dx = g, and "energy" the full kinetic energy.
   - The stress from the same integral is (1-m)(1/r) int e^(-x/r) g dx = m/r. So (2) is a consequence of (1), not a separate input; the page lists it as if it were one. Inserting E = u_tau^2 r/m into S = r c sqrt(E)/y gives (3).
   - Own g(x), round births, closed-form integrals over directions, two nets (160x128, 300x200): start slope .26667 = 4/15; g(4) = .8065, g(32) = 1.300 and 1.305, limit 2 ln2. g > 0 to x = 3e4 (numerical, not a proof). H rises throughout.

   | m | .01 | .1 | .3 | .5 | .7 | .9 | .99 |
   |---|---|---|---|---|---|---|---|
   | r | .195 | .658 | 1.363 | 2.235 | 3.82 | 10.04 | 78.4 |
   | -uv/E = m/r | .051 | .152 | .220 | .224 | .183 | .090 | .013 |
   | E/u_tau^2 | 19.5 | 6.58 | 4.54 | 4.47 | 5.46 | 11.2 | 79 |
   | S y/(c u_tau) | .859 | 1.69 | 2.91 | 4.73 | 8.94 | 33.6 | 698 |
   | c for kappa = .4 | 2.91 | 1.48 | .861 | .529 | .280 | .0745 | .0036 |

   The stress computed directly agrees with m/r to all digits shown. Roots agree with Cuthburg's table and between my nets to .03% up to m = .9, .2% at .99.
   - Limits: m -> 0: r ~ 1.94 sqrt(m), S y/(c u_tau) ~ 2.7 m^(1/4) -> 0. m -> 1: r ~ .72/(1-m) -> infinity. The last-but-one row rises without turning, from 0 to infinity.
8. **LIMITS (2). Does realizability remove slopes? No, in this model.**
   - Positive energies: round births under linear shear keep them; no restriction.
   - There is a real restriction the page does not state: -<uv>/E never exceeds .228 (at m about .41), so **E/u_tau^2 is at least 4.39**. For any mixture of lives T0432 has .281 [R], so at least 3.56. This limits the energy, not the slope, as c absorbs it.
   - It would matter only with a bound on c from elsewhere. At fixed c and m bounded away from 0 and 1, kappa is bounded on both sides. The page's "any slope" therefore rests wholly on c (or m near 0 or 1) being free. A real crowd has one c, not a free one.
   - I tried the separate budgets of stress and of each component: in the model they follow from the same renewal integral and add no relation. Cutting births by size adds unknowns (a brake per size), not a condition.
9. **LIMITS (4). Count of what is missing.**
   - *Fewer, in the model:* kappa needs only the one combination c r(m)^(3/2) m^(-1/2). With c known, m alone spans every slope, and the other way round [O]. "Two numbers" are needed for the energy as well, not for the slope.
   - *More, in the fluid:* shape of the births (round is assumed), the law of survival (exponential), one brake for all sizes and directions, no exchange between heights, even shear across a swirl, m not knowing r, no wall in g. The page says "none forced" and lists most as assumptions, but section 4 then names two numbers as "what is missing". No wall, m independent of r and no exchange between heights aren't on its list at all; the earlier judge had asked for the last three.
   - m = dissipation / brake loss: steady budget S u_tau^2 = m beta E is (2) exactly. Right, and a definition rather than a condition.
10. **LIMITS (4c).** "Supply both with no number" and "one unknown, lambda(1/kappa) = 1" go beyond the record. Cuthburg's page says of pairs "nothing solved"; the Kaneda brief says "no version beside a wall" and "if shear can't be put right, nobody spends anything on walls"; T0804, T0947 and T0948 are failures of the sheared form [R]. The page's reservation covers existence and uniqueness only, not whether the theory is defined there or has convergent sums. A full pair theory also has no single c or m: it has a brake per size, direction and age.
11. **Stop lines.**
   - *(b) "the balance fits any slope at all":* **met**, for two statements: the crowd's budget taken alone, and break-even in the one-brake model with c free. Not met for life-long balance together with a clock, as the page says.
   - *(a) "can only be had by guessing a number":* **not met as worded**. The page says that putting either number in is (a), and also that a theory may give them. Neither "only by guessing" nor its opposite is shown.
   - By its own rule the claim is dropped on (b) alone. Dropping it is right.
   - That the lines came before the page is not in the repository: one commit holds claim, lines and result. I can't confirm it. The page does say it is an argument, not a blind forecast; fair.
12. **MINOR.** "Typical swirl" in the claim becomes "average over all births" without comment; no single swirl need break even. "One root for round births" rests on g > 0 by computer. "This is the same gap as in the judged page on the drag asked backwards" is a fair likeness, not a shown identity. "Malkus ... slopes too high" rests on T0362 and T0320; T0320 is about a restricted nonlinear model, not fixed viscous neutrality, and its numbers are kappa .71-.77, so "slopes" there means kappa, while the mean slope 1/kappa is too low. The wording is open to both readings.
13. **Known already [M], none confirmed here.** Local balance of production and dissipation needing one more length or constant to give kappa: textbook (Townsend's equilibrium layers, 1961; Bradshaw and others, 1967). Linear distortion cut off by an eddy lifetime, with the lifetime constant left to be supplied: Townsend 1970, Maxey 1982, Mann 1994. So the negative is most likely known in substance. No novelty may be claimed.

## Constants and free choices
Fitted or calibrated: none. Exact: 4/15, 2 ln2. Free: c, m. Not forced: births' shape, one brake, exponential survival, beta ~ sqrt(E)/y, no exchange between heights, no wall in g, even shear. No hidden tuning found: no number is picked by a result.

WHAT MAY BE SAID
- "Added over all swirls, gain = loss is the energy budget. It ties the slope to the dissipation and does not fix the slope by itself."
- "In the one-brake model with round births, break-even fixes shear times life for a given lost share. Every slope then fits, with a suitable brake speed c."
- "In that model the stress is at most .228 of the energy, for every slope."
- "What is missing in the model is the clock: how fast a crowd of given energy brakes, and what share is lost."
- "The claim 'break-even alone sets the slope' is dropped, on stop line (b)."

WHAT MAY NOT BE SAID
- "For any splitting into births", with each swirl having its own energy.
- "Carries no information on the slope", without "by itself".
- "The slope is free because the strength drops out"; "the gain is linear in the swirl" as a fact of the fluid.
- "c and m are the only things missing"; "they can come only from swirls acting on each other".
- "Births with a gap in m would leave only some slopes."
- "Pairs and Kaneda's theory supply c and m in the layer"; "one unknown is left", as a result.
- "Stop line (a) is met"; that life-long balance is useless; that this is new.

NOT CHECKED: all published work (names from memory); the strong-swirl route of finding 2 (dimensions and the earlier judge's proof only, no computation); walls or curved mean flow in g; g > 0 by proof; pair and Kaneda layers (read in briefs and ledger, not derived); the T0432 ceiling itself; what was told to the owner. The page has no check script, so verify_logs had nothing to run. No comparison with measured values.
Programs: g.py (output out.txt), split.py in this folder. My first run of g.py had a wrong weight (energies 128 times too large); corrected before any number above was taken.

Ledger: change to Ada-0102-5. Judged: with limits (Ermintraud, 2 January 2027). Outcome failed, this form only: stands, shown by a second hand (own g(x), roots, c for slopes). Taught, corrected: strength dropping out is not the reason (with a fixed viscous loss it drops out too, and a shear is fixed); what is missing is the crowd's clock c, and in the model only the combination c r^(3/2) m^(-1/2). Added: -uv/E at most .228 there, E/u_tau^2 at least 4.39, no slope removed; a gap in the allowed m removes no slope either. Open, added: a swirl strong enough to end its own gain by turning (gain not linear, its clock holds its strength); whether pairs or Kaneda's theory are defined in the layer. Proof: this report.
