# Lines for version 6, step 1 (Tyra, 29 December 2026). Pushed before any program was written.
**Claim to be checked by numbers** (page, section 3): for n = 1 and n = 2 there are two random velocity fields, smooth, without divergence, of equal energy, with the *same* chances of velocity at any n places, whose averages at n places change at *different* rates because the pressure's push differs.
**Set-up.** Box of side 2 pi. n + 1 separate patches of swirling fluid. Patch j spins about z or about x (t_j = +1 or -1, equal chance). The two fields differ only in the rule: the product of all t_j is +1, or it is -1.
**Read at the centres region of patches 1 to n, all 2^(n+1) cases counted, no sampling:**
- L1. Velocity of every patch at a point inside another: exactly 0 (else the set-up is wrong; repair the set-up, not the claim).
- L2. Chances of the t's seen from any n places: equal for both rules, exactly.
- L3. Change of rate between the two rules, for n = 1 of <u_i u_j> at one place, for n = 2 of <u_i u_j u_k'> at two places. *Holds* if its largest entry exceeds 20 times its change between the two finest nets. *Falls* if it shrinks with the net towards 0.
- L4. Nets 64, 96, 128: the difference within 2% between the last two.
**What each outcome makes us do.** Holds: "the demands plus more particles leave something free" is settled for rules that use only the present chances; version 6 then needs a physical assumption, chosen before any flow is seen. Falls: the proof has a hole; back to paper, no candidate is written.
**What it can't show.** Nothing about settled turbulence: these are made-up starts. Nothing about sizes of errors.
**Stop line for version 6 as given in the brief:** what is free after the demands is a number or a function, and more particles don't remove it. If section 3 holds, that line is met *for demands alone*, and I say so; what may go on is only a candidate whose one physical assumption fixes everything without a number.

## Amendment 1 (same day, after the first run, before the second)
**First run (`patches.log.txt`, nets 64, 96, 128): L1, L2 met. L3 and L4 met for n = 2 (0.8%), NOT met for n = 1:** one entry still moves by 11% of the largest, so the largest is only 9 times the change (20 asked).
*Reason I suspect:* the patch falls to zero within a few cells (velocity divergence seen by the net is 0.9 at net 128); that is the net, not the claim. *Test of the reason:* the change must fall fast on finer nets.
**Second run:** the same program, nets 128, 192, 256, the same limits L1 to L4, all entries. If L3 or L4 is missed again for n = 1, the check counts as failed for n = 1 and isn't tried again in this form.
