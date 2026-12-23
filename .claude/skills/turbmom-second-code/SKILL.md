---
name: turbmom-second-code
description: Check a solver or a computed result with a second, independently written code and a sweep, and find the cause when they disagree. Use for every new solver, before a number steers a decision, and first when a result looks wrong or a flow won't converge.
---
# Two codes and a sweep

The method and its reasons are in `reports/turbmom_ops/lessons.md`, "Finding solver bugs" (owner, 2026-12-22). This is how to run it.

1. **Write the equations on a page**: unknowns, boundary conditions, constants, units, what is reported. Check them against the governing equations, not against
   the first code. Both codes inherit a mistake made here.
2. **Write the pass line** (how close, at which conditions, what counts as the same state) and commit it before any second number exists. Name the definitions
   that could make two right codes differ: ratio or difference, cut height, reference case.
3. **Give the page, not the code**, to `turbmom-second-coder`. Another numerical method, no shared solver code, no sight of the first code or its numbers.
4. **Compare states before numbers**: laminar or turbulent, converged or not, each solve by itself, from two starts.
5. **Sweep** about 12 conditions per flow around the cases of interest, off the rows. **Every solve goes through `tools/b1d_row_guard.py` before it runs**, also a
   made-up profile, a control, and every point a root finder tries: its bracket ends count. No option to switch the guard off.
6. **Read the pattern.** Codes disagree: a bug or an unclear equation. One fails at scattered conditions: its start or iteration. Both fail over one range: perhaps
   the model. Then print the state after each stage until the cause shows.
7. **Test the equations**: the residual at every node, on the unclipped unknowns, signs first; grids to a finer level than you need.
8. **Keep the failing cases as tests** and repeat the sweep. Log it on both processor classes.

**Report** the line as written, met or missed. A miss explained afterwards by a definition stays a miss, with the explanation beside it.
Agreement is strong evidence, not proof.
