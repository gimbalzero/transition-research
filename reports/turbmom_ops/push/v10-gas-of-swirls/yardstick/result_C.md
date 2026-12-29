# Flow C: the bed's errors (Hallveig, 29 December 2026; **no value of the flow on this page**)
**AUDITED (Asdis, `../../../judge/push_v10_flow_C_audit.md`, whose wordings bind): upheld with limits. Total sigma and <u'²> stand with their errors, checked with a second program to 2e-5. The errors first given here for sizes and memory were too small and are corrected below; E(k,t) had none.**
A weak sudden shear on decaying round swirls in three dimensions, first order in the shear ([build_C.md](build_C.md)). 12 draws in a box of 4 pi, 40 in a box of 2 pi as the check. Values are in a file outside the repository; hash and errors in `bed_C2.log.txt`.
**In per cent of the quantity:**
| t | .4 | .8 | 1.2 | 1.6 |
|---|---|---|---|---|
| *sigma:* scatter (one standard error) | .6 | 1.1 | 1.3 | 1.3 |
| box, \|d\| + e | 2.1 (1.1 + 1.0) | 3.7 (1.9 + 1.8) | 4.1 (1.9 + 2.2) | 4.0 (1.3 + 2.7) |
| grid | .01 | .01 | .01 | .01 |
| **bed's error** | **2.2** | **3.8** | **4.3** | **4.2** |
| *<u'²>:* bed's error | .1 | .4 | .9 | 1.5 |

- *v now with v earlier on bare paths,* box included: **2.3 to 2.7% of the value at age 0** (scatter alone .7 to 1.0%).
- *sigma by size and E(k,t):* next section; audited, upheld with limits.
- The box's part is mostly the scatter of the small box, not a seen difference: \|d\| is .5 to 1.1 of its e. It is an upper figure: the box used is twice the one it is compared with.
**What this can tell apart.** A miss below 7.6% at .8 or 8.4% at 1.6 can't be told from none. A miss just above that, at one time, decides nothing either: "twice the bed's error" is no confidence level. **The two times are close to one test:** their errors go together (correlation about .8).
**Checks:** the program's six (`validation/turbmom_v10_flow_c_checks.log`); grid and scatter lines passed; without swirl on swirl the endless-box sum over shells gives Ermengild's independent numbers to 4e-5.
**Faults found and mended on the way:** the ride check's reference run; shells that took both borders into even sizes; an angle average in the shell formula (caught by the check above). None touched total sigma.
**The estimate was sharpened after the errors had been seen, before any value was** (`build_C.md`). It differs from the plain one by .2 to .7 plain standard errors. *From the audit:* it doesn't sharpen sigma at the deciding times (variance .96 and 1.07 of the plain one); the bed's error fell there because |d| happened to come out smaller. That is chance. By the plain estimate the bed's error is 5.1 and 5.2%.
**Not done:** any closure; steady or strong shear; other start, viscosity or times. Values can be made by anybody from program and seeds: "blind" is a declaration. Worse, by the audit: the answer without swirl on swirl stands on public pages, and the pilot and the gate report say roughly how much swirl on swirl changes it, so a rough estimate of the deciding values can be made from public files.

## By size, from the repeated run (21:19 UTC; `sizes_C.log.txt`)
**AUDITED (Jofrid, `../../../judge/push_v10_flow_C_sizes_audit.md`, whose wordings bind): upheld with limits. The table holds; E(k,t) is an estimate, not an exact input.**
All 52 draws made again, each wave filed under its exact size. Total sigma, <u'²> and memory equal the first run to 8e-11. Shell n holds n - .5 <= k < n + .5.
| bed's error, shell | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| sigma, t = .8, per cent of **total** sigma | .8 | 3.6 | 1.9 | 2.5 | .5 | .2 | .3 | .1 | .1 |
| sigma, t = 1.6 | 2.4 | 3.6 | 3.9 | 2.1 | .4 | .2 | .1 | .1 | .1 |
| E(k,t), t = .8, per cent of **that shell** | 5.7 | 6.5 | 4.9 | 2.3 | 3.0 | 2.6 | 2.3 | 2.5 | 4.9 |
| E(k,t), t = 1.6 | 14.4 | 5.7 | 3.9 | 2.0 | 4.9 | 4.0 | 4.0 | 3.6 | 4.7 |

- **The first reading of this record was wrong at small sizes, and the reading was changed after its errors had been seen** (`sizes_C_first.log.txt`: E of shells 6 to 9 off by 5 to 26%). *Cause:* a window of waves was corrected for its width with the shape of the starting spectrum, which falls far more steeply at large k than the later one. *Now* each window is corrected with its own shape at that time, found by repeating (12 rounds, a numerical limit). *Test with a known answer,* a made-up spectrum with a gentle tail: before, off by up to 1.9% (large box) and 5.8% (small); now 1.4 and 3.3% at shell 1 and at most .9 and 2.3% above it. The viscosity-only test couldn't show the fault: there the shape hardly changes.
- Shell 1 is poor: few waves fit into the box at that size.
- *From the audit, on the mended reading:* the reason for the change holds without the result, but my committed test doesn't show the fault at its size. The judge's own does: with a tail shaped like the data's, the old reading misses shell 9 by 8% (large box) and 29% (small), the new one by .1 and .3%. A second route from the same records agrees within 1.3% for shells 2 to 9 and 3.2% for shell 1. The first reading is the script with 0 rounds, bit for bit; its own script wasn't committed.
- **E(k,t) may be put into a closure only as an estimate,** for a diagnosis, never for a pass or a fail:
  - 2 to 14% a shell; up to 7.5% at single k from 2 to 9.5; 28 to 101% at k = .5; nothing below that.
  - At t = 0 take the exact start spectrum, not the file: the file keeps the draws' scatter there (up to 11%).
  - Errors exist at t = .4, .8, 1.2 and 1.6 only, and nothing is known of how errors at different k or times go together. So they can't be carried through a closure that adds up over k and the past.
  - Below k = 2 use a smooth curve through the points: straight lines miss by about 20%.
- **The nine shells don't add up to "the draws' value" of total sigma** (1.0% off at .8, 1.5% at 1.6). *Cause (audit):* the two are different estimates; at 1.6 most of the gap (1.24%) is there before any reading by size, at .8 most lies above k = 9.5. It is inside the total's error. The total of 32815fb stays the value.
- A shell given as .1% of the total isn't thereby accurate in itself; for shells 7 to 9 the choice of reading alone moves sigma by up to .2% of the total.
- "Endless box" is a reconstruction from a box of 4 pi, not a run without a box.
