JUDGE REPORT  mode=GATE (amendment)  item=push/bench/amendment_ratio.md, arrival.md  commit=f6903559; sum and renewal 994e9d2f  (Aldous, 2026-12-26). The momentum line of 52858ec is ruled on in report_line.md.
**VERDICT: FROZEN WITH CONDITIONS.** The change from sums to integrals is right. As written, though, no E run can earn its word, the program for them doesn't exist, and two outcomes have no line. No E run and no arrival run starts before the conditions stand in the pages.

## Findings
1. [decides] **"Converged" is out of reach for E1 to E3.** At a steady state, work minus loss equals the leftover of the exchange, exactly. arrival.md asks for work = loss to a tenth of 0.5%, that is 0.05%; the amendment allows a leftover of 0.25%.
2. [decides] **The linear solver's line can't be read.** "Didn't count" needs a solve to 1e-6; `renew_together` stops at 0.1 and returns no miss.
3. [decides] **No program for E.** `evaluate` hands over no drift; `carry` interpolates on an even net (`kx / kx[1]`, factor `area`), which is wrong for ratio nodes and densities, so E2 and E3 can't start "from E1's end state". Single precision was tested on E1's net only; building E2's and E3's warns (strain 8581, 9942).
4. [decides] **It does touch the frozen plan.** "After A4" puts E1 before A3, B1, W; "before B2" can drop B2, on which plan.md's box sentence and item 4 of this page both rest.
5. [decides] **Outcomes without a line:** converged but over 2%; settled but negative; E1 and A1 both die. "E1's end state with that cell empty" can mean one evaluation or a new steady state.
6. [decides] **Check 2 can fail through the even net.** My test (4 modes, averages peaking near k = 1 to 2), exchange by wave, largest miss: spacing 0.25 x 0.5 against 0.125 x 0.25: 2.3%; ratio net against the coarser 3.6%, against the finer 0.8%. "Smaller on E2's net" fails too on harmless averages (0.13% and 0.14%): the leftover changes sign.
7. [decides] **Long streaks: seen by E2, not by E3, and underrated.** First kx 0.18, 0.14, 0.17. Linear response with stirring narrowed in kx, against 22 waves on scale 0.25 (first kx 0.07):

   | Narrower by | E1: energy; exchange moved | E1 against E2 as planned | leftover/moved, E1 |
   |---|---|---|---|
   | 1 | 0.00%; 0.1% | 0.00%; 0.03% | 0.13% |
   | 8 | 1.0%; 0.6% | 0.8%; 0.8% | 1.8% |
   | 12 | 8%; 43% | 5%; 33% | 2.4% |
8. [limits] **B2 against E1 isn't "box against no box".** B2 stops at waves 14.7 and 29.3, E1 at 50. Box, cut-off, spacing and method change at once.
9. [limits] E2 and E3 replace the box row only as a test of waves. All start from E1's end, with 28 modes throughout; B1's 36 modes have no counterpart.
10. [limits] arrival.md is a fair and stricter second look, fixed before A1's word. But q "taken as 0.9 if larger" hides a crawl: at q = 0.98 the lines pass with 0.5% still to come. "A1 isn't called settled" contradicts "doesn't replace the first". After "died" the percentages mean nothing.
11. [limits] Cost: E1 has up to about 10 000 cap maps an evaluation; at the timing in the first gate that alone is 1.5 to 2 minutes on 4 cores, before renewal. 100 evaluations may take 6 hours, E2 about twice that.
12. [minor] "Nobody but its author has tested" isn't so: Barnaby tested the sum by brute force. The bench wrapper and fading had no outside test until section "Checked".

## The three questions
- **0.25% of the work:** fair as a limit, once finding 1 is cured; it is of the order of 1% of the swirls' own budget. It is no measure of accuracy: E2 as planned had 0.8% left over with the exchange 7% off.
- **Cell (0,0):** a sound choice, not a consistent one: partners meet its energy, but its stress, its energy and what it receives are left out. That makes most of the leftover when streaks are long (4 times narrower: 0.75% filled, 0.07% empty; the exchange right to 0.1%). Emptying it moved the exchange by 0.4% (smooth) to 1.6%. The test is enough if run to a new steady state.
- **1% on made-up averages:** enough to start, not to claim. The claim rests on E2, on the state itself.

## Conditions (replacement wording)
**1. Line 1, "In a run", and "Convergence":** "On this net the budget line, in both steps, is read for work - loss + total of the exchange. The leftover (total of the exchange, all ages) is read by itself: at most 0.25% of the work and at most 1% of the production in the last evaluation; above either the run 'didn't count'. Converged: as on arrival.md with this budget and the momentum line changed on 26 December, within 100 evaluations. The line on the linear solver isn't used; the residuals, taken afresh from the state, replace it. Certificates and the negative line stay as in plan.md. Before E1: on made-up averages the leftover is at most 0.5% of the energy moved on both nets."
**2. Before E1, added:** "The drift in `evaluate`, a carry between ratio nets for densities, the word program and the log of these checks are committed before E1. The carry is tested on made-up averages: energy and largest <uv> within 0.5% after E1's net to E2's. E2 and E3 run in double precision, or one evaluation in both precisions agrees to 0.1%. A stop and resume is bit-identical."
**3. Line 2, "on an even net of spacing ... within 1%":** "against even nets of spacing 0.25 x 0.5 and 0.125 x 0.25, all with cell (0, 0) empty, up to a common largest wave and with as few modes as needed: traces of exchange and h at six waves named beforehand, over the largest of all waves, within 1% of the finer even net, if the two even nets agree to 3%. With the drift taken out."
**4. Row E2 and item 3:** "E2: 22 waves on scale 0.25 in kx, 18 on scale 1 in kz, 44 points." "In place of the box row E2 and E3 test the waves: bulk velocity, energy, largest <uv> within 2% of E1. The share of energy and of <uv> at kx = 0 is printed."
**5. "Which net for what":** "A1 to A4, B1, B2, N, W, R stay as frozen, in their frozen order. E1 to E3 run in a session of their own, or after the last run of plan.md; they delay or replace none. The clock and the printing rules of plan.md hold."
**6. Item 4:** "B2 against E1 is reported in per cent, with no line and no cause named: box, largest wave and spacing differ together."
**7. Item 5:** "its cell is filled from the nearest nodes in sums and fading; it is left out of <uv> and the energy. E1's end state, carried on to 'converged' with that cell empty, must stay within 2%, else the word is 'depends on the plane-average cell'."
**8. Outcome table:** "*E1 to E3 converged, no negative average, within 2%, cell test held:* screen-grade; with A3's and A4's tests repeated on this net: 'form 1c has a steady state with swirls at Re_tau 150 on waves without a box, settled in waves, ages and border, at 28 wall-normal modes, found from one start by one program'. *Converged, one over 2%:* 'a coarse answer', screen-grade, with the size. *Negative beyond plan.md's lines:* said of form 1c only if found again on E2 and E3, with border 1e-7, A4's added energy and A3's ages. *One of E1 and A1 dies:* net, box or search decides; nothing about the equation. *Both die:* 'dies from the strong start on both nets in this search'. *Else:* no answer."
**9. arrival.md:** "q the ratio of the last two, as it is; a quantity whose last change is below 0.002% passes whatever q is." "A1's word stays in the table. Every sentence of plan.md that needs 'A1 settled' needs 'arrived' as well; 'not arrived' and 'no answer' make A1 screen-grade. Comparisons between runs use the carried-on states of both. After 'died' it isn't run. A second attempt that ends 'converged' is screen-grade."

## May and may not be said
*May:* the sentences in condition 8; for A1, "settled and arrived" or both words side by side. *May not:* that the box doesn't matter, or how much it matters; that form 1c is right or wrong; that a state lasts (W runs on the even net only); friction, slope, version 1 or any row; "settled in wall-normal modes" from E runs; that arrival tests memory, cap or sums, which both ways share.

## Checked
By reading: the 2 and 4 in F and S match the bench, so do its symmetries; a shift by the mean of two heights cancels in p + q = k; R as a density gives F, S and h without extra factors. By running: energy and largest <uv> of ratio over even net agree to 2e-5; h to 2e-4; exchange as in finding 6, the miss falling as the even net is refined. All weights are positive. E1's net on smooth averages (10 modes) against 31 x 27 waves: exchange 0.07%.

**NOT CHECKED:** anything on a solved state; E1 to E3 at 28 modes, their time and memory; `renew_together` beyond reading and its author's log; the cap on this net; exchange against an even net beyond k = 8; whether interpolation can make F negative; the papers. My made-up averages are few. No friction, bulk velocity or profile was printed.
