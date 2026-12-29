CARD  seed=S2  round=v7-1  (Ljufa)
GROWER REPORT  idea=S2-memory-that-answers-every-prod  commit=76a23e3. Screen-grade, one hand, made-up nets.

**First question.** I found no way to get the states in a driven, sheared flow without either the full motion or an added claim about the surroundings' statistics. The idea stands on that claim.

**Core.** Two pasts that no future prodding can tell apart are one state.
- **Followed:** a few swirls x (or the mean flow).
- **Prod:** the history of x and mean shear S, entering the rest y as a source (xx), a tie (xy) and a straining (Sy).
- **Answer:** the statistics of the push on x from xy and yy, from then on.
- **Store:** what of the chances of y, given the past, changes that answer. Its coordinates are averages of test functions: the push, its rates under y's own motion, their responses to prods.

The couplings give these functions with no run. They do not say which few combinations matter (that needs y's statistics), or their settled values. In equilibrium, moments follow from couplings, but finitely many with no loss give an answer that never dies.

Nature would need the answer to have low rank, not growing with the sea.

**Everyday picture.** You keep the few impressions that change how a friend will answer next.

**A. Tests carried** (Galerkin). Chances = Gaussian of the current R × polynomial of degree D; the averages m of degree ≤ D move by their exact equations, m' = <L He_α>.
- Claim: higher Hermite parts vanish. R and S reshape the weight automatically. D is a numerical limit.

**B. Compressed leg memory** (state space, self-consistent).
z_k' = A_k z_k + b_k f, push = −c_k·z_k + noise,
(A,b,c)_k = Cut_n [ Σ_pq M M (A_p⊕A_q, b_p⊗b_q, c_p·c_q) ], colour likewise.
- Claim: the sea is made of swirls like the followed ones, with independent phases. This is the pair closure, its memory held in n states per swirl, so it is **not new physics**.
- Cut_n should be the positive-real balanced cut, to keep a real process (from memory; not run).

**B′.** States belonging to the trio, as repair for the ride. Written only as a sentence; it needs about N³ memories.

**C. Mean flow followed** (strain history is the prod).
σ_n' (corotating) = −λ_n σ_n + (4/15) K w_n S,  −uv = Σσ_n,  Σw_n = 1.
- Σw = 1 and 4/15 are exact rapid distortion of an isotropic sea under weak strain.
- λ_n, w_n are the sea's states, **not computed**. K needs its own budget, **not given**.
- In plain steady shear only Σw/λ shows.

**By hand, and the runs**

| | A | B | C |
|---|---|---|---|
| Uniform ride, fixed / random | exact / truncated | **fails** | exact / exact |
| Energy trio by trio | yes | only to the cut's error (per-swirl cut) | none; K budget missing |
| Whole table possible | **no** | yes at n→∞; cut unshown | **not guaranteed** |
| Trio's memory ends by | losses, higher states | losses, partners' forgetting | λ_n |
| Numbers followed (given: couplings, losses, S) | C(N+D,D)−1; N=100, D=3: 176 850 | about 4nN | 6n+1 per point |
| Still flow | stays zero | stays zero | zero |

- **Ride, B:** k=1, p=q=10, vt=0.3: the true factor is 0.956; averaging legs apart gives 1.2e-4. A failed assumption: legs averaged separately.
- **C, table:** corotating, steady shear, −uv ≤ (2/15)K = 0.133K for any states. The textbook wall-flow value is near 0.3K (from memory). Which objective rate to use is a **gap**.

**One trio, losses 5,1,1, two swirls unstirred** (stirred energy 4, couplings −2,1,1; unstirred start 0.04). Unstirred energy:

| exact (200 000 draws, t 10–12) | pair closure, whole memory (B as n→∞), t=12 | A: D=2 | 3 | 4 | 5–7 | 8 |
|---|---|---|---|---|---|---|
| .001, falling | .27 (.24 at double step: not converged) | 0 | .20 | .44 | ran off | .98, table impossible |

- **More states made A worse.** D=2, with no memory, is right here.
- With the stirred swirl losing 1 instead (couplings 1,−2,1; losses 1,5,1), all give 0, but A's table is impossible at D=4, 6, 7.
- C has no content without mean shear.

**Compressibility** (the sea alone, followed swirls held at zero, equilibrium; its push correlation is then the exact linear answer to a source prod):

| sea swirls | 8 | 16 | 32 | 48 |
|---|---|---|---|---|
| averaged answer, states for max error 10% / 3% | 2/2 | 2/2 | 2/2 | 2/2 |
| one draw, Hankel values above 3% / 1% of largest | 3/4 | 4/5 | 5/6 | 5/6 |

- 1% counts for the average (4–7) are sampling noise.
- **Weak test:** one prod channel, one output, short horizon. A single smooth curve compresses for almost free. "Every sequence of prods" was not tested.
- Model spectrum, every size counted alike, rate ratio 10, 100, 1000, 10⁴: states for a 1% error bound are 2, 3, 3, 3.

**Surprising prediction.** The sea's mean answer to a held trio needs about the same few states (2–3 at a few per cent) for 50 swirls or 5000, and grows at most like log Re. They are no band of eddies: keeping as many sea swirls, chosen by size or energy, gets the answer wrong. This can be tested by prodding clamped nets or a simulation, with no closure. The band comparison has not been run.

**Weakest point, as fact.** No computation of the states for a driven, non-Gaussian, sheared sea exists here. The compression seen is of an equilibrium average. In the one exactly checkable case, both routes that compute states from the equations (A at D≥3, B's limit) feed swirls that die.

**What would tell against it** (no line set)
- Hankel rank growing in proportion to sea size with many prod channels, strong prods or shear.
- A: no weight that keeps the table possible.
- B: the cut breaking energy or possibility at small n.
- C: sea states that cannot be had short of the run.

**Reach.** Free shear, rotation and unsteady flows through the history in σ. Walls not reached: C gives y² or y⁴, not y³ (isotropic sea). In A and B a no-slip basis would hold y³; untested. In 3-D, σ_n are symmetric tensors, one set in 2-D and 3-D, with the objective rate open.

**Choices, unforced:** A's Gaussian weight; B's likeness claim and cut norm; C's isotropic sea, corotation and K budget. n and D are numerical limits only if answers settle; A's did not.

**Forms tried: 7.** A, B, B′, C, and three dropped:
- states from exact short-time moments: no decay without loss (on paper);
- weighted stand-in seas: each as large as the sea (on paper);
- made-up hidden random variables: a real process, but loses energy per trio or repeats random coupling (from the disturbers page).

**Comparisons made:** averaged answer against one draw; four sea sizes; four rate ratios; trio draws against pair closure and A at D=2–8 (first case) and D=2–7 (second); ride and table by hand. D=8 in the second case did not finish; I stopped my own process.

**Lab book.** Question: can future-defined memory states be computed with the followed things? Outcome: not without a claim about the sea (HINT). Broke: "carrying more tests approaches the exact answer". Taught: compressibility and computability are separate questions.

**Read:** no paper this session; Kraichnan, Grad and balanced truncation are from memory. No wall or scored flow, no closed file; repository unchanged.

**Files** (kept, as asked), in `/tmp/claude-0/s/704935686741/scratchpad/ljufa.tsxf/g.7d9jKC/`:
- comp.py, comp.log (compressibility)
- trio.py, trio.log, trio2.py, trio2.log (A and draws)
- dia.py, dia.log (pair closure)
- span.py, span.log

**QUESTIONS FOR THE LIBRARIAN**
1. Has the Hankel rank of a clamped sea's push been measured, with several prod channels?
2. Is there a moment closure on record whose weight keeps the table possible on this trio?
3. Has a compressed-memory pair closure been tried in a changing flow?
