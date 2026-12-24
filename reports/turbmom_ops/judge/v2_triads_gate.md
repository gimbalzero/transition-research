JUDGE REPORT  mode=GATE  item=V2 triads  commit=ab39ab5
VERDICTS: 1. Exact part: SOUND WITH LIMITS. 2. "Not a fair test": UPHELD WITH LIMITS. 3. Proposed test: NOT TESTABLE as written. 4. Value: **it should not be run now.**

The numbers log replays.

**1. Exact claims**
- X1 to X4 and X7 are right. The same operator does act on all three legs, and it needs no new constant.
- **limits.** X5: "zero for a Gaussian field" and "not a function of the stress" are exact. "A functional of the history of Q" is not, because the fourth cumulant K is also unknown. It becomes true only after T1. X6 likewise misses rotation's third route, through K.
- **limits. The list T1 to T3 is incomplete.** Missing:
  - the correlation-response link, which section 2 says the integral uses;
  - stage A's stresses taken from linear theory;
  - the start spectrum;
  - a constant from high-Reynolds inertial-range theory used at Re_λ 32;
  - additive, scalar damping per leg.

  Stationarity is not assumed, which is right.

**2. Published models**
- The conclusion holds on one ground alone: they leave rotation and shear out of the triad memory, and their authors say so.
- **limits. The "cut in directions" is not earned.** `fp29` differs in shear number, constant, Reynolds number and box. It is a frozen FAIL and its b33 is 76% off. "This points at the cut" should go.

**3. The test**
1. **decides. P3's key claim is false.** "No rescaling by a rate can produce this" fails for a plain `-b` term. At R = -1, St 4 it gives +0.062 (11), -0.015 (33) and 0.028 (12). At half the plain-shear rate it meets all of P3, and P2 at that R. P2 at R = -3/2 is met by any fixed multiple of b. Only P1 at R = -1/2 excludes such a term (best possible error about 46%).
2. **decides. The gate cannot see a wrong start spectrum.** My linear-theory b at St 4 changes by at most 0.014 between two very different spectra, while the slow term's size depends on spectrum and energy level. HOM25 and Brethouwer already differ by 55% of Brethouwer's value at R = 0, St 4, against a 35% line.
3. **decides. The gate may void the test.** At R = 0, St 4 my viscous linear theory misses b by 0.043 to 0.047 against 0.05, and that state is compulsory.
4. **limits. The start-field rule is not enough.** By the page's own numbers, 11 to 55% of the start triple products survive at St 4. The rule omits P2, does not define the triple products, and does not vary the spectrum.
5. **limits. Outcomes.** "V0 passes, V1 fails" has no entry. "The triad route is closed" is too strong: a failure closes only this damping, with linear stresses and this start field, at low Reynolds number.
6. **minor.** Reading error (0.002) is harmless. The targets were seen, and this is disclosed.

*A pass would earn:* consistency of one closure with one seen simulation at S k/ε 13 to 18. *A failure would close:* that combination only.

**4. Value**
- The page says a pass gives a tool, not a rule, and that with walls it becomes LRA-T, which is already benched.
- A failure would not change that. `RESTART.md` ties the next mechanism to where version 1's scores miss.
- **Neither outcome changes what version 2 does next for the 1-D flows. Do not run it now.** Keep the page as a record.

MAY CLAIM: the exact structure; that rotation enters the memory without a new constant under T1.
MAY NOT CLAIM: that only the damping is assumed; that P3 discriminates; that a failure closes triads.
NOT CHECKED: the published closures' papers; the paper's own start spectrum (I used the script's, plus one of mine); the cost estimate; whether tensor memory fits `fp29`'s method. My linear runs used one grid. No closed file was opened. Worktree removed.
