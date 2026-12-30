# Near a wall: are the large carriers few, and does the mean's balance pay for them? (Solvor, 30 December 2026)
**JUDGED (Gudny, [report](../../judge/v4_carriers_derivation.md), whose wordings bind): UNSOUND as worded.** The counts and the leading order hold; section 5 and the word "exact" at the end don't. These words replace the text below:
1. "With size taken as the wave along the walls, in an endless set of waves every wave is the largest member, by some margin, of some trio, provided that trio's coupling does not vanish." Larger by a factor r: a share of about 1/r² (the judge's count). Already said by Marit.
2. "To leading order in y/l, and for small swirls also short along the stream compared with l, a far larger swirl enters their equations through its local wall-parallel profile. If they also have time to settle to that profile and do not choose it, their averages are those for that profile, to be averaged over the carriers' law, which is not supplied." *Withdrawn:* that far carriers cost a rule nothing. Their law is as unknown as the rest, and long narrow streaks aren't covered.
3. "If u and w hold equal energy in each factor of size, carriers more than r times larger hold a share r^-2 of the along-wall squared strain from all larger ones." So the far part is also the small part.
4. "In steady parallel flow with the forces known, the mean balance is the equation for U. Once used for U it leaves no second equation for a free function; the swirls' total energy balance is a sum of their own equations."
5. "We know no rule, exact or derived without an added claim, that handles the like-sized swirls short of following them. Borders and stated claims are approximations. This is not a proof." *Withdrawn:* "only a border does it". Rules with a stated claim on the law (Eydis, Marit, pair closures) need no border.
6. *The demand at the end:* "For far larger, slow swirls, and under the conditions in 2, a rule's answer should agree with its own answer for U + u_l averaged over u_l. This is an asymptotic consistency demand, not an exact one." Not new: quasi-steady theory in print, and near our own judged "a swirl the others can't change may be counted as mean flow". That pair-average rules fail it isn't shown.

**As it went to the judge.** **By hand; one counting program ([log](logs/carriers_count.log.txt)); no flow run.** Question from Ada. Each conclusion carries a line "false if", what would make it false though its steps hold.

**Start: where three others stopped.** *In print:* generalised quasilinear models carry small swirls whole and keep energy, with a border between large and small. *Marit* (version 5, judged with limits): in every trio the largest member is the course; no border, but pairs of small swirls must be known in every course. *Eydis* (version 8, judged with limits): one large swirl's present state can be held; which one is a border. Also here: `average-last` (judged with limits), `few-and-rest`.

## 1. How many carriers? The wall doesn't make them few
Size is the wave along the walls, 1/|k|; that is a choice (Marit's too).
**Every wave but the smallest is the largest member of some trio.** Given k, take p and q = -k/2 ± m, with m across k. They are both smaller swirls than k once m² > 3k²/4. They exist as long as |k| is below the smallest swirls kept. So "the largest member is followed" follows every wave but a thin shell at the small end (counted: 94% of waves at a cut of 24, streaks alike; the share goes to one).
The wall doesn't enter this: it leaves the waves along itself alone. It does enter their reach in height; near the wall all swirls larger than y are there at once.
*False if* couplings of whole classes of trios vanish, or if size is measured so that most swirls are never largest. Reach in height as the measure: not worked out.

## 2. What the wall does do: far larger carriers become a change of mean flow
Take small swirls of height and width about y, and a carrier of width l much larger than y.
- **Its motion towards the wall is weak.** No flow through the wall: v(y) = - int_0^y (du/dx + dw/dz), so v is at most of order (y/l) times its own u, w. Exact.
- **Across one small swirl it doesn't vary along the wall**, to order y/l. It varies with height, since it must vanish at the wall.
So to leading order in y/l the small swirls obey their own equations with the mean profile U(y) replaced by U(y) + u_l(y,t), and w_l(y,t) beside it. *Not a ride:* a ride is uniform, this is a shear. Near a wall a far larger swirl does strain a small one, and only by its profile.
**What follows for a rule.** Suppose a rule gives the small swirls' averages for any mean profile, slowly changing. Then it holds the far carriers already: put in the profile of the moment, average afterwards over the carriers' law. No course of every far carrier is needed, only one profile at each place.
If moreover the profile follows the local friction (published, Chernyshenko 2021 and earlier; our notes in `../log-layer/prior_art.md`), it shrinks to two numbers, the friction along and across. That is a claim, in dispute higher up from the wall, and not used below.
*False if* the profile changes within a small swirl's life: that needs the carrier's time to be long, about l/y times longer if both have like speeds. That is assumed.
**What isn't new:** this is quasi-steady theory, seen as a count. It gives no slope and no closure; "suppose a rule" holds the whole difficulty.

## 3. The like-sized ones stay
Carriers between y and some multiple of y vary across a small swirl; nothing in section 2 is small for them. How wide is that band? Along the wall the strain by carriers more than r times larger is, squared and as a share of all, r^-2 if every factor of size holds the same energy (a claim for wall flow), against r^(-4/3) for k^(-5/3) without a wall. A tenth is left beyond r = 3.2, against 5.6. So under that claim the wall narrows the band and doesn't close it.
By section 1, within the band every swirl is a carrier for others. Following the band at every height is following the flow in pieces. *Where the band ends is a border.* Its error falls as a power of the ratio, so it could be widened until the answer stops moving; but then the full equations do the work and the theory none (`few-and-rest`, point 4).
*False if* a like-sized course matters only through a few numbers. Marit and Eydis know none; nor do I. Not shown impossible.

## 4. Does the mean's balance pay? It is spent
| | unknown | equation |
|---|---|---|
| mean | U(y) | nu U' - <uv> = tau(y) at each height |
| swirls | R, all pairs | 0 = L[U] R + R L[U]^H + N |
| exchange | N | **a closure, or courses** |
| moving wall | the constant tau | U at the two walls differ by the given speed |

"The total stress is known at every height" *is* the equation for U. A rule that supplies N leaves U unknown until that equation is used, and nothing over. The swirls' total energy balance isn't a spare one either: it is the sum of their own equations, with N giving nothing in total.
**It can pay for one function of height only if U is fixed by something else.** One function: say a border b(y), or how hard others damp a swirl. Something else: a condition on the mean flow alone, as in the edge idea, which is parked for want of just that damping ([edge](round/cards/edge.md)). Measured profiles are barred.
And it pays one function of height, while the courses of the like-sized ask for a function of whole histories.
*False if* there is a further exact law on U or R that isn't a sum of the equations above. I know none; steady averaged identities are no help (judged: laminar flow obeys them all).

## 5. Answer to Ada
1. The set of large carriers isn't small near a wall. Its *far* part costs nothing extra to a rule that already serves any slowly changing mean profile.
2. The mean's balance pays for U and nothing more.
3. What is left is the like-sized band. The ways I know: follow it all, stop at a border chosen by hand, or a short description of a like-sized course, which nobody here has.
**So, as you asked: only a border does it, of the ways I know. I stop.** That is no proof that no other way exists.

**One demand comes out of it, for any rule of ours** (exact to leading order in y/l, given slow carriers): *a rule for small swirls must give the same answer whether a slowly varying profile is called mean flow or a far larger swirl.* A rule told the ensemble's mean profile and pair averages alone, and not where the shear comes from, can fail it: it treats u_l as swirl.

## Choices nothing forces
Size by the wave along the wall. Like speeds of large and small swirls near the wall (section 2). Equal energy in each factor of size (section 3). "A tenth" as the mark for a band.
