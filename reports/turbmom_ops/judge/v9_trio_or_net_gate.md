JUDGE REPORT (Sigrdis)  mode=GATE  item=version 9, `reports/turbmom_ops/push/v9-chances-in-motion/carrier_lines.md`, second version  commit=94da90f51389d0d2159c8457c1634b4f62cee202

## Verdict: PASS WITH CHANGES
The nets are now well defined, but the rows and the sign line can read a result wrongly, and a program would still have to choose a few things. All changes below are text. They must be committed before any truth or closure number on the new nets.

## Required changes (most serious first; line numbers are in `carrier_lines.md`)

**1. [decides] Row 4 (l.37) can say "inside the trio" when the surroundings dominate or remove the fault.**
- It asks only for no resolved sigma of the other sign in A or B.
- "Alone -.14, A .00, B .00" reads "inside the trio", although the net removed the whole fault.
- "Alone -.07, A -.8, B -.5" also reads "inside the trio", although the net raised it tenfold.
- Section 4 (l.28) says "same sign as alone", which is stricter than the row.
- **Change:** row 4 requires that in the same n-1 triangles all of these hold: alone has a wrong share; A and B each have a resolved sigma of alone's sign; and alone's |sigma| is at least a third (row 3's own figure) of the larger of |sigma| in A and B.

**2. [decides] Rows 2 and 3 (l.35-36) let noise count towards "from the net".**
- Row 3 sets no resolution or size floor on A or B.
- Example with n = 6: three triangles have alone .00, A -.2, B .2. One has alone .10 and A = B = .10. Two have alone .001, A .004, B .002.
- Row 2 passes (four triangles with a wrong share somewhere). Row 3 passes (five triangles), two of them on noise. Only three show any wrong share in A or B.
- Row 2 can also be read two ways: (a) count triangles with a wrong share in at least one of the three; (b) require four in each of alone, A and B.
- **Change:** row 2 reads "fewer than four counted triangles have a wrong share in at least one of alone, A, B". Row 3 adds that the larger of |sigma| in A and B is itself a wrong share, in the same n-1 triangles.

**3. [decides] The sign line (l.40) cannot pass with one setting, and "not reached" reads as "failed".**
- One setting gives at most 6 x 2 = 12 signs, but 16 are required.
- If strong x is unsettled or not run, the outcome is automatically "not shown to be the loop". Line 48 then concludes that weak exchange does not reach R = .5.
- "Read only after row 3" also does not say whether row 3 must apply in one setting or both, or which settings are pooled.
- **Change:**
  - The line is read if row 3 applies in at least one setting.
  - It pools resolved sigmas of counted triangles from both settings.
  - Fewer than 16 resolved is "signs not examined".
  - Only 16 or more with under nine tenths right is a failed line.
  - Line 48 applies only to a failed line, and adds "on these nets".

**4. [decides] Section 6 (l.45-46) does not cover settings that disagree.**
- "From the net (hole or strong x)" lets one setting conclude that the fault "isn't about the trio".
- The other setting may return "inside the trio", and strong x is the one offered to the carrying claim (l.30).
- **Change:** each conclusion is stated per setting. The unqualified sentence "isn't about the trio" is used only if both settings return "from the net". If the two differ, both rows are reported and neither unqualified conclusion is drawn.

**5. [decides, for running by program] Closure acceptance is incomplete (l.15-16).** The first gate asked for a tolerance, and none is given, although section 8 says all is in sections 2, 3 and 5.
- `closure2.py.txt` l.50 returns the last iterate even when the round limit is hit. One programmer counts that as an answer, another does not.
- "Steps .08 and .04, range 9" has no unit. It is presumably `grid()` of `closure2.py.txt`.
- For "alone", the three corner waves are decoupled but still in `nu`, so they can set the step and range. The text does not say whether they do.
- "Agree within .5% of |Pi|" does not say whether this is per number or vector length, or which |Pi|.
- No range or decay check remains (the examiner-of-memory lines had one), and e (l.21) does not include range.
- **Change:** state all of the following.
  - Step and range are `grid(n, step, 9)`.
  - Alone uses the losses of x, y, z only.
  - Tolerance is 1e-7 with at most 200 rounds; not meeting it means no answer.
  - G must be below 1e-3 at the end of the range, else not counted.
  - The starts are compared at step .08, each of the three numbers, against .5% of the exact |Pi|.

**6. [limits] Exact-side acceptance (l.14).**
- `solve()` in `memory2.py.txt` stops after a fixed number of iterations and only reports its residual.
- "3% of its |Pi|" does not say which ruler or rung.
- **Change:** |Pi| is the length of the mean of the two rulers at rung M. A solve with residual above 1e-6 does not count as a rung.

**7. [limits] Random paths (l.16, l.42).**
- e is defined through M-1 and rulers, which paths do not have.
- Path count, steps and seeds are not given.
- It is not said whether by-path triangles enter n. Run last, they could change a row already read.
- **Change:** by-path results are reported beside the rows and change no row and no sign line.

**8. [limits] Partial runs (l.34, l.42).**
- "Not run" and "not examined" can be confused if the hours end inside a setting.
- **Change:** rows are read only for a setting whose 18 nets have all been attempted; otherwise the setting is "not run".

**9. [minor] Control wording (l.41).** "Two things change at once" misses a third. The tetrahedron's R also rises. At triangle R = .5 it is 1.26 to 2.25 in the control against .78 to 1.31 in hole (triangle 4: about 10.5 against 6.5). The R figures on l.11 are for hole, and strong x is close to it. **Change:** say so.

## First gate's numbered changes, checked against text and `apex.py.txt`
| # | Status |
|---|---|
| 1 "alone" | Met. `net()` takes losses, theta* and nubar from x, y, z and their one trio, the same for alone, A and B. |
| 2 triangles | Met. Six listed, and the |y| figures are right. |
| 3 control | Met. Figures verified, and no verdict is taken from it. |
| 4 rows | Met as to renaming, third causes and stirred x. The rows themselves have changes 1 and 2. |
| 5 no verdict without wrong share | Partly met (change 2). |
| 6 section 6 | Mostly met (changes 3 and 4). |
| 7 seen before | Met as far as I checked. |
| 8 undefined choices | Partly met (changes 5 to 8). |
| 9 corner search | Met. The box covers the allowed lengths, coplanar corners are excluded in text and code, and triangles 5 and 6 use multiples of 3 as stated. |

## Figures against the log
`apex.py.txt` reproduces `apex.log.txt` (6 s; only number formatting differs). These all agree:
- R ratios of 1.55 to 2.61, and 12.5 to 13.7 for triangle 4.
- Control/hole of .59 to .97 in A and .92 to 1.22 in B, same signs.
- Hole: A negative and B positive in all six.
- Strong x: A positive in all six.

Not stated in the text: in strong x, B is negative in five and **positive in triangle 4** (+.378). The sign line uses it.

"R = .5 here is about the hint's R = 1" holds for tetrahedron R in five triangles (.78 to 1.31), not triangle 4 (6.3 to 6.9). The hint's own trio, by the triangle's definition of R, had .70 (computed from scales only).

## Rows: an example landing in each
| Row | Example (alone, A, B) |
|---|---|
| 1 | Only four triangles settle. |
| 2 | All |sigma| under .06 in most triangles. |
| 3 | .01, -.15, +.10 in five of six. |
| 4 | -.14, -.12, -.05 in five. |
| 5 | -.10, +.10, -.10 in three, no wrong share elsewhere in A or B. |

Rows 3 and 4 cannot both hold. Wrong readings are under changes 1 to 3.

## Reachability (limit, not a required change)
- Strong x is stirred unevenly, with rulers at 1.2 and 2 while most waves have F = 1.
- In the committed `settled2_rung10.log.txt`, most nets stirred with F = 3 did not settle even at R = 1. F = 2 is milder, so this is a risk, not a result.
- Triangle 4 sits at tetrahedron R of about 6 and may not be counted.
- At R = .5 the weak-exchange formula gives |sigma| from about .03 up to 12 on these nets (half the logged R = 1 values). So the sign line tests an extrapolation, as the file partly says.
- Ladder cost looks affordable from the committed timings.

## Sections 4 and 6: what the test can give
**May claim:**
- On the counted ones of these six triangles, at triangle R = .5, whether the y/z share error of this closure is present in the lone trio and how it compares in two chosen tetrahedra.
- With the sign line, whether the signs there match the weak-exchange formula.

**May not claim:**
- Anything about randomly chosen or typical surroundings, or a flow.
- That the loop is shown to be the size or cause of the error.
- That carrying or memory is harmless.
- Anything from one setting as if it held for both.
- A separation of carrying from the lone trio's other higher couplings.
- A failed or absent sign line as evidence against the derivation.

## Not checked
- No truth or closure was run on any new net at any finite R, so settling, cost and outcomes are untested.
- The loop formula and `carrier.md` were not re-derived (judged before).
- `verify_logs.py` was not used. I ran `apex.py.txt` directly; `loop.log.txt` was not re-run.
- Besides reading committed logs, I computed only net scales, and sigma for the already seen S hint from `slow2.log.txt` (-.14 at R = 1, -.18 at R = 4).
- Prior art was not checked.
- No closed file was opened, no repository file was changed, and my scratch directory has been removed.
