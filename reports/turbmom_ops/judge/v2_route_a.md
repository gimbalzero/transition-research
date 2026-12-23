JUDGE REPORT  mode=DERIVATION  item=V2 route A  commit=b79953fd
VERDICT: SOUND WITH LIMITS. "Do not build A now" is earned as a priority decision. "A cannot do better" is not, because one option was passed over. The log replays.

1. **Pipe: rederived, correct.** The cancelled fraction is g5/4 + (g4/4)·A/(2Ω + A), with A/(2Ω + A) = 0.31 at N = 1. This gives 0.46 and 0.44 (LRR) and 0.20 (published).
   - *limits:* 0.44 to 0.46 are LRR's values, not a property of the symmetry. Along the exact line it runs from 0.27 (g5 = 0) to 0.51 (g5 = 1.6). Reaching 0.95 needs g5 of about 4.6, far outside the range examined.

2. **decides. The "price" is not general.** My scans on a 0.03 grid give:

   | Form | Window in 2Ω/S | Pipe |
   |---|---|---|
   | LRR as on the page | -0.69 to +0.15 | 0.46 |
   | exact line, SSG's g1* = 1.8 and g3* = 1.3 added | **-0.99 to +0.48** | 0.46 |
   | SSG's g4, g5 without those two | -0.78 to -0.09 | 0.20 |

   - The size-dependent pair widens **both** ends. The published reach to -1.02 comes from it, not from broken symmetry. This hybrid is the option passed over.
   - It is not free. With those borrowed values plain shear is wrong: b_12 is -0.22 against -0.155, and b_11 is 0.09 against 0.19. Whether a refit repairs that is open.
   - For the linear term, changing g5 moves both ends together. Raising g1 widens both slightly.
   - "Never reaches -1" is false outside 0 to 1.6: g5 = -1.2 gives -0.99, at the stable side's cost.
   - Changing the target P/ε from 1.02 to 2.5, a stand-in for a rotation-dependent dissipation equation, moves the ends by at most 0.06. A target that varies with rotation, and terms quadratic in b, were not examined by the page or by me.

3. **Constants: sound, with limits.**
   - The 0.017 reproduces, and stays between 0.005 and 0.036 when the states vary by 7%.
   - It is **one** weak direction (mainly g1*, g3*, g5), not five undetermined constants. "60 times" is a worst case.
   - Linear theory as a constraint is reasonable but is an assumption: its limits are not those of nonlinear turbulence. In the rapid limit the published form itself grows only for -0.75 to -0.13.

4. **"No reason": earned only as "none found".** No flow was solved, the hybrid was not considered, and the author's own tests 1 to 4, which cost minutes, were not run.

5. **minor.** "SPEC section 4 must be amended first" is out of date: at this commit it already gives stress models the exact Coriolis production.

**Worth keeping:** the symmetry line for g4 and g5; the pipe fraction with A in it, and the equilibrium window, as cheap filters for any rapid term; the row-by-row list of exact terms; the fitting order.

NOT CHECKED: wall terms, the form count per family, the odds, papers. No closed file was opened. Worktree removed.
