# Whose memory does the shear stress feel? Paper and trial program (Thordis, version 7)
**Status (30 December 01:52 UTC).** *Found:* section 15's sum rule of -2/3 is **not** right for "multiply theta" (section 2). *Parked:* a small stirred solver of my own (section 3), on Yrsa's word that the judged `endless*` programs are used instead (page sections 15.1, 15.2). *Next:* trial and plan on those. HINT, one hand, unjudged.

## 1. Is it done already?
**Not found**, here or in print: the response of the shear stress to the memory (or strength) of one class of trios. Searched by search summaries only (four searches), so "not found" is weak.
- *Near kin in print.* Which trios move **energy**, and whether that is local: long studied. Distant trios as the main source of small-scale lopsidedness (Yeung & Brasseur; Brasseur & Wei; read only in a search summary). Weak shear in Kaneda's theory, with the shear-stress spectrum going as k^-7/3 and two constants (Ishihara, Yoshida & Kaneda 2002; Yoshida, Ishihara & Kaneda 2003: on our record, not re-read by me). The 2003 work is closure 2 below in the inertial range; it asks nothing about classes.
- *Ours.* Version 2's switch-off runs **removed** classes of exact interactions and mostly could not tell (theory book, section 4). `push/shear-averages/` and `push/memory-sheared/` test whether memory along paths is right in shear, not where it matters. `first_principles/fp29_edqnm_shear.py` solved pair averages in shear on a 3-D net, with one matched constant and the shear left out of the memory.

## 2. The sum rule
"Multiply theta" and "multiply swirl-on-swirl" are two operations. Section 15 names the first and derives the second.

**Right, and stronger than written, for strength.** Multiply the swirl-on-swirl term of every trio by c, c² = lam. Then v = c u obeys the old equation with the same viscosity, shear and box, and c² times the stirring power P. So uv(lam, P) = uv(1, lam P)/lam, exactly, and

    s_all = d ln uv / d ln lam = -1 + m,      m = d ln uv / d ln P  (same viscosity, shear, stirring shape)

- Far from viscosity m = 1/3 and s_all = -2/3: **section 15's number is right.**
- *With viscosity or a finite range* the number is not -2/3 but -1 + m, still exact, and the same program measures m. With no exchange uv goes as P, m = 1, s_all = 0.
- It holds for a pair closure if the factor stands wherever a coupling squared stands: in the exchange, **and** in the forgetting rates.
- The classes' s_c add to s_all.

**Wrong for theta.** Take theta -> lam theta in the exchange, with each closure's forgetting rates computed by its own rule. Far from viscosity the flux is then lam E^(3/2) (rate goes as E^(1/2)), so E goes as lam^(-2/3); the lopsided part's loss rate goes as lam^(2/3); **uv goes as lam^(-4/3), not lam^(-2/3)**. And once the shear stands inside the memory, its part holds theta twice and scales differently from the exact production, so there is **no closure-free sum at all**.

| What is multiplied, for every trio | Sum, far from viscosity |
|---|---|
| A. strength: coupling squared, wherever it stands | -2/3, any pair closure |
| B. theta in the exchange only; rates by their own rule | -4/3 without shear inside the memory; else depends on the closure |
| C. theta in the exchange and inside the rates' equation | -2/3 without shear inside the memory; else depends on the closure |

**What this means for the question.** A measures how much the stress feels a class's *exchange*; B how much it feels the class's *memory*, which is what a memory rule gets wrong. They are different questions and both can be run.

## 3. Parked: a stirred, settled solver of my own (screen; not refined further)
`stress.py.txt`: Kaneda's response equation for the round stirred state, then the first-order answer to a uniform shear with the shear acting on the pair averages only (the memory stays round), so **not** memory along paths. At first order the answer is two functions of wavenumber, so it costs a minute. Logs: `check`, `trial`, `plateau`, `err_*` (`err_*` runs stopped where they stood).

- **It works:** round transfer equals the scalar form to 1e-10; a lopsided trio conserves energy to 1e-16; the assembled operator equals a direct 3-D integral of the whole tensor to 0.4% at 8 bins an octave; the strength sum equals -1 + m to five figures.
- **What it shows** (nu = .02): theta-only sum -1.27 to -1.28 against strength -0.659.
- **Traps for any such map.** (1) One sample point per trio cell converges slowly: Kolmogorov's constant 1.60, 1.64, 1.66 as cells are split 1, 2, 3 (Kaneda 1.72), and the one class tried moves from .18 to .155 of the sum. (2) The answer to weak shear has a slow tail from scales larger than the stirred ones: moving the lower end from 1/4 to 1/16 takes that class from .12 to .20. A range must be moved until this stops.
- **Seen:** the values of one class (w 0.1 to 0.25), no other. Shares of |exchange| for all four classes were printed; they move with the grid.
