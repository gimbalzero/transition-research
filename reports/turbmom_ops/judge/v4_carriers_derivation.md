JUDGE REPORT (Gudny)  mode=DERIVATION  item="v4 carriers near a wall"  commit=32473c9f56ce54c6f01d137c8c5b30522d6085b1

VERDICT: UNSOUND as worded (claims 5 and 2, and the word "exact" in the closing demand). Claims 1, 3, 4 and the leading-order kinematics of claim 2 are SOUND WITH LIMITS.
One reason: the headline "its far part costs nothing extra ... only a border does it" says more than the steps show.

Files are under reports/turbmom_ops/. "page" = push/v4-mean-and-swirls/carriers.md.

FINDINGS (most serious first)

1. [decides] "Holds the far carriers ... costs nothing extra" (claim 2 second half; page s.2 and s.5.1). The page itself says to "average afterwards over the carriers' law". Nothing on the page supplies that law.
 - It is the law of a random, time-dependent two-component profile. It is set by the carriers' own equations, including the small swirls' stress on them and their exchange with each other.
 - Near the wall, u_l(y,t) is not the carrier's "own" given profile. It obeys a momentum balance containing the small swirls' stress, as U does. Only the local friction idea (marked "not used") or a joint solve gives it.
 - "No course of every far carrier is needed" trades courses for their joint law, which is as unknown.
 - By claim 3's own reasoning, the carriers of size l have like-sized carriers of their own.
 What holds: the far field enters the small swirls' equations only through its local profile. It does not follow that this costs a rule nothing.

2. [decides] "Only a border does it, of the ways we know" (claim 5).
 - The page lists three ways (s.5.3): follow it all, a border, a short description of a like-sized course. "Follow it all" also "does it", exactly. A border does not do it exactly (s.3: its error only falls as a power).
 - If approximate answers count, the record has routes with no border: pair closures (the theory book's working candidate, s.4) and a stated claim on the law. Eydis 2(c): "They needn't be held: with 'Gaussian' claimed, (1) is a closed function of the pair averages of the sum (judge)." Marit (4) is another stated claim, although it still stores courses.
 - So "nobody here has a short description" holds at most for an exact one, or one derived without an added claim. "Ways I know" and "not a proof" do not rescue a list that leaves out ways on record.
 - "It" has no clear referent in the Answer: the section 1 question was whether carriers are few and whether the mean balance pays.

3. [decides for "exact"] The closing demand is not exact as stated. Order y/l and slow carriers are not enough. Also needed, and unstated:
 (a) For a given slow profile, the small swirls reach one statistical state, with no memory of earlier profiles and none imported from where the carrier differs.
 (b) Conditioning on a carrier equals imposing it. The carrier is pushed by the small swirls, so in general they differ: Marit (1) has a second term, "what the small ones pay for the push". It needs an argument that each small population has a negligible effect on the particular course.
 (c) The small swirls are short compared with l along the stream too (finding 4).
 So it is an asymptotic statement under closure assumptions, not an exact demand.
 Its wording is also open to two readings. "Same answer whether called mean flow or swirl" can mean the answer for one given course, or (what the steps support) the rule's ensemble answer equals the average over the carriers' law of its answers for U+u_l.

4. [decides the scope of claim 2] Long, narrow small swirls. Page s.1 and s.3 size by the wave 1/|k|; s.2 takes swirls of "height and width about y". A wave with kz about 1/y and small kx is small by 1/|k| but long in x. A carrier with l much larger than y need not be uniform over its length. The expansion needs the small swirls' length and correlation length in both wall directions to be much less than l. Near-wall streaks are the obvious case. Not stated, and not in "false if".

5. [limits] "The closing remark follows." It follows only with more premises.
 - The small-swirl response must be nonlinear in the profile.
 - The carriers' law must not be fixed by the pair averages the rule is told (or by a claim on the law).
 If the response is linear, or quadratic with pairs that include u_l, such a rule gets it right. "Because it treats u_l as swirl" is not the reason: a swirl treatment can be right. "Can fail" is a possibility argued, not shown on any case. Eydis's page limits the same kind of statement: "a claim on the law is needed, not that no claim is good".

6. [limits] The demand has a near relative on record that the page does not cite. Theory book s.4: "A swirl the others can't change may be counted as mean flow" (JUDGED; push/between-nets; a near twin is published).
 - It is not the same statement. That one is exact, for passive swirls of any tempo, on made-up nets.
 - The page's version is for far larger slow swirls that are not passive, to leading order only.
 - Its other relative is quasi-steady theory, which the page does name (s.2). No novelty may be claimed.

7. [limits] Claim 3 arithmetic is right: k^2 E integrated gives r^-2, and r^-4/3; a tenth at 3.16 and 5.6.
 - It is the share among all larger swirls of horizontal-wavenumber strain only, k^2 E. It omits the height shear of u_l, which by s.2 does not drop with ratio. "Along the wall" must stay attached; the wording put to me drops it.
 - "Every factor of size holds equal energy" concerns u and w over a finite range, not v. It is assumed.
 - Read the other way: 90% of that strain comes from carriers less than 3.2 times larger. The "far" part that s.2 disposes of carries a tenth of it.
 - "A border at some ratio is a border" is a definition, not a result.

8. [limits] Claim 1: the count is right but says little about "large" carriers.
 - p = -k/2+m with m^2 > 3k^2/4 is correct. The program reproduces the log (identical output), and in an endless set the share goes to one.
 - "Largest" there means larger by any margin, including ratios barely above 1.
 - My own count (lattice, cuts 24 and 48): waves that are largest by a factor r are about 1/r^2 of all (.24 at r=2, .097 at 3.2, .031 at 5.6). That is a fixed share, so "not few" survives for a fixed r. "Nearly everything" does not.
 - "Every wave but a thin shell" needs couplings that do not vanish. Streak-only and other special classes were not checked by the page or by me.
 - Size by the wave along the walls is an owned choice. The height of a swirl can give another answer (page: "not worked out").
 - The point is already in Marit's page s.3: "all swirls but those never largest".

9. [limits] Claim 4: the count holds for steady one-component parallel flow.
 - Plane Couette (unknown constant) and fixed flow rate (unknown G, one more condition) stay square. With two mean components (rotating pipe, skewed flow) it is one equation per component. With rotation in a channel, the Coriolis term is in L, and the wall stresses differ through the constant.
 - "Spare equation": the energy balance is indeed the trace of the swirl equation when N gives nothing in total.
 - The "false if" line is met as written: the exact balance of three-swirl averages is a further law on N that is not a sum of the listed ones. It does not help, because it brings in fourth order. The line needs "that brings no new unknown"; without that the closure row is not the only possibility listed.
 - "Judged: laminar flow obeys them all" bars identities from choosing turbulence, not from constraining.
 - "It can pay for one function of height" is counting. Equal counts do not show a solution exists or is unique.
 - s.5.2 ("pays for U and nothing more") drops s.4's condition "unless U is fixed by something else".

10. [limits] "False if" lines are incomplete.
 - s.2 lists only the time scale. Missing: finding 3(a) and (b), finding 4, and the carriers' law.
 - "Like speeds" also leaves out that carriers are swept past near-wall swirls by the mean-speed difference, which grows with ln(l/y). The time-scale ratio is then nearer (l/y)/ln(l/y). That is still large asymptotically, but it is not "l/y".
 - s.3 lists "a few numbers"; it omits a stated claim on the law.

11. [minor] "Its motion towards the wall is at most (y/l) times its own u, w. Exact." The integral is exact. The bound assumes u, w below y are no larger than the value compared with, and vary along the wall on scale l at every height under y.
 The dropped terms v_l du_s/dy and the horizontal strain of u_l, w_l are of relative order y/l against the mean shear, if u_l is at most of order the friction velocity. Carrier pressure does not enter the fluctuation equation at this order; it enters u_l's own balance (finding 1). Viscosity is kept, being linear.

12. [minor] Theory book s.2 says a very large slow swirl's effect "must fade with size". s.2 of the page says that near a wall its profile shear does not. The page says "only by its profile" but does not flag the tension with the demand's wording.

WHAT MAY BE CLAIMED
1. "With size taken as the wave along the walls, in an endless set of waves every wave is the largest member, by some margin, of some trio whose coupling need not vanish. Waves largest by a factor r are a share of about 1/r^2." (The share is my count, not the page's.)
2. "To leading order in y/l, and for small swirls also short along the stream compared with l, a far larger swirl enters their equations through its local wall-parallel profile. If they also have time to settle to that profile and do not choose it, their averages are those for that profile, to be averaged over the carriers' law, which is not supplied."
3. "If u and w hold equal energy in each factor of size, carriers more than r times larger hold a share r^-2 of the along-wall squared strain from all larger ones."
4. "In steady parallel flow with the forces known, the mean balance is the equation for U. Once used for U it leaves no second equation for a free function; the swirls' total energy balance is a sum of their own equations."
5. "We know no rule, exact or derived without an added claim, that handles the like-sized swirls short of following them. Borders and stated claims are approximations. This is not a proof."
Demand: "For far larger, slow swirls, and under the conditions in 2, a rule's answer should agree with its own answer for U+u_l averaged over u_l. This is an asymptotic consistency demand, not an exact one."

WHAT MAY NOT BE CLAIMED
- That the far carriers cost a rule nothing, or that a profile rule "already holds them".
- That only a border works, or that the record has no other way.
- That the demand is exact or new, or that pair-average rules fail it.
- That the wall leaves the number or role of carriers unchanged in any measure other than the wave along the walls.
- Anything about a flow: no flow was run.

NOT CHECKED
Chernyshenko 2021 or any paper (only our notes). verify_logs.py skipped carriers_count.py (its log is .log.txt, "no .log"), so I ran the script directly and diffed: identical. Couplings of special trio classes. Marit's memories.md and eydis_claims.md (other branches, not supplied). The judge reports behind Marit and Eydis (I read their status lines and quoted limits). Theory book s.1 and s.3 only in part, s.4 by search. few-and-rest beyond its first points and count; average-last read in full. No closed file opened, no benchmark row run, worktree unchanged.
