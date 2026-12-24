JUDGE REPORT  mode=DERIVATION  item=D90  commit=aee8b217
VERDICT: SOUND WITH LIMITS
The shift algebra is right and "no roughness effect is predicted" is honest. But the prediction does not test this form, the cause suggested for the S1 failure is wrong, and D90 does not by itself meet SPEC's entry conditions for a version.

Both scripts reproduce (`verify_logs`: OK, OK). "Own check" means my read-only run on off-row cases. I solved no scored row.

FINDINGS

1. **limits. Exact statements (Q1).**
   - Re-derived and correct, given A135: U_r(y) = U0(y+δ) − U0(δ). With U0 → ln(y)/κ + B0 this gives δ → k_s e^(−κB_s) = k_s/30.2 and l(0) → 0.0133 k_s.
   - E-def and linear stress hold. E-smooth holds, but only as the k_s = 0 identity.
   - Mislabelled: page section 2.2 is headed "no closure", but E-shift, E-rough and E-smooth all need A135. D90 section 5 labels them correctly.
   - E90.2 is not exact in its second half. k_s absorbs the shape in the log intercept, not in l(0). That step needs A135.
   - Own check: l(0)/k_s is 0.0127, 0.0104, 0.0111 and 0.0129 at k_s+ 70, 300, 1000 and 3000. The form is fully rough in ΔU+ long before it is in the length.

2. **limits. Labels and numbers (Q2).**
   - "No new fitted constant" is fair only if quoted in full: one added measured number (8.5), one imported empirical law (Colebrook), and two inputs per case (k_s, zero plane).
   - k_s comes from measured drag, not from geometry. Requirement R9 is not discussed.
   - A136 is called "correct at both ends". At the smooth end it gives ΔU+ = 1.40 at k_s+ 3. Result 39 has 0.18 for sand at k_s+ 1-3. Page section 3 itself argues against the linear term.
   - A136 also enters "fully rough" cases: +0.14 at k_s+ 70 and +0.10 at 100 (log, E3).

3. **limits. Rows (Q3).**
   - True: none of the seven fully rough rows is a blind test. The five pipe rows still test the outer part.
   - "No k_s-only law fits all surfaces" is well supported. By dimensions ΔU+ depends on shape, and Result 49's surfaces differ at similar k_s+.
   - A universal transition law therefore needs shape information. That it cannot be derived is not proved; only "none found" is. I found no missed k_s-only argument.
   - The page says it did not look at the transitional targets. Result 49, read in full, prints the data at grit k_s+ 13 and graphite k_s+ 20, which are rows.

4. **limits. Screen S1 (Q4).**
   - The suggested cause (stress not constant) is mostly wrong. The form's own constant-stress identity already gives a deficit of about δ/(κy) at finite height.

   | Re_τ, k_s+ | S1 result | Identity alone |
   |---|---|---|
   | 330, 22 | −0.175 | −0.146 |
   | 1500, 45 | −0.047 | −0.044 |
   | 750, 150 | −0.144 | −0.149 |

   - So the miss scales with δ/h, not with low Reynolds number as such. It does not refute the form. It does refute "a channel returns the input ΔU+".
   - It depends on the measure. At (330, 22) it is −0.05 at the centre line and −0.27 in bulk velocity. The four grit and graphite rows use the centre line and the two Barros rows use bulk, so 0.175 must not be carried over to them.

5. **decides what P90 may claim. Prediction (Q5).**
   - The number is blind and could fail, but it is not specific to this form. Own check at h/k_s 50 and 25:

   | Method | 50 | 25 |
   |---|---|---|
   | D90 | 1.757 | 2.022 |
   | Two textbook log laws, same κ and intercepts | 1.768 | 2.050 |
   | Smooth rule minus Colebrook ΔU+ | 1.757 | 2.023 |

   - It tests the rule's outer part, zero stress at the velocity maximum, and k_s. D90 does not say that a standard model would probably pass too.
   - The ±1.6% covers B_s only, not A134, A136 or the zero-stress assumption.
   - The frozen script applies a different test: total C_f within at least 5%. In its made-up self-test case, the plain mean of the two symmetric C_f values lands within 3.2% of D90.
   - 2.022 is on the page, not in the frozen entry.

6. **limits. Entry into a version (Q6).** It may be proposed as the rough-wall part, but D90 alone does not meet SPEC section 9.
   - "Entry" asks for a prediction for the rows to be repaired. There is none.
   - No constant may be chosen on a flow outside the calibration list without the owner. 8.5 comes from rough pipes.
   - S1 solved six rough-channel cases. `versions.md` has no line for them.
   - The form is unchecked in a pipe, where five rows lie.

7. **limits, reaches beyond D90. The k_s convention (f7c55b74).** Partly right. I read the open papers and measured the plotted lines.

   | Rows in the row files | Source's fully rough line | Rule's asymptote lies below it by |
   |---|---|---|
   | grit, 2 | ln(0.3 k_s+)/0.40 (Thakkar 2018, text) | 0.45 |
   | graphite, 2 | ln(0.3 k_s+)/0.41 (Busse 2017, fig. 3b, measured) | 0.23 to 0.29 |
   | Barros, 2 | about 8.0 at k_s+ 100 (fig. 3, read by eye; no constant in text) | about 0 |
   | Yang, 2 (`rows.json`) | intercept 8.48 with B 5.2 (eq. 2.9) | 0.19 |

   - "More than 0.3" therefore holds for grit only. These are gaps between asymptotes. The rows are transitional, so they are not row errors.
   - The author misquotes Thakkar 2017. Its eq. 3 prints 0.26 and its eq. 2 prints −3.4. Only its figure 1 uses 0.3.
   - The two meanings are not rivals: 0.3 equals an intercept of 8.5 when the smooth intercept is 5.5. The gap comes from each model's smooth intercept.
   - Every model receives the same ambiguous k_s, and any model built on 8.5 with a smooth intercept below 5.5 is affected. The size differs by model; I computed none.
   - Ruling: this is not an input error. The rows carry the sources' own k_s, and converting it would mean choosing a smooth intercept. It is an unstated input uncertainty, so it belongs in the limit.
   - The sources show its size: the same group gives grit k_s ≈ 1.0 S_z (2017) and 0.87 S_z (2018), 15% apart, or 0.35 in ΔU+ on the fully rough line.
   - Any change to a frozen band is the owner's decision. It should be settled without sight of any model's errors and applied to every column.

8. **decides the blind label. Meyer 1979.** No, a test on it would not be blind.
   - Its text says the rough-wall constants do not differ between one-side and two-side rough channels, and that friction computed with them is the same in both. That is the transfer the frozen script tests.
   - It also says zero stress does not lie at the velocity maximum in any one-side rough channel, which contradicts the rule, and that the rough log slope varies.
   - It can serve as a disclosed quantitative check only. The D90 entry still names Wilkie.

WHAT THE RESULT MAY CLAIM: given k_s, a zero plane and an assumed ΔU+ law, the rule has a defined rough-wall form with correct smooth (k_s = 0) and fully rough intercept limits.
WHAT IT MAY NOT CLAIM: predicted roughness drag; a derived transition; a hydraulically smooth regime; that a finite channel returns the input ΔU+; that P90 supports this form in particular; a blind test on Meyer; novelty.
NOT CHECKED: any scored row or model score; pipe, annulus or Couette forms; Wilkie, Hanjalić, Jiménez, Colebrook and Luchini papers; Meyer's friction values (not opened); the reference models' roughness conditions; the band script's handling of a k_s uncertainty.
