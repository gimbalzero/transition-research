JUDGE REPORT  mode=GATE  item=push/rivals/exam/CLOSED_TO_RIVALS  commit=9fab61f  (Gunnhild, 28 December 2026)
**Closed to the rivals: describes the flows, gives values.**

# VERDICT: CLEARED WITH CONDITIONS (8)
Draws may run on; none need be redone. **Open none before 1 to 6 are met:** the yardstick fails the exam's own acceptance test, and a flat factor on all exchange can meet the ring lines.
[K] own run: their programs, my seeds, shorter draws. [H] by hand.

## Conditions
1. **Yardstick.** Plain pairs pass every acceptance line of `lines.md` (balance within 1% at each level, r moved under .01) on all ten flows; a log without stresses is pushed first.
2. **Flat factor.** Pairs with all exchange times one constant, scanned over a stated range, go through `score.py` as a second control. No constant may earn PASS for rings or the exam, at either size.
3. **Carrying.** W's word can't be earned by mending rings only. The plan says ride and strain aren't readable apart, and reports from the draws the slow wave's V², energy share and memory. If it isn't large and slow, the word says so.
4. **Ride control.** `score.py` runs it on the exam's draws. Fixed beforehand: sizes, harm line only, and what "no accepted answer" means there.
5. **One go.** Each form's program is hashed and pushed before scoring; no second go once a word is known; raw hashes pushed before scoring; who opens `OUT.json`, and when, is written.
6. **Interface.** It says `A` rules even where `F`, `dF` would give another coupling. Practice adds public nets with a dead swirl and with changed signs. File names given to forms are neutral.
7. **Cost.** Order, budget and a status "not run", apart from "no answer", are fixed.
8. **Wording** as below. The seen list names this report; .01 and the half aren't moved because of my values.

## Findings
**(b) Lines**
- **[decides] Yardstick not accepted.** At level 0, through `score.balance`, P_2 is off by 1.11% and W_2 by 1.87% (line 1%), so `load()` refuses them and P, X, W at size 2 all read NO DECISION. No draw is needed to see it. Halving the step gives .17% and .28%, but moves r by .0098 and .018 (line .01). P_8 passes the balance (.62%, ages 25.6). The pilot's "checks of both accepted" read only the solver's own flag [K].
- **[decides] A flat factor can pass.** Less exchange raises the stress here, so a cut fails; a raise doesn't. Size 2, base step [K]:

| factor | r P | mean \|r\| X | r W | de P | ds P |
|---|---|---|---|---|---|
| 1 | +.079 | .040 | +.178 | .092 | .087 |
| 1.035 | +.043 | .005 | not run | .081 | .055 |
| 1.08 | +.000 | .036 | +.096 | .086 | .028 |

  At 1.035 P's gain beats half the gap by .016 (2s .004), nothing harmed. At 1.08 the central values of P, X *and* W meet every line (nearest: ds of X, +.008 against .01). Numerical errors are left out; at the base step they would give NO DECISION. "Rings PASSES" needs one size only. The factor has one answer for flow and twin: it knows nothing of rings.
- **[limits]** Half the gap at P_2 is .020; the summed numerical parts are about .03. Partial fixes can't be decided there.
- A right form has r = 0 and can't fail the fix line [H]. It can get NO DECISION: refused yardstick, "no gap", or two pair faults cancelling in W (not at size 2).
- **[minor]** The scatter between twins (sd .5%, .16%) isn't in e. `score.py` takes |d|, so noise below zero counts as a miss.
- .01 and "half" are argued from the task or owned as judgement; none rests on a closure's results.

**(a) Unseen: yes, but near.** nu = .02 is the *same number* as in S and U; S/nu is new (75 against 50, 67). Same planes, swirls, band. Enough to fail a form, not to show reach. *Rival 1's boxes* (as told to me): other wavenumbers than 1/3. No matter, if declared and nothing in the form was chosen from them.

**(c) Both halves: partly.** Flow and twin differ by 3.8% and 4.6% in stress [K], but no line uses that for rings.
- **[decides for the word]** W's gap mixes rings, ride and strain: b comes from flows without the slow wave.
- **[limits] "Slow, large" isn't borne out at size 2:** V² is 4.5 against 138 in the shell waves; each kx = 0 shell wave holds more. Its memory is .39 at lag 2, then about .36: a third is slow [K]. Still the pairs' miss doubles (.09 to .20, halved step), so W shows something.

**(d) Ride control: fails, as it must,** since pairs count the ride as forgetting: r .079 to .182, de .092 to .193 at P_2 [K]. It doesn't guard against a flat factor. `score.py` has no code for it; size 8 is unshown.

**(e) Dear forms: runnable by the examiner, in principle.** 30 answers per start, up to 90. At 4 hours each: 120 core hours for one start, more at levels 1 and 2. The yardstick at P_8, level 0, took over 8 minutes.

**(f) Order, seals.** All 16 hashes match. Lines (2ff84e22) precede pilot and yardstick change; `lines.md`, `score.py` unchanged since. Pilot and draw seeds are disjoint. That the yardstick changed before the control was read rests on the plan's word. "Closed" is a folder name in a public repository. *Owned:* half, loss .05, V², path. *Not owned:* same nu, W's b, one size enough.

**(g) Can fail, never ranks: kept.** r, de and gain mustn't be set side by side in the comparison.

## May be said of a pass (conditions met)
"On two small wave sets, gradient held, no no-slip walls, the form removed at least half of the pairs' extra stress miss and harmed nothing by over .01"; with W: "also with one added wave".
## May not be said
That it gets rings, ride or strain right; that it holds at other Reynolds numbers, many waves, walls or an answering mean; that one passing form beats another. NO DECISION is no support.

## Not checked
W_8; ages doubled; ride at size 8; flat factor at size 8 (two tries ran off) or halved step; a second hand for `exact.c`; `verify_logs.py` (.txt programs). Exam draws and rivals' branches not opened.
**Slip:** yardstick checkpoints took my folder to 209 MB for some minutes (limit 10); removed. Repository only read. Programs here: `own.py`, `cut.py`, `cut8.py`, `lines.py`, `word.py`.
