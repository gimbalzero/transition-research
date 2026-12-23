---
name: turbmom-second-code
description: Check a solver or a computed result with a second, independently written code and a sweep, and find the cause when they disagree. For whoever asks for the check. Use for every new solver, before a number steers a decision, and first when a result looks wrong or a flow won't converge.
---
# Two codes and a sweep

For the person who asks for the check; the one who writes the second code follows the definition `turbmom-second-coder`. Reasons and history:
`reports/turbmom_ops/lessons.md`, "Finding solver bugs" (owner, 2026-12-22).

1. **Write the equations on a page**: unknowns, boundary conditions, constants, units, what is reported, which quantity is given and which is found. Name the first code's
   numerical method, so that the second can differ. Check the page against the governing equations, not against the first code: both codes inherit a mistake made here.
2. **Write the pass line and commit it** before any second number exists: how close, at which conditions and inputs, what "same state" and "converged" mean (residual, how scaled).
   Name the definitions that could make two right codes differ: ratio or difference, cut height, reference case.
3. **Brief `turbmom-second-coder`** with the page, the conditions, the commit of the line, and its own new directory. Not the first code, not its numbers, not where they are.
4. **Compare states before numbers**: laminar or turbulent, converged or not, each solve by itself.
5. **Sweep** about 12 conditions per flow around the cases of interest, off the rows, with both codes.
6. **Row guard, both codes:** every solve passes `tools/b1d_row_guard.py` *before* it runs: controls, made-up profiles, and every trial solve of a root finder, its bracket ends included
   (iterates inside one nonlinear solve don't count). Give the bulk Reynolds number as an input: with the pressure gradient given, the guard can't see the row until the solve is
   done. No option to switch it off; the case may be changed, never the number the guard sees.
7. **Read the pattern.** Codes disagree: a bug or an unclear equation. One fails at scattered conditions: its start or iteration. Both fail over one range: perhaps the model. Then
   print the state after each stage until the cause shows.
8. **Restart each code once from the other's answer.** "Unconverged" describes our starts, not the model; two starts that agree don't show a single solution. Never write "has no
   solution" from failed iterations.
9. **Keep the failing cases as tests** in the repository, repeat the sweep, and log it on both processor classes (`turbmom-ci-triage` has the settings).

**Report** the line as written, met or missed. A miss explained afterwards by a definition stays a miss, with the explanation beside it. Agreement is strong evidence, not proof.
