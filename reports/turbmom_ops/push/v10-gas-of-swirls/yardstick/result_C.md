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
- *sigma by size:* known to **a few per cent of the total,** a shell; small and large box differ by up to 4.2% (.8) and 3.9% (1.6), more than scatter. *E(k,t) by shells:* no trustworthy error yet; the two boxes' shells differ by up to 16%. Both rest on shells that were filed wrongly and mended afterwards. **Not to be used until the draws have been made again with a clean record** (`build_C.md`, last section).
- The box's part is mostly the scatter of the small box, not a seen difference: \|d\| is .5 to 1.1 of its e. It is an upper figure: the box used is twice the one it is compared with.
**What this can tell apart.** A miss below 7.6% at .8 or 8.4% at 1.6 can't be told from none. A miss just above that, at one time, decides nothing either: "twice the bed's error" is no confidence level. **The two times are close to one test:** their errors go together (correlation about .8).
**Checks:** the program's six (`validation/turbmom_v10_flow_c_checks.log`); grid and scatter lines passed; without swirl on swirl the endless-box sum over shells gives Ermengild's independent numbers to 4e-5.
**Faults found and mended on the way:** the ride check's reference run; shells that took both borders into even sizes; an angle average in the shell formula (caught by the check above). None touched total sigma.
**The estimate was sharpened after the errors had been seen, before any value was** (`build_C.md`). It differs from the plain one by .2 to .7 plain standard errors. *From the audit:* it doesn't sharpen sigma at the deciding times (variance .96 and 1.07 of the plain one); the bed's error fell there because |d| happened to come out smaller. That is chance. By the plain estimate the bed's error is 5.1 and 5.2%.
**Not done:** any closure; steady or strong shear; other start, viscosity or times. Values can be made by anybody from program and seeds: "blind" is a declaration. Worse, by the audit: the answer without swirl on swirl stands on public pages, and the pilot and the gate report say roughly how much swirl on swirl changes it, so a rough estimate of the deciding values can be made from public files.
