JUDGE REPORT  mode=DERIVATION  item="v4 the law at one time and the answer"  commit=39fcd347d  (Hallveig)
VERDICT: UNSOUND (the formulas and the equal-F example stand; the headline, the converse conclusion and the swirl-3 statements do not).
Reason: the example rules out only "P without the motion's couplings"; a committed log contradicts the converse conclusion under formula (1); the swirl-3 numbers depend on solver range and node limit.

FINDINGS (my scripts ran on copies in my own directory, since removed)

1. [decides] The headline doesn't answer the question where the motion is known. The two "trios with exactly the same law" differ in coupling g, a term of the motion. Given L, n, the couplings and stirring, G_ab(t) = average over P of d f_a(t,x)/dx_b, where f solves the known backward equation: P and the motion fix it. Section 3 itself gets every time derivative of G at 0 from the known motion and P. What is missing is a solution or closure of the motion, not a further law of nature. "Same P, other motion, other answer" needs no trio: du = -n u dt + noise with F = 1 has law N(0,1) for every n, and answer e^(-nt). So "In section 2 all the rest is the same" and "A law for P, however good, leaves the answer open" are false as written.
Acceptable: "P alone, without the couplings, doesn't fix the answer; with the motion known it does, but only through its two-time solution."

2. [decides] "So in this trio the law's finer shape hardly matters to the answer once the motion is known" holds only for the derivative form (2). I put the same wrong law (Gaussian, true E) into both, degree 18:
 - derivative form: largest miss .0004, .0017, .0026 at g = .5, 1, 2 (as on the page);
 - formula (1), the page's formula: .025, .046, .056 (swirl 3). At g = 2, t = .5 it gives .104 against .0705, 47% high.
logs/answer_held.log.txt, committed beside the page, already shows the second row (its "Gaussian" lines).

3. [decides] Swirl 3 is not solved, converged or shown to fail. heldown.py, same equations and end condition:
 - with max_nodes 4000 raised and finer continuation, ranges of 5, 6 and 7 widths give solutions at g = .5 and .75. "Past .6 it fails in mine too when the range is widened" is a property of the solver setting.
 - at g = .5, <xyz> = -.1334, -.1346, -.1355, -.1357 for ranges 4 to 7 (truth -.1175). The energy account stays at 1e-3 or worse (1e-5 for swirls 1 and 2). Range 8 stopped at g = .3 in my run.
 - at ranges 6 and 7, M is not positive over a small weight (7e-6 to 7e-5). So "14% off at g = .5" is not shown to be a possible answer; this leans to Eydis's "no possible answer".
The page's "range of q [is] numerical" is not met here: the answer has not stopped moving (rule 11).

4. [limits] "If the stirring is white in time, P is smooth and the ends vanish" is false as an implication. With only swirl 3 stirred, x1 = x2 = 0 is invariant, so delta x delta x Gaussian is a settled law: singular, S1 undefined, while swirl 1 still answers a nudge. It needs a condition on which swirls the noise reaches (all here).

5. [limits] "Cubic alone doesn't help" is overstated. At weak coupling it is worse for swirls 1 and 2 (confirmed, b.py), but it cuts swirl 3's much larger miss: max error/g^2 .167 to .083 at g = .05. At g = .5 (a.py, t = .25) swirl 3 goes from .023 off to .010; at g = 2, from .056 to .003. The worst miss over swirls falls.

6. [limits] Numbers without a committed log: Bergdis's programs have none, yet the .0007 nudge check and "worse than with pairs alone" rest on them. mc.py covers only g = 2, swirl 3, t up to 1; its t = .5 gap to the truth is .0009, above the quoted .0007 (about 1.3 standard errors, so agreement itself is fine).

7. [limits] Unlisted choices: the far-end condition j = R/w ("the solution that doesn't run away"), continuation in g from zero (which solution counts), and the solver's node limit, which changed an outcome (finding 3).

8. [minor] ".239, .408, -.490" are not "fourth-order averages" but <u_b^2 u_c^2> - E_b E_c. "That one choice leaves it without an answer is an argument, not a rule" can't be parsed.

CLAIMS
- Formulas (1), (2): sound with limits (finding 4). Coloured example (1+t)e^-t: sound.
- Equal F gives the same Gaussian, unique: sound (noise on all three). Table: sound, reproduced.
- "The law at one time doesn't fix the answer": sound only for P without the motion; unsound as answer to the question.
- Converse numbers: sound for form (2); the concluding sentence: unsound.
- Short-time order counting: sound. Cubic term, balances in nets: sound. "Cubic alone doesn't help": sound with limits.
- Exact fourth-order relation: sound. Quartic formula: sound (my own Fokker-Planck solve gives .1009, .0891, -.1006); 37%: sound.
- "Rename or supply", false at order g^2: sound.
- Own solve, swirls 1 and 2: sound with limits (logged at g = .5, 1, 2). Swirl 3: unsound.
- Nets, and "all three held leaves only the Gaussian": sound under the claim as worded.
- Section 5: item 1 unsound; item 2 sound; item 3 sound with limits.

REPRODUCTION: early, equal, trio, held and heldown (all three holds) match their logs, apart from signs of zero and 1e-16 residues. I diffed directly; tools/verify_logs.py was not used.

MAY SAY: white-noise-stirred trios of equal F share one Gaussian law and answer differently as the coupling changes. With swirl 1 or 2 held, the held-state equations give exchange within 1.3% on this trio at the g shown. The quartic part of ln P at order g^2 is fixed by the steady equation.
MAY NOT SAY: that P plus the known motion leaves the answer open; that a separate law has been shown to be needed or unneeded; that the law's shape hardly matters in formula (1); any number or failure point for swirl 3; anything about nets, unstirred or real flows.

NOT CHECKED: the cited literature (Agarwal; Falcioni et al.) and novelty; the Steinunn search; bergdis/held.py and c.py as run (c.py's result I rederived independently); Eydis's program (page and tables list read, not run); g values not in the logs. No closed file opened; nothing edited or committed.
