JUDGE REPORT  mode=AUDIT  item=v9 fresh triangles, result  commit=66643916c07bd5bcb966d1b36d3b185fe47eb5a8

VERDICT: UPHELD WITH LIMITS
The numbers reproduce, the three lines read as stated and my own tests support the loop; several sentences reach further than corners picked at extremes allow.

WHAT I RAN
- All 30 nets replayed with the committed fresh.py: identical to fresh.log.txt except cpu times. Corner picks (fresh.py corners 1-6) identical to fresh_corners.log.txt. fresh_read.py and fresh_sizes.py outputs identical to the committed logs.
- My own reader: 30/30 counted; alone max |sigma| .0034; signs A 6 neg, B 6 pos, D 6 neg (all resolved); wrong shares A 6, B 4, D 6, N 1; |N|/max(A,B) .101 .114 .351 .023 .050 .037; largest e .0111.
- Closure by my own route (gudbjorg_own.py: 24 real variables built from the Navier-Stokes term, two-time direct interaction marched from rest, coarse steps, extrapolated). x,y,z: 1A .1126 -.1140 .0014 (logged .1125 -.1137 .0011); 1B .1177 -.0919 -.0258 (.1177 -.0916 -.0261); 3D .0970 -.1493 .0522 (.0967 -.1474 .0507).
- Exact side by my own route (stochastic paths, gudbjorg_mc.py + .c), sigma with the logged closure: 1A -.178+-.008 (ladder -.183); 1B .172+-.016 (.164); 2D -.136+-.007 (-.134; a first seed gave -.154+-.008, two further runs agree with the ladder); 3N -.064+-.006 (-.063).
- The two first-order numbers from the exact ladder alone at R=.002, .004 taken to 0, no formula, no closure (gudbjorg_weak.py), 7 corners, loop (mine/formula): 1A -1.077/-1.078, 1B .880/.880, 2D -.775/-.776, 3N -.204/-.204, 4B .636/.637, 5D -.447/-.447, 6A -1.548/-1.550. Feeding agrees to .004 or better.
- A test of the cause (gudbjorg_flip.py): negate every coupling of one face that is not read. Each trio still conserves energy; closure, first-order transfers, feeding and R don't change (closure checked, 2e-7); anything through all four faces once changes sign. On all 24 non-alone nets, sigma split into the part odd / even in that face, one common norm:
    A: whole -.18 to -.24; odd -.17 to -.24; even -.003 to -.014
    B: whole .016 to .243; odd .020 to .266; even -.005 to -.023
    D: whole -.07 to -.23; odd -.07 to -.23; even -.015 to .011
    N: whole -.063 to .009; odd -.051 to .035; even -.030 to .019
  (The flipped 4A and 4D don't settle: they move 8% and 6%.)
- New corners, same triangles and setting (gudbjorg_new.py), all 30 settled and answered. (i) 6 "reverse D" corners (loop>0 AND feeding>0, so the readings disagree the other way round): sigma .043 .001 .026 .023 .077 .099; the 5 with |sigma|>=.01 all have the loop's sign, none feeding's. (ii) 24 corners at random (seed 7): of 20 with |sigma|>=.01, loop's sign 20, minus-feeding 14, "always negative" 17; rank correlation with loop .92, with minus feeding .33; |sigma|>=.06 in only 5 of 24. (e was not computed for these.)

(a) DOES EACH CLAIM FOLLOW
1: yes, by the frozen lines. 2: yes. 3: for A, B, D; not as a blanket statement. 4: sign and order yes, "wrongly when the other three are there" only for corners picked for a large loop number. 5: no line of the plan tests it; on these nets my flip test supports a narrower form.

(b) PLAN
Followed. fresh.py, trio.py, apex.py, loop.py were last changed before 5ec47d8c; fresh_read.py at 5ec47d8c; fresh.log first appears at 66643916. The 98bbaddd edits change the hours remark and the wording about strong x; no line, net, threshold or program. The order of the runs (alone, A, B, D, N) cannot be checked from commits.

(c) as above.

(d) OTHER EXPLANATIONS
- Ruled out as leading cause, on these nets at R=.5: feeding, and anything else blind to the sign of one face's coupling (flip test; reverse-D corners); "negative in any net" (B; reverse D); a faulty closure solution (own march from rest, three nets); a faulty ladder (own paths, four nets); the strength of the net's exchange alone (flip holds it fixed).
- Not ruled out: the odd part holds all terms through the four faces, not the lowest loop alone, and at R=.5 the lowest one is several times too large. An even part of .003 to .03, mostly negative, is not the loop's; at N it is as large as or larger than the odd part in 1N, 2N, 6N.
- Choice of setting and triangles: the setting (x at F=.5) is the one where the earlier run settled and showed the loop's signs; strong x, where four of five resolved signs went against it, was not rerun. I ran nothing in strong x, hole, other R or other triangles.

(e) FINDINGS (most serious first)
1. limits. fresh_result.md section 3 says the closure is wrong "when the other three trios of the tetrahedron are there"; "In short" says "with an extreme fourth corner it is wrong". At B two of six are below .06 (.016, .058), and the table's own note says so. At random corners |sigma| reaches .06 in 5 of 24. The box "corners at extremes" must travel inside both sentences.
2. limits. Line 2 tries one orientation only: at all six D the loop expects negative, the same as at A. "Negative in any net" passes it, and is right in 17 of 20 random corners. The page says this of the three lines together (section 3), not beside "six of six" in "In short". The reverse case, which I ran, goes the loop's way 5 of 5.
3. limits. Line 3 has little bite against "a typical corner gives a small sigma": 21 of 24 random corners are under a third of that triangle's larger A, B. It does tell the loop from feeding's size. At N sigma does not follow the loop number (my flip: even part comparable).
4. limits. "The formula is far too large: sigma is .09 to .34 of it" is true of A, B, D only. At N: 2N is about 28 times the formula, 6N has the opposite sign (unresolved). At random corners sigma/loop is .08 to .55 where |loop|>=.05; where the loop is smaller, sigma is sometimes about twice it.
5. limits. Section 4 (claim 5) is an argument no line examined. "Misses here a corrected coupling" is supported (my flip test: the closure is blind to a sign the exact answer follows). "A sum over trios one at a time can't hold it" may be said of a correction built from one trio's own couplings, losses and pair functions, for the odd part, on these nets; not of every per-trio form, and it says nothing about the even part.
6. limits. The setting was chosen knowing how the earlier settings came out (lines, "Why": declared). The strong-x counter-signs stay standing and unexplained.
7. minor. 4A and 4D move 2.3 and 2.4% between rungs and have e about .010 to .011 on .23 (4.5%): inside the frozen 3% rule, over CLAUDE.md rule 7's 2%. The small N values have e of a tenth to the whole of their size.
8. minor. No assumption of the ledger is named (GATE/AUDIT kind of run). No standard model baseline applies: the thing tested is the pair closure itself.

WHAT THE RESULT MAY CLAIM (wording I would allow)
1. "On six hand-picked triangles, R=.5, this setting, the lines read: from the net, at corners picked for a large loop number. All 30 nets count."
2. "Line 2 reads the loop's signs, not feeding's: six of six negative, as the loop says; the plan tried only that orientation. At B all six resolved signs are positive, as the loop says."
3. "At A, B and D the formula is several times too large: sigma is .09 to .34 of it. It is not an amount. Line 3 reads small, as the loop says, five of six."
4. "On these nets the pair closure shares a trio's transfer rightly when the trio is alone. With a fourth corner picked for a large loop number the share is wrong in A and D in all six and in B in four of six, with the sign the loop gives. At corners where the loop is near zero the error is small (at most .063)."
5. "Here a closure of pairs alone misses a coupling correction that runs through the four trios of a tetrahedron. A correction made from one trio's own couplings and pair functions would not get it on these nets. What it does over the many fourth corners of a flow is open." Marked as an argument, not a line of the plan.

WHAT IT MAY NOT CLAIM
That a fourth corner in general spoils the share; anything of amount; anything about strong x, hole, slow waves, other R, other triangles or flows; that the lowest loop term is the whole cause at R=.5; anything that sets or mends a form. My flip, reverse-D and random-corner tests were made after the numbers, are mine and are not committed: they are not part of the result and are not a frozen or blind test.

NOT CHECKED
Sealed and closed files (not opened). The two gate reports and other judges' reports (not read). The 25-minute rule and run order (not in commits). The core-hour total of earlier runs (4.95; only the .33 recomputed). "None run before in any setting" for the new nets (only that the y's differ from carrier_lines' list and the hint). e for my new corners; my closure on 2D finished only its coarse step.

Programs beside this file: gudbjorg_flip.py, gudbjorg_new.py, gudbjorg_weak.py, gudbjorg_own.py, gudbjorg_mc.py, gudbjorg_mc.c (run in a copy of the v9 folder; mc built with gcc -O3 as ./mc).
My runs took more than the 30 minutes asked for, about 45 to 55 minutes of wall time, on at most 3 busy cores.
