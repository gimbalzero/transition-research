# Small box, exact side: the run and its mark (2026-12-25)

**Mark by the frozen rule: between.** No pass and no stop. Audited: [upheld with limits](../judge/small_box_run_audit.md). Run once, with the owner's yes of 2026-12-25, by the [plan](v2_small_box_plan.md) and the [program](v2_small_box_program.md)
whose three hashes stand at the top of the [log](v2_small_box_run_log.txt); 17 minutes on 4 processes. Every check passed, the late step check and the budget included.

| Late -uv, form 1c over exact | Net 2.5 | Net 3 |
|---|---|---|
| All 256 draws (the quantity of the plan) | 2.49 (2.26 to 2.83) | 1.99 (1.84 to 2.18) |
| Draws living at S t = 120 alone | 1.52 (1.43 to 1.61) | 1.40 (1.35 to 1.45) |
| Fading over the kept triads only, all draws, no verdict | 2.27 (2.06 to 2.58) | 1.87 (1.72 to 2.05) |
| Share living at S t = 60; 120 | 0.76; 0.58 | 0.77; 0.69 |

- **Not a pass:** both intervals lie wholly above 1.25.
- **Not a stop:** that needed all four intervals of form 1c above 2. Only net 2.5 over all draws is.
- Over all draws and over living draws, on both nets, form 1c has more late momentum than the exact equations.
- By S t = 120, 31% of the exact draws had died on net 3 and 42% on net 2.5; they lower the average over all draws. The run does not isolate any cause of the gap, the memory included (corrected after the audit).
- **By the plan** a pass was needed before one coarse channel may be planned; so none is planned from this. Nothing is rerun with other steps, seeds or draws, and no number of any form is set by it.

The records are sealed on the coordinator's machine, their hashes in the log; they are not encrypted and not pushed.

**Limits from the audit.** The intervals hold sampling error only. The exact set of draws is still dying inside the window, so the ratios belong to S t = 60 to 120 and are not settled values. The late step check is weak; the step rests on the early check and the budget.
Living draws are chosen by their outcome: that ratio shows only that dropping the dead ones does not remove the gap. **May be claimed:** "In two coarse boxes at viscosity 1/20, averaged over S t = 60 to 120 and all 256 draws, form 1c's -uv is
2.49 (2.26 to 2.83) and 1.99 (1.84 to 2.18) times that of the exact equations on the same waves; sampling error only. By the frozen rule: between. Among draws alive at S t = 120 it is also higher, 1.52 and 1.40 times." **Not:** passed, nearly passed,
stopped or refuted; that the memory is wrong or too long; that deaths explain the gap, or that 1.4 to 1.5 is the true error; that net 3 being nearer 1 shows convergence; anything on real shear flow, walls, rows or other closures.
Hashes of the two resume-check files, missing in the log: resume_net2.5.sealed fafd105a02b390c1d196fd72f10080b2ea19b56a083971af4f30092c3de42290; resume_net3.0.sealed ae22811ef5377765ce50e51edc4809feed2e7de40d9419ae3e9801420b98a154.
