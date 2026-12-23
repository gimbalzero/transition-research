JUDGE REPORT  mode=GATE  item=V2 rolls  commit=622f407
VERDICT: NOT TESTABLE as written. **DON'T RUN.** The budget and scaling argument are sound; the test's lines are not.

**1. Sign: SOUND, with limits.** Exact for the streamwise-averaged motion in a finite box. Drift and unsteadiness are fine if the average is along the stream first and then in time; averaging in time first erases drifting rolls. Triads are inside W; pressure is zero only at exactly k_x = 0. Real rolls have finite length and can gain v and w through pressure, so W > 0 does not identify their source.

**2. The law: known, not derived.**
- It is the quadratic nonlinear eddy viscosity (Speziale's class) or QCR. The page cites the QCR work but does not say plainly that the form is old.
- Its sign comes from simulations; its constant would be calibrated.
- *S-ROLL:* the page does not address it. By its own formula the new term adds growth on both curved walls. S-ROLL already had growing rolls, and they left the convex error unrepaired.

**3. Scaling obstacle: SOUND** for constant `a` and a long log layer. "The channel's stresses lie above the window": **NOT SHOWN.**
- D81's 0.51 and the QCR scale belong to different forms, with different thresholds (4 against 6.75 in the page's own table).
- I read the committed channel profile at 2000. On the QCR scale the coefficient is 0.53 at y+ 100 but falls to 0.25 at y/h 0.3; the median is **0.32**. K2a found 0.3 quiet in the channel.
- So the law is not dead on paper. But `a` is not constant: it varies twofold across the layer.

**4. D81: SOUND, with limits.** K2a (section 8) grows at 1.257 and 1.251 on two grids without the clipping option. A judge report records 1.2527 from the other solver. Section 10.5 blames the clips on `hz_imp`. This shows *linear growth*; no valid channel amplitude or drag exists. The page's "fitted quadratic law (0.3)" is QCR.

**5. ROLL-W**
- **decides.** R3 depends on the height chosen: the coefficient spans 0.25 to 0.53, against a 10% margin. By the page's own argument, any part of the log layer above threshold grows, so a median is the wrong measure.
- **decides.** R1 does not test the no-go: a threshold set by the outer layer would also be independent of Reynolds number.
- **limits.** The wavenumber range is not given. K2a's scan ended at 30, and D81's channel peak was already at 20 at Re_tau 2000.
- **limits.** The thresholds depend on D81's chosen host model.
- *Null:* an eddy viscosity fails, as it should.
- *Right question?* Only as an exclusion. Growth says nothing about drag, and real channels do have weak large motions.
- **It covers no Couette-Poiseuille flow, which is 18 of the 24 rows.**
- Known already, screen-grade: QCR at 0.3 gives Couette about -3.8% (base -11.5%).

**6. SPEC section 2.** By the letter yes, if the truncated equations *are* the rule. No, if they stand for a tensor law, whose full solution has harmonics; that also conflicts with R11. Setting the amplitude by neutral stability is a second assumption, not counted, of a kind that failed before. It needs a ruling.

**NOT CHECKED:** the cited papers, D81's "14 chosen", the threshold for either form. Worktree removed.
