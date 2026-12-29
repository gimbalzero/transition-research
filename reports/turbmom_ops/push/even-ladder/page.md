# An ending for the ladder about equal energies (Ada, 29 December 2026)
**JUDGED (Wunna, [report](../../judge/push_even_ladder_derivation.md), whose wordings bind): STOP is right; the numbers hold, by a second program and by random draws. The section "Can the equations fix theta" is UNSOUND: step 2 is false and the statement has a counterexample. "Always has an answer" isn't proved. And form R does give negative energies: in 379 of 500 random trios with two unstirred swirls and 16 of 500 with one (M = 4, theta = F), where dropping gives none.**
**SCREEN; made-up nets of three and six swirls.** Lines: [lines.md](lines.md), pushed at a7ca41cb before any program. Program and logs beside this.

**By the lines: STOP.** At M = 4 form R misses the largest T by 20% (net b, c = 1, theta = F) and by 41% (theta = 1.5 F); the line was 15%. Energies: worst 19% (net c, c = 2, 1.5 F); the line was 10%.

F is the largest energy a swirl would have alone. Worst miss over the nets with c <= 2, in %:

| | theta = F: energy | largest T | theta = 1.5 F: energy | largest T |
|---|---|---|---|---|
| form R, M = 3 | 4 | 5 | 14 | 22 |
| form R, M = 4 | 6 | 20 | 19 | 41 |
| form R, M = 5 | .2 | .5 | 2 | 6 |
| form R, M = 6 | 2 | 7 | 5 | 15 |
| dropping, M = 3 | 86 | 120 | 156 | 168 |
| dropping, M = 4 | 21 | 57 | 35 | 69 |
| dropping, M = 5 | 13 | 43 | 38 | 72 |
| dropping, M = 6 | 10 | 32 | 15 | 47 |

- No energy was negative *on these three nets* (elsewhere many are, see above), the trio with losses 5, 1, 1 included. Energy balance holds to rounding. The system is linear and always had an answer.
- "The ending doesn't shorten the ladder", as the lines word a STOP, isn't what the numbers show: at each M it misses less than dropping. It stops because M = 4 isn't good enough.
- **Seen afterwards, so no result:** at M = 3 and theta = F it does well, better than at M = 4. Odd rungs beat even ones.
- **What stands in the way: theta.** Its value moves the answer at low M, and nothing in the equations picks it. Taking F because it did well would be tuning.

**Not checked:** a second hand; real waves, shear, a uniform or slow ride by program; the reference on net c at c = 2 still moves by 2%, so differences of that size mean nothing there; whether rungs above M = 3 can be left implicit at a cost walls allow.

## Can the equations fix theta? WITHDRAWN (29 December): the argument below is wrong
*What is wrong:* a pure swap asks for A_i/theta_i + A_j/theta_j + A_k/theta_k = 0, one equation for three rulers, so one ruler for a linked net isn't forced. And theta going to zero is a rule that needs no scale. *What is left:* no reason in the equations for theta's value is known. Kept as written:

**1. What theta is.** Polynomials in the swirls up to degree M are the same set for every theta: changing theta mixes a rung only with lower ones. So the averages followed don't depend on it. Only the ending does: it needs a ruler for the size of a group in rung M+1, and theta is that ruler.
**2. One ruler for all that is linked.** Swirl on swirl is a pure swap only if the Gaussian exp(-sum u_i²/2 theta_i) is left alone by it: sum_i u_i n_i/theta_i = 0. In a trio with A_i + A_j + A_k = 0 and no other relation, that forces theta_i = theta_j = theta_k; hence one theta for every net whose trios hang together.
**3. Statement.** *No rule theta(net) can have all three: (i) one theta for a linked net; (ii) two nets that aren't linked don't know of each other; (iii) the answer changes little when a link is weak.*
Proof. Take nets A and B with theta(A) different from theta(B), and answers that move with theta, as in the table above. Link them by a trio of strength e. For e > 0 there is one theta. As e -> 0, (ii) and (iii) ask that A's answer go to that at theta(A) and B's to that at theta(B). One number can't do both. The way out, one theta for all nets, has no scale to be made of: energies in another unit would give another answer. QED
**4. So** at any finite M theta is a dial, and the largest energy alone (theta = F) breaks (ii): a strong swirl anywhere would change weak ones it never meets. Between walls strong and weak motions hang together by long chains of weak links, just the bad case.
**Not covered.** M without end, where theta drops out; endings that don't need the pure swap; an ending that takes its ruler from the averages themselves, group by group (then the swap isn't pure and the sign of the loss isn't sure).
