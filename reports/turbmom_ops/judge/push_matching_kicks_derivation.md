JUDGE REPORT  mode=DERIVATION, and GATE on section 5  item=push matching-kicks  commit=9c678e0ce6370433011aba61589c36e4a5289beb
Judge: Leofwaru. [O] own derivation or run (gain.py, toy.py, form.py), [R] read in committed files, [M] memory, not confirmed.

**VERDICT, sections 1 to 4: SOUND WITH LIMITS. GATE, section 5: NOT TESTABLE as written; the run may not start until conditions C1 to C5 are in the committed page.**
The algebra of sections 1 to 3 is right. But it describes a form that was never run, "must be lopsided" is not earned, and section 4 has a sign that, taken literally, blows up. Line 3 would usually miss its "holds" mark even with a perfect form.

| Claim | Ruling |
|---|---|
| (1) exact formula; "replace (X, Y) by Gaussians" | formula **upheld**; the sentence **upheld for one way of drawing the kicks**, which the page doesn't name |
| (2) gain (2/3) a^4 e^3 t^4 | **upheld** for the form without a bill; **not upheld** for form 1 as run |
| (2) runaway | **upheld**, and understated |
| (2) "must be lopsided by exactly as much", "can't be consistent" | **not upheld** as worded |
| (3) 1/M | **upheld** as a short-time law for equal partners that never meet; the toy reproduces |
| (4) properties | **upheld** if the sign is corrected and G is the full answer; otherwise **not upheld** |
| (5) novelty | fair ("nothing new is claimed"); the known schemes aren't named |
| (6) gate | **not testable as written** |
| (7) reach | nothing here about a real flow |

## FINDINGS
1. **DECIDES (4, 6). The sign of the drag.** The page writes dw/dt = ... `- int Sig w` with `Sig = 4 A_u A_u : C G`. In living-large (3) and its code the same product enters with a plus: the couplings' signs (A_i + A_j + A_k = 0) already make it a brake.
   - With the minus, drag feeds energy in instead of paying for the kicks.
   - [O, form.py] Plus: energy holds. Minus, read literally: total energy 10^7 times the start by T = 1, then nan.
   - A second coder who follows the page gets a blow-up.
2. **DECIDES (4, 6). Which answer G.** "Mean answer of w to f" has two readings. By hand, `<f w>` = int D G (Gaussian f of given strength) needs the **full** answer: f moves w, w moves q, q moves w. In living-large G was the answer **given q's path**.
   Equal starts at .7, T = 2, two nets that are not among the 16 (seeds 101, 102), plus sign [O]:

   | net, followed, copies x crowds, step | full G: total/start | G given q's path: total/start |
   |---|---|---|
   | 101, one, 4000 x 12, .1 | 1.003 +- .006 | not run |
   | 101, one, 2000 x 8, .1 | 1.008 +- .017 | .967 +- .016 |
   | 102, one, 2000 x 40, .1 | .986 +- .005 | .969 +- .005 |
   | 102, one, 2000 x 20, .05 | 1.000 +- .008 | not run |
   | 102, two, 2000 x 24 or 30, .1 | .993 +- .005 | .968 +- .005 |

   - Given q's path, single energies are off by up to .06 (net 102: .643, .653), so sharing breaks.
   - With the full G, sharing holds within errors. By hand: if C = e G, the kicks and drag obey the balance of a heat bath, and the exact part keeps equal shares by itself. C = e G holds only for the full G (largest gap .01 to .02, against .22 to .34).
   - So average C and average G **are** the right ones, if C is the plain average `<w w>` over all copies and G is the full answer. The page must say so.
3. **DECIDES (6). Line 3 can't be read at the size given.** One crowd of 4000 scatters by about .021 per energy at T = 2 (2000: .03 to .04), because all copies share C and G. Plain sampling would be .016.
   - A correct form then puts all seven energies within +-.02 in roughly one net in twenty. It passes .05 somewhere in roughly one net in ten, more often over several nets.
   - So it would fail for the wrong reason. The page doesn't say how many nets or crowds, nor whether each energy or their average counts.
4. **DECIDES (6). Lines 1 and 2 don't define "nearer".** Missing: the measure (root of the summed squares over seven, as before?), the swirls counted, ties, and which step decides.
   - The form carries sampling error and pairs carry none, so the error of the form is always inflated. Seven scatters of .02 to .03 give .05 to .08 in that measure. Pairs are off by .050, .072, .091, .092 in nets 7, 11, 10, 3 [R, log].
   - Several nets are therefore near coin tosses even for a perfect form, and the mark is 12 of 16.
5. **DECIDES (2). The gain isn't that of form 1 as run.** Rederived: q' has the term a^2 X Y t^2/2, so `<q^2>` holds a^3 `<X^2 Y>` t^4/3. True `<X^2 Y>` = 3e^3(b+c), Gaussian e^3(b+c). Gain (2/3)a^4 e^3 t^4, confirmed by own series.
   - **With the bill** the same order changes: gain = (a^4/2 + (2/3) a^2 b c) e^3 t^4 [O, by hand]. It equals the page's only for b = c, is zero for (1, -1.5, .5), and is a **loss** for (1, -2, 1).
   - Own stepping with the bill at t = .5: -.036 +- .003 for (1, -2, 1); -.003 +- .003 for (1, -1.5, .5). Without: +.014, +.026.
   - So "always a gain" and "here the bill is only needed to read u and v" hold for the bill-free form only. In living-large the bill acts back on q. Section 2 alone doesn't explain what was run there.
6. **DECIDES (2). "So the kicks must be lopsided" doesn't follow.** Shown: *with the mean push and the exact two-time strength on q's path*, Gaussian kicks break sharing in one trio. Gaussian kicks of **another** strength needn't.
   - [O, toy.py, (-2, 1, 1)] Same push to all strengths, kick a X s(t) with X Gaussian and one factor s(t): `<q^2>` stays e up to t = .96, with s rising from 1 to 1.29 and falling again. Steps .02 and .01 agree. Energies of u and v follow from the exact books. No copy ran away (largest |q| 5.7).
   - After that no s of this kind exists. Whether a wider Gaussian family carries on is open. Such an s is picked to fit and is no theory, but it refutes "must".
   - Lopsidedness alone isn't enough either: the runaway is stopped by the *sign* of Y and by 2k|X| <= |Y|, not by a third average. "Exactly as much" is shown for one average at order t^4 only.
   - "Can't be consistent": energy and possible averages can hold. What fails is equal sharing, for this strength.
7. **LIMITS (1). How a kick that depends on the path it makes is to be read.** Strength "given q's path" is an instruction, not a fact about the crowd: among copies that share a path, X and Y are no longer Gaussian.
   - Drawn **step by step from its own past** (as the program does), the sentence is exact. The kernel has rank two, the past kicks reveal X and Y, and the rest follows [O].
   - Another root of the same strength, one that looks ahead, gives a fixed-point problem and another process. The page should name this choice. It also needs Gaussian, independent starts of u and v.
   - It is true for one trio, or for pairs that never meet. In a net form 1 also has pairs among the rest.
8. **LIMITS (2, 3). The runaway is worse than "exponential".** With a Y > 0, theta'' ~ sinh(2k theta) blows up in **finite time**. A Gaussian Y has such copies at every M when b and c have one sign, so strictly `<q^2>` doesn't exist at any t > 0 and the t^4 term is the start of a formal series. For many partners the share is tiny.
   - "The push always brings q back": it brings *theta* (the integral of q) back; q swings.
   - `<Y^3>` is also wrong at third order; it only enters later than t^4.
9. **LIMITS (3). The toy.** Own code, 10^6 copies, other stepping: true 1.000 to 1.003; (-2, 1, 1) at T = 1: M = 16 1.223, M = 64 1.052 (page 1.065 +- .009); wrong sign 15.9% and 2.3%. Reproduces.
   - Copies above 25 are set to zero and still counted, not "left out". For M = 16: 1.223 with the cut at 25, 1.245 at 100 or 2500. For M = 4: 1.7, 2.4, 4.6, so there is no number: the page's "none" is right.
   - The size of the law isn't compared. At T = 1 it says +.67 and +.17 for M = 16 and 64; the runs give +.22 and +.05. At T = .5 it is fair (+.042 against +.034).
   - Unlike signs: "2 to 5%" is right, but at T = 1 the gain **rises** from M = 1 (3.0%) to M = 4 (4.7%), then falls (2.3%, .7%). 1/M shows only for many partners or short times. The page doesn't say that.
   - Only (-2, 1, 1) was run at half step; "half the step gives the same" reads wider.
10. **Section 4, rest of the list.** With finding 1 corrected: *possible averages* yes (a product of real correlations is possible, f is drawn from the past). *Energy per copy* in trios with a followed swirl: yes. *On average for the rest*: yes, in the limit of many copies. *Second order* of the energies, also with two followed: yes by hand; all trios missing in living-large are there. *Mean shear*: the linear term is exact. *Ends*: yes; nothing followed is the known random-process form of the pair closure.
11. **LIMITS (4). Faults not listed.**
    - Kicks among the rest are blind to the copy and to q: a copy with a strong q gets the crowd's kicks. That is the fault guessed at in living-large, now moved into the trios among the rest.
    - The rest gets a mean, and lasting ties to q, from A_u(q,q). The closure for the rest treats it as strangers. Whether C holds that mean isn't said. It is zero in nets with one followed, not in general.
    - Triple averages among the rest are lost copy by copy; only their energy exchange is modelled.
    - G needs the answer of every copy for every past age. That is the dearest part, and "cost as much as large ones" leaves it out.
12. **LIMITS (6). What the run can't test.** One followed swirl never meets a trio with two followed, so the newest claim of section 4 stays untested. Line 2 compares like with like (three trios each), and its way of failing is real. Line 1 alone says little, as the page admits. These 16 nets have been used three times; their truth and pair errors are known. No number is tuned, but the page should say it.
13. **MINOR (5).** "Close to T0945 and to known schemes (large scales kept, the rest linear with noise and drag from a closure)" is fair. It is the known practice of large-scale simulation with random small scales from a closure: Kraichnan, Leith, Chasnov, Frederiksen [M]. No name or source is given. Here the small ones are also kept one by one, which the page says.
14. **MINOR.** The logs are `.txt` and can't go through verify_logs.py. Ledger line Ada-0102-16 says "must be kept to the same order, all together": same overstatement as finding 6.

**Choices on the page.** Owned: border, Gaussian f, nets. Not owned: drawing from the past (7), reading of G (2), C from the whole crowd, the cut at 25 as zeros, measure and ties (4).

## GATE: NOT TESTABLE as written. The run may go ahead when the committed page settles:
- **C1.** The sign of the drag, with the order of indices in Sig and D.
- **C2.** What G is (q moving or held) and what C is (plain average or about a mean); how G is computed.
- **C3.** Line 3: number of nets and crowds, which quantity is judged, and marks that are wide against the *measured scatter between whole crowds*.
- **C4.** Lines 1 and 2: the measure, ties, the deciding step, agreement between steps, and how the form's own sampling error is kept from deciding nets. Error bars from independent crowds, not from copies within one.
- **C5.** Stepping scheme, how f is drawn, any small added part.

No new derivation is needed for these. The lines must be committed before the run. The result may speak only of these nets with one followed swirl.

## MAY BE SAID
- "For one trio, all that the small pair does to q sits in X and Y."
- "Gaussian kicks of the exact two-time strength, drawn from the past and without a bill, gain (2/3) a^4 e^3 t^4 in one trio at short times."
- "With b and c of one sign such kicks let some copies run away, because the random push can have the wrong sign."
- "With M equal partners that never meet, the short-time gain falls as 1/M."
- "With the right sign and the full answer, the form of section 4 keeps energy on average and equal sharing." (By hand; own code on two other nets, within about 1%.)

## MAY NOT BE SAID
- That this gain, or "always a gain", is that of form 1 as run in living-large.
- That kicks "must" be lopsided, by "exactly" anything; that a push to all strengths with Gaussian kicks "can't be consistent".
- "Many weak partners: right" without "at short times, partners that never meet".
- That section 4's equation is right as printed, or that the planned run tests two followed swirls.
- Anything about large swirls in a real flow: no sizes, loss, shear, ride or count of partners is here.

## NOT CHECKED
The literature. Lines 1 and 2 (not run, on purpose). The 16 nets in section 4's form. Nets with loss, shear or ride. The gain beyond t^4. Gaussian kicks of another strength for other couplings. The page's ledger search. Sources behind the ledger lines. verify_logs.py wasn't tried.
**Own slips:** for a few minutes two of my programs ran at once on one core's allowance, one left in the background by a time limit; it ended by itself. Its output file was not opened; the cases were run again in my folder. Nothing of others was touched.

Ledger: Ada-0102-16, change: judged "with limits" (Leofwaru). happened: "Without a bill Gaussian kicks gain (2/3) a^4 e^3 t^4 in one trio; with living-large's bill it is (a^4/2 + 2 a^2 bc/3) e^3 t^4, which can be a loss. Falls as 1/M only at short times or for many partners. Runaway comes in finite time." why: "shown by two hands; but 'must be lopsided' is refuted: Gaussian kicks of another strength keep equal sharing in one trio to t = .96." taught: "A kick that depends on its own path must say how it is drawn. The mean answer that balances the energy must let the followed swirl move too; with its path held, 3% of the energy is lost by T = 2." open, add: "wider Gaussian kicks at later times; sign and reading of G in section 4's page; two followed swirls in a run." reason_checked: "in full for one trio".
