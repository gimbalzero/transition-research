# Lines for the third test: does linking help where trios are many and weak? (Marit, 29 December 2026)
Pushed before any program for it exists. Additions go at the end with a reason; no line moves.

**Question.** In a flow with many weak trios, is the linked form ([page.md](page.md), section 9) still nearer to the exact answer than the pair closure? If its gain was only "each trio exact", it should be gone.

**Known beforehand** (audited, `judge/push_many_waves_audit.md`): model shear flow S of `push/many-waves/` (gradient held, stirred, free-slip planes, three swirls a wave). The pair closure's stress is too large by .083, .054, .071 at 20, 50, 94 waves. Exact draws and pair answers are taken from there, not made again. It is no benchmark row and nothing is set from it.

**Forms.** N copies of the whole net. Every table is a random *permutation* of the copies: a stranger is one swirl of one other copy, with its answer. Fresh in each run. Reason in section 9, last part.
- **L, linked:** in each wave trio the largest wave (smallest |k|) comes from copy pi_k(i), one permutation per wave, the same for its three swirls and its mirror image -k; the other two are of copy i. If the largest occurs twice in a trio, the third leg is the stranger. Equal |k| are ordered at random.
- **Lr:** the same with the *smallest* wave as the stranger. Shows how much the choice moves the answer.
- **T, trios only:** each trio draws all its three legs through permutations of its own. No linking.
**Cells:** S at 20, 50, 94 waves (mx² = mz² = 4, 10, 20). N = 64; two orders of the ties, two draws of tables each.

**Read.** r = stress of the form over exact stress, less 1. Standard error from the four runs together with the exact side's error. Also total energy, the same way.

**Checks.** (1) All permutations the identity: the exact stress and energy within three standard errors, at 20 waves. (2) Energy handed between swirls sums to zero in every draw, to 1e-6 of its size. (3) Stirring in = losses less work by the gradient, within three standard errors. (4) N = 128, and half the time step, at 20 waves: r moves by less than .01. (5) Standard error of r at most .007 at each size, by longer runs if needed; if not reached in 15 core hours in all, the size is "not decided".
(6) The twelve nets of [lines_2.md](lines_2.md), T and the 51 assignments with permutations beside the orthogonal ones: reported, no word.

**Lines** (at 94 waves; 20 and 50 are reported)
| Outcome | Word | What I do |
|---|---|---|
| \|r_L\| at most half of the pairs' .071, beyond two standard errors | linking helps where trios are many | audit; then a ride; then its dependence on the order (Lr) before any cost |
| \|r_L\| at least .8 of the pairs', within two standard errors or beyond | no use as a repair of pairs in this flow | parked; I go back to the question who is held |
| anything else | open | said so; 192 waves only if a judge agrees |
Beside it, no line: r_T (I expect the pairs' value), and |r_L - r_Lr|. If that is above .5 of .071, the order is a dial whatever r_L is, and the first word is not used.

**What it can't show.** One flow, one gradient, waves within a factor 2 in size, so "largest" is hardly larger. No large carrying swirl, no walls that stop the flow. A near stress may hide wrong parts: energy is printed beside it.
*Choices nothing forces:* .5 and .8, the stress as measure, N, one permutation per wave, the order of equal sizes.

## Second version, 29 December, after the gate and before any program (it replaces the checks, the lines and the open points above)
[Judge](../../judge/v5_lines_3_gate.md): not testable as written. Inert tables would have passed every check, no word compared L with T, one line read two ways.
**Seen, and overlooked by me:** the same flow with one random sign per wave trio (rings gone, no closure) has stress too large by .034, .032, .057 at 20, 50, 94 waves (`many-waves/run/part1read.log.txt`). T also opens all rings and keeps every trio exact, so I now expect T near these values and not at the pairs'. The judge counts that L leaves whole about .34 of the rings of three trios, .26 of four, .11 of six, and Lr more.

**Fixed.** Size of a wave = the whole number a² + g² of its box counts, no rounding. One order of all waves per run, equal sizes at random; the same for a trio and its mirror. Lr uses that very order turned round. In T a wave that occurs twice in a trio has one permutation there. Permutations are drawn evenly, fixed points allowed, and stay fixed in time. The answer of a trio goes back to the copies its legs came from.

**The question is now: does linking bring the flow nearer than exact trios do?** Pairs are printed beside it.

**Checks**
1. *Tables that do something, known answer.* A subset of the 20 waves' trios without rings: L, Lr and T with random permutations against the plain net; stress and energy within three standard errors, those at most .01. The same with the answer sent back to the wrong copy, on purpose, must fail.
2. *Not inert.* The six-swirl nets by the same rule: T must miss net 5 by more than .05 (it does by .100 with blends).
3. All permutations the identity, 20 waves: exact stress and energy within three standard errors, those at most .007.
4. Exchange sums to zero in every draw, to 1e-6 of its size. Stirring in = net loss, within three standard errors.
5. At 20 waves, L and T: N = 128 against 64, and half the step, move r by less than .01, with a standard error of the difference at most .004. At 94 waves, L: N = 32 against 64 the same.
6. Standard error of r at most .005 for L and T at 94 waves, within 15 core hours for everything.
A failed check stops the reading; the cause is found and stated and *all* runs are made again. A size that misses 6 is "not decided". A run that blows up means "no answer" and gives the second word.

**Lines** (94 waves, s the standard error of |r_L| - its bound; tried in this order)
| Test | Word | What I do |
|---|---|---|
| \|r_T\| < .02 | exact trios are enough here; the question is void | said so |
| \|r_L\| + 2s <= .5 \|r_T\| | linking brings this flow nearer than exact trios do | audit; then equations for the linked pair on a given course |
| \|r_L\| >= .8 \|r_T\| (central values) | linking adds nothing worth having here | the linked form is parked; back to what replaces rings |
| else | open | said so |
**No word says that the largest is the right stranger.** Lr differs in how many rings stay whole as well as in the stranger. |r_L - r_Lr| is printed, no word. **Label: SCREEN.** Only for this flow at 94 waves.
*More choices nothing forces:* tables by wave and not by swirl; size by the wave in the plane alone; tables fixed in time; stirring independent in each copy.
