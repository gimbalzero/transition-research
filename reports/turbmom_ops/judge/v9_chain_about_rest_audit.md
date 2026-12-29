"v9 chain about rest"
JUDGE REPORT  mode=AUDIT  item=v9 chain about rest (screen; next_rank.md part C)  commit=d1e10e1   judge: Asta

VERDICT: NOT UPHELD
The numbers reproduce and the letter of the line is met, but the meaning drawn from it (claims 4 and 5) does not follow: with exchange weakened, the same chain reaches 1% at F = 32 and F = 256 in a few links.

RULINGS ON THE CLAIMS
1 (first 2K derivatives, computed exactly): upheld. 2 (references to .2%): upheld, with one wrong number (finding 5). 3 (CLOSED by the lines): upheld as the letter of the line, for c = 1 only. 4: not upheld. 5: not upheld. 6 (what it doesn't mean): true but misses the largest limit (finding 1).

FINDINGS (most serious first)
 1. DECIDES. F is not a fair stand-in for "far from rest". chain_lines.md fixes c = 1, theta = 1, so c*sqrt(theta)/nu is of order one: thermal rest is itself strongly coupled, unlike water. Raising F then raises the distance from rest and the nonlinearity c^2*F (Reynolds number squared) together. I separated them with the author's own functions (chain() from chain.py.txt with c = Fraction; ladder() from cut.py.txt, M = 56, width .55 F). K1 = least K for 1% (stirred wave / fed wave):
      c=1,   F=32  (c^2F 32):  none / none   (the page's row)
      c=1/4, F=32  (c^2F 2):   2 / 8
      c=1/8, F=32  (c^2F .5):  1 / 4
      c=1/16,F=256 (c^2F 1):   1 / 4   (misses at K=28 about 1e-7 % or less; reference spread 2e-9)
      c=4,   F=2   (c^2F 32):  20 / 20  (only twice rest, yet long)
    So "by 30 times rest's energy, 56 derivatives don't give the answer" and "the mean's law is short only near rest" are false as general statements. The extrapolation to water (E/theta 1e16) has no support from this run.
 2. LIMITS (the other side, so that 1 is not over-read). E/theta does matter at fixed c^2F, and strong nonlinearity at large F is bad. At c^2F = 4 the fed wave goes K1 = 13 (F=4, c=1) to none (F=64, c=1/4; reference spread 7e-4). On paper, waves 1 and 3 are linearly unstable about wave 2 alone when c^2F > 16.7. At c=1/2, F=128 and c=1/4, F=512 (c^2F 32) the chain sits near the unstirred-like value: wave 2 about 128 and 512, against my Monte Carlo 87.7 and 367; wave 3 near zero or negative against 32 and 112. That is one hand's screen, not a new law; the ladder references do not converge there.
 3. DECIDES claim 5. F3 (other-foundations/page.md) is a series in the exchange about a self-chosen Langevin state (mu_n, Q_n fixed so that R and the nudge answer are unchanged), not about rest and not in time derivatives. It was tested separately (judge/push_series_rungs_audit.md), and is not hit or touched here. Mori's chain with rest as measure uses an inner product <f g>_rest, hence correlations <phi G^k phi>; chain.py computes only one-sided <G^k phi> (m[k] = rest(G^k u_i^2)). It is a different approximant. "Version 7 has the same chain" (next_rank.md B): v7's committed directory holds only brief.md, which defines no chain and says its measure is unknown. A Pade from time derivatives (expansion at short time, read at infinite time) is also not "a series in the number of meetings"; no series in c was computed. next_rank.md C is wider than its own "What it doesn't mean" two lines above.
 4. LIMITS. "30 times rest's energy" overstates even the row run: F = 32 is wave 2 stirred alone. The settled energies are 1.5, 20.8, 9.6: total 32 against rest's 3, about 11 times. Water "at about 1e16" is compared with the stirred-alone number.
 5. MINOR. chain.py.txt says of F=32 "rungs 70 to 100 1.8e-3". From chain_ref.log.txt it is 2.1e-3 (9.61709 against 9.63758), over the .2% rule, and no second neighbouring rung (98) is committed at F=32, though the lines ask two widths and two rungs. I ran it: M=98, width .40 gives 1.51825, 20.77126, 9.63749, within 1.2e-5 of the reference. So the row counts; the committed evidence for it was short.
 6. LIMITS. One approximant (this two-sided Pade) on one trio, two second moments in place of a mean flow (the trio has none). "56 exact derivatives don't give the answer" is shown for this way of using them only.
 7. MINOR. The maker of the idea declared it CLOSED before any judge (AGENTS.md rule 6). The line's ".. for either observable, or no K1 up to K = 25" is met (both waves none at F=32), so the word follows by the letter.
 8. MINOR. Page table, F=32 miss of fed wave "about 90 / 90 / 89" at K=10/20/28: log gives 95 / 91 / 89. "9e+02 %" at K=1 for wave 3 is not a miss but the program's sentinel 9 for a singular system (m2 = 0). chain.log.txt joins several runs without their commands, and its c=0 rows have 4 entries where the default command prints 28. Programs are .py.txt, so rule 7's verify_logs route was not available.

ORDER AND CHANGES
Lines: f02be00 (15:15:26) holds chain_lines.md and no chain program or log; unchanged at d1e10e1. Exact arithmetic in place of 30/50 digits: harmless, stricter. New references: harmless (values confirmed; they change no K1 and no verdict; the first log is kept). The program that produced the first log is not committed. Program and all logs arrived in one commit, so nothing shows what was tried between.

OWN CHECKS
- Reran chain.py.txt 0 8, 1 2, 1 4, 1 8, 1 16, 1 32: identical to chain.log.txt except the c=0 row length.
- Second route for the chain (own generator, integer moments, y_K = det[m(i+j)] / det[m(i+j+2)] by fraction-free elimination): same K1 and misses at F = 8, 16, 32.
- Second route for the reference at F=32, c=1 (own Monte Carlo, split OU + RK4, dt .002, three seeds): 1.5183-1.5192, 20.764-20.769, 9.630-9.652, against 1.51825, 20.77115, 9.63758. Agrees.
- To reproduce finding 1: in the v9 folder, exec chain.py.txt up to its last "if __name__" and cut.py.txt up to its first; compare chain(Fraction(1,16),256,w,28), w = 1, 2, with ladder(56,.55*256,1/16,256).

MAY BE SAID
"On one trio (losses 5, 1, 1), with c = 1 and theta = 1, the two-sided Pade chain built from derivatives at rest does not hold either stirred energy within 1% for any K up to 28 at F = 32; by the lines set beforehand that row reads closed. The computation is exact and the references are right. With weaker exchange the same chain converges quickly at F = 32 and 256, so the failure is not set by E/theta alone; the run does not say what happens for a real fluid."

MAY NOT BE SAID
That the chain fails because or whenever a flow is far from rest; that the mean's law is short only near rest; that 30 times rest's energy is enough to break it; anything about water or 1e16; that F3, Mori's chain, version 7, or series in the number of meetings from rest "meet this wall"; that other uses of the same derivatives fail; that the chain works for turbulent flows far from rest (finding 2).

FOR THE OWNER, IN PLAIN WORDS
The calculation is right, but it does not show that starting from still water is hopeless: the test turned up "how far from stillness" and "how strongly the eddies push each other" together, and when only the first is turned up, the method often still works.

NOT CHECKED
Sealed, vault, final-check, scores and other Closed files (not opened). chain_ref.py.txt rows below 98 rungs beyond those cited. More than one trio. K above 28. 30 against 50 digits (replaced by exact). Any version-7 work on other branches not present here. Whether a different reconstruction from the same derivatives would do better. Nothing of others was touched; nothing written into the worktree (git status clean); my scratch folder asta/ was removed after use.
