# How the lines apply to F4 (Drusilla, 2026-12-26). Written before any new net was solved and before I ran F4 on anything.
**Known to me:** all of round 1, and the author's answer with their screen-grade numbers (F4 over F3 by 1 to 6%, no four-swirl average broken on 15 nets, slow swirl moves E by up to 4e-5, g about 1.5). `lines.md` (94302f2d) is unchanged. Script tested: forms2.py 54e400dc with forms.py d26d0dbc.
**Seeds.** Six swirls 2061 to 2120; larger 2105 to 2108 (six corners), 2203, 2204 (seven); complex 2306 to 2310; ten scales with one swirl fed: 2061 to 2068, longest wave fed 1, the rest 0.001. Search B1: fresh cases (round 1's recipe with other case numbers).
**Exact answers:** random runs only, two time steps taken to step zero, c times step at most 0.08. c: walk up from 0.1 scale until theta falls below the target, confirmed by a ten times longer run, then refined to 1%. Settled: theta within 1%, error of d below 0.005. Counting and the bar (better median W of Edwards and direct interaction, on these nets) as before.

**F1-line, declared choices of F4. I decided:**
1. *Rungs alike.* The sentence holds one pure number: th_5 / th_4 = 1. It is moved to 1.5 and to 1/1.5. In F4's equation that multiplies c² S by 1.5 or 1/1.5. This treats F4 as F3 was treated, whose ratio 1 was also stated as a sentence.
2. *The plain mean.* It holds one number: equal weight of the two neighbours. Their ratio is moved to 1.5 and 1/1.5 with the sum kept (0.6 and 0.4).
3. Each is moved alone. h moves by "the more moved twin", as in round 1; the less moved twin and the mean are printed too. Kill if either choice moves h by over d/2 on half the counted nets.
4. The other choices (order of N4 and X, completion, which states count, N5 = N4) hold no number that can be moved. They are listed, not tested.
*Not blind:* round 1 and the author's "10% in S gives 5%" let me expect choice 1 near the line. I would rate it so for any form with such a ratio. Whether one assumption in words is allowed at all is the judge's question, not this line's.

**B1. I decided:**
1. The form now has a rule in time, so it is run in time with `rhs`, from round 1's starts: E and T from the draws. An empty swirl is started at 1e-12 (the author's proof needs E > 0; said so).
2. Energies, B2 and blow-up: as in section 3 of the lines, at any time.
3. Four-swirl averages are those the form itself uses, z = c Theta (b/2 - W) r. Broken in the steady state: kill, as for F1. Broken in time: kill if the bounds held at some moment of the run and are broken later. If they are broken from the start on, the cause can be my start (drawn T beside the form's own four-swirl averages); such runs are counted and shown, without a word.
4. Pass needs none found and the proof on paper. The proof covers energies only; with none found anywhere the word is "pass for energies, none found in N tries for four-swirl averages".

**G1.** Carried numbers: 10 (E, T); with the eliminated four-swirl states 25. As in round 1: if the two counts give different words, no decision. **D1, C, E, A:** nothing to decide. C1 uses random E and random r.
**F3, F1:** same nets, same program as round 1. F3's marked word stays; new and pooled counts (120 nets) are printed.
**Author's predictions:** (a) medians of h, F1 < F3 < F4, at both strengths. (b) wrong signs of F4 at most those of F3 plus one net, each strength. (c) marked nets at 10, 100, 1000 scales: distance to equal energies falls with a power between -0.8 and -1.2 from 100 to 1000; medians of h over its end value 0.58 and 0.71 within 0.05. (d) nets of the side check where F3 is too high: F4's miss not smaller, on more than half. Their kill: median W of F4 above F3's at both strengths, or wrong sign on a quarter of the counted nets.
