GROWER REPORT  idea=A "the third makes the flux"  commit=3ed8847

Screen-grade. Marks: [D] derived here, [P] checked by program, [G] guessed or argued only. Energies are mean |a|^2. Programs and logs sit beside this card.

## Core
Exchange goes by trios of waves. Two waves with a nonzero product drive a third, so "two eddies left alone" is one trio: da_i/dt = C_i conj(a_j a_k), C1+C2+C3 = 0. A "third eddy" is a second trio sharing a wave. Claim: lasting transport is the part of a trio's loan not paid back because third trios intervene.
Everyday picture: two children on linked swings; what a passer-by takes and does not return is what moved.
Carried: the unreturned part (the triple product z = a1 a2 a3 and its age). Given up: in form R the phases, in form G nothing.

**Sharpened by the first question (core not swapped):** third eddies do not simply interrupt. They take and they hand back, and the flux source is the difference.

## First question
- One trio alone, any start: energies are periodic (the separatrix, a set of measure zero, is the exception), so the long-time mean *rate* is zero, falling as 1/T [D; P: -8e-5 at T=2000].
- The *energy moved* does not average to zero. Single starts keep a period-mean shift from their start of +0.17, -0.41, -0.10 (wave 1). A Gaussian ensemble moves for good by phase mixing: (5,1,1) -> (4.79,1.33,0.84); (1,5,1) -> (1.83,3.32,1.83), so 1.7 of 5 units, with no third eddy [P]. Equal energies: nothing moves [D,P]. So the seed's "alone, no net transfer" holds for rates, not for amounts.
- One third trio added: the system is still finite and bounded, so the long-time rate is still zero [D]. It changes where energy comes to rest. It does not by itself make a lasting flux.
- Exact identity for what the third trios take and give back [D; P to 6 decimals]. With f_a = sum' C_a conj(a_b a_c) over the other trios on wave a:
  take <|f_a|^2> = sum' C_a^2 E_b E_c = k_a^2 E_a ;  give back d f_a/dt = -W_a^2 a_a (mean), W_a^2 = -sum' C_a (C_b E_c + C_c E_b) ;
  **(k_a^2 - W_a^2) E_a = sum' C_a S'**, S' = C_a E_b E_c + C_b E_c E_a + C_c E_a E_b (the third trio's own flux source).
  At equal energies k^2 = W^2: all that is taken is handed back.

## Forms
**R, restart (integral over ages).** Each trio runs exactly; at rate k_T it restarts from a Gaussian draw with the current mean energies. The ledger E_a adds up the work of all trios. k_T^2 = sum over a in T of <|f_a|^2>/E_a (curvature of z's correlation under the third trios).
- Choices not forced: replacement as the ending; all three phases forgotten; this measure (pooled version sum<|f|^2>/sum E_a also run); constant hazard.
- Exact: energy kept; lone trio; Gaussian equipartition at rest; order t^2 from a Gaussian start [D].
- **Already broken [D]:** a lossless Gaussian start gives E(t) even in t, and any constant rate puts in a t^3 term. The repair with no constant (hazard k^2 x age) does not mend the errors below [P].
- k diverges for an empty wave under this measure, so empty waves fill late [P].

**G, give-back (a carried field, no rate).** Each member gets one extra variable B_a, drawn once with <|B_a|^2> = k_a^2 E_a:
  da_a/dt = own trio + B_a ;  dB_a/dt = -W_a^2 a_a.
- Physical claim: third trios act on a member as a restoring push with a random start, and their partners' other trios can be left out.
- Exact: order t^2; even in t; sum |a|^2 + |B|^2/W^2 constant at fixed W^2 [D,P]; the limit of many weak third trios with private partners [D, leading order; P].
- Choices: B drawn independently of a and of the other B's; W^2 taken from ledger energies.

**L, steady local law (the seed's).** J = S k/(k^2 + W^2): the integral of S cos(Ws) e^{-ks}. It needs one W and one k per trio; a trio's period depends on amplitude. G says that for third trios of this kind k = 0, so the lasting part is zero until a floor higher supplies an ending [D for the integral in the Abel sense].

**Terms that vanish in plain shear:** not worked out; these are forms on wave nets and no flow was solved.

## Small nets against exact ensembles [P]
Largest energy error over waves and output times (times as in the logs; G's lossless runs use t = .5,1,3,6, the others end at 8 or 10):

| net | R (member k) | R pooled | R per member | pairs, same k | G |
|---|---|---|---|---|---|
| two trios, (5,1,1,1,1) | .08 | .10 | - | .21 / .27 | - |
| two trios, strong third (5,1,1,6,6) | .97 | 1.10 | 1.05 | .99 / 1.34 | .58 |
| seven waves in seven trios, (5,1..) | .57 | .61 | .67 | **.34 / .34** | 1.11 |
| same, four waves empty | .57 | .54 | 1.14 | .73 / 1.36 | 2.26, min energy -0.74 |
| stirred wave, losses .5 and .1 (seven waves) | .48 | 1.06 | .66 | - / .69 | not run |
| stirred, losses 5:1:1, unstirred (five) | .10 | .10 | .10 | - / .10 (all forms tie) | not run |

Pairs columns: member k / pooled k. Third trio split into many weak ones (on the trio's third wave, all E=1, strength g); energy passed to the trio's second wave at t = .25, .5, 1, 2:

| g=2, 64 trios | exact .320 .475 .537 .327 | G .315 .494 .536 .318 |
| g=8, 64 trios | exact .237 .196 .201 .167 | G .247 .184 .255 .119 |

Sampling error about .04. One strong third trio, g=24: exact .15 .14 .10 .11; R .11 .19 .31 .40; pairs .12 .22 .33 .40.
Negative energies of G persist at half the step and three times the samples (-0.80, -0.88).

## Asked of it
| demand | R | G |
|---|---|---|
| uniform ride | exact if the ride is one wave and is left out of k; counted member by member it fails [D, not run] | exact only if B is tied to a (B = ik U a). Independent draws over many distinct swept partners decorrelate z [G] |
| energy | kept by the ledger [D] | kept by the ledger [D,P] |
| positive | no negative seen; no proof | **fails** [P] |
| weak exchange, Gaussian | to t^2 | to t^2 |
| one strong partner | early times only | best of the forms on the strong-third nets; drifts on the seven-wave nets |
| border | none drawn | none |
| wider box | third trios split: k unchanged, but exact goes to G, not to R. Own trio split: its weight vanishes and R becomes a pair closure with rate k [D in outline] | third side checked at g=2. Own side: pairs with memory cos(W1 s)cos(W2 s)cos(W3 s), which does not die [D in outline] |

The second trap: "flux = mean rate at age" and "k x mean energy moved at restart" are the same sum [D]. "Restart all three", "replace one member" and "reset z only" are not the same; nothing forces one [P for the first two].

## Surprising prediction
A wave shared by many weak trios with private partners does **not forget**. Its correlation is cos(Wt), with W^2 = -sum C_a(C_b E_c + C_c E_b), and not a decay. [P: 64 trios, W=1: .54, -.33, -.60, .07 at t = 1, 2, 4, 8; cos gives .54, -.42, -.65, -.15; exp(-t) gives .37, .14, .02, .00.] So a stronger crowd of this kind stops the strong trio's trade: it swings back instead of saturating. For eddy-damped closures more crowd means a shorter memory that still runs one way. Novelty not checked. It is the linear answer of a star-shaped net and may well be known.

## Reach, 2-D and 3-D
No wall flow or family of flows is reached yet. A field version needs W and k for swept swirls, so a frame following the fluid. In 2-D and 3-D the net is the helical or Fourier trios of the flow; B would be a vector field, with pressure inside C.

## What would kill what
- R: already the t^3 term and the strong-third nets. As a model it would need errors no larger than pairs' on a new large net.
- G: negative energies (found) unless a floor higher cures them; a many-wave uniform ride.
- L: any net where one W per trio gives the wrong steady flux (not tested).
- Core: a stirred, damped large net where the strong trio's steady flux at fixed member energies does not change when third trios are cut or strengthened. Fact to face: a stirred, damped lone trio already carries steady flux, so viscosity and stirring must count among the "thirds" [D].

## Tried (8)
1 local law J (kept on paper as L). 2 triple moment with rate k (pairs; the whole trio is lost; comparator). 3 R, member k. 4 R, pooled k. 5 per-member replacement (same faults). 6 hazard k^2 x age (same plateau). 7 closed cluster, trio plus its third trios, no rate (exact on a net that is the cluster; finite, so it only moves the question a floor; not a closure). 8 G.

## PARKED: what is missing
1. A derivation of what ends the memory of the third trios' partners: d f_a/dt = -W_a^2 a_a + R_a, where R_a holds the partners' own third trios and the fluctuation. G sets R_a = 0. All ending is in R_a.
2. A form of R_a that keeps energies positive when W^2 < 0 (seen: -0.27, -1.07), where the member is fed and grows.
3. The same for swept swirls, so that a many-wave ride is harmless.
4. An exact large net where third partners have their own trios, to separate "no ending" from "ending a floor higher".

## Questions for the librarian
- Is G the same as "strangers that answer (T)" in push/trio-in-sea, or as a known form? Was T ever run on a star-shaped net?
- Is the identity (k^2 - W^2)E = sum C S, or "k^2 = W^2 at equipartition", already in the record?
- Is the even-in-t exclusion of constant-rate endings recorded?

## Sources
No paper or web page opened. From memory, unchecked: helical trios (Waleffe), eddy-damped quasi-normal closure, Kraichnan's direct interaction and its sweeping fault, random-coupling models, stochastic resetting. Read: the packet, round_2 choice.md, what_failed.md, plan.md, both seed files. A one-pattern grep of theory_book/README.md returned nothing.

## Files
net.py, lib.py (solvers); q1 (first question and checks on invariants and t^2), t1-t3 and t11 (nets), t4-t6 (blocking, hazard), t7 (correlation), t8 (give-back, many trios), t9 (identity, nets), t10 (resolution); each .py with its .log. Run with one thread; each under a minute.
