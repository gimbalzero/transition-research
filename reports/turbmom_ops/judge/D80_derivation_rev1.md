JUDGE REPORT  mode=DERIVATION (re-review)  item=D80 §2, §3  commit=fb073e3
VERDICT: SOUND WITH LIMITS
§2 applies fixes 1-6 faithfully. The §3 log supports (N′) on its grid points. But the §3 wording claims a continuum and says the σ limit is closed, when the best member sits on the new σ edge. The status line does not record that §3 skipped the judge.

FINDINGS (most serious first)
1. The σ limit is moved, not closed (derivations.md §3 result; turbmom_d80_class_scan_sigma.log).
   - The best member, Couette −5.26 and channel +5.26, is at σ 4.0, the new upper edge. It is also on the edges β* 0.05, σ* 0.4 and σ_d 0.25.
   - "Extends to σ ≤ 4" should read "to the grid points σ ∈ {1.6, 2.0, 2.5, 3.0, 4.0}". The test is no more continuous than §0.
   - The §2 statement "whether a larger σ would bring Couette into band is unknown" still holds for σ > 4. §3 does not say so.
2. A frozen report item is only partly delivered. §3 froze "the best Couette error and how it changes with σ". The log prints only:
   - the overall best (−5.26);
   - a mean slope (+0.24 per step, over unequal steps of 0.4, 0.5, 0.5 and 1.0).
   It gives no per-σ best. "Improves only slowly" is therefore supported only by the endpoints (−6.52 at σ 1.3 from the §1 log, −5.26 at σ 4).
3. The judge deviation is undisclosed in the entry.
   - The D80 status line still reads "JUDGED SOUND WITH LIMITS … revision 1 (§2)". It does not mention §3, or that §3 was frozen (5bec0cb) and run (fb073e3) without a judge pass, against lessons.md:168-174.
   - My ruling on the effect: it is procedural only.
     - The freeze at 23:03:43 came 24 s after the judge report was stored, and the run took 1 min 51 s under my verify_logs re-run. The 2 min 07 s gap to fb073e3 fits that. Git cannot prove the scan was not run before the freeze; this limit is the same as for §0.
     - The extension was prompted by my finding 2 (σ moves Couette +0.81 per step). Extrapolating that slope linearly would have put a Couette pass inside 1.6-4.0, so the range was not picked to avoid a pass.
     - The script (16 lines) changes only BOX["s"] and the log path, and reuses the §0 functions, grids, stop test and outcome logic unchanged.
     - The rows are not held out, and no member is selected.
4. Backlog fact 63 (backlog.md:108) says more than the "may claim".
   - Its headline says "core mixing"; the judged quantity is the composite drag error.
   - "Near the wall the closure's ν_t is right in every flow" overstates §0, which says "within about 10%" in the four flows read.
   - Those readings are screen-grade diagnostics of the π-only closure, and I did not judge them. They sit under a "judged" heading without that label.
   - The fact is not updated for §3, which makes it stale but not an overclaim.
5. Two smaller points in §2.
   - Fix 4 says "every channel error … reads about 0.4 point high". That was measured on the π-only member only; my first report made the same extrapolation.
   - Fix 3 says "the only published closure that is a grid point". I said "standard", and I did not check all published closures.
   - The superseded §1 Reading and Limits are not marked inline; only the §2 header says so.
6. The §3 reading otherwise follows from the log.
   - 1875 of 1875 members converged, and 0 are in band.
   - The 20 nearest members agree between grids to 0.01 point.
   - 1762 members fall in the channel bin [4, 6).
   - σ +0.30 / +0.24 per step, same direction.
   - The Couette error ranges from −6.49 to −5.26 over the whole box, so Couette fails on its own at every member, whatever the trade-off.

REQUIRED FIXES
1. In §3, state (N′) on the five σ grid points, and record that the best member is on the σ = 4 edge (and the other three edges), so σ > 4 is unknown.
2. Limit "how it changes with σ" to what the log prints (endpoints and the mean slope over unequal steps), or say the per-σ trend was not reported.
3. Update the status line: say §3 was frozen and run without a judge pass, citing lessons.md:168, and that it is now judged with limits.
4. In fact 63, say drag error and "within about 10%", and label the readings as unjudged diagnostics of the π-only closure.
5. In §2 fix 4, say the 0.4-point bias was measured on the π-only member.

WHAT THE RESULT MAY CLAIM: in class C at κ = 1/√(2π), with the Couette-DNS inner layer, on the 3750 grid points of the §0 box and the §3 box (σ up to 4.0), at channel Re_τ 2000 and Couette Re_τ 1975, no member has both drag errors within ±3%. The best Couette error is −5.3%, at a box corner.

WHAT IT MAY NOT CLAIM: anything for σ > 4 or between grid points, at another κ, or with state-dependent coefficients; a mixing deficit of a stated size; that §3 went through the judge gate before running; anything about other rows or Re.

NOT CHECKED: whether the per-σ trend is monotone (not in the log, and finding it would need new solves). The §0 core and k-flux readings (diagnostic, not part of this item).

Ran: python3 tools/verify_logs.py --jobs 2 validation/turbmom_d80_class_scan_sigma.py, which gave OK in 1 min 51 s. I also read git log and git show for d9bca10, 5bec0cb and fb073e3.
