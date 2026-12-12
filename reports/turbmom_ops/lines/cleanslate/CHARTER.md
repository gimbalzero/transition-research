# Line `cleanslate`: from the governing equations, nothing inherited

Opened 2026-12-12 at the owner's request. The owner's concern, in the owner's terms: the other lines may all be
running on assumptions that the field baked in long ago and that could be wrong; one lane should start with no
hypothesis and no inherited modelling idea, from the fundamental equations only.

**Foundation.** None given. The lead starts from the incompressible Navier-Stokes equations, the boundary and
initial conditions, and committed simulation and measurement data. Nothing else is taken as true.

**The one rule that makes this lane different.** A concept inherited from turbulence modelling may be used only
after the lead has either derived it exactly from the equations, or stated it as an assumption with a number in the
assumption ledger below and tested it against data with a test declared before it is run. This applies to, among
others: splitting the flow into a mean and a fluctuation, and the choice of average; the idea that a closure in
terms of the mean flow exists at all; eddy viscosity and gradient transport; the mixing length; wall distance as a
variable; the law of the wall and the log layer; local equilibrium of production and dissipation; a cascade and a
dissipation rate set by large scales; separation of scales; self-similarity; universality of any constant;
Reynolds-number independence; the thin-layer approximation; that the stress at a point depends on the flow near
that point; that the long-time state is unique and independent of initial conditions.

**No constants on entry.** A number enters only by being derived, or by being counted in the open as a fitted
constant with the data it was fitted to. The lead does not start from κ, C_μ, A⁺ or any other inherited value.

**What an honest clean slate can and cannot be.** The lead has read the literature in training and cannot unread
it. The lane therefore does not claim to have no priors. It claims that every prior it uses is written down and
tested, and that the ones it does not need are not used. It also holds one fact that is not an assumption: the
averaged equations have more unknowns than equations, so any predictive rule must add a statement that is not in
them. The lane's job is to find what the least such statement is, and whether the data support the usual ones.

**First product: the assumption ledger** (`ASSUMPTIONS.md` in this directory). One row per inherited assumption:
its exact statement; where the field uses it; whether it is exact, derived under stated conditions, tested and
holds (where, to what accuracy), tested and fails (where), or untested; the script and data behind the verdict.
Rows are shared with the other lines through the coordinator as soon as they are replayed. An assumption found to
fail where the other lines rely on it is reported at once.

**Second product, only if the ledger points to one:** a statement in terms of quantities that the ledger shows are
well defined and that the data support, written as a derivation in the claim lane like any other.

**Isolation.** To avoid anchoring, the lead does not read the other lines' directories, the idea backlog, the
prior-art log, the novelty register, the findings synthesis or the numbered results before its ledger has its
first twenty rows. It may read: `AGENTS.md`, `lines.md`, `goal.md`, `requirements.md` (as constraints on what a
rule must satisfy, not as physics), `coverage.md`, the data directories and their READMEs, the solvers' interfaces,
and this charter. After twenty rows it reads the negatives ledger and marks which of its rows the project had
already tested. Novelty is rated by the independent agent through the coordinator, never by the lead.

**Lanes.** Sketch lane for the ledger tests: each test is frozen before it is run (freeze, push, send the SHA, wait
for the coordinator's acknowledgement), cheap, on committed data, screen-grade. No held-out data. A rule proposed
as a result goes through the claim lane: derivation, claims file, judge.

**Entry exam.** Not attempted until a rule exists. The usual exam applies then.

**Kill conditions.** The lane is not judged on the scoreboard in its first phase. It is reviewed after twenty
ledger rows: if no row contradicts what the other lines assume and no new well-defined quantity has appeared, the
coordinator recommends to the owner whether it continues. After a rule is proposed, three judged negatives in a
row.
