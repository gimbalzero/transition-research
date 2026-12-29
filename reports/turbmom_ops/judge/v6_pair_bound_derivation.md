JUDGE REPORT  mode=DERIVATION  item=v6 pair bound  commit=60a2604978890f47602d9088c9223cb2197713b1
VERDICT: SOUND WITH LIMITS
The bound and the inequality from the four-fifths law are correct under conditions the statement should carry; "stops at a fixed fraction of L that depends on M³/(eps L) alone" overstates an inequality, and the whole conclusion is empty as written if speeds at L have any unbounded tail.

Own programs (in /tmp/claude-0/s/546368170825/scratchpad/valdis_out): valdis_check.py, valdis_check.log; author_rerun.log (copy of pair_r.py.txt, output identical to pair_r.log.txt). "r.md" below is round_1/pair_r.md.

FINDINGS (most serious first)

1. [limits, binds the wording] r.md:32 "stops at a fixed fraction of L that depends on M³/(eps L) alone". Claim 2 gives only a floor: the four-fifths law cannot hold BELOW r/L = [(4/5) eps L/M³]^(1/(3e-1)). Where it actually fails may be much higher, and is not set by M. The floor also depends on z: with M = 10 (eps L)^(1/3) it is 0.075, 0.047, 0.028 at z = 0, 2/3, 2. "With M = 10 it stops at 0.05" uses an illustrative M with no source. (The floor is not sharp: the partner law gives 4/3 in place of 4/5, 0.059. Still a floor.) The same wording is in page.md "For Ada".

2. [limits] r.md:27-33: any unbounded tail at L makes M infinite; claims 1 and 2 then say nothing, and no stopping point follows from them. "M³/(eps L)" does not exist. My own check, not the author's and not judged: the density obeys f_r(g) = f_L(g_L)(L/r)^N exactly, N = (20z+30)/(3z+4), with g_L >= |g|(L/r)^e. So if the DENSITY at L is bounded by F(|g|), and the density at r integrates to 1, then for any lam
   <|g|³>(r) <= lam³ (r/L)^(3e) + (r/L)^(-5z/(3z+4)) * integral over |h|>lam of |h|³ F(h) d³h.
At z = 2/3 a Gaussian F still gives a floor, set by the width and the shape, not by an M: per-component widths 0.5, 1, 2, 4 (units (eps L)^(1/3)) give r/L >= 0.39, 0.11, 0.038, 0.013. A power bound F ~ |h|^-mu gives a floor by this estimate only if mu > 8; below that it is silent. A tail bound on speeds alone, without a density bound, I did not treat. So the physical conclusion can survive a fast tail, but the written claim does not deliver it.

3. [limits] r.md:34, claim 3. As a conditional on the form it follows. The hypothesis as stated (a largest relative speed at L, not growing against (eps L)^(1/3)) is asserted, not derived or sourced; turbulent velocity chances are not known to have any finite largest value, and nothing committed here shows one. "Relative speeds at the largest distance" is also loose: L is any distance up to which the push holds with these numbers and the four-fifths law holds, so it lies below the stirring size, not at it. "Out for high speeds" means: not able to carry four-fifths over an ever longer range r << L. It needs, besides the bound: push exact and unchanged over the whole of [r, L], one z, steady, round. Nothing was compared with a flow.

4. [limits] A consequence not stated, and it bears on the premise. The three numbers were found using <g_n²> ~ r^z. Claim 1 gives <g_n²> <= M²(r/L)^(2e), and 2e - z = (3z+5)(2-z)/(3z+4) > 0 for z < 2. So with a finite M that power law itself, not only four-fifths, can hold over a finite range only: (r/L)^(2e-z) >= <g_n²>(L)/M². The form with a bound and a given z < 2 cannot be used over an unlimited range at all.

5. [limits] Conditions of claim 1 to be carried: (a) the chances are steady and solve g.grad_r f + d_g.(A f) = 0 with exactly this A everywhere in [r, L] (not needed below r: the argument only moves outward from r); (b) z is one given number, 0..2; (c) the bound M holds for the chances at L itself (a shell or trace; "every pair" means all but a set of zero chance). The paths are paths of the AVERAGED push: they carry the chances correctly but are not the motion of real pairs, so "an outgoing pair keeps going out" (r.md:31) is not true of actual particle pairs. "However small the viscosity" needs, in addition, M/(eps L)^(1/3) bounded uniformly in viscosity and the push law still holding down to the r in question; below the smallest swirls nothing is claimed.

6. [minor] r.md:31, the "Why", otherwise holds. I rederived dc/dln r = (1-c²)(1+beta+gamma c²)/c, resting c² = 3/5 for every z, 1+beta > 0, q >= e. Orbits: c = 0 with g > 0 turns outward at once; c = +1 does not "move towards" sqrt(3/5), it stays +1 and still reaches L; an outgoing path reaches L in finite time because |g| only grows and c stays above min(c, sqrt(3/5)) (step not written). Incoming paths with |c| >= sqrt(3/5) never reach L going forward and fall to r = 0 over infinite time; only the backward path is needed, and it reaches L in finite time. c = +-sqrt(3/5) has |g| ~ r^(3/2), inside the bound. Pairs born at zero distance are covered for the same reason. Pairs at rest (g = 0) are neither incoming nor outgoing and never reach L, so "every pair at r is one or the other" is false for them; they satisfy the bound trivially. Probability carried over infinite time does not matter: at any point of r > 0 only a finite stretch of path to L is used, and steadiness preserves chance along it, for singular chances (rays, atoms) too.

7. [minor] Numerical check of claim 1: z = 0, 2/3, 2; 315 starts each at r = 1e-3 L, including c = +-1, 0, +-sqrt(3/5) and neighbours, followed to L; all arrive, none exceeds the bound (equality at c = +-1). The author's program tests only paths started at r = 1 going far out, not the claim as stated.

8. Earlier report's steady chances: consistent with claims 1 and 2, no contradiction. Computed: thin beams on c = -+sqrt(3/5), speeds K r^(3/2) in and half that out, give <g_n³> = -0.8000 eps r; their share is proportional to r^(-7/2) and reaches 1 at r/L = 0.24, 0.033, 0.0047 for K = 10, 100, 1000, each above the claim-2 floor with M = K (0.047, 0.0024, 0.0001); their speeds lie inside M(r/L)^e. So the range lengthens only as the speed at L grows. Note the beams alone do not meet <A> = 0; the earlier report meets it only approximately, with a background, over a finite range ("to any wished accuracy", not exactly). Its self-similar background must have unbounded speeds at L (or be cut), else it would break claim 1; so no conflict there either.

WHAT MAY BE CLAIMED (copy)
- "Take steady chances of two particles that obey the quadratic push with a given z (0 to 2) at all distances from r to L, and suppose no pair at distance L is faster than M. Then no pair at r is faster than M (r/L)^e, e = 5(z+2)/(2(3z+4))."
- "Such chances can satisfy the four-fifths law at r only if (r/L)^(3e-1) >= (4/5) eps L/M³. This is a floor on how far down the hand-over can reach, not where it stops."
- "To carry the hand-over over an ever longer range r/L, this push needs pairs at distance L that are ever faster compared with (eps L)^(1/3), or speeds there without a largest value."
- "Whether real relative speeds at L have such a limit is not shown. With unbounded speeds this bound says nothing."
- "The steady chances with thin fast beams agree with the bound."

WHAT MAY NOT BE CLAIMED
- "It stops at a fixed fraction of L" / "depends on M³/(eps L) alone" / "stops at r/L = 0.05".
- "Out for high speeds" or "no steady cascade" without the bound on speeds at L stated as an unproven assumption.
- "Every pair" read as a statement about particle trajectories.
- "However small the viscosity" without M/(eps L)^(1/3) being independent of viscosity.
- That a fast-falling tail is covered by the stated bound.
- That smoothness, or "nothing but r and g", is the assumption that failed.

NOT CHECKED: the three numbers alpha, beta, gamma from the demands anew (rerun of the author's solve only; the earlier report re-derived them); the earlier report's logarithmic third moment and normalisation exponents; a tail bounded in speed only; whether a normalised steady solution with a Gaussian tail at L exists (finding 2 is an upper estimate for any that does); how large real relative speeds are; the "Kin" and "From version 10" lines; verify_logs.py skips this script (.log.txt), so I ran a copy. No closed file was opened; nothing in the worktree changed.
