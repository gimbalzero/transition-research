JUDGE REPORT  mode=AUDIT  item=B1D version 1, held rows  commit=19a3702d

I opened only the blind file; its hash matches. Record for both rows: 3c1c5ebed0957497aea4c02e5d836692ac77b25e12cce805f04d523b7968ce4d.

**1. RULING**
- annulus_axial.Cf_i.alpha0.99, v1, main: **unconverged**
- annulus_axial.Cf_o.alpha0.99, v1, main: **unconverged**

I agree with your reading. The shift is not shown to be below a tenth of the limit, and SPEC leaves no other choice.

**2. Sentence: yes, but not yours.** The file does not show whether the two starts agree. Use exactly:

> "Two rows, both walls of the annulus at radius ratio 0.99, count as misses because the correction test gave no number for at least one of their solves. Both starts had an accepted grid pair and no finer-grid label. This is not evidence that the rule misses the measured values there."

**3. Looking for the cause: yes, off-row.** The rows stay as ruled in this score. Any later rescoring needs section 9's route: a fault shown without targets, a judge's ruling, and both scores kept.

**Finding [limits]: the test can fail on a good state.** I solved six off-row annuli, radius ratios 0.96 to 0.995.
- At 0.995, Re 5100, start 1, 400 intervals, the code gives "inf" because its linear solve does not converge.
- The residual there is 4e-16, and my own dense solve gives a correction of 8e-14.
- So my earlier "no false flag" was too broad. This probably explains the two rows, but it is not shown for them.

**NOT CHECKED:** the records, values, and the failing solve on the rows themselves.
