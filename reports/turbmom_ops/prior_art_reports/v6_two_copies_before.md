# Prior art: a particle with viscosity's jitter, stage BEFORE (search by Ravn, 29 December 2026; written down by Tyra from the report, shortened, not verbatim)
**Short answer.** Known exactly, for momentum too: Drivas & Eyink 2017, Part I, (5.5) u = E[u0 - int grad p ds], (5.6) nu int <|grad u|²> ds = ½ <Var>. They credit (5.5) to Albeverio & Belopolskaya 2010 and build on Constantin & Iyer.
- *Walls:* paths that stop at the wall give a lower bound on the loss (Part II, (3.9)), not the loss. The equality (3.30) needs reflected paths and a wall flux. In Weber's form, stopping with zero wall data "is *false*" (Constantin & Iyer 2011, p. 8).
- *Paths that part even without jitter:* proved for Kraichnan's model flow; for a dye equivalent to a loss that stays finite. For momentum not: "the limiting stochastic particle trajectories might become deterministic" (Part I, p. 17). In simulations "suggestive but far from compelling" (p. 13).
- *A closure on it without a fitted number:* none found. Nearest: Kraichnan 1966, a theory of how pairs part, no fitted number (seen as a search snippet, not read).
- *Backward against forward:* pairs part faster backward; Bragg et al. (abstract) trace this to the direction in which energy is handed on.
- *Channels:* used for vorticity (Eyink, Gupta & Zaki 2020) and for a dye's time at the wall; no mean flow built from time since the wall was found (not a systematic search).
- *Against it:* true for every solution, so it selects nothing; "does not appear to be particularly useful", "misses essential physics" (Part I, p. 17). They argue that the loss belongs to the *difference* between backward and forward (p. 18; argued, not proved).

**Novelty:** without walls N0 (high confidence); with walls N1; a law of parting closed by the loss N2 (low confidence, shallow search).
| Source | Link | Read |
|---|---|---|
| Drivas & Eyink 2017 I | https://arxiv.org/abs/1606.00729 | p. 1-14, 16-21 |
| Drivas & Eyink 2017 II | https://arxiv.org/abs/1703.08133 | p. 1-16, 20-23 |
| Constantin & Iyer 2011 | https://arxiv.org/abs/1003.2461 | p. 1-10 |
| Eyink, Gupta & Zaki 2020 I, II | https://arxiv.org/abs/1912.06677, https://arxiv.org/abs/1912.06684 | in part |
| Kumar, Meneveau & Eyink 2023 | https://arxiv.org/abs/2302.03738 | p. 1-3 |
| Eyink & Goldenfeld 2025 | https://arxiv.org/abs/2512.24469 | p. 18-21 |
| Berg et al. 2006 | https://arxiv.org/abs/physics/0610150 | p. 1-3 |
| Bragg, Ireland & Collins | https://arxiv.org/abs/1403.5502 | p. 1-3 |
