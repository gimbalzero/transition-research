CARD  seed=T3  round=v7-1  (Hallgerd)
GROWER REPORT  idea=the fence (T3)  commit=76a23e3. All numbers screen-grade; nothing judged.

**Core.** Swirls have a shape: which way their velocity points and which way it varies. That shape gives the mean flow a springiness against sideways pushes. Drive makes the shape lean until the spring goes slack; then the mean motion grows out of it and reshapes the swirls. For this to be true, the shape must be able to make that stiffness negative, and the pushback must restore it.

**Why this isn't the closed line.** The tested thing is the stiffness the swirls give, with no eddy viscosity. In non-rotating plane shear, a long wave uniform along the stream loses the mean shear exactly (Lagrangian: ξ_tt = −Kξ), so the mean alone is identically neutral and the shape decides.

**Fence (rapid-distortion equations, long wave ξ = a·e^{iκx}, a⊥κ, |a|=|κ|=1, β = k̂·κ, α = k̂·a, v = κ·u):**
ω² = ⟨v²(1−2α²) − 2αβ v (a·u)⟩ ≥ 0 for all a, κ.
- Round swirls give 2/15·⟨u²⟩ (by hand and code).
- The Reynolds stress alone has no fence. Three waves (k=x,u=y; k=y,u=z; k=z,u=x) have round stress and ω² = −1/3 for a=x, κ=y; a smooth round field gives +2/15.
- Kept numbers are R and ⟨k̂k̂uu⟩ (27 independent). Moving them needs the whole table over directions, Φ(k̂).

**Uniform shear from round swirls, no fence:** min ω²/⟨u²⟩ = .133, .078, .041, .009, −.017 at St = 0, .5, 1, 1.5, 2. **The fence is crossed near St 1.7**, by a spanwise-varying wave with mostly wall-normal displacement, a roll.

**Push.** The wave strains the swirls by ±s; the average effect is of order s². At the crossing it raises the stiffness (+0.12 per s²; shear lowers it 0.05 per St). The swirls' energy change per s² equals the stiffness, so on the fence the push costs nothing. Its amount follows from staying on the fence, with no rate constant.

**Forms**
- **A (local condition and push law).** ∂Φ = (shear distortion) + Σ λ_j·(second-order distortion by wave j); λ_j ≥ 0, ω_j² ≥ 0, λ_j ω_j² = 0. Constants: none.
  - **A-all** (every κ tested at the instant, softest wave pushes): the shape stays on the fence. Mean over St 5–20 of R11, R22, R33, −R12 (over ⟨u²⟩) is .59, .135, .28, .19 on one grid and .55, .14, .31, .20 on a finer one. They differ up to 7%, so not converged. Unfenced at St 8 it is .76, .018, .22, .08.
  - **A-x** (only stream-uniform waves, the ones with an exact equation): **does not hold.** By St 9 it is .82, .045, .14, .07 on one grid and .79, .034, .17, .09 on another; by St 20, .92, .023, .05, .06.
  - **A-x2** (every outside stream-uniform wave pushes equally): also slides, about .77, .05, .18 at St 9. Runs hit my per-step push limit.
  - At failing states some other wave's push does raise the worst stiffness, so a restoring push exists; nothing yet forces which.
- **B (carried wave).** One spanwise wave of finite strain, two swirl groups at opposite phases, full history: ∂t g = (−S g_y, 0) + κ²·ΔR/2. No fast-wave assumption. One missing number, κq/S (tried 1, 3, 10, 30).
  - The wave grows; at 10, R22 recovers to .23 at St 8.
  - Nothing settles. Strain reaches 10–20 S and runs away (St 12.7 and 8.5); halving the step changes nothing.
- **C (integral over sizes).** A wave of size L feels only smaller swirls: ∫_{k>1/L} E(k)·m(k) dk ≥ 0, m being the shell's stiffness. Large swirls may then lean further than small ones. Needs E(k), which isn't given. Not computed.

**By hand**
- *Held uniform shear:* above.
- *Trio* (losses 5,1,1): A says nothing, since there is no scale separation. As a fence on the kept swirl: a1 ≤ 1/√(b2b3). Below it, a1 = f/5 and the others vanish. Above it, a1 sits on the fence, a2a3 = (f−5a1)/(−b1) and a2/a3 = √(b2/b3): the trio's exact steady state (stable for b2=b3). This is growth-per-strength-zero algebra (Ignatius), with kept waves, not shapes.
- *Laminar:* no swirls, nothing to push; exact at any speed. **Why it doesn't last is not explained.**
- *Common ride:* unchanged exactly.
- *Rotation:* stiffness gains 2Ω(2Ω−S)κ_z². For long waves it dominates, giving Rayleigh's criterion and, pushed, mean shear 2Ω (known, from memory).
- *No shear:* inside; push never acts. *No viscosity:* fence unchanged. *Zero stress:* size-free, so says nothing.
- *Near a wall:* **no statement**, no y³. It needs swirls much smaller than the wave.
- *Followed against given:* a function of two angles (three numbers per direction) at each place; given S, ν (unused) and the start. The trio follows one strength.
- *Other drives (no push applied):* plane strain crosses at strain 1.8, axial stretch near 2.7, squash between 2 and 3.

**Choices in A-all, and what forces each**
- Round start: nothing.
- Testing tilted waves at one instant: **nothing**; they turn under shear.
- One wave at a time, random sign: nothing. It breaks mirror symmetry in single steps.
- Second-order push: small overshoot.
- No swirl-on-swirl forgetting: **a gap**, not derived.
- Long waves: the premise. No cutoff was added.

**Surprising prediction.** A wall-free sheared patch, started round, given a weak spanwise-periodic sideways kick much longer than its swirls: before St≈1.7 it springs back like an elastic wave; after, the roll grows. No inflection, no wall. A linear eddy viscosity never does this. Test: rapid-distortion or DNS kick experiment.

**Weakest point.** With only the waves whose equation is exact, **the pushback does not keep the state inside**. The settled shape comes from tilted waves tested by an inexact instant criterion.

**Also:** a wave at the fence has zero frequency, yet the fence uses the swirls' instant response. A positive fading memory keeps the sign; that is assumed. The fence fixes shape, never ⟨u²⟩, so not how much momentum is carried.

**What would kill**
- A: no forced push rule holds the state with exact waves.
- B: runaway persisting with many wave harmonics.
- C: measured large swirls inside the small-swirl fence.
- Core: sheared swirls living far outside the fence with no growing roll.

**Reach.** Shear, strain and rotation shape; 2-D and 3-D would test waves at each point. Walls need a finite-wavelength version.

**Tried and dropped, 9 in all:** A-all (kept, flawed); A-x (slides); A-x2 (slides); B (no settled state); B-linear (wave intensity carried, needs a length; paper only); C (paper only); energy-convexity fence with lamination (shear response is no state function: my test gave .154 against .273, from a wrong swirl law); Reynolds-stress-only fence (no fence exists); trio fence (exact, not a shape).

**Comparisons made:** stiffness against 2/15; formula against energy second derivative (above); push energy against stiffness; pairs of grids; step halving for B. After the A-all run I noticed its numbers resemble what I remember for homogeneous shear. Not checked, no file opened, nothing changed because of it; treat me as not blind there.

**Prior art (search summaries only, nothing read):** [Crow 1968](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/viscoelastic-properties-of-finegrained-incompressible-turbulence/CF20D325C94C57E9A82C87251FF6CE30), elasticity of turbulence; [Farrell and Ioannou roll-streak work](https://brian-f-farrell.fas.harvard.edu/publications/stochastic-structural-stability-theory-rollstreak-formation-forced-and), instability of mean plus pair averages. No novelty claimed.

**Lab book entry.** Question: can kept shape give a fence? Outcome (hint): yes for stiffness, crossed at St≈1.7. Broke: the exact waves' own push does not hold it. Taught: stress alone has no fence; directions are needed.

**QUESTIONS FOR THE LIBRARIAN:** Has the swirls' elastic stiffness, or a complementarity push law, been tried here? Is homogeneous shear a scored row?

**Files**, kept in /tmp/claude-0/s/704935686741/scratchpad/hallgerd.ivT5/ :
- f1.py: library. Its `distort` is the wrong law; `rdt` and `Kmat` are right.
- t1.py: round check (ran before `rdt` was added).
- t2.py: unfenced shear. t4.py: push and drive slopes.
- t3.py, t3.log: early noisy A.
- t5.py (a.log, b.log): A-all. t6.py (c.log, c2.log): A-x. t11.py (f.log, g.log): A-x2.
- t7.py, t8.py (d.log, e.log): B.
- t9.py: restoring push. t10.py: other drives, moment count, three waves.
- The outputs of t1, t2, t4, t9 and t10 were not saved; rerun them.

Nothing in the repository was changed.
