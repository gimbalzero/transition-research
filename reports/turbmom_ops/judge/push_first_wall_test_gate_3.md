# VERDICT: NOT CLEARED under this hash. Five changes, new hash, short check
GATE, twin run program, a3955ad4 (Solveiga). Signed term and reading are right; the starts blow up on large nets and count as deaths. [K] own runs, Re_tau 90 only.

## Findings
1. **[decides] Starts blow up.** Two kinds of start in three have the laminar mean, 50 faster than the frame at mid-channel at 120. Step x carrying as at 120 [K] (7x7, D: fine):

| net | .005 | .0025 | .00125 |
|---|---|---|---|
| 9x9 | blows up | fine | fine |
| N | blows up | blows up | fine |

 N's spin-up is fixed at .0025. The step test sees only settled states, where 9x9 passes at .005 [K].

2. **[decides] Blow-up counts as death** (`run.py`: not finite, or E > 1e6). That would falsely put 9x9 or N out.
3. **[decides] Untested step.** If a spin state "died", `step.py` uses the living one, or .0025 untested. The lines ask for both.
4. **[minor]** Page: no step below .000625. Code: down to .00015625.
5. **[minor]** A kill between the renames in `save()` blocks resuming; deleting both files and restarting is allowed.

## What holds
All 15 hashes agree. My brute-force reading (own formulas, 924 ordered splits) equals `read.py` in 12 of 12 cases. False "differs" .13 to .33% per measure (expected .22%); 1% found in 99.8%, .5% in 52%. Words follow the lines. Guard before any print; one reading.

## Choices
Accepted: 1, 2, 3, 4, 8, 10 to 13. 5 needs change A, 6 B, 7 A and C. 9 accepted, but scatter between sign draws doesn't shrink with time, so T may reach 1500 for nothing.

## (a) Dropping runs
Allowed now: twins on **N and also B** in spin, step test and pilot (no line uses them), and F10. The 5x5 twins carry no word: drop now, or by hours alone before the pilot, not later.

## (b) The copies' gap
Harmless: it falls eightfold a halving and comes from the made-up start. From settled twins, step .001 against .000125, one time unit [K]: whole state 2e-6 (5x5), 2e-5 (7x7), bulk speed far less than the energies. So the energy test isn't blind to it. Small nets will likely pass at .005 to .0025: fewer hours.

## (c) Deaths
One death, no averages: fair, keep it. But the pilot can't protect: no death in 1800 exact units still allows one per 600 (95%), and production runs up to ten times longer. So deaths need a word (D).

## Exact changes
- **A.** Spin-up, and the first 50 units of every run (always thrown away), at the smaller of .00125 and the net's step.
- **B.** Not finite or E > 1e6: "BLEW UP". Not a death; the phase stops and goes to the judge.
- **C.** Step accepted only on settled exact and twin (N, B: exact). If a spin state died, take the next start; none left: net out, "no step". Page and code: same lowest step.
- **D.** Add to the lines: "Lived time = time to death or to the end. If the difference between T and E1 is strictly the largest of the 462 splits: 'the twin dies sooner' (or 'lives longer') 'on this net, in this box'; else 'can't tell'. Void if E2 against E1 is the largest too (D uses 7x7's). Given also where a production death puts the net out. Nothing on d, A, channels or pairs."
- **E.** Runs dropped as in (a), in lines and code; T for N, B from exact scatter counted twice.

Add checks: every start on every net survives, away from 120 with the step scaled as above; a forced blow-up isn't a death; D on made-up lifetimes.

**Not checked:** N settled, resume, long averages against step, hours.
