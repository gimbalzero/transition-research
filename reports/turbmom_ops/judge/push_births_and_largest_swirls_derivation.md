JUDGE REPORT  mode=DERIVATION  items=A (push/births), B (push/largest-swirls)  commit=37e41b09  judge: Richardis

VERDICT A: SOUND WITH LIMITS. The formula and every number stand; the readings "lean is hardly handed on", "start linear swirls flat and without lean" and "the same picture in pairs" (for lean) are not earned.
One sentence: births at one moment are flat and have almost no net lean, but the small lean is two larger effects cancelling, and it does not stay small once a push is followed in time.

VERDICT B: SOUND WITH LIMITS. Count, split, line readings and the shear formula stand; "four fifths sit on waves as wide as the box" is wrong as worded (it is .60), and the word "pointing, not which waves" depends on the order in which the split is taken.

Programs of my own in /tmp/claude-0/s/755704392552/scratchpad/judge_births/ : b.py, c1.py to c5.py, outputs c1.txt to c5.txt. B is done there by Fourier convolution on the moving net, a different route from births.py.

FINDINGS A
Pairs of numbers are for shells k^2 2-5 ; 5-10, true flow, unless said otherwise.

1. [holds] Formula. With f = -(i/2) P sum u u, independent (Gaussian) partners give (1/4)PP times two pairings; P_mab is symmetric in a,b, so they are equal and give 1/2. Right factor, both pairings counted once. My program gives the page's table to all printed digits, with and without streak waves, true and pairs. "Exactly" is conditional on independent partners; page and lines say so. The real part alone is used; mirror symmetry of the mean justifies it, the page does not mention it.
   Half waves: each listed wave carries the record's double weight and its opposite is added with the same weight, so B's absolute size is in the record's convention, not per wave. Shares don't feel it. The .00217 check uses the same convention, so it confirms one component on one wave and not the absolute scale.

2. [decides the wording on lean] The two controls.
   | partners R | flatness | lean |
   |---|---|---|
   | true | -.269 ; -.245 | -.015 ; -.034 |
   | round, true energy on each wave | +.021 ; -.014 | -.149 ; -.133 |
   | round, energy by |k| only | +.014 ; +.015 | -.002 ; -.001 |
   | round, all waves equal | -.006 ; -.004 | .000 ; .000 |
   | true pointing, energy by |k| only (my addition) | -.180 ; -.161 | +.106 ; +.082 |
   Group errors on these entries are below .003.
   - Flatness of B is NOT the count of waves or the projection: round partners give about zero. It does come from the partners' own pointing. "Handed on" is earned for flatness in that sense, in these two shells.
   - Lean is NOT "hardly handed on". The partners' pointing hands on about +.08 to +.11; the tilt of the energy among waves (more on waves already leaning with the shear) gives -.13 to -.15; the sum is near zero. Against the round control, the partners' pointing moves B's lean by +.134 ; +.099, which is .57 ; .67 of the swirls' lean. What may be said is "the net lean of B is near zero".

3. [decides "born flat, not round"] The shell numbers mix which waves are pushed with how each push points. Waves are weighted by strength of push in one column and by energy in the other.
   | | which waves | pointing | sum |
   |---|---|---|---|
   | flatness, births | -.159 ; -.119 | -.110 ; -.126 | -.269 ; -.245 |
   | flatness, swirls | -.125 ; -.080 | -.259 ; -.178 | -.383 ; -.258 |
   | lean, births | -.118 ; -.125 | +.103 ; +.091 | -.015 ; -.034 |
   | lean, swirls | -.112 ; -.094 | +.346 ; +.242 | +.234 ; +.148 |
   Pointing alone: births hold .42 ; .71 of the swirls' flatness and .30 ; .38 of their lean. So half or more of births' flatness is where pushes land, and each pushed wave does lean. A "swirl born round" in the hand-made sums is a statement about pointing and about directions alike; the page tests only their sum. Table and text don't say so.

4. [limits] B is a strength at one moment, not "how swirls are born". In the pair closure births are the history integral of D(t,s) with the answer function. Small check by algebra from the same records: partners and pushed wave carried over the lag by shear, pressure and viscosity only (c3.py; no crowd brake, hence an indication, not the closure's value).
   | lag, shear times | flatness | lean | strength |
   |---|---|---|---|
   | 0 | -.268 ; -.245 | -.015 ; -.035 | 1 |
   | .3 | -.318 ; -.334 | +.034 ; +.027 | .91 ; .83 |
   | .6 | -.373 ; -.432 | +.075 ; +.076 | .80 ; .68 |
   | 1.2 | -.485 ; -.607 | +.142 ; +.149 | .56 ; .44 |
   Summed with an assumed fading time of .5 : lean +.043 ; +.032 (.18 ; .22 of the swirls'), flatness -.335 ; -.355. Fading time 1: lean +.065 ; +.057 (.28 ; .39), flatness -.367 ; -.405 (shares .96 ; 1.57).
   So the lag-zero shape misleads on both: the lean changes sign within about .15 to .3 shear times, and flatness is understated. Part of this is shear acting on the pushed wave after the push, which a sheared-swirl sum would add by itself; part is the partners' own shearing, which it would not. I did not separate them. The page names the limit ("not how long a push lasts") but its two bullets and the lab book's lesson are written without it.

5. [holds, with a fault] Reading by the lines: correct. Neither wording applies, so "the numbers". Order: lines 21:09:47, result 21:12:40; the sum needs about 20 s a part, so the order is possible. But the ledger's idea line was changed with the result, from "born nearly round" to "born nearly round and without lean", and its outcome became "held in part". By the frozen lines no wording was reached and the flatness half is wrong. Title and headline ("No: flat, but without lean") also say more than "the numbers". [limits]

6. [limits] "Share" of lean. The swirls' lean is itself a difference of two parts and crosses zero near k^2 = 15-20. Shares -1.1 (shell 15) and +16 (in the output) mean nothing; the page rightly drops the last but keeps -1.1. In shells 15 and 20 the births' lean is -.074 and -.120: there "without lean" is wrong on the page's own table.

7. [minor] Net edge. Partners cut at k^2 15 or 10 in place of 20: flatness -.270 ; -.252 and -.274 ; -.254, lean -.015 ; -.038 and -.018 ; -.052. The two scored shells are safe for flatness; lean in the second moves by up to half of itself, still small. Shells 15 and 20 are not safe (-.160 goes to -.090 in the last). A cut from above only; a larger net is unseen.

8. [minor] Phases and errors. Single phases scatter: flatness -.24 to -.30 and -.23 to -.26, lean -.033 to +.005 and -.041 to -.025; even and odd phases agree within .01 in share. The groups use five of ten phases and the main sum ten; this isn't stated. With all ten I get +-.005 on the shares of the first scored shell and +-.007, +-.005 on the second. These are spread over draws only; nothing covers one box, one viscosity, one net.

9. [limits] Pairs. "The same picture" is fair for flatness (.66, .85). Lean share is -.47 against -.23 in the second shell: same sign, twice the size (error of the true one .005; pairs have none from draws). It is agreement of one formula on two similar inputs, not a second test of births.

10. [limits] "Births bring almost none of the swirls' lean" is a budget statement and needs input over time beside what shear makes. Neither is on the page.

Hidden or unowned choices, A: equal weighting of pushes however long they last; shells and "half trace" as measure; sum over phases before the ratio; waves (0,0,n) out of the output but in as partners (shown both ways). None is forced by an argument on the page; the third is harmless.

FINDINGS B
11. [holds] Count: -.009 and the 1/k^4 figure -.290 reproduce (first block of count.py); at the record's own ten phases I get -.008. "c below 0: the claim is wrong" follows, though -.009 against a line at 0 is "nothing", not "the other way". With .175 as the other line the claim fails either way.

12. [holds] Split: an identity. First part over N is -.04, pairs .28; kz = 0 holds .485 and .443 of the energy. Both lines read correctly. Lines were pushed before reading, pairs first and then the true flow, as declared.

13. [decides that sentence] "Four fifths of it on waves as wide as the box (the same all across)" is true only of |kx| = 1/3 with kz = 0, that is waves as wide AND as long as the box.
   | class, shell up to 2, true flow | share of N | share of energy |
   |---|---|---|
   | kz = 0, |kx| = 1/3 | +.81 | .257 |
   | kz = 0, |kx| = 2/3 | -.04 | .079 |
   | kz = 0, |kx| of 1 or more | -.02 | .034 |
   | kz = 0, kx = 0 | -.15 | .117 |
   | all kz = 0 | **+.60** | .485 |
   | |kz| = 1 | +.40 | .515 |
   The page's own output says it too (|kz| = 1: +.0597 of .1484). The shares are of a signed sum. The table row states |kx| = 1/3; the paragraph, the ledger and the lab book title drop it. The ledger goes on "such waves hold half the energy": that is the whole kz = 0 class; the waves with the four fifths hold a quarter. In pairs the whole class has .84, so there the two nearly coincide; in the true flow they don't.

14. [limits] Is the split fair? It is exact but one of two orders, and the cross term goes to "pointing". In N/E, first shell, true flow:
   | order | count | energies | pointing |
   |---|---|---|---|
   | the page's: energies first, on round waves | -.008 | +.002 | +.178 |
   | the other: pointing first, at equal energies | -.008 | +.069 | +.111 |
   In the other order "which waves" (count and energies) is .35 of N and pointing .65: just between the lines, so no word. The page's word holds for the split it froze, not as a fact free of the choice. "In the smaller shells, too, more than half of N is how the motion points" is order-bound outright: in the other order it is .23 and .38 in the next two shells. The choice isn't listed.

15. [limits] "How each wave's motion points" as cause. Four fifths of N on a quarter of the energy is also a "which waves" statement; the two aren't rivals. For kz = 0 the round reference is negative by geometry (-.505 for the decisive waves), so a large positive "rest" is partly the distance from that reference. The word is a description, not an explanation; the page does say "not known: why".

16. [holds, as no evidence] Shear formula for box-wide waves: re-derived. v k^2 kept but for viscosity, u from no divergence, w only fades (no pressure on w at kz = 0), viscous integral right, round birth split right. The table reproduces. At life 6 and |ky| up to 3, N/E is .53 but v^2/w^2 is 2.31 against 2.51. With |ky| up to 1.4 it never passes about .24, as said. The true-flow pair ".54, 2.5" and the pairs' ".64, 3.0" are right by my sum but no committed output prints them (rule 7).
   Its birth assumption disagrees with item A: on these same waves (shell up to 2) B has N/E -.40 where round would give -.82 at the same weights, and .77 of its strength sits on waves already leaning with the shear, not against it. So "it can" rests on round, even births that A's sum does not show at k^2 up to 2. The page sees neither. Smaller waves feeding these were not examined.

17. [minor] One box, viscosity, net; "the largest swirls" are about 72 waves, the decisive class about 5 or 6 at a time. "The flow's own doing" means only "not the equal-weight count".

MAY CLAIM
- A: "In the small box, for independent partners and at one moment, the push on waves of k^2 2 to 10 is flat (-.27, -.25; .70 and .95 of the swirls' shell value) and has nearly no net lean (-.02, -.03). Round partners would give no flatness, so it comes from how the partners point. The near-zero lean is the partners' lean handed on, cancelled by the tilt of the energy among waves."
- A: "The claim 'births are nearly round' is not met; by the lines, the numbers."
- B: "Counting waves alike gives about zero, so the box's shape by count doesn't explain the largest shell's sign. With energies put on round waves it is still about zero. Waves as long and as wide as the box (|kx| = 1/3, kz = 0) carry .81 +- .01 of N with a quarter of the shell's energy; all waves with kz = 0 carry .60."
- B: "Shear alone can give such waves this sign if they live about six shear times and round, even births reach to |ky| about 3: not evidence."

MAY NOT CLAIM
- "How swirls are born", "swirls are born without lean", "lean is hardly handed on", "births bring almost none of the lean".
- "Start linear swirls flat and without lean": the net shape of a shell at lag zero is not the shape of one wave's birth, and pushes that last do lean.
- "Held in part" on a claim reworded after the sum.
- "The same picture in pairs" for the size of the lean, or as a confirmation.
- "Four fifths on waves as wide as the box", or that those waves hold half the energy.
- "Not which waves but how each points" without "in this order of splitting"; the same for the smaller shells.
- Anything for other boxes, nets, viscosities, walls, or the real dependent partners.

NOT CHECKED: the records themselves (program, seed, settling); partners that aren't independent; the crowd's brake in the lag check; a net above 20; a continued shear formula with A's births; the files biread.py, bicheck.py, bywave.py and bygroup.py were read, and their numbers recomputed by my own programs rather than rerun. births.py was timed on one phase only. No simulation was run.

Ledger:
Ada-0101-18: idea back to its committed wording ("New swirls are born nearly round, because each is pushed by partners pointing many ways; little of flatness and lean is handed on"). tested: strength at one moment, independent partners, true box and pairs, lines first; recomputed by a judge with a second program, with round partners as controls and a lag check. outcome: failed (this form only); by the lines neither wording, the numbers. why: shown: births of k^2 2 to 10 are flat (-.27, -.25) and round partners give none of it (+.02, -.01), so the partners' pointing is handed on. Net lean is near zero because the partners' lean (about +.1) is cancelled by the tilt of energy among waves (about -.14). NOT shown: that swirls are born without lean: with pushes followed in time by shear alone the lean turns to +.03 to +.07 for fading times .5 to 1. taught: shell sums mix which waves are pushed with how each push points. open: how long a push lasts under the crowd's brake; dependent partners; each wave's own birth; larger net; walls. judged: yes, sound with limits.
Ada-0101-15: outcome failed (this form only), judged: yes, sound with limits. why: shown by two programs: count -.009 and energies on round waves -.04 of N, record +.175. happened: waves as long and as wide as the box (|kx| = 1/3, kz = 0) carry .81 of the sign with .26 of the energy; all kz = 0 waves carry .60 with .485 of the energy (not "four fifths", not "half the energy" for the same waves). The word "pointing, not which waves" holds for the order of splitting chosen; in the other order it is .65 to .35. open: why these waves hold more up-and-down motion; the shear formula needs six shear times of life and round, even births, which the births sum (Ada-0101-18) doesn't show for them; wider and longer box.

Housekeeping: my programs read the three record files from their own folder; I deleted those copies, take them from the commit with git show. The checkout showed uncommitted changes of others during my work (ledger, lab book, births/at_a_wall.md, wallbirth files); I did not open, use or touch them. Two of my runs went to the background; I read their results from my own folder only.
