JUDGE REPORT  mode=AUDIT  item=v9 few waves at a time  commit=fa4ade8  (Aslaug)
VERDICT: UPHELD WITH LIMITS. Claim 3 is not upheld as read from the lines, and claim 4 is not upheld.
The runs reproduce and "s = 4 near the truth by the line" follows, but the s = 3 verdict picks a different ruler for each family and "rulers that agree" was never tested and fails when tried.

FINDINGS (most serious first). Paths are under reports/turbmom_ops/push/v9-chances-in-motion/.

1. [decides claim 3] The lines say "Rulers .6 F and 1 F; the worse counts" (partners_lines.md). The page does not apply this to s = 3 (partners.md, "Rows of the lines"; partners_far.log.txt).
 - Ring, R = 8: the worse ruler (1 F: 15.3, 13.5, 10.0% off) has NOT settled. M 11 to 12 moves 1.3, 4.0, 2.5%, above the 1% line, so by the lines this is "can't tell". The page took the .6 F ruler to call it settled wrong.
 - All, R = 8: here the page took 1 F (settled, 5.5 to 5.9%). On .6 F it is settled at 2.0 to 2.6%, inside 5%.
 - "At R = 32 it hasn't settled: can't tell, and it isn't near" is false for "all" on .6 F. It has settled in all three draws (moves .21, .34, .25%) and is 1.3, 2.3, 2.0% off, i.e. near.
 Beyond the lines (my build, s = 3 to rung 20): at R = 8 the ring does settle wrong on both rulers in draws 1 and 2 (1 F 15.4, 12.2; .6 F 11.5, 7.6; draw 3: 9.2 and 3.0). "All" settles at 5.4 to 7.4% on 1 F and 1.3 to 2.6% on .6 F, at both R. So "three is too few" holds for these ring draws. For "all" it depends on the ruler, and at R = 8 clears 5% by only .4 to .9 point.

2. [decides claim 4] "Two rulers that agree are a sign that s is large enough" (partners.md lab entry; also sent on in page.md's "Useful to others"). No run compares agreement with error, and no threshold for "agree" is given. I ran other rulers (my build; only converged solves counted):
 - ring R = 8 draw 2, s = 3: rulers .5 F and .6 F differ by 1.4% in the energies, and are 6.4 and 7.6% off;
 - ring R = 8 draw 1, s = 3: .4 F and .5 F differ 2.0%, off 9.7 and 10.6%; .5 F and .6 F differ 1.5%, off 10.6 and 11.5%;
 - for comparison, at s = 4 (adequate) ring draw 2 the committed pair .6 F and 1 F differ 2.6%.
 Agreement between two rulers does not tell adequate from inadequate. One pair of near rulers agrees while both are wrong.

3. [limits claim 2] "Near the truth" belongs to the two rulers chosen. At 1.5 F (a ruler I picked), ring R = 8 draw 2, s = 4 is 6.9% off at rung 16; draw 1 is 4.6% at rung 14. The error moves smoothly with the ruler, so it is a free dial. The lines' "Free choices" list omits the rulers, although partners.md says elsewhere that nothing forces the ruler.

4. [limits claim 1] "At most 1 more" is correct, but coarse.
 - s* is 5 in 91 of 168 rows. s = 4 fails the 2% line there.
 - All minus ring by draw number: -1 five times, 0 thirty-nine, +1 twenty-eight. "All" needs the extra wave far more often than the reverse. At R = 32, "all" has s* <= 4 in 4 of 36 rows, ring in 18 of 36.
 - s* only takes 3, 4 or 5, so a rise of 2 needed "all" to fail at s = 5 or the ring to pass at s = 3 (only 4 of the 168 rows have s* = 3).
 - At fixed s the "all" error grows with n: s = 4, 2.9, 3.0, 3.8 (R = 8) and 2.9, 3.1, 4.2 (R = 32); s = 5, .3 to .5 and .5 to 1.0. "All-strong" has s* = 5 in every n = 12 row.
 - The lines' "at most 1 more at n = 12 than at n = 8" is broken once (all, R = 8, draw 1, .6 F, M = 7: +2). It changes no verdict, because s* <= 4 already fails. It is not reported.
 - Comparing by draw number is harmless although draws aren't paired: over all 216 cross-draw pairings the difference is still only -1 (15), 0 (117), +1 (84).

5. [limits claims 2 and 5] "All" moves two things together: more partners and weaker trios (exchange felt held). The family with trio strength held ("all-strong") was never run against the truth. Truth exists only at n = 10, so partners go from 4 to 9. "s = 4 is enough" at n = 100 has no support. The arithmetic is right (133,441; 646,646; 1.94e9). Work also grows with couplings per unknown, which in "all" goes as n^2 and is not counted.

6. [limits] s = 4 on 1 F is unconverged at rung 12 (moves 1.4 to 10%), so under research rule 7 those are not converged numbers. The page says this. Taken further (my build; ring to rung 18, "all" to 15), s = 4 ends inside 5% on both rulers (ring draw 2 at R = 32 is 6.0% at rung 14 and inside from rung 16):
 - ring R = 8: 1 F about 1.1, 1.9 to 2.5, 2.1 to 2.3%; .6 F .69, .38, .33%.
 - ring R = 32: 1 F 2.6 to 2.8, 1.3 to 4.3 (still swinging), 2.3 to 3.8%; .6 F about .5 to 1.1%. So the ring's "can't tell" at R = 32 was too few rungs. This is outside the lines and changes no line verdict.
 - all R = 8: 1 F 1.3 to 2.0%; .6 F .63, .97, .97%.
 - all R = 32: 1 F 1.2 to 3.2%, still swinging; .6 F .85 to 1.4% (draw 3 to rung 15).
 The odd-even swing passing through the truth is therefore not why s = 4 is near.

7. [minor] "Three truths ... were at or above .5%": their first-set values were .827, .497 and .498%. Two were below .5 and show 0.5% only by rounding (the program's own gate is 1%, not .5%). The redo is harmless: energies moved at most .45%. I re-scored the three nets at s = 3 and 4 with the first set and no line verdict changes.

8. [minor] "Every net is its own draw": "all-strong" uses the same couplings as "all" (same seed), by design. R = 8 and 32 share a net. Every truth uses the same noise seed (5). Ring and "all", and each n and draw, are otherwise separate.

OTHER QUESTIONS
- Energy law: the cut keeps the mean energy at exactly 2.5, as the truth does (2.499 to 2.503), so misses are redistribution between waves.
- Equal sharing: "all equal" is 23 to 114% off against at most 4.2% for s = 4 on the nets scored "near", so it does not explain the result.
- Tables against logs: the values I compared match, both reading 1 and reading 2.
- Lines before program: f4b02ea holds the lines alone.
- Kind of run: SCREEN, no ledger assumption, not evidence for a law.

REPRODUCTION
Identical to the committed lines: partners.py.txt check; ladder all 10 32 1; far all 10 32 1 4 1; truth all 10 32 1 .1 30000.
My own route (scratchpad/aslaug/own.py):
- Cut: own basis, matrix and solve; net couplings from the committed net(). Ring R = 8 draw 2, s = 4, 1 F gives 9.25, 9.71, 3.72, 5.94, 1.66, 4.07 at rungs 7 to 12, as committed.
- Truth: own integrator and seeds. Ring R = 8 draw 2 (100,000 paths) agrees within .40%; all R = 8 draw 3 (30,000) within .27%.

WHAT MAY BE SAID
- On these made-up nets (equal losses, stirring 4 to 1, energies only), s* (2%, against the whole ladder at rungs 6 and 7) is 3 to 5, and "all" never needs more than one wave above "ring" at n = 8 to 12.
- By the lines, on the .6 F and 1 F rulers: s = 4 is within 5% at rungs 11 and 12 for ring at R = 8 and "all" at R = 8 and 32 (n = 10, three draws); ring at R = 32 can't tell.
- s = 3 is clearly off on the ring (beyond the lines, both rulers, two draws of three); on "all" it is off by a little on 1 F and near on .6 F.
- At too small an s the answer depends strongly on a ruler that nothing forces.

WHAT MAY NOT BE SAID
- That by the lines s = 3 settles to a wrong answer for both families at R = 8, or that it is not near at R = 32.
- That two agreeing rulers show s is large enough.
- That "partners don't spoil the cut" means four waves suffice as n grows, or at held trio strength.
- That s = 4 is near on any ruler.
- Anything about unequal losses, unstirred waves, a feeding mean flow, shear, real waves, a wall or a flow.

ONE SENTENCE FOR THE OWNER
On small made-up sets of ten waves, following at most four at a time lands within 5 percent of the true energies with the two settings tried, but the idea that two settings agreeing tells you four is enough is not supported, and nothing shows this holds for large or real flows.

NOT CHECKED
tools/verify_logs.py (I ran the committed programs directly). The full 168-row ladder log and all 96 truth lines by re-running (sampled as above). The check of the fast truth program against the old one. Settled values at n other than 10, or s = 4 beyond rung 18 (ring) and 15 ("all"). My findings 2, 3 and 6 are one hand, screen-grade. No closed file was opened; nothing in the worktree was written (git status clean). My programs and logs are in scratchpad/aslaug/; all processes I started have ended.
