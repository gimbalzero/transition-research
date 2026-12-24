JUDGE REPORT  mode=AUDIT  item=annulus limits  commit=89aaa3f
(HEAD moved to ed56334 while I worked. Only versions.md and roster.md differ.)

**VERDICT: UPHELD WITH LIMITS.** All twelve limits are what section 5 gives as frozen. None must change, so no column is rescored. One row, inner α 0.5, rests on an undocumented omission from the closed source list. Channel spread may not set any of these limits.

**Per row**

| Row | Limit | Set by | Ruling |
|---|---|---|---|
| α 0.0244, 0.0476, both walls | 1% | floor | stands; no second source held |
| α 0.111 inner | 1% | floor | stands; accuracy unconfirmed |
| α 0.111 outer | 4.97% | b, Wang | stands |
| α 0.2, both walls | 1% | floor | stands |
| α 0.5 inner | 1% | floor | stands on the closed list; about 1.56% if Zhao is admitted |
| α 0.5 outer | 1% | floor | stands either way (0.91%, or 0.80% with Zhao) |
| α 0.99 inner, outer | 1.69%, 1.46% | b, Wang's channel case | stands |

**FINDINGS**

1. **decides.** The limits reproduce. `verify_logs.py` on `validation/turbmom_b1d_bands.py` gives OK, and my recomputation agrees. Part a is empty ("no uncertainty of C_f is stated", `rows.json`) and part c has no route (table only).

2. **decides.** Wang's interpolation is correctly rejected at inner 0.111, 0.2 and 0.5 and at outer 0.2. Its errors are 4.04, 11.2, 2.99 and 1.44%, against a 1% limit. In ln α alone, outer 0.2 would pass with a 3.35% difference. The text tests both variables, so it fails.

3. **limits.** Zhao, Wang & Lyu (arXiv:2601.04590) is held only in the docstring of `validation/turbmom_annulus.py`.
   - It gives η 1, 0.5, 0.333 and 0.0909 at R_b 6000. It is by Wang's group and solver.
   - I found no mention of it in `b1d/` or `judge/` markdown, so its omission is unexplained.
   - Pooled with Wang, η 0.5 is bracketed in R_b (4900 to 6000). Inner α 0.5 then differs by +1.56%, with about ±0.55% from Wang's rounding.
   - Wang's case 2 alone, carried by exponents −0.25 to −0.357, gives +1.6 to +1.9%. It is excluded only for being 2.2% away in R_b, against the 2% rule.
   - No other limit would change: outer 0.111 gives 5.00%, and the 0.2 rows are still rejected.
   - Section 5 does not say whether two papers from one group pool as one source. Admitting Zhao is an amendment, not a correction. It would not be blind and would rescore every model's column.

4. **limits.** At η 0.1, Wang differs from the row source by +5.6% (inner) and +5.2% (outer).
   - Zhao at η 0.0909 confirms the outer wall (+4.9 to +5.6%) but not the inner (+1.1 to +2.6%).
   - The 1% inner limit at 0.111 is therefore doubtful, and the group is not consistent with itself there. SPEC section 13 discloses the Wang contradiction, not the Zhao figure.

5. **decides.** Channel spread is not admissible under section 5.
   - A reference must be within 2% in both α and R_b, or its cases must span both. Lee & Moser's lowest case is at R_b 5714, 14.5% above the row. A channel-only source spans no radius ratio.
   - Wang's η = 1 case meets the 2% test and already sets both 0.99 limits.
   - Precedent agrees. The open-channel 0.3% limits are called "probably too tight" on other simulations' evidence, and the rotating pipe at N 0 is marginal. Both are recorded in section 13 with limits unchanged.

6. **limits.** The channel spread is real but smaller than 3% is certain to be. C_f × 10³ at R_b 4990, exponent −0.25:

   | Source | C_f × 10³ |
   |---|---|
   | Wang | 8.18 |
   | Zhao | 8.22 |
   | Bernardini | 8.31 |
   | Lee & Moser | 8.40 |
   | Hoyas & Jiménez | 8.43 |
   | Row source, α 0.99 | 8.30 / 8.29 |

   - Lee & Moser minus Wang is 2.8%. Wang's rounding is ±0.64%. Exponents −0.22 to −0.357 give 2.3 to 4.5%, and the worst rounding leaves about 1.7%.
   - Carried only 5% in R_b, Zhao is still 2.2% below Lee & Moser. The extrapolation therefore does not create the gap.
   - The Wang/Zhao group is low and the row source sits mid-range. At α 0.99 Wang is below the row source, but at η 0.1 above it. The channel offset therefore does not carry over to the annuli.
   - Counted anyway, the channels would give about 1.6% (inner) and 1.7% (outer) at α 0.99, against 1.69% and 1.46%.

7. **minor.** The 0.99 limits carry a channel with the η = 0.1 exponents. The Wang–Zhao channel pair (−0.22) gives 1.45% and 1.33%. Integer Re_τ alone moves the inner limit between 1.06 and 2.32%.

8. **minor.** The own-source error test checks radius ratio only. The row source has one R_b per ratio.

**MAY CLAIM:** the limits follow the frozen rule.
**MAY NOT CLAIM:** that 1% is the measured accuracy of the nine floor rows, or that channel spread shows the annulus limits too tight.

**WHAT WOULD DECIDE THE OPEN POINTS:** for inner 0.5, a judged ruling on admitting and pooling Zhao, with its table read at source. For inner 0.111, an independent annulus near that ratio and R_b.

**NOT CHECKED**
- No paper was read. The Orlandi, Wang and Zhao values are the repository's transcriptions.
- The row source's domain length, averaging time and grid are in no committed file I found. In the channel limit I saw only its table: inner C_f scatters 0.4% over α 0.976 to 0.990.
- Iwamoto's bulk Reynolds number and C_f are not in the files I searched. The README gives only Re_τ 150.5, so I left it out.
- I ran no web search for other annulus data. `bands_notes.md` names Chung et al. 2002 as unread and at other Re.

**Blindness:** a permitted grep of SPEC.md showed me one S-A error, inner α 0.99 (−0.86%, line 337). It played no part in the ruling. I opened no scores file.

Harriet
