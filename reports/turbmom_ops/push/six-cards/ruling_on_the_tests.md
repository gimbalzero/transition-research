JUDGE REPORT  mode=DERIVATION  item=`v7 tests for a memory rule`  commit=fa995147b51a23e6d20bdc88cf660ff4d3241f15  (Steinvor, 29 December 2026)

# VERDICT: UNSOUND as written (as a sheet that may stop other people's forms). It may be used after changes W1 to W9.
M2, M3 and M5 are failed by the exact flow under their stated conditions, M6 fails a closure on something it doesn't give, and the line about the kit is wrong.

[H] by hand, [K] own program `push/v7-kept-and-dropped/judge6/rows.py.txt`, log `rows.log.txt` (copy to `rows.py` to run; about a minute). **[decides]**, **[limits]**, **[minor]**.

## Rows
| Row | Ruling |
|---|---|
| M1 | **Upheld** (minor) |
| M2 | **Not upheld** as written: the exact flow fails it |
| M3 | **Not upheld**: start not scaled; its stated purpose is false |
| M4 | **Upheld**, with two additions |
| M5 | **Not upheld**: "conditions: none" is false |
| M6 | Identity **upheld**; its last sentence and the fail of plain pairs **not upheld** |
| M7 | **Upheld with limits** |
| M8 | **Upheld**, "binds" reworded |

## Findings, most serious first
1. **[decides] M5 is false with no conditions.** Zero mean and independence leave the new swirls' own pair averages. Where those push an old swirl (A_a <w_j w_k> = F_a, not zero: an uneven addition, or an old swirl that is the mean), dT/dt gains F_a <u_b u_c>. [K] two new swirls, zero mean, independent of the old: dT/dt 0.716 -> 0.956, predicted +0.240. The judged statement this row comes from (`lopsided_memory_derivation`, claim 5 and finding 7) has "homogeneous" and says it was missing once before.
2. **[decides] M2 fails the exact flow.** (a) A ride of speed differing between realisations smears any average that varies along it. [K] no walls, u = a cos x: <u(0)^2> is 1.00, and 0.25 with the sheet's own lopsided ride. Every wake or jet does this. (b) Under a mean gradient a steady uniform speed isn't a solution unless G C = 0: in shear U = S y a ride across the stream makes the streamwise one grow as -S C_y t [H]. (c) "No walls, or walls riding too" lets walls move across their own plane, each realisation differently [H]. (d) White stirring also needs to be homogeneous and drawn independently of C [H]. (e) The ride is itself a mode; "exchange" must mean the swirls' own.
3. **[decides] M3 as written is failed by the exact flow.** The conditions scale the stirring and not the start. [K] c = 2: T/c^3 wanted -0.0171; start divided by c gives -0.0171; start left alone -0.0278. L must also be held (not re-solved from the scaled stresses). **"Catches any time, size or strength put in by hand" is false for a time (and a length):** the row compares the same times. [K] a closure with a hand-put loss rate 1/0.3 passes to the last digit. It catches a given strength or amplitude of swirls.
4. **[decides] M6 fails a form on an object it doesn't give.** The formula is exact (L closed on the three, stirring none or Gaussian white). It speaks of <u_j^2 u_k^2>. A closure on pair averages doesn't give those, and by the sheet's own definition it *can't be tried*. The sentence "the trio's own members add no loss of T" is not a consequence: <u_j^2 u_k^2> differs from R_j R_k, and for a lone trio the difference is the trio's own doing. [K] one trio, no L, Gaussian start, at t = 0.5: exact dT/dt = +0.110 = pair products -0.277 + remainder +0.387. The remainder works against T and is larger than the source. So a form with no own-loss at all is no better:

| t | exact T | pair closure | no own loss |
|---|---|---|---|
| 0.5 | -0.137 | -0.169 | -0.217 |
| 1.0 | -0.028 | -0.023 | -0.158 |
| 2.0 | +0.013 | -0.022 | +0.231 |

One trio, one start: it shows that the headline sentence is wrong, not that pairs are good. A fail here rewards the quasi-normal closure. The card M6 comes from says this itself (`kolfinna_distortion_clock.md`: excluding own members on a lone trio "leaves θ undamped, the quasi-normal closure"). A form that writes <u_j^2 u_k^2> = R_j R_k plus a loss makes a claim about fourth averages: a warning.
5. **[decides for the sheet's header] "What Ada's kit already runs isn't repeated" is wrong.** M1 is kit check 5b (energy trio by trio). M2 with a Gaussian ride is kit 4a (whole and in parts; the pair plug already fails it, `logs/only_pairs_4.log.txt`). New in M2: the lopsided law. M7 sits close to kit 1a (leading order, but settled and fed) [limits]. M3, M4, M5, M8 aren't in the kit; M6 is not check 1z.
6. **[limits] M7.** "Strangers" isn't defined, and independent swirls may be skew: where L feeds one swirl into two legs, T(0)'s image is of order e^3 and T/e^4 has no finite value [H]. "A finite value" also lets zero pass; the exact value is the one linear motion gives.
7. **[limits] M4** is exact: linear motion about a uniform gradient runs back [H; K one wave, a random G(t) with rotation: changed by 0.79 at the turn, back to 2e-15]. Needed words: the limit is at fixed total deformation with the duration going to zero; where G has rotation a force on the *mean* holds it. A one-point rule that doesn't come back fails rightly.
8. **[limits] "Binds" and the three kinds.** The kinds are named, not defined. M8 "settled" must mean any form that offers settled states, every-state forms too. M4 "every state" must mean forms that take a G changing in time; a stated-starts form that does is one. M5: mid-flight additions are offered by every-state forms only (right). M6: a form written only for a box of many waves or a continuum offers no lone trio: doesn't apply. M2: a form whose states hold no ride: doesn't apply. Under these, no row fails a form on states it doesn't offer.
9. **[minor] M1.** Gains are 2 A_a T. Exact for the energy form of the header, at every moment; unaffected by mean gradient or walls that pass nothing [H].

## M2 and M6 against the pair closure (question 3)
- **M2 is a fair test.** It asks only one-time pair averages and exchange, which the pair closure gives. Closures on pair averages with a rate that a uniform speed doesn't touch can pass it, so it asks nothing impossible. Its fail of plain pairs stands.
- **M6 is not.** It asks for four-swirl averages. Warning, not test.

## Section C
| Item | Ruling |
|---|---|
| Unknowns against unknowns | Fair to print. "Three ... to give one saves nothing" is false in general: shared memories save (12 swirls, every triple coupled: 78 pairs and singles, 220 trios). Solrun's ground was waves, one pair one trio. |
| What is dropped, summed | Fair. |
| Closeness and "possible" | Fair; where a form gives no trios and fours: "not supplied", as the kit does. |
| Two unstirred swirls | Right for A2 A3 > 0 and c held in time: det of [[-d2, A2 c],[A3 c, -d3]] = d2 d3 - A2 A3 c^2, trace negative [H]. With Gaussian c some realisations always grow, and <u^2> without bound. "So no fail" holds only for a rule that is handed <c^2> alone; handed c itself, this is linear motion and must be got. |
| Geometry | Fair. |

## Section D (plain pairs)
| Row | Ruling |
|---|---|
| M1 | Right, can't fail. |
| M2 | Fail right. **Citation wrong:** `v7_rule_that_divides` says nothing on pairs under a ride. The record is `push_pairs_high_speed_derivation` (c), `push_pairs_ride_tests_audit` (given ride, one small net) and kit 4a. |
| M3 | Right, can't fail (with the start scaled). |
| M4 | Right; it **can't fail** by the sheet's own definition (linear motion exact by build). |
| M5 | Right for a homogeneous addition; can't fail. |
| M6 | **Wrong: can't be tried.** |
| M7 | Right; **can't fail** (leading order by build; no number, no clock). |
| M8 | Right. |

Kaneda's column is empty: nothing to rule on.

## Question 6: an exact demand the record holds and the sheet lacks
**The start of the memory** (`lopsided_memory_derivation`, claims 1, 2 and 6, in their allowed wordings): through second order in age this memory is exactly (2); and a round steady state without viscosity, raised by the same small factor at every size, starts its trios growing at the exact rate, which 1c misses by half. It is the one judged demand on memory at age zero, and M5 doesn't cover it. A warning rather than a row: the exact trio memory need not be of positive type (`push_trio_memory_derivation`), so no sound row may ask that of it. I didn't search the record for more.

## Wording allowed
- **W1 header:** "What Ada's kit runs is repeated only in part: M1 (kit 5b) and M2 for a Gaussian ride (kit 4a). Run the kit too." Add: "Settled = statistically steady. Strangers = independent swirls of zero mean."
- **W2 M1:** "... through it is 2 A_a T ..."
- **W3 M2:** "Give every realisation its own steady uniform speed C, drawn from any law, lopsided ones too, independently of the start and the stirring. The swirls' one-time averages and their exchange don't change." Conditions: "averages the same along every direction C can point (or taken at places that ride along with each realisation's own C); mean gradient doesn't act on C (G C = 0); walls, if any, parallel to C and riding too; no rotation and no force or field fixed in the frame; stirring riding, or homogeneous and white in time." Binds: "forms whose states can hold a ride".
- **W4 M3:** "Multiply all A by c with L held, start u(0)/c (start averages of order n divided by c^n), stirring force divided by c (power by c^2), and any other given data of the swirls likewise: the same rule must give R/c^2 and T/c^3 at the same times. Catches a strength or amplitude of swirls put in by hand; not a time or a length."
- **W5 M4:** add "in the limit of fixed total deformation and vanishing duration" and "(a force on the mean holds G(t))". Binds: "forms that take a G changing in time".
- **W6 M5:** "Add at one moment swirls of zero mean, independent of those present and of their stirring, whose own pair averages push no old swirl (A_a <w_j w_k> = 0 for every old a; so for a homogeneous addition when no old swirl is the mean)." The rest as written.
- **W7 M6:** "With one trio only, L taking the three to themselves, means zero, stirring none or Gaussian white: dT/dt = L T + A_a <u_j^2 u_k^2> + A_j <u_a^2 u_k^2> + A_k <u_a^2 u_j^2>. A form that gives these fourth averages must satisfy it; one that doesn't can't be tried." The last sentence moves to section C: "Say what stands for <u_j^2 u_k^2>. A loss from the trio's own members beside R_j R_k is a claim about fourth averages; 'no own loss' is not the exact flow either." D: plain pairs, can't be tried.
- **W8 M7:** "Scale all swirl velocities by e at fixed mean gradient, viscosity and finite time, from a Gaussian start of strangers, no stirring. The trio's memory goes to the linear one, and T/e^4 to the value linear motion gives."
- **W9 M8 binds:** "any form with settled states". C item 1: "A rule that needs three memories of its own per trio, none shared, to give one saves nothing." C item 4: add "A2 A3 > 0, c held in time"; "So no fail for a rule handed only <c^2>". D: M2 citation as above; M4 and M7 "can't fail".

These change conditions and statements and drop one demand (M6 on pair closures); none adds a test. I haven't judged the text as it would read after them.

## WHAT THE SHEET MAY CLAIM
M1, M4, M8 are exact quick checks now; M2, M3, M5, M7 with the wordings above; M6 for forms that give fourth averages. A pass is worth little.
## WHAT IT MAY NOT CLAIM
That plain pairs fail M6. That M3 finds hidden times. That M5 holds for any addition. That the sheet doesn't repeat the kit, or that it is complete.

## NOT CHECKED
No program for M1, M7, M8 or the two unstirred swirls (hand). M2 (b) to (e) by hand. The kit wasn't rerun; its log was read. `tools/verify_logs.py` not run (the item has no script; mine are `.txt`). The theory book, `requirements.md` in full and published literature not read. No wall flow solved. No sealed, scores or closed file was opened or shown. One recursive filename search of mine over `reports/turbmom_ops` did pass through every file there, closed ones included; it printed names only, none of a closed file. Nothing refused.
