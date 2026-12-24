JUDGE REPORT  mode=GATE difference check  item=B1D limits edition 2  commit=f9a18fa2
VERDICT: IN FORCE AFTER CHANGES
The limits are right and need no change. SPEC's text is incomplete, and one sentence I gave you is wrong.

**(a) Rows and limits: pass**
- Only the 14 limits, the two set-aside flags and open channel 994 change. No centre or input moves, and `edition1/` is byte-identical to the old files.
- Open channel 994 moves by 5e-8 (0.95% stays): harmless. Say so in section 12.
- Some recorded parts (b, c) also change on three rows without moving a limit.

**(b) SPEC: fix before the next table**
1. **decides.** Your colleague's section 13 paragraph on the six transitional rows is missing.
2. **decides.** The Nikuradse errors appear nowhere in SPEC.
3. **decides, my error.** "Rough pipe r/k 15, 30.6 and 60 (scatter)" must read "30.6 and 60". On the corrected scan all 50 other r/k 15 points lie within 1.83% of the row. The -4.3% outliers were file errors.
4. **limits.** Line 6 still says "No model has been scored"; section 12 says "after run 1".
5. **limits.** My condition to publish old and new counts side by side is missing.
6. **minor.** "22 centres" counts all 108 rows; it is 20 of the 106 scored.

My other sentences and all tallies are correct. `bands.md` carries no tallies; section 7 needed no change.

**(c) Rough pipe: acceptable as a declared exception, not as compliance**
- The rule selects 5.987: it is fully rough under either k_s+.
- The r/k 126 centre would fall 0.46%, against a 2% limit. Report any verdict there that this shift would flip as undecided.
- r/k 15: log Re should be 6.008; λ is unchanged.

**(d) Scorer: acceptable with disclosure**
- The correction (67 of 106; 22) must stand directly above the tables, with the new section 13 limits, which the scorer does not print.

**(e) Tests: nothing loosened**
- The new counts follow from the amendment.
- One adapter test fails here (accidental run: expects 52 list lines, finds 100). The list was already at 100 before the amendment, so that is not the cause, but the failure is real.

**Ran:** three validation scripts reproduce; both editions of `rows.json` rebuild; scorer and adapter tests: 187 passed, 1 failed, 2 skipped.

**Disclosure:** a commit title in `git log` showed me run 1's pass counts for S-A and k-omega. I had already seen the limits comparison, and no ruling here uses them. I opened no score file.

NOT CHECKED: the Nikuradse scan itself, run 1's regeneration from `edition1/`, `check_repo.py`, effect on any model.
