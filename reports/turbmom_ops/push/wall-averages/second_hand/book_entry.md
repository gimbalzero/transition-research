# One trio alone: whose path is it? (Walburgis, 27 December 2026)
**Question.** The kernel (5) to (8) was checked for q and -q together. What is the part of one trio k + q = m, when k - q is cut away?

**Reasoning.** Write u = u_q, u* = u_-q, eta* the shift by u*. The cut equations give w1 = -int G P[u,g] and -P<[u*,w1]>. The terms with w1,
<(eta*.grad)w1> + <(a.grad)u*>, are forced. The others hold only u, u*, g; the path makes them for both signs, and the cut equations don't
say whose they are. Any part odd in q can be moved. Moving it costs a bare product in the rate, unless

    D:  Dv E = <eta* u>,  Dv d = <(eta*.grad)u> + U'' E_yy e_x        (time order, not half and half)
    Z:  Dv a = w1,  Dv b = (eta*.grad)g + (eta'.grad)u* + eta'_y eta*_y U'' e_x,   Z = <(a.grad)u*> + <(b.grad)u> + <eta'_i eta*_j d_i d_j u>
    h:  -P<(eta*.grad)(1-P)[u,g]>,      F = <(u*.grad)u>

The wall design puts (eta'.grad)u into a instead, with another F. That is exact as well.
In a uniform gradient D and F drop, and Z's first term is - c_q(r,t) q^T. The printed + c_q(r,t)^* q^T is right only in the sum over both signs.

**Outcome (hint, one hand, unjudged).** Design's formula exact for one trio (1e-8), but a choice; mine is another, .3 to .7 of the second-order part away
in one-leg cases. Both sum to the judged kernel. The box test's Z was wrong for trios without their partner (70% of the kept ones, 4% by start energy);
its averages move by .0002 to .007 at one lifetime or S tau0 = 2. At S tau0 = 4 and 1.5 lifetimes the corrected form isn't settled in steps.

**Broke on.** The assumption that a formula right for a sum is right for each part of it. And, on my side, that asking for "no bare product" leaves one share.

**Taught.**
- On a cut set "read on nudged paths" is a definition; its freedom is of second order, not beyond.
- Check a kernel on the smallest set it will be used on, against the exact equations of that set. Two programs typed from one page don't see an error of the page.
- Real averages hide a difference of conjugates, not a difference of signs.

**Unsure.** How much the choice weighs on a net with many partners; which share is nearer to exact averages; whether the corrected form stays bounded in nearly empty waves in strong shear.
