EXAMINER REPORT  mode=LINE, then EXAMINE  read at 270bd6d
**Status (coordinator, 28 December 2026):** not judged. The capped closure is no longer a candidate for the final equation (research rule 11), so an audit is asked only if it is taken up again; until then nothing here is quoted as a result.

# Do solved steady states depend on the ruler of the limit? (Wunhild, 28 December 2026)
**One hand, small nets, unjudged. Closure of push/held-trios, main flow held; no flow of the benchmark. Lines hashed and pushed (5527e5b) before the first solve with another ruler; no line changed.**

## Result
1. **Yes, the choice shows.** "Solved states don't depend on the ruler" is **contradicted by the lines**: 5 of 10 cells move by more than 5%, on three nets, at both steps, confirmed with a second limit routine. Largest: exchange .26 (worst wave .34), averages .20 (.31).
2. **It isn't only a matter of held waves.** A cell whose memory ends by itself under all four rulers moves by .15 (N1, 4 motions, .005). For such cells *alone* my lines ask for a second one, and the lined cells hold none: **no decision by the letter**. Two cells on a further net, added after I had seen this, both show (.08, .19). They are readings and don't complete the verdict.
3. **It grows with the number of motions, on every net and viscosity where two numbers were run** (table; S2 has one). The three cells that don't show are at the lower viscosity, two of them with the fewest motions. So they don't promise independence on finer nets.
4. **Whether the memory ends did not depend on the ruler:** the same waves are held under all four in every cell.
5. **Solving anew mostly enlarges it:** with the averages held, the same exchange moves about half as much where the choice shows (one cell: nearly as much).

This is no error bar, says nothing on which ruler is right, and chooses none.

## 1. The rulers
In small steps dG/da = (L - h - Q Lam) G. Q = 1 (energy, used so far), R^1/2, R, and F = stirring plus the exchange's gain in the steady state. **F could be defined in all ten cells:** as a fixed point (agrees with its own last march to 1e-4), always positive (least over largest eigenvalue >= .012). It keeps the flaw a judge named: where the limit acts, the births it cuts are not the F it measures with.

## 2. Solved anew with each ruler
Largest change between any two of the four rulers, over the energy ruler's size; base step / half step. In every cell that isn't flat the largest pair is energy against R.

| cell | net, motions, nu | held, all rulers | exchange dX | worst wave | averages dR | worst wave | class |
|---|---|---|---|---|---|---|---|
| E1 | N1 4 .002 | none | .005 / .003 | .006 | .004 / .003 | .004 | doesn't show |
| E2 | N2 4 .002 | none | .0001 / .0004 | .0004 | .0000 / .0004 | .0004 | doesn't show |
| **E3** | N1 4 .005 | none | **.153 / .150** | .206 / .203 | **.116 / .114** | .159 / .156 | **SHOWS** |
| E4 | N2 4 .005 | none | .043 / .040 | .053 / .050 | .035 / .033 | .038 | between |
| E5 | N1 5 .002 | none | .033 / .030 | .047 / .042 | .026 / .024 | .028 | between |
| E6 | N2 5 .002 | none | .006 / .005 | .007 | .005 / .004 | .005 | doesn't show |
| **H1** | N1 5 .005 | (1,0) | **.260 / .255** | .345 / .338 | **.201 / .197** | .309 / .300 | **SHOWS** |
| **H2** | N2 5 .005 | (1,0) | **.117 / .114** | .153 / .150 | **.100 / .097** | .123 / .119 | **SHOWS** |
| **H3** | N1 6 .002 | (1,0) | **.067 / .064** | .098 / .093 | **.052 / .050** | .063 / .060 | **SHOWS** |
| **H4** | S2 4 .005 | (1,0) (2,0) (3,0) | **.087 / .086** | .111 / .110 | **.076 / .075** | .095 / .094 | **SHOWS** |
| *extra* | S1 4 .005, energy and R only | none | .084 / .082 | .121 / .119 | .061 / .060 | .098 / .097 | (shows) |
| *extra* | S1 5 .005, energy and R only | none | .187 / .185 | .288 / .285 | .149 / .148 | .294 / .292 | (shows) |

- *With motions:* N1 .005: .15, .26 (4, 5). N1 .002: .005, .033, .067 (4, 5, 6). N2 .005: .043, .117. N2 .002: .0001, .006. S1 .005: .08, .19. Nothing is converged in motions.
- *With viscosity:* smaller at .002 than at .005 at the same number of motions. A known reason: with few motions the solved states at .002 hold much energy and forget fast (`push/solved-averages/`). It is no promise for low viscosity with enough motions.
- *Which way:* away from the energy ruler every wave gains energy in every cell that isn't flat, most with R (H1: +13 to +24% by wave; E3: +9 to +13%).
- *R^1/2 against F* is the closest pair in most cells (dX up to .06), but not always; and even they differ by .03 in E3.
- *Survivors do move:* H1 (1,0): .069, .062, .027, .031 for 1, R^1/2, R, F. In E3 the slowest growth goes from -.017 to -.094, -.14, -.15: the energy ruler is much nearer to holding that wave than the others are.

## 3. The averages held (the energy ruler's state, marched with each ruler)
Same numbers as lines, a separate question.

| | E1 | E2 | E3 | E4 | E5 | E6 | H1 | H2 | H3 | H4 |
|---|---|---|---|---|---|---|---|---|---|---|
| dXh, base | .002 | .0001 | .062 | .014 | .014 | .003 | .103 | .053 | .034 | .072 |
| half step | .002 | .0002 | .060 | .013 | .013 | .002 | .101 | .051 | .033 | .071 |
| worst wave, base | .003 | .0001 | .104 | .020 | .020 | .003 | .163 | .067 | .048 | .099 |
| reading | doesn't | doesn't | shows | doesn't | doesn't | doesn't | shows | **no decision** | between | shows |

H2 is above .05 at both steps, but the step moves it by more than a third of its distance from the line. In E4 and E5 the held state hides what the solved one has: "small with R held" isn't "small".
**When the limit works** in the cells without a held wave: only at early ages (E3: up to .64 lifetimes). There the choice enters through the first bend of the memory, not through its end.

## 4. Controls and checks
| | must | reads |
|---|---|---|
| C1 made-up state II, averages held, energy against R | show | .165 (.184); half step .158 (.179): **right** |
| C2 energy ruler from another start, H1 and E1 | not show | at most 6e-5; below 5e-6: **right** |
| C3 H1 with R against the auditor's program | .15 to .27; survivor .02 to .035 | .201; .027 (theirs .21; .027): **right** |

- *States:* all 80, and the 8 extra ones: residual <= 1e-5 at T and at 4T, least eigenvalue of R over the largest >= .01, energy sum over trios <= 4e-14, main flow the larger source in the sum.
- *Another start with ruler R* (E3, H1): the same state to 9e-5.
- *Second limit routine* (dual, shares nothing with the first), states solved anew: E3 with all four rulers, H1 with energy and R: same changes, .1531 and .2599. All its calls counted, none went to the first routine; the exchange differs by 2e-7 or less, a held answer by 4e-4.
- *Limit maps:* allowed, no allowed rival nearer, a wrong ruler's answer is beaten, small-step form right (`logs/capcheck.log.txt`).
- *Weakness of C1:* it doesn't test the solving. No made-up solved control was found (two tried, no solution). C3 stands in, and its answer was known.

## 5. Verdicts
| Claim | Verdict |
|---|---|
| Solved states don't depend on the ruler | **contradicted** (H1, second routine, two steps; also on other nets and numbers of motions) |
| - cells with held waves, alone | **contradicted** (4 of 4) |
| - cells whose memory ends, alone | **no decision by the letter:** one lined cell shows (E3, second routine), three don't, two between; both extra cells show |
| The end of memory depends on the ruler | **not seen** in 10 cells with these four. An auditor saw it with another limit (whole answer scaled), which isn't of this family |

What broke: "a least-change limit needs no further choice". It hits results that are quoted from one ruler, not the limit itself.
*For scale only:* in the same cell (H1) the form 1B differs from the energy limit by .04 in the exchange, and doubling its floor moves it by .05 (`push/held-trios/`). The ruler moves it by .26.
**My guess beforehand** was .1 to .5 for held cells and .02 to .1 for the others. Two held cells came out lower (.07, .09); the others spread wider both ways (.0001 to .15).

## 6. What small nets can't say
Which ruler is right. How large the change is with many motions or waves: it still grows here. Anything with a mean flow that answers: here it is held, so nothing limits the energy gained but the few motions. Anything on a real flow, a thin wall layer, or high speed. Four rulers don't bound the others: nothing says that a fifth stays inside.

## 7. Not done, slips
- All lined cells were run. The half-step limit "within a third of the distance" holds in every solved cell that has a class.
- The extra net was run with two rulers only, and after a look.
- One commit title (aef28dc) says "unread"; I had read six cells by then. No line moved; noted in `times.log.txt`.
- The first control runs used more threads than cores for some minutes; stopped and redone with one thread. `logs/ctrl2_failed.log.txt` holds the last attempt at the extra-growth control only.
- Second hand on the rulers only: coefficients, exchange, h and the iteration are the earlier authors' programs, copied unchanged.
- About 2700 marches in the solves, about 3.3 core hours. Row guard asked first: clear. Nothing refused, no closed file opened.
**Files:** `lines.md`, `times.log.txt`, `programs/` (`rulers_solve`, `cell`, `read`, `fixed`, `cmp`, `second_used`, `capcheck`, `ctrl`), `logs/` (`read_1`, `read_2` hold all pairs; `H_*` averages held; `C*` controls; `D_*` second routine; `S_*` second starts). They need `mine.py`, `solved.py`, `age.py`, `true_pressure.py`, `two_h.py` from push/held-trios beside them, and a folder `out/`.
