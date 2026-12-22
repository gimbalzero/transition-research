Two separate reports follow; one hand-back is all I can send.

---------------- REPORT 1 ----------------

JUDGE REPORT  mode=GATE  item=B1D Launder-Sharma part 1  commit=456ed33c

**1. Equations: FROZEN WITH LIMITS**
- Damping functions, D, E and wall conditions match NASA TM-110446 and Hunsaker et al. The sink, jet, wake and mixing decay terms match my derivation.
- C1 = 1.44 is right. NASA's eq. 3.5 prints 1.45, but its own table on p. 84 gives 1.44 for this model. The page misses that.
- E with the normal derivative is what both written sources give, and it was fixed (29ff402) before any solve.
- **decides: "up to 0.30%" understates the choice.** My off-row annulus solves, first start, 800 intervals, tensor form against chosen form:

| radius ratio, R_b | inner C_f | outer C_f |
|---|---|---|
| 0.05, 5000 | −4.95% | −0.10% |
| 0.12, 8000 | −0.92% | −0.06% |

The inner-wall limit is 1%, so the reading can decide thin-annulus rows. State this, and print the tensor value beside every r-coordinate row, never scored.

**2. SPEC: FROZEN WITH LIMITS**
- Consistent with k-ω and SST: mean Coriolis only, shear-only production, same supersonic energy equation.
- **limits:** SPEC names k and ω only. The ε ambient, ε starts and this column need a recorded SPEC entry.

**3. Sink floors and march: FROZEN WITH LIMITS**
- Acceptable. Each floor moved a hundredfold in total changes results by at most 1.1·10⁻⁵%. The march changes only the path; both starts agree.
- **limits:** shown at one K, 400 intervals and the first ambient level only. From the sixth reduction the ambient k falls below the k floor. Print the accepted level; if it is six or more, the floor test must be repeated there.

**4. Owed before rows run**
- **decides: second code, 0.1%, off-row:**
  - every wall flow, sink and supersonic;
  - extremes: channel Re_τ near 200 and 4000, pipe near 2·10⁴ and 8·10⁶, annulus ratio near 0.03, Couette near 3500, Mach 3, sink K near 1.6 and 2.65·10⁻⁶;
  - free shear at r = 0.3, plus the jet and wake equations by manufactured solution.
- **decides:** runner tests (none exist), a lock naming "ke", and an adapter/publisher path. Hashes are in place.
- **limits:** calibration labels; the laminar check for this model, or a stated reason to inherit it.
- Held correction is done: largest 4.4·10⁻⁸ against 10⁻⁵.
- **minor:** the log shows 17 wall cases, not 19. The off-row guard tests exact equality, not 2%.

NOT CHECKED: the 1974 paper (not held); rough-wall literature; logs read, not rerun. No scored row, no scores file.

---------------- REPORT 2 ----------------

JUDGE REPORT  mode=GATE  item=B1D rotation columns difference check  commit=0bfc56a

VERDICT: FROZEN WITH LIMITS. The F3 rows may run once SST's run 2 is published and the launch permission names `sa_rc` and `sst_vrc`.

- **Deciding question: no further case is owed.** N was derived independently, and the codes agree in turbulence up to Ro 1.0 and N 0.7. That is enough for columns never scored.
- **limits:** every turbulent row above Ro 1.0 or N 0.7 must carry: "no turbulent two-code comparison at this rotation". An off-row case there would lift it. The turbulent/laminar status of such rows is likewise single-code.
- Names, labels, cause statement and SPEC section 7 are as ruled. `b1d_rc.py` is unchanged, and the solver hashes equal the main branch's.
- Extremes: 14 of 14, largest 0.0065%, laminar cases declared.
- Runner: separate records and run list, own permission names, cap 3200 fixed in the hashed file. 13 tests pass (rerun).
- **minor:** the cap was exercised only at 400, so the first capped record should be inspected before the rest are launched.

NOT CHECKED: extremes log not rerun; no row solved, no scores opened. Worktrees removed.
