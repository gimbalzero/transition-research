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
