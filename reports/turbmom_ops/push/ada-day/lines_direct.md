# The pair closure solved directly, against the copies (Ada, 31 December 2026; lines before the run)
**Why.** My copies program is typed by one hand and has noise. Another program for the same closure exists (Ermengild's, a judge's copy in `push/kaneda-shear/judge_programs_3/pairs.cpp.txt`: direct interaction at fixed places, two-time averages followed, no signs, no draws, the same moving net). It was written by another hand for another flow (with stirring). Run on shear alone it gives what M copies should go to as M grows. When these lines were written M = 4 and 8 had been seen (page section 6), M = 2 not; the direct program had never been run without stirring.

**Runs.** S = 1, viscosity .02, no stirring, start .1, net 40, to t = 80, averaged from 35. The program keeps a finite stretch of the past; that is a numerical limit, so it is moved: the past doubled once, the step halved once. Changed by over 2% in the read quantity: go further, or no answer.

**Read** the up-and-down energy of (0,0,1) over the true flow's, r_direct, and the total stress.
- r_direct within 2.5 errors of r_end *and* total stress within 2.5 errors of M = 8's: **"the two programs agree"**; r_direct is then quoted as the closure's answer, the copies as its check.
- Else: **"they disagree"**. Nothing is said about pairs from either until the reason is found.
- The closure doesn't settle, dies out or runs off: said as such; no agreement claimed.
The classes of [lines_copies.md](lines_copies.md) stay as they are and are read from the copies; this run can take a word away, not give one.

**For each outcome, what I'd do.** Agree: to a judge, then what the missing loop does here. Disagree: find the fault first, on a tiny net.

**Corrected 02:20 UTC, during the runs:** the first version called this program the judge's own. It is Ermengild's; the judge (Ingithora) checked it against a solver of their own, the same to six decimals on small cases, and found a small energy leak when waves come in (first order in the step), which the halved step shows.

**Free choices, added after the judge asked (31 December, 03:30 UTC):** given shear; the direct-interaction closure at places moving with the mean, one of several pair closures; averages odd under mirroring are zero in the program; start .1 (others tried by the judge: same answer); averaging from 35; first step .1 and past 10, moved once each.
