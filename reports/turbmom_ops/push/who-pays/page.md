# Who pays when a swirl forgets? Five ways to a memory that ends (Notgard, 28 December 2026)
**JUDGED (Gerswind, `judge/push_who_pays_derivation.md`, 28 December 2026): hints only, nothing ready to freeze; candidate 3 UNSOUND as printed, the rest sound with limits or incomplete.** These words replace the text below where they differ:
- Section 1: in a changing flow dR/dt = **+B** + (L-h)R + mirror. The identity is algebra. "A held wave is a fault in the books" holds only for "for ever", in a settled flow that mixes.
- 1A ends memory if a solution exists, R stays bounded and the floor grips every motion. 1B's end is conditional on h settling. Strike "acts only where the books are proved wrong": on the two nets it acts on about three quarters of the motions, and its late rate there *is* the assumed floor.
- The net programs aren't the printed form (half the clock rate, no viscosity in the floor). Printed: floor halved or doubled moves the exchange by 9 to 14%.
- 2B's end is shown under 1A's conditions, 2A's isn't. The test named for 2 can't fail.
- 3: the page prints a factor 2, the program uses 4. Printed: Kaneda's constant 1.84 (+7%), not +18%. Neither factor is right throughout, and the form mistreats shear. The idea behind it isn't refuted.

**HINT: one hand, unjudged. Candidates, no evidence.** Read at e57b0ac5. No flow solved, no form run on a solved state, no line fixed beforehand.

**In five lines**
1. **Ada's condition is an identity in disguise.** In a settled state a motion that goes on alone grows in memory *exactly when* its births, as the closure books them, are negative. So a held wave is always a fault in the books. By hand, three lines.
2. **As a law of the fluid it is half true.** The *end* is exact (settled flow that mixes), and so is "what isn't remembered was brought" at fixed places. The *rate* has no sign at any age, and on paths a swirl may hold more than today's R until viscosity has reached its wrinkles.
3. **"Late" needs no number:** late is when strangers' pressure alone has turned the swirl over. That clock leaves first slope and second order at fixed age alone. **Least change does land on the edge;** a floor is needed, and the floor is an assumption.
4. Five candidates: births at late age (limiter); *what must end is the trio* (limiter on the trio, answer untouched); wrinkles met by viscosity (**no limiter**, nearest to what the fluid does, but moves Kaneda's constant by about +18%); pushes in step first, out of step later (**no limiter**); a lasting wave joins the main flow (PARKED).
5. *Order:* 1 motion by motion, 2, 4, 3, 5. **Weakest points of the first:** its floor (halving or doubling it moves the exchange by 8 to 12% on made-up states), and that strong given partners with short memory can make the true answer grow at just the ages where the rule acts.

Signs: L linear motion, h(t,s) pressure forgetting as in `push/candidate/page.md` (dG/dt = (L-h)G), X net exchange, F stirring, G^H mirror, a = t-s. **inner limit** = Ĝ = M G inside exchange and h only (`push/inner-limit`, A1). R^½ the symmetric root.

## 1. What is exact
**(a) The identity.** Let B = X + F + hR + R h^H. In a settled state (L-h)R + R(L-h)^H = -B. Take a left motion: l^H (L-h) = λ l^H. Then

    2 Re λ (l^H R l) = - l^H B l            growth of memory = minus births over energy, motion by motion

*Hence:* h may have any sign, L may be as lopsided as it likes; only B along l counts. For a flow that changes, dR/dt = -B + (L-h)R + mirror takes its place. `alg.py`: 1000 made-up growing cases, off by 1e-14.
**(b) Is "births aren't negative" true of the exact equations?**
- *Fixed places, any start: yes, gathered.* What the past doesn't explain, R(t) - C R(s)^-1 C^H, is a square (known here). *As a rate: no, at no age.* A memory exp(-a) cos 5a comes back for ever and is possible.
- *The end: yes, if the settled flow mixes* (noise in all motions of a finite net is enough: textbook, from memory). For the *answer* too: if the law of the state at s is smooth, with density p,

        G(t,s) = - <u(t) (d ln p/du)(s)^H>            so G goes to zero as soon as u(t) and the state at s are unrelated; on paths the same with W for u

  Schwarz on this gives a ceiling for the *answer* in a settled flow, which `push_remembering_loss_derivation.md` had for C only: **G J^-1 G^H <= Q**, J = <(d ln p/du)(d ln p/du)^H> >= R(s)^-1, Q energy by label. For a Gaussian law J^-1 = R. By hand; needs a second look.
- *On paths, per wave: no.* h isn't the whole bill: relabelling carries energy to finer sizes, and marked fluid still holds it there. **Example (ink):** ink fed at rate gam, smooth random flow, diffusion kap. On paths L - h = gam for ever, the held wave in its purest form. The exact old part by label is e^(gam a)<exp(-½k.S.k)>, S the spread of the noisy way back. `ink.py`, gam .15: it climbs to 1.06, 1.30, 1.68 at kap 1e-2, 1e-4, 1e-6, *then dies*. The bill comes late, and later the smaller the diffusion.
- *Summed over all waves the old part has the same energy by label as by place* (paths keep volume; exact for ink). A condition wave by wave has no such backing.
**(c) Who pays?** Viscosity, at the end of the cascade, for everybody. For ink this is a published exact relation: dissipation = spread of what noisy return paths bring ([Drivas & Eyink](https://arxiv.org/abs/1606.00729); velocity has a like picture, Constantin & Iyer 2008, not opened).
**(d) A limit no rule may forget (by hand).** Given independent partners, weak, with short memory: exp((L-h)a) becomes *exact* out to ages 1/strength², growth included, as far as h is the whole second-order rate. A rule for late age that acts there is wrong for given partners. It can be right only for partners belonging to the same settled state, where (a) says the books don't balance.

## 2. Candidate 1. Late births (Ada's thought, repaired; a limiter)
**Core.** *Once strangers have turned a swirl over, what it loses has to be replaced by strangers, and nobody brings less than nothing.*
**Mechanism.** Exchange takes from every wave the main flow feeds. h books only pressure. If the exchange took more than h knows of, the rest was carried off to other sizes and will be lost for good; late memory must pay it.

    floor     hq = 1c's loss: h built with partners A R A^H, dA/da = ½(viscosity - hq)A, no main flow in it; a square, >= 0 in energy      (exists: two_h.py '1c')
    clock     dD/da = -hq D, D(0) = 1;     chi_k(t,s) = 1 - tr(D R(s) D^H)/tr R(s)            0 at birth, 1 when turned over
    answer    dG/da = (L - h - chi m) G
    1A, all directions:    b = R^-½ B R^-½,    m = R^½ [½(2 hq - b)_+] R^-½,     (.)_+ the positive part, R = R(t), hq made hermitian
    1B, motion by motion:  m = sum_i max(0, q_i - β_i) x_i l_i^H,   β_i = l_i^H B l_i / 2r_i,  q_i = l_i^H R^½ hq R^½ l_i / r_i,  r_i = l_i^H R l_i     (l_i^H x_j = δ_ij, motions of L-h)
    exchange  as now, with the inner limit; X in B is that same exchange
**End, proof for 1A** (no main flow excluded). With chi = 1 the new births are >= 2 R^½ hq R^½, so in the measure of R(t) the answer falls at least at the rate lowest(hq). hq grows with age and goes over to a positive value; 1 - chi then dies exponentially while h grows at most linearly (inner limit), so what it misses adds up to something finite. *Holds in changing flow too,* and for all partners at once, so no circle. Assumed: a solution, R > 0, hq > 0 (some partner's pressure grips every motion). **1B:** the settled operator has all growths <= -min q_i < 0, once h has settled. In a changing flow: no proof.
**Tried and failed in my hands:** *no floor* (births >= 0, least change): lands on the edge. With one motion births are then exactly zero and it is held for ever; with several, turning usually saves it, by luck (`alg.py`). *Floor = h's own taking part:* the same trouble where h only feeds. *Clock from partners' ages:* spoils second order through viscosity. *Clock from |G|:* a growing wave is never late.
**Order.** m is of the partners' strength, chi too, so the answer changes at strength² only: `order.py`, departure over strength .054, .017, .0057, .0017, .0006 at strength .1, .03, .01, .003, .001 (1A). First slope exact. S t³ from a round start kept (chi m starts at a^4 or so in the answer). *Not uniform:* in nearly empty directions B/R is large.
**Round flow.** hq = h, X + F = 2 nu k² R, so b = 2(nu k² + h) >= 2 hq: **idle, Kaneda untouched** (settled). In decay X + F < 0 at energy-holding swirls: it bites there, late.
**Very large partners.** Clock, floor and h see gradients only. X sees them by net exchange only, (q/k)² by the judged scaling. So no clash by hand; uniform carrying does nothing.
**Where it bites:** 1A wherever the main flow feeds more than viscosity and h take: *most productive swirls near a wall*, since only births count. 1B only in motions that truly grow, or nearly. That is why I prefer 1B. *1B's own flaw:* x_i l_i^H is large where two motions nearly coincide, and jumps when they do (condition up to 23 in my 5 x 5 cases); then take the nearest m that gives the same growths.
**Assumed:** the floor ("main flow can't make strangers slower than they would be alone"); the clock's one number per wave; h for the full kernel's S, Z, D. **Constants:** none fitted; 3 chosen forms (floor, clock, measure). **Cost:** one more sum per age (1c's), small matrices: under twice linear + h + cap.
**Hint** (`net1.py`, `net2.py`: made-up state II, true pressure, program of `solved-averages`; X + F taken as what a settled state would need): see section 7.
**Kills 1:** a settled sheared box in which the exact memory outlives R/2q_i by a clear factor. *Kills the core:* a true settled flow whose late old part keeps rising in one wave.

## 3. Candidate 2. What must end is the trio (a limiter that leaves the answer alone)
**Core.** *Swirls hand on energy three at a time; the exchange needs the trio to be forgotten, not each of its members.*
**Mechanism.** The last age enters the mean flow only through the exchange, and that holds three legs. One held leg is harmless (Heilwig's cells). Only a trio whose three late growths add up to more than nothing keeps the exchange waiting, and by 1(a) its members' births then sum to less than nothing.

    2A   T_kpq integrand  ->  T_kpq exp(-int_0^a mu_kpq),   mu = chi_kpq max(0, g_k + g_p + g_q + q_k + q_p + q_q),   g_k = fastest growth of L-h(t,s), q_k = lowest q_i of section 2,  1 - chi_kpq = product of the three (1 - chi)
    2B   the same with g_k = -½ lowest(R^-½ B R^-½) and q_k = lowest(hq): growth in the measure of energy, bounds every age, bites more often
*Exact:* one number for all three legs, so **energy per trio is exact**. Every term still ends on the swirl's leg now, times a number <= 1, so **the proof of possible averages survives word for word** with the inner limit. The *answer* isn't touched: first slope, second order, turning as before; the exchange changes at one order beyond. Round flow: g_k = -(nu k² + h) , sum negative, idle.
*End:* 2B, the exchange settles, by the proof of 1A for three legs at once. 2A: in a settled state. **The single wave may stay held:** this ends the last age in the exchange, not in the memory.
**Weakest point:** h itself sums one partner's leg. If (1,0) is held, h of the others grows with age without end; it then meets dead legs, or feeds. Repair to try: the same factor for the pair (swirl, partner) inside h. *Constants:* none. *Cost:* one number per wave and age, but a sum that is no longer a product of legs unless max(0,.) is idle: **fast sums lost where it acts**.
**Kills:** a net with (1,0), (2,0), (3,0) where the exchange still moves with the last age through h. *Core:* a settled state whose exchange needs a leg to end alone.

## 4. Candidate 3. Viscosity finds the wrinkles (no limiter)
**Core.** *Marked fluid gets wrinkled, neighbours on a wrinkle came from different places, and viscosity blurs them: that is where memory on paths ends.*
**Mechanism.** Follow two walkers *back* from one point: the fluid's own path and one shaken by viscosity. If they come from places δ apart, the old wave arrives as <exp(ik.δ)>, never more than 1. L holds this for the main flow alone. Partners pull the walkers apart much faster. It is the last part of S made whole: Hedwiga has the first term (-nu k_x²<(d eta_x/dy)²>).

    3A   Gaussian spread:  dW/da from  dD/da = 2 nu + grad U.D + D.(grad U)^T + 2 int_0^a sum_q C_q(r)(1 - e^{-½ q.D.q}) dr,   D(0) = 0;     W = D - (D without partners)
         answer   dG/da = (L - h) G - w G,      box:  w = ½ k.(dW/da).k ;     walls:  w g = -½ P div( (dW/da) grad g ), D by height, no flux through the wall
    3B   two walkers:  d rho/da = div_δ [ K(δ,y,a) grad_δ rho ] + shear,  K = nu + int sum_q C_q (1 - cos q.δ) dr;   factor(k) = int rho e^{ik.δ}
    3C   by size:      dye the swirl's energy, let the exchange hand the dye on as it hands energy;  w = nu ( <m²>_dye - k² )
*Bound:* 3B can't exceed 1, and spreads until every wave has died, k_x or k_z not zero (by hand). With shear the way apart along the stream goes as age³, which hits just waves like (1,0). **End: likely, not proved:** a finite rate against a finite growth. If dW/da >= 0 (3A), w takes only.
*Meets:* first slope (W starts later than a); second order as a viscous term only, not the whole of S; uniform and very large partners harmless (1 - cos); any cap or none, inner limit for averages; energy by T; walls: no flux. *Assumed:* turning and stretching of the old piece left to h; Gaussian or diffusive walkers. *Constants:* none. *Cost:* 3A about one more sum per age; 3B one three-dimensional diffusion per height.
**Weakest point, with its number:** in a round settled range viscosity acts however small it is, so it is **not idle**: 3A alone moves Kaneda's constant from 1.72 to **2.04 (+18%)** and shortens the memory by 38% (`inert.py`, `inert2.py`; two resolutions alike). Its spread is 1.65 eps a³ per direction, 5 in all, where runs of the exact equations report about 1.5 backwards ([Yeung et al.](https://meetings-archive.aps.org/dfd/2015/g20/2/), abstract). So 3A pulls walkers apart too fast. The core stands apart from that.
**Kills 3A:** already near it, for whoever holds it to Kaneda. *Core:* exact marked fluid at small viscosity whose memory doesn't change when viscosity's work on fine wrinkles is taken off.

## 5. Candidate 4. In step first, out of step later (no limiter)
**Core.** *A swirl answers its strangers one-sidedly while it still has the shape they first met; once turned over, only the square of their pushes is left.*

    4A   dG/da = [ L - (1 - chi) h - chi hq ] G                                chi, hq as in section 2
    4B   the partner's side: in h put (1 - chi_q(r)) J C_q(r) + chi_q(r) A R A^H for each partner's leg        (h then changes at once, not with the swirl's age)
This names the tension on the blackboard, "S t³ asks for a one-sided push, a sure end for a square", and gives each its age. 4A: second order and S t³ exact as in 1; round flow hq = h: **identical to Kaneda, not only idle**; uniform carrying nothing; energy, averages, walls as 1c with inner limit; cost as 1. *End:* sure if hq beats the energy growth of L; otherwise open, as for 1c ("ends in all four cells tried"). 4B can still feed.
**Weakest point: the reason.** At late age each pair of pushes is as fresh as at the start, so nothing in the equations turns one into a square; 1(d) speaks against it wherever there is shear, not only in faulty motions. *Kills:* exact draws in weak steady shear past one lifetime that follow h and not hq.

## 6. Candidate 5. What never forgets isn't a stranger (PARKED)
**Core.** *A wave that a nudge keeps up for ever belongs to the main flow's side of the books.* 5A: R = z z^H + R', z moved by L, by its own trios exactly and by the strangers' h; its strength is where growth(L - h) = 0. 5B: strangers' books with R' only, R from the sum. *Missing:* the phase. A settled flow that mixes has no lasting wave (1(b)), so z must drift out of step by a rate nobody has; related to our parked "largest motion exactly", but memory chooses the wave, not size. *Kills:* z's size changing with the box length.

## 7. Demands, and what my hints gave
| | 1A / 1B | 2A / 2B | 3 | 4A |
|---|---|---|---|---|
| Memory ends, settled, main flow | **proof** / proof once h settles | exchange only | likely | if hq beats L |
| Averages possible (inner limit) | yes | yes | yes | yes |
| Energy per trio; first slope; second order at fixed age | yes | yes | yes; slope; as linear + h | yes |
| Right turning at late age | L - h's (1A adds none) | untouched | untouched | hq's: poorer |
| Uniform carrying; very large partners | yes; yes by scaling | same | same | same |
| Round flow | idle settled, not in decay | idle | **+18%** | equal |
| Changing flow | proof / open | open | natural | open |
| Walls | no distance, no label | same | no flux | same |
| Cost over linear + h + cap | < 2 | 1, or lost fast sums | 1.5 / dear | < 2 |

**Nets, made-up sheared state II, last age T, "e" = largest survivor at T/4, T/2, T:**
| net, motions, nu, T | cap | 1A | 1B | 4A |
|---|---|---|---|---|
| N1, 3, .002, 48 | .60 .62 .82 | .003 2e-5 5e-10 | .004 2e-5 6e-10 | .02 3e-4 5e-8 |
| N1, 5, .002, 32 | .31 .56 .71 | .04 .002 5e-6 | .02 .001 2e-6 | .10 .005 2e-5 |
| N2, 3, .002, 32 | .33 .56 .60 | .005 4e-5 2e-9 | .006 5e-5 3e-9 | .03 6e-4 3e-7 |
| N1, 3, .0002, 32 | .36 .62 .81 | .02 8e-4 1e-6 | .03 6e-4 4e-7 | .14 .011 8e-5 |

All growths at T are negative (-.13 to -.31) without the cap's help on the answer; half step on the first row alike (1A, 1B). Without cap and rule the first row blows up at age 9. The rows show that programs do what the algebra says, no more: X + F there is what a settled state *would* need, not the exchange.
**The floor shows.** Exchange to age 24, nu .002, 3 motions, against 1B (`floor.py`): floor halved 12% (N1), 8% (N2); doubled 12%, 9%; 1A 10%, 8%; 4A 16%, 8%; cap alone 56%, 13% (not settled). So here an assumed floor is worth about a tenth. In a solved state: unknown. Exchange wasn't compared with the truth.

## 8. Cheapest tests I'd fear (for somebody else)
- **1:** Heilwig's three held cells, solved again with 1B, then read *how much the settled exchange moves* when the floor is halved. If it moves there as on my made-up states, the result hangs on the assumption. Then exact draws: a steady sheared box on few waves, C on paths past two lifetimes, along the motion that grows.
- **2:** the net (1,0), (2,0), (3,0). **3:** ink first (exact answer known), then Kaneda's constant with 3B. **4:** exact draws in weak steady shear, h against hq, ages 1 to 3 lifetimes.
**Order: 1B** (acts only where the books are proved wrong; ends by proof when settled), **2** (cheapest promise: we need the exchange, not the memory), **4A** (simplest, weakest reason), **3** (truest story, wrong constant), **5**. 1A is the safe one if 1B jumps. *Against Ada:* the condition isn't a missing fact of the fluid; it says that h alone and X keep two sets of books. The missing fact is 3's, and 1 stands in for it.

## 9. Archive, sources, not checked
**Archive** (book, judge, push, ideas, derivations): births, late age, left motion, two bills, wrinkle, pair dispersion, Eyink, Drivas, Fisher, fluctuation-response, ergodic, turned over, crossover, lasting wave, trio and last age. *Near:* one bill 2a and 2b and the falling ceilings. **Is 1 one of them? Relative, not the same:** those capped the *amount* from age zero and counted births by partner, or had none where the main flow feeds. 1 counts the whole wave, acts late, on the rate, and has a floor. The floor is what the whole-wave count lacked; it may prove as chosen as their counts. 3: `push/spread-of-paths` (first term; "on paths wander alone never ends ink's memory" is right without viscosity only). 4: Swantje's tension; 1c's loss. 5: `ideas/round_4` large-motion cards. *No hit:* the identity 1(a), the clock, the trio's end, walkers in the memory, the ceiling with J.
**Sources.** Drivas & Eyink (search summary); [Benveniste & Drivas](https://arxiv.org/abs/1401.0521) and Yeung et al. on backward spread (summaries); [Bowman, Krommes & Ottaviani 1993](https://www.math.ualberta.ca/~bowman/publications/rmc1.pdf) through our record; response formula, Lyapunov: textbook, from memory. No novelty claimed.
**Not checked.** A second hand on anything; 2, 3 between walls, 5: never run; hq > 0 at walls beyond the runs; S and Z beside these rules; whether a settled state exists with 1.
**Programs:** `alg.py`, `order.py`, `ink.py`, `inert.py`, `net1.py`, `net2.py`, `floor.py` (logs of the nets beside them); `lib/` holds the authors' copies. *Slips:* first net run stopped by a missing guard; net1 stopped by me after seven rows to try other nets. Nothing refused, no closed file opened, repository untouched.
