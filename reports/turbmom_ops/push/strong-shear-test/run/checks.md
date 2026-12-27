# Every frozen check of the plan, and where it is done (Gislind, 27 December, after the main reading; asked for by Ada)
"Enforced" means that the reading program itself changes the word. "By hand" means that a log shows it and a person has to look.

| Check (plan) | Line | Where | State |
|---|---|---|---|
| 5.1 exact program, one weak pair, held and not | 1e-4 | `ka_second.py`, `known_second.log`; by hand | met, 6e-5 or less |
| 5.1 form, all pairs, weak, S tau0 = 8, every choice | 1% | `ka_all.py`, `known_weak.log`; `ka_back.py`, `known_back.log`; by hand | met, .01%. "Carried back" only for one wave alone (.13% at strength 1e-5, .01% at 1e-7); in the net it isn't finite. *Departure:* strength 1e-5, not 1/16 |
| 5.2 no partners; uniform wind | 1e-6 | `ka_exact.py`, `known_exact.log`; by hand | met, 1e-8; 4e-7 |
| 5.3 S = 0, nu = 0; S t³ on three shells | none stated | `ka_form.py`, `known_form.log`; by hand | 8e-5 at 80 ages; third digit agrees within .002 |
| 5.4 exact, net 24 against 32 | condition 3 | `controls.py net`, `verdict.py`; ages enforced, see next line | met, .034 at most |
| Condition 3, "must not change the word when E's ends are moved by it either way" | | **was missing in the program** | by hand, see below |
| 5.4 half the step | .01 on every draw | `half.log`; by hand | met, 2e-5, 8 pairs only |
| 5.4 form, 40 against 80 ages | .05 | `verdict.py`: printed, **was not enforced**; now enforced | met, .031 and .022. *Departure:* 48 ages, not 40 |
| 5.4 form, both wave cuts | .05 | `verdict.py`: printed, **was not enforced**; now enforced | **MISSED, .93 and .43** |
| the same, wider cuts, after the reading was seen | .05 | `cuts.py`, `cuts_5to8.log`, `cuts_8to10.log` | largest change 7 to 8 .082 and .033, 8 to 9 .079 and .027, 9 to 10 .020 and .016. Whether this may give a word is with the judge |
| Conditions 1, 8: gain in C = G R; reference case | .001 | `form.c`; `ka_reference.py`; by hand | met, 2e-6 |
| Condition 2: E, two readings, 2000 redraws, bar | | `verdict.py`, `reading` | done |
| Section 4: both partner averages; bar above .15 | | `verdict.py`, `word`; enforced | bars .026, .035 |
| Condition 4: E at S = 0, upper end | .25 | `verdict_S0.log`; the wording is by hand | met, .19 and .13. The form's own error there: .0003 at most |
| Condition 5: C4 cancels only "not killed here" | | printed; by hand | to 1.5 tau0 E is .26 to .32 |
| Condition 5: C3's sentence | lower end .5 | `controls.py C3`; enforced | running |
| Condition 6: two strongest pairs; halves; less than 1 tau0 left | .1; twice the bar | `verdict.py`, `tails`, `word`; enforced | all ages count |
| Condition 6: reruns above stretch 5 | .01 | `run_exact.py`; enforced | none needed |
| Section 6, signs of fat tails: strongest 1% above .1 of the average | .1 | `tails`, printed; by hand | .024 at most |
| Section 6, signs: bars falling as 1/sqrt(draws) | none stated | `extras.py`, `extras.log`; by hand | see the log |
| Condition 7: tau0 | | `read0.py` | done, 1.1261 |
| Condition 9: sentence beside every word | | `verdict.py` | done |
| Section 2: v and -v; fixed places read too; energy by component with every table | | `run_exact.py`, `verdict.py` | fixed places in `extras.log` |

**Condition 3 by hand:** moving E's ends by .034 leaves the lower ends at .57 and .61, still above .5; so the net alone doesn't change what the lines say. The word stays "no decision", because of the wave cut.
