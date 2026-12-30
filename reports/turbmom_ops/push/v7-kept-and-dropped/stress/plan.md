# Plan for the run that counts: the map of section 15 (Thordis; for a judge, with sections 15, 15.1, 15.2)
**State:** nothing of this has run except what [page.md](page.md) section 5 lists. HINT, unjudged. **Written since:** `map.py.txt` does items 1 to 4, checks a to f and the words with page section 15.3's six additions; it saves every solver run as it ends and resumes (tested: half the lines dropped and one cut, same values and output). Tested on class 4-10 at the base set (`map_test.log.txt`: checks a to d pass; e needs all classes, f a second set); words tried on five made-up cases (`--selftest`). **One reading the judge should see:** 15.3 (6) "with either W" is coded as with *each* of uv and energy W.

## What runs
`form.cpp.txt` and `pairs.cpp.txt` (the committed programs with factors per class) through one script, committed before the run:
1. e = 0: sigma at t = .8 and 1.6, W per class (uv and energy).
2. A, all classes, lam 1.1 and .9, against the start with lam times the energy.
3. B, F, A with all classes at once, e = ±.1.
4. B, F, A for each of the four classes, e = ±.1.
Printed: s_c, s_c over that operation's total, the sum of |s_c|, sum over c of s_c against the total, B+F-A per class, W.

## Resolutions, checks, time (one core each, from timed runs)
| Set | sizes, dk, step | one run form / pairs | 35 runs, both |
|---|---|---|---|
| base | 42, .5, .05 | 22 s / 8 s | .3 h |
| range | 56, .5, .05 | 50 s / 19 s | .7 h |
| step | 42, .5, .025 | 88 s / 27 s | 1.1 h |
| net | 84, .25, .05 | 167 s / about 60 s | 2.2 h |
| | | | **4.3 core h** of the 5 |

Four processes, under 1.5 h by the clock. Each run is seconds to minutes; a script saves each line as it comes.
**Must pass, or nothing is read:** (a) factors at 1 give the originals' figures; (b) item 2 to 1e-5; (c) exchange sum under 1e-12; (d) lowest energy positive in every run; (e) sum of s_c over classes equals the all-at-once value within .005 of the total; (f) from base to each other set, every s_c over its total moves less than .02.

## Are the lines of section 15 fair, and can they be decided? Proposed beside them, not in their place
*What I had seen when writing this:* the all-at-once totals, class 4-10's s, and all four W (page section 5); from my parked stirred solver, one class (smallest/largest .1 to .25).

1. **Two classes can't be judged in this flow.** Classes 4-10 and above 10 hold 7% and .1% of the exchange. "A class doesn't matter" needs W >= .2, so it can speak only of 1-2 and 2-4. "Nothing can be dropped" asks a factor 1.5 of *every* class, and for W = .0007 that ratio means nothing. *Proposed:* a class with W < .02 gets "too little exchange here to say" and doesn't enter either line. *And said on the result:* this flow says nothing about far trios, which is where the carrying question lives. That needs a flow with a wide range (stirred, high Re; my parked solver is a start, without memory along paths).
2. **The convergence line is looser than the verdict.** s_c may move by .02 while "doesn't matter" asks |s_c| <= .05 of a total near .2 to .6, that is .01 to .03. *Proposed:* .02 **of the total** (check f).
3. **A word should survive the second closure and the second time.** *Proposed:* a line word is given only where both closures give it at t = 1.6; t = .8 is printed beside it (there F's total is .04 to .05: no words for F).
4. **B's total is not fixed by anything exact.** Only A is checked by the sum rule; B and F are checked together through B+F=A. Say so beside B's words.
5. **Near a line.** *Proposed:* if the value and its movement between sets straddle 1.5 or .05: "no verdict".
6. **W is a choice** (how the sum of sizes is cut; page section 7). *Proposed:* print energy W beside uv W, as written, and give a word only if it holds with either.

## What each outcome would make us do
- ~~*Nothing can be dropped* (classes with exchange, both closures): the road stops; a memory rule must be right in proportion to the exchange.~~ (struck by the gate, C1 and C2)
- *A class doesn't matter:* it is named, with the meaning of C4 (page.md, 15.3) and no more.
- *Neither:* the map is printed. No rule is changed by it.

## What it can't say
Anything on far trios; strong shear; walls; a stirred or settled flow; whether either closure is right (Kaneda's form has up to 11% too little energy left in this very flow, `endless_box.md` 8c, 8d); what a real memory error looks like (a uniform factor on a class is one kind). Sensitivity isn't fault.
