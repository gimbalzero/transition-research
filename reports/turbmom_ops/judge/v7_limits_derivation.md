JUDGE REPORT  mode=DERIVATION  item=`v7 limits the equations own, page section 13`  commit=716a7f37d2706ebb646d554d860a52db0026b68f  (Thurid, 29 December 2026)

# VERDICT: UNSOUND as worded (13.1's reading, 13.3 second pair, 13.4's "answered"). The algebra of the Kelvin mode is right; the table stands only as "no such limit shown", with gaps

One sentence: uniform shear has no turning factor in unbounded Kelvin modes, but phases of components do move, only v's linear memory is ended by pressure, and several "yes" and "no" entries go beyond what is shown.

[H] by hand, [K] own program (`push/v7-kept-and-dropped/judge5/`; copy `.py.txt` to `.py`; `steiner.py M nets spread dt sizes...`). [P] page = `push/v7-kept-and-dropped/page.md`.

## Claims
| # | Claim | Ruling |
|---|---|---|
| 1 | 13.1, shear and phases | **UNSOUND as worded.** A narrower sentence is sound |
| 2 | 13.2, table and reading | **SOUND WITH LIMITS** as "not found"; **NOT SHOWN** as "no" |
| 3 | 13.3, standing memory | **SOUND WITH LIMITS** |
| 4 | 13.3, spread of strengths "arrives as 1/n. Stops" | **NOT SHOWN** |
| 5 | 13.4 wording | **Closes more than is shown** |

## FINDINGS (most serious first)

**1. [decides 1] "Never its phase" is false, and "real M" is no reason.** ([P] 13.1 and the "For Ada" 21:22 item.)
- What holds [H]: in unbounded uniform shear without rotation, following the wave, the propagator is real and has no turning factor. v of each leg is multiplied by a positive number (k0²/k², times viscosity); u and w get real multiples of that v added. So the v-v-v part of a trio keeps its phase exactly.
- What doesn't: every part with u or w mixes numbers of different phase. One realisation [K, `linear.log` A]: the u-u-u phase goes -0.08, +0.93, +0.65 radians at S t = 0, 2, 8; w-w-w -2.46, +0.36, -0.07; v-v-v stays at +2.45. An average of three is mapped by the same real tensor product, so the same holds for it. A real number can also change sign. "Only changes sizes" (For Ada) is wrong too.
- "Real M" doesn't give the conclusion [K, C]: rotation alone has a real M with eigenvalues ±1.414 i, the very waves of the table's third row; shear with rotation too. Pure shear has no turning because everything is driven by the one scalar v, not because M is real.

**2. [decides 1] "What ends its linear memory is pressure's 1/k² on v and viscosity" is half wrong.** Pressure ends v only. For k_x and k_z not zero, inviscid, u and w tend to constants: from a start in v, |u| 1.349, |w| 1.351, |v| 2e-6 at S t = 1000 [K, B; also H from incompressibility]. Their memory is ended by viscosity alone (or by the swirls), not only for k_x = 0. The time (nu k_x² S²)^(-1/3) holds for k_x not zero.

**3. [decides "safe to hand on?": no] Heights, walls, other U(y).** All three change it.
- *Different heights:* with Fourier waves along the wall only, carrying turns a trio by exp(-i Σ k_x U(y_m) t). The k_x add to zero, but the rate is zero only for equal heights (or a special choice); for kx = (1,1,-2), U = y, heights (0, .5, 1) it is 1.5 [E, H]. This is the same physics as k_y drifting: v's fall "through pressure" (Orr) is vorticity at different heights running out of step, seen wave by wave. "Shear alone gives no dephasing" reads as the opposite.
- *Between walls:* there is no k_y. Plane Couette, a perfectly uniform shear, has linear modes that turn: least damped growth -.2335, turning rate ±.3685 (kx = kz = 1, Re 200, two grids) [K, D]. Real M in a box does not mean real eigenvalues.
- *U not uniform:* i k_x U and i k_x U'' stay in the operator; waves with frequencies and critical layers. Nothing in 13.1 covers it [H].
- *"At one point":* right for one time and for carrying terms alone, by homogeneity along the wall, for moments of any order. It says nothing about two times (a fixed point is swept), nor about the shear's other terms, nor about a memory.
- **The project's first stage is flows between walls. 13.1 is about none of them.**

**4. [decides 2] The rows.** (Entries the page calls "yes" are not checked on any exact case.)
- *Weak exchange:* yes at second order, for a Gaussian start or white stirring (not said). Right that nothing puts a self-fed turbulence there ("as strong as its own shear lets it get" is words, not shown).
- *Strong shear: "yes" NOT SHOWN.* Among waves uniform along the stream, (v,w) obey 2-D motion with no S in it [K, F; H], and u is carried and fed by v, so S only sets the unit of u: **S scales out; it is no small parameter for them at all**, and their exchange is not weak. The page's own "u grows on v" says the limit is not uniform in time. It holds for tilted waves over a time short against the swirls', not as a settled state.
- *"An output, not a parameter":* right for a steady self-fed flow with only geometry, fluid and force (the goal's flows). Not in general: in a suddenly sheared or a stirred sheared box, shear over the swirls' rate is set from outside.
- *Fast rotation:* (from memory, Galtier not read) the kinetic law is for the 3-D waves; the motions uniform along the axis keep strong exchange of their own. So "fewer numbers than the flow" holds for the wave part, not for the rotating flow. The page notes the drop and still says yes.
- *Box endless: "no" NOT SHOWN.* The record it cites (`judge/push_many_waves_audit.md`) is a model shear flow, finite (192 waves), and its "What may not be said" forbids exactly "it never fades" and "any limit for endless waves". By that judge's words this row is open.
- *Directions:* "open" is fair. The quoted words are in [Clark et al.](https://arxiv.org/pdf/2105.15163) section 2.2 (that section read): Fournier, Frisch and Rose "No obvious simplifications were found"; the same paragraph records a later dispute over the pressure's role.
- *Viscosity to zero:* "large ones are as before" is by hand. In wall flows Re to infinity does more than add small swirls: see finding 7.
- *The reading* says "for these six, no" with one of the six open and one (endless box) unshown. **Also the question:** as written in 13 ("is there a parameter ... whose limit ...") rows 1 and 3 answer *yes*. The "no" answers a narrower question, "does a non-rotating turbulent flow sit at such a limit", added after.

**5. [decides 4] "Arrives as 1/n" is a count, and the page's own judge struck out the same move.** The algebra is right: C_bc enters dT_abc/dt by A_a C_bc beside A_a R_b R_c. But (i) that C_bc is of order 1/n is section 8's count, which its run did not bear out and Gudrid upheld "entry by entry only"; (ii) an energy takes the sum over its swirl's trios, and Aslaug's check asked for the path "into one energy", not into one trio. Screen [K, `steiner*.log`]: nets where any two swirls share exactly one trio (Steiner triples, as the page's case), random couplings summing to zero, scaled n^(-1/2), no loss, Gaussian strangers, unlike energies, 6 nets to n = 19 and 4 at 25 and 31:

| trios a swirl n | 4 | 7 | 10 | 13 | 19 | 25 | 31 |
|---|---|---|---|---|---|---|---|
| rms C_bc/(R_b R_c), t = 1 | .216 | .215 | .205 | .163 | .104 | .085 | .079 |
| the same, t = 2 | .185 | .179 | .179 | .137 | .084 | .057 | .057 |
| C part over R R part, summed into d²E/dt², t = 1 | 1.34 | 1.12 | .92 | .68 | .46 | .53 | .41 |
| the same, t = 2 | 1.20 | .93 | .73 | .83 | .71 | .53 | .50 |

Flat to n = 10, then falling (entries roughly n^-0.6 to n^-1; the summed part slower and unsteady). This doesn't refute 1/n for large n. It shows it isn't established, and that at 31 partners what reaches the energies is not small: about half the R R part (that part partly cancels, which enlarges the ratio). Half step on n = 4, 13: same to the digits shown.

**6. [limits 3] Standing memory.** First half right: in the exact Mori formula for a settled state, with the constant kept, the projected force has no mean, so a plain |<trio>|² is not in the memory (given that the projected motion mixes, not shown here). "Zero at a Gaussian start" is no reason: the standing part is about late ages. "Adding it counts exchange twice" follows for adding to the *exact* memory, which needs nothing added; it is not shown for a closure with a built memory. It does not remove Solrun's finding that single and pair memories can't hold the plain trio correlation's standing part.

**7. [limits 2 and 5] Parameters missing from the list** (I name them; none is shown to give a "yes"):
- *Reynolds number to infinity in wall flows:* vortex-wave interaction states (Hall & Smith 1991; [Hall & Sherwin 2010](https://www.cambridge.org/core/product/identifier/S0022112010002892/type/journal_article), search summary only): one wave, rolls and streak, the other exchange dropping out. A limit of a non-rotating flow that the equations own. These are particular states, not turbulence statistics.
- *Distance to where motion first lasts:* small exchange only at a supercritical onset; in the wall flows that start at finite strength it gives none (from memory).
- *Stratification:* a second outside frequency, with motions that have none, as in rotation.
- *Stirring* (rate, correlation time; strong friction belongs to row 1), *box shape* (thin: toward 2-D; narrow: few waves, not fewer numbers than that flow), *distance to a wall* (exchange weak against viscosity, but driven from above, so not closed).

**8. [minor] 13.5** "nobody has asked how good a memory must be": on our record perhaps; in print, closures' answers are known to move with the chosen memory time (EDQNM's constant and the Kolmogorov constant; from memory). Not checked further.

## Choices not listed (section 6 doesn't cover 13)
The wave followed (Kelvin, unbounded) in 13.1; which "memory of a trio" (one time, two-time correlation, answer to a nudge); "exact in a limit" as the only way to count; "non-rotating turbulent" added to the question; the six parameters.

## WHAT MAY BE SAID
- "In unbounded uniform shear without rotation, followed wave by wave, linear motion has no turning factor: v only shrinks or grows by a positive factor; u and w take on real multiples of v, so their phases can move. Pressure ends the linear memory of v; that of u and w ends by viscosity or by the swirls."
- "None of the parameters looked at is shown to take a non-rotating turbulent flow to a limit where a trio's memory follows exactly from fewer numbers while exchange survives. Weak exchange is such a limit, and nothing puts self-fed turbulence there. Directions, box size, strong shear and Reynolds number in wall flows are open; the list is not complete."

## WHAT MAY NOT BE SAID
- "A uniform shear never puts a trio out of step", "only changes sizes", "shear alone gives no dephasing", to anyone, and least for wall flows.
- "Version 7's question is answered", or "no parameter takes a flow there".
- "Strong shear gives the memory"; "an endless box keeps the rings"; "strengths arrive as 1/n, so they don't matter".

**13.4** should not be upheld as it stands. "Answered for the parameters listed" counts "directions", which the table itself calls open. "For flows without outside waves" includes wall flows, on which neither 13.1 nor the table argues. Its reopeners miss the simplest one: any row whose reason fails (strong shear, endless box).

## NOT CHECKED
Galtier 2003, Hall & Sherwin (search summary only), Fournier's papers, novelty, the earlier sections beyond what 13 leans on; a continuum or walled version of the three-height turning; Steiner nets past n = 31, with loss or stirring, or a second half step at other sizes (largest single-draw energy drift 1.6e-2 at n = 7); whether projected motion mixes. No closed file opened, no wall flow solved (finding 3 is a linear eigenvalue problem, no flow), nothing refused.
