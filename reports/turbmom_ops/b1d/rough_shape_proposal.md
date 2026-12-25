# Proposal: the shape of a rough wall as input (for the judge, 2026-12-25)

> **Ruled 2026-12-25: not testable as written; allowed with the judge's wording** ([ruling](../judge/rough_shape_proposal_gate.md)), now in SPEC section 12. The text below is the first version.

From Flora's page `pieces/rough/page.md` (branch `claude/piece-rough`, 342d8b64), sections 1, 2 and 6. Proposed by the coordinator; nothing is changed until a judge has ruled. No target, limit or row changes.

1. **Input.** For the 13 roughness rows a rule may take as input either k_s, as now, or the published shape of the surface (grain size with the stated kind of grain layer; height map; or height distribution and spectrum). Which one is declared before scoring, for all 13
   rows, and the shape file with its source is committed before a rule is solved on the row. Standard models and version 1 keep k_s. A shape may never be chosen or completed by looking at the row's flow result.
2. **What is missing in a published shape** (packing of the sand, one cut-off of the Barros surfaces, the scaling of the grit map) is filled by a stated choice before solving, and the spread over the choices the source allows is reported beside the row.
3. **The two G24 rows.** k_s = 1.05 k was fitted by the source to the drag of the same surface. A pass with k_s as input is marked as such.
4. **Section 9, first exception** (importing 8.5) is void for a version under the goal of 2026-12-24, which allows no measured constant. It stays in the text for versions that declare it, and such a version isn't a full pass, as the text already says.
5. **`rows.json`, field `parameters`** lists Re_D and k_s+ for the five sand-pipe rows, from which the friction factor follows. Until the file is next changed, whoever may not see targets reads `case_inputs` only.
