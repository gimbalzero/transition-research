# Large swirls alive, the rest in pairs, kicks paid for: the full equations (Ada, 2 January 2027; paper, tiny made-up nets; lines before the run; UNJUDGED)
> **JUDGED (Godwynn, 2 January 2027): upheld with limits**, [report](../../judge/push_living_large_audit.md). Form 2 loses to pairs (judge's own code: 15 of 16 nets at T = 2, one tie). **Corrected, and the text below is wrong where it differs:**
> - These are *not the full equations.* With two or more swirls followed, trios of two followed and one of the rest are missing (the rest's mean given the path, and the terms linear in the rest), and second order isn't exact. With one followed, as run, nothing is missing.
> - *Form 2's energy does not fail.* All nets shared the same draws; with fresh ones the total drifts by -3.1 to +2.1%.
> - *Form 2 breaks the uniform ride* when copies ride differently: the crowd's average fades though nothing was forgotten.
> - Equal sharing at T = 1 fails in one net and is between the marks in two, not the reverse. By hand in one trio (couplings a + b + c = 0): energy_i = e - (abc/3) p_i e^3 t^4. Flow and pairs keep e.
> - Form 1's runaway is in the equations (one trio shows it), and its energy on average isn't exact even with a true g.
> - The cause is narrowed to kicks, bill or g, not shown. Nothing here speaks about large swirls in a real flow.
> - Not said below: a small independent part (1%) is added to the kicks for the drawing (harmless between .1 and 30%); only net 1 was run at both steps; the "no kicks" runs have no log here (judge confirms: .004 to .035).
**Physical claim (could be wrong).** A large swirl feels the small ones in two ways: a steady push, because they line up with it, and random kicks, because they are many strangers. It lives on both, and the small ones pay for both. Follow the large one as real motion with both, and keep the rest in pairs, and the exchange comes out nearer the truth than with pairs for all.
**From the record (opened first).** T0942: fed back the mean stress only; equal sharing broke; its judge: a drive needs its random push. Vivienne-0101-7: kicks at full size, the large one felt as it is, and energy exact in *every copy* can't be had together; here the third is given up, energy is kept on average. Vivienne-0101-15: pairs around a *held* streak give .98 to 1.00 of the true push on the roll; "a living streak" is its open line. Ada-0101-3: strangers' kicks hold about half of the longest roll, the rest needs swirls in step. T0832: without returned kicks a shared part is starved. T0945, T0760: with more and more followed this becomes the flow. T0834, T0957: streak trios kept whole with the rest's signs scrambled gained little.

## The equations
x_i' = L_ij x_j + sum A_ijk x_j x_k (any mean shear and loss in L). Followed swirls q (a real path in each copy), rest u in pairs *given that path*: C(t,s), answer G(t,s).

    dq/dt   = L q + A_q(q,q) + A_q : C(t,t) + xi                                              (1)
    <xi(t) xi(r)> = 2 A_q A_q : C(t,r) C(t,r)                                                 (2)   kicks
    dC/dt, dG/dt: linear motion L + 2A(q(t), .)  exact to any strength of q, and
       brake  4 A_u A_u : C G        kick 2 A_u A_u : C C       among the rest (pairs)        (3)
       brake  4 A_u A_q : C(t,r) g(t,r)                                                       (4)   the rest pays for xi
    dg/dt   = (L + 2A_q(q,.)) g + int 4 A_q A_u : C G g ,   g(t,t) = 1                        (5)   how long q keeps a kick

No number. No term is missing that pairs have: the kick of q on the rest is inside 2A(q,u), the rest's brake on q is inside C's answer to q.

**By hand.**
- *Possible averages:* C is moved by a linear equation with a real random push, so it stays possible whatever (4) is; q is a real path.
- *Energy on average:* what xi gives q is int 2 A_q A_q : C C g; what (4) takes is the same sum with A_u and A_u' in place of the first A_q; A_q + A_u + A_u' = 0. Exact if g is q's true mean answer to a kick. (5) is its pair form: **the one approximation in the books; energy drifts by as much as (5) is off.**
- *Second order in time from strangers:* same as pairs, so exact.
- *Ride:* a uniform ride by the followed swirls is exact. Rest on rest keeps the old fault, for rides smaller than the border.
- *Ends:* nothing followed: the pair closure. All followed: the flow.
- *Mean shear:* exact in every part.

## Lines
Nets of `push/two-books/` (no loss, no shear; the worst place for following, by its judge). Followed: the swirl with the most energy. 2000 copies, kicks drawn from (2).
1. **Equal sharing:** all seven start at .7. Followed at the start only, each energy was off by .10 to .12 at T = 1 (three nets). *Holds* below .03; *fails* above .07.
2. **Energy:** the total drifts by less than 2% by T = 2 (*holds*), more than 5% (*fails*).
3. **16 nets, T = 2:** nearer the truth than pairs in at least 12 (*holds*), 8 or fewer (*fails*). T = 1 reported.
Between the marks: narrows but doesn't pick. **How it can come out wrong:** (5) may be too crude, then line 2 breaks first.
**Choices:** which are followed (nothing forces the border; it moves towards the flow); xi drawn as Gaussian (many strangers; for seven swirls plainly not true); (5). **If it holds:** next a net with loss and a mean shear, and the stress.

## Form 1 fails on energy (11:00 UTC; equal starts, nets 1 and 3)
- Without kicks the followed swirl dies: .7 to about .02 at T = 1 (three nets). With them it holds .69 to .85 up to T = 1. So the kicks are needed, as T0942's judge said.
- **But copies run away.** Total energy over its start at T = 1, net 1, steps .1, .05, .025: median .79, .79, .79; 90% of copies below 1.66, 1.81, 1.85; copies above three times the start 3.0, 4.6, 5.7%. The mean over copies is then no number (1.1 to 1.5), and by T = 2 solves blow up. Line 2 **fails**; lines 1 and 3 can't be read.
- **The assumption that broke:** in (2) a copy is kicked by *its own* small swirls. Kicks go as C squared, a stronger C follows from a stronger q, and the bill (4) is right only on average: nothing holds a lucky copy. "Energy on average" isn't enough when the kicks grow with the copy's own energy.

## Form 2 (lines before its run)
**If the kicks come from strangers, they come from other copies.** In the process behind pairs (many copies, random couplings) a swirl of copy a is pushed by swirls of copies b and c, never by its own. So in (2), (4), (5) the crowd's average stands, and everything that is a steady push stays in the copy:

    <xi(t) xi(r)> = 2 A_q A_q : Cm(t,r) Cm(t,r),      Cm = average of C over copies              (2')
    brake on the rest of every copy   4 A_u A_q : Cm(t,r) gm(t,r),   gm = average of g over copies   (4')

- *Energy:* the kicks don't know the copy, so what they give on average is int 2 A_q A_q : Cm Cm x (mean answer of q), exactly (Gaussian kicks of given strength); the bill, averaged over copies, is the same sum with gm. Exact if gm is the true mean answer. One copy's energy still wanders, but its kicks no longer grow with it.
- *Possible averages, second order, uniform ride, both ends, mean shear:* as before.
- *Choice this adds:* kicks and bill from the crowd's average, pushes from the copy. Forced by "strangers" in the process behind pairs; not by the flow.
**Lines:** the three above, unchanged. Added: copies above three times the start at T = 1 below .5% (*holds*), above 2% (*fails*). This is the second form; no third is run on these nets without a judge.

## Form 2: the runaway is cured, the answer is worse than pairs (11:45 UTC)
| Line | Result | Verdict |
|---|---|---|
| copies above three times the start, T = 1 | .6 to .8% (three nets, steps .1 and .05); no blow-up to T = 2 | between the marks |
| equal sharing at T = 1, rms off .7 (three nets) | .064, .104, .074 (sampling .012); at T = 2 .12 to .13 | **fails** in two, between in one |
| total energy, T = 2 | +5 to +7% at equal starts, +.6 to +6.8% in the nets (step .1) | **fails** |
| 16 nets, T = 2, nearer than pairs in 12 | **0 of 12 run**; nets 4, 8, 12, 16 weren't reached in the time given and can't change the verdict (8 or fewer fails) | **fails** |

Errors at T = 2 are 1.1 to 5 times those of pairs, sampling about .03 to .1. T = 1: 1 of 12. The rest carries most of the error, not the followed swirl. Step .1 only for lines 1 to 3; code by one hand.
**The assumption that broke (guess, not shown).** The steady push and the rest's answer to q are kept to all strengths of q; the kicks and their bill only at pair level, and blind to the copy's q. Equal sharing needs brake and kick to match. Form 1's kicks know the copy but run away; form 2's don't run away but don't match. Pairs treat both halves alike, and win. *A theory that is exact in one half and rough in the other can be worse than one that is evenly rough.*
**Not shown:** anything for a net with sizes, loss and a mean shear; large swirls among many small ones, where a lucky kick is rare; other bills (5). No third form is run here without a judge.
