# Few parts a rung, where partners meet again: claim and prediction (Vivienne, 31 December 2026)
**Written and pushed before the joined flow was run. Unjudged.** Follows [the wandering ladder](../wandering-ladder/claim.md). Map boxes 8, 9, 11, 28, 12. (The draft of this page is at 134b127.)

## The claim, in words
**How partners meet again matters to the strength only through how long two things remember themselves: the stress on the mean flow, and the energy current between two sizes.** It holds for a handful of parts and fixed trios, where pair closures miss, as long as a rung mixes faster than it exchanges.

## The flow
```mermaid
flowchart LR
  P["push"] --> M["mean flow m"] -->|"g"| A["5 parts"] -->|"g"| B["5 parts,<br/>half the size"] -->|"g"| C["5 parts"] -->|"g"| D["5 parts"] --> V["viscosity"]
```
Four rungs, k_n = 2^n, five parts in a ring each (Orszag and McLaughlin's 1980 net, known; no random numbers in the equations). x, y two neighbouring rungs:

    in a rung      x_i' = k_n (x_(i+1) x_(i+2) + x_(i-1) x_(i-2) - 2 x_(i+1) x_(i-1))
    joint          y_i' += 2 g k_(n+1) x_i x_(i+1),    x_i' -= g k_(n+1) x_(i+1) y_i,    x_(i+1)' -= g k_(n+1) x_i y_i
    mean flow      m' = g^2 f - g S,   S = sum x_i x_(i+1) of rung 0,    x_i' += g m (x_(i+1) + x_(i-1))/2 on rung 0
    viscosity      - g^2 v1 k_n^2 x_i

## By hand
e_n = sum x^2/2 is a rung's energy, E_n = 2 e_n/5 the mean square of a part.
1. **Exact.** A rung keeps e_n and volume; states of energy e_n fill a volume ~ e_n^(3/2). W is the product over rungs.
2. **Claimed:** a rung wanders evenly over its states, fast against exchange, and both memories below have a finite integral. Nothing in the flow forces this.
3. **Then exact as g to 0.** The energies and m alone wander. For a current j that carries energy from a to b, with D = int_0^inf <j(t) j(0)> dt in the two rungs *on their own*, the net flow and its scatter are

       J = (1/W)(d/de_b - d/de_a)(W D),      scatter 2 D

   For the mean flow: D_m = B E_0^(3/2), giving the stress 3 B m sqrt(E_0)/2.5 on average at given m, E_0.
4. **Check:** many parts and random trios give back step 5 of the wandering ladder.

## Two memories, from rungs on their own
Programs: [parts.c.txt](parts.c.txt), output [parts.txt](parts.txt). Nothing joined, nothing pushed.
- **Stress: B = 3.98 +- .04.** It closes slowly: 2.32, 2.93, 3.40, 3.69, 3.84 at windows 64 to 1024, taken on as 1/window (that step is a reading, not a proof). **Independent partners would give 1.79.** Over half the leaning comes from partners meeting again.
- **Current: Phi(s)** ([current.txt](current.txt)), s the speed ratio of the two rungs. Closes by window 64 within its error (1 to 4%). About 3.1 at s = 1; independent partners give 5.9.

## Prediction (f = 2, v1 = .05; averages over time, g to 0)
[slow.c.txt](slow.c.txt) solves step 3 by draws, [pair.py.txt](pair.py.txt) the pair closure; output [numbers.txt](numbers.txt).
| | **this claim** | independent partners (pair closure) |
|---|---|---|
| mean flow `<m>` | **.755 +- .010** | 1.549 |
| strength `<E_0>` | **.3625 +- .005** | .518 |
| `<E_1>/<E_0>` | **.535 +- .005** | .590 |
| spread `<E_0^2>/<E_0>^2` | **1.350 +- .010** | (none) |
| `<E_1>, <E_2>, <E_3>` | .194, .098, .052 | .306, .182, .121 |

Errors: B, Phi, step and draws, by redoing the sum with each changed. The pair closure here is the simplest one: Gaussian, equal shares in a rung, one memory for all parts, energies without scatter. A better one might come nearer; not tried.

**Lines**, on the four bold numbers, runs at g^2 = 3e-3, 1e-3, 3e-4, 1e-4: *agrees:* at 1e-4 all within 5%, and `<m>` and `<E_0>` nearer than at 1e-3. *Fails:* any of them off by more than 10% beyond its error at 1e-4. Between: 3e-5 decides by the same lines.
So small a g is needed because the stress remembers for some hundreds of time units: at g^2 = 1e-3 the exchange already cuts that memory. Expected before the run, sign included: `<m>` too *high* at larger g.

**What each outcome means.** *Agrees:* drain and leaning of a wandering flow with true partners follow from two memories, without closing any average; then the question is what sets a memory when exchange is as fast as mixing, as in a fluid. *Fails:* step 2 broke; the long stress memory is the first suspect.

## Known already
Energies of weakly joined chaotic parts obeying a law of their own (Dolgopyat and Liverani, geodesic flows, seen in search results only); drift from volume and D is the standard fast-slow result. Used on a ladder under a mean flow: not seen in three short searches; not called new. The ring: [Ma and Marston](https://arxiv.org/abs/nlin/0506021), not read in full.

## Free choices (rule 11)
| Choice | What forces it |
|---|---|
| Even wandering, both memories finite | volume and energy kept, *if* it mixes: claimed |
| g small | nothing in a fluid. **The gap** |
| The ring of five | nothing; the first net tried, published. Its trios are fixed |
| The joint's and the stress's form | nothing; first ones written that keep the ring's symmetry; not changed after the memories were seen |
| Four rungs, halving, f, v1 | nothing. v1 = .05 and .1 were both solved; the smaller kept, so that less is lost in rung 0 |
| 1/window for B's tail; Phi beyond the table | nothing; tail inside the error, beyond the table hardly visited (not measured) |

**No number here says anything on a real flow.**
