JUDGE REPORT  mode=DERIVATION  item=`push/possible-from-start/plan.md`, sections 1, 2, 4  commit=206484cb  (Sigrun)

# VERDICT: SOUND WITH LIMITS
The main result stands, by hand and by a second program: without cap, (1) and (3) to (8) with C = G R give a negative average from possible starts, at the first power of time where they can. **Two sentences need correcting: the named cause, and "the fault is C = G R".** With 1c's cap, the same start stays possible.

## Rulings
**1. Growth at t^4: SOUND.** By hand: the empty part starts as u_n = (t²/2) a, so exactly
R_nn = r t^4/4 [kap² + sum over pairs of kap_q²] (Gaussian, independent pairs). The bound kap² r t^4/4 is right for the exact flow, which lies above it. The form gives kap(kap+h) r t^4/12 + gain. The gain is treated rightly.

| R_nn/t^4, their three pairs | by hand | run |
|---|---|---|
| form | .104 | .104 |
| needed | .736 | .737 |
| exact, 40000 draws on the same waves | .983 | .975 |

- *The start is possible:* real, divergence-free, Gaussian. The exact equations cut to the same waves also keep averages possible, so the cut isn't to blame.
- *Condition:* negative at once if and only if gain/(r t^4) < kap(2 kap - h)/12. "Unless h >= 2 kap" must read h/kap >= 2, since kap is negative in all their cases. [minor]
- **[limits] The gain often does fill the gap.** "Falls as 1/(number of partners)" helps only if the partners share a preferred direction; otherwise kap² falls alike. Negative at t^4 in wave k: 51, 41, 34, 25, 21% of random starts with 1, 2, 4, 16, 64 pairs; 53, 74, 80% with 4, 16, 64 pairs of like direction. So "from possible starts", never "from every one-direction start".

**2. Own program (`own.py`, iterated trapezoid): CONFIRMED.** Committed trio -.0430. Their start -.0662 of the total at t = .95, the same with 24 and 48 steps.
- *Slightly filled:* their filling touches wave k only; partners and bent waves stay on the border. I filled **every** wave: 1, 3, 10% give -.060, -.049, -.023. So starts strictly inside the possible fail too.
- *Another start of mine* (three pairs) goes only to -.0044, in a partner wave, and not at all with 3% filling. Of eight random starts filled by 1%, seven go negative (-.001 to -.042; one step size).
- [limits] The -6.6% isn't the size of the t^4 effect: by then the form has emptied the *full* direction too (R_mm -.10, exact +.13).

**3. Cause: NOT SOUND as named [decides the wording].** The exact t^4 term is three equal parts: kap²/12 from R(t'), kap²/12 from forgetting *at places*, kap²/12 from trios that hang together at t'. The form lacks the third, and has h where kap stands in the second. Shortfall on their start: **.245 from the trios, .470 from h (on paths) in place of kap (at places)**, since h is about -kap there.
- In the form's own reading, on paths, C = G R is *right* at second order without main flow and viscosity; the next-form page (section 2) and the two-curves ruling say so. So "the page's dropped D" is the wrong name: that D is zero here.
- *What may be said:* "The one-time exchange is right only to second order in the partners. At fourth order it treats the trios as strangers at each earlier moment, and uses an answer read on paths for averages at places." With h = kap it still fails in 3 to 11% of my random starts with two or more pairs, and never with one pair.
- *The scattered part isn't to blame:* right; it is exactly zero here.
- *1c without cap, same leading term:* right. Run without main flow: -.0666; filled by 1%, -.0603.

**4. Shear and viscosity: SOUND.** By hand: linear motion keeps a one-direction swirl one-direction, and the empty direction moves with it. S and Z change the answer by one more power of time. Run with S and Z on (checked against the exact second-order answer, miss 4e-4 or less, falling as step²): lowest/t^4 tends to the same -.63 at S = 1. Lowest over the total: -.051 (S 1, nu .05), -.041 (S 2), -.047 (S 1, nu .05, all waves filled by 1%). Six shears of size 1: from -.007 to -.29. So the sign of the result survives; its size depends on the shear.

**5. Two-time demand and the cap: SOUND, with limits.**
- *Broken by the exact equations:* yes. By hand on their example: 1 - G² = .60 e², loss of R_k 5.1 e². At fixed places the demand is exact.
- *For 1c's cap:* used on paths, it is a **closure assumption, not an exact demand**. 1c's own page says this already ("Limit of exactly"), so it isn't new. *Cost:* where slow partners empty a wave into emptier neighbours, the cap books that carrying as forgetting, at the order of forgetting itself. It is idle where R_k doesn't fall that way, as in round steady flow.
- ***The cap on this start:* it stays possible.** By hand: with one direction filled, the bound forces C_nm(t,t') = R_nm(t) at leading order, which is the exact value at places. The loss then gives kap²/4, and the gain comes on top. Run: .817, against .736 needed + .083 gain.

| With cap (form's own fading; 1c's differs by at most .0001) | lowest over total, by steps |
|---|---|
| all waves filled by 1% | +.0021, +.0022, +.0022 (24, 48, 96); same to t = 4 |
| all waves filled by 10% | +.0080 |
| empty direction | -8e-7, -1.4e-7, -4.5e-8 (24, 48, 96): step error |
| three committed trios; eight random filled starts | none negative |
| S = 1, nu = .05, filled by 1% | +.0007 |

  Averages also lie nearer the exact ones: at t = .8, (R_mm, R_mn, R_nn) = exact .197 .077 .155; no cap .023 .253 .051; cap .159 .140 .142.
- [limits] With an exactly empty direction 1c doesn't settle M; my program takes the least of its second formula. The filled starts are free of that.

**6. Section 3.** Still worth half an hour, for one question only: does an *ordinary* round start get there? The wording is fair, and "none found proves nothing" is right. A negative value counts on one net, since the exact exchange cut to that net can't give one. "tau0" isn't defined in the text. The part "Added" is answered here for this start and needn't be the reason to run.

**7. Known.** Our record holds it: 1c's page and `prior_art_reports/exact_motion_1c_before.md` cite Bowman, Krommes and Ottaviani 1993 for "C = G R(s) gives no guarantee". So the plan's "from memory, not looked up" undersells our record, and no novelty may be claimed. I didn't open the paper. The committed trio had shown the negative value before; new for us are the proof at t^4, filled starts, and the cap run.

**8. Section 4: SOUND WITH LIMITS.** "It needs a second assumption, or the trios at the start of each memory" is too narrow an either-or: the place where the answer is read matters as much, and other equations for the two-time average weren't tried.

## May be said (widest)
"Without a cap, the next form (exchange (1) with C = G R and answers read on paths) gives negative averages from some possible starts, also from starts strictly inside the possible, and in modest shear with viscosity. With one empty direction it can happen at once, at t^4, where the exact flow can't. So possible averages aren't guaranteed by the form itself. On the starts tried, 1c's cap prevents it."

## May not be said
- That every one-direction start fails, or that -6.6% is typical.
- That C = G R alone, or D of the next-form page, is the fault.
- That the cap is right, exact on paths, enough for all starts, or the only cure.
- That a settled flow, a round start or a wall flow gets there.
- That Kaneda's theory is wrong: it is made for round steady flow. It has the same term at such a start, but that isn't where it is used.

## Findings by weight
Decides wording: 3. Limits: gain (1), size (2), cap on paths and at an empty direction (5), either-or (8). Minor: sign of h/kap; `short.log` prints -.0517 for the committed trio because h is cut there, and the plan quotes only the uncut -.0428; "28 waves -7.4%" shows the size isn't settled in waves, which the sign doesn't need.

## Not checked
Their programs weren't replayed (logs read only; `verify_logs.py` can't take .txt). Not run: their 28-wave net; 1c in shear (by hand only); a round start; steady states; long times without cap; the cap beyond t = 4 or on larger nets; cost of section 3. The random shares depend on how I drew the partners. Strong-shear pages and the lab book were read in part. I used `truth.py` once, only to check my scattered part, and removed the copy. No closed file was opened, nothing was refused, the repository is unchanged. Programs and logs beside this report: `own.py`, `a.py`, `b.py`, `mc.py`, `shear.py`, `capt.py`, `cap.py`, `cap2.py`.
