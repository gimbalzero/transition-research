JUDGE REPORT  mode=AUDIT  item=reports/turbmom_ops/synthesis_constant_free_closures.md  commit=ba84eb4
VERDICT: NOT UPHELD

The status line says "Each statement carries the scope its judge allowed". That is not true. Reading point 3 contradicts a D83 finding, reading point 1 contradicts itself and is not scoped, point 4 turns a screen-grade reading into a "fact", point 2 leaves out the state-dependent-coefficient limit, and the D82 row claims text that no judge has reviewed. The table numbers are quoted correctly.

FINDINGS (most serious first)
1. Reading 3, "once pressure is treated exactly", contradicts D83_derivation_rev1.md finding 1 ("Pressure is not 'exact, no assumption'… exact given A83.1+A83.2") and required fix 1.
2. Reading 1 overreaches and contradicts itself.
   - The bold sentence states, for "one-point closures" in general, that κ is carried by a coefficient the homogeneous limits do not see. D84 may claim only the formal scaling in F3/F4 (D84_second_opinion.md "MAY CLAIM"; derivations.md:14700-14707). SSG/TCL are undecided and Rotta + IP is paper-level only (D84_derivation_rev3.md "MAY CLAIM"). The synthesis drops both qualifiers.
   - "Not the ones κ depends on" is false for k-ω. κ² = (β/β* − α)√β*/σ (D80 judge, "Checks that passed") depends on α, β and β*, which homogeneous shear does constrain. The same paragraph uses this: S1 gives κ = 0.
   - Second-opinion finding 4 ("'Any condition' fails… Inequalities can intersect at one point… high-Re necessity does not follow") is not reflected.
3. Reading 2 does not follow. Its "would need an exact limit that reaches the κ-carrying coefficient" holds only for constant coefficients. Both D80 judge reports list state-dependent coefficients as "MAY NOT CLAIM", and D84 is constant-coefficient by its title. Goal.md allows coefficients set by the flow's state. The D80 row's "may not" cell also omits this limit.
4. Reading 4 calls a screen-grade D81 reading "the route-independent fact" and gives advice for "any future… route". D81_derivation_rev13.md bars "anything about… the law", and the sketch-lane rule forbids using screen numbers as evidence. D81 is not one of "the four entries" the heading names.
5. The D82 row is beyond the rev2 scope.
   - "S1 (exact)" and "No steady canonical problem fixes any of the five host numbers" come from §12 (derivations.md:13957ff). §12 was written after D82_derivation_rev2.md, whose "MAY CLAIM" is only E82.1-E82.5, the ±24% window and P82r.
   - S1's algebra is judged only as D79 E7 (D79_derivation_rev1.md:52). The synthesis does not cite that. The "five numbers" statement has no judge.
   - "Which committed uniform-shear DNS contradict" is the entry's own reading but appears as a claim.
   - The high-Re limit the judge required (rev2 fix 3; "may not claim… a₁ Re-independent… above Re_τ 4200") is missing.
6. The D84 row is not fully strict.
   - "κ took values 0.29-0.49 (k-ω)" drops "σ* fixed" (rev3) and the second opinion's "under reduced tests" (finding 5: joint W3 on one grid, wall diagnostics on the fine grid only, decay from one integration).
   - "What remains open" lists only limits outside L84. Under the second opinion, whether L84 itself fixes κ is still open, because joint satisfaction was not shown. Second-opinion finding 1 also adds that "non-identification… does not exclude a parameter-free member". Neither point appears.
   - Otherwise the verdict cell reflects the stricter reading.
7. The D80 row's question says "core mixing", which D80_derivation_rev1.md finding 4 rejects (the judged quantity is drag error). Its "may not" cell also omits "a mixing deficit of a stated size" and "other rows or Re".
8. D81 paragraph:
   - "Brought the drag error inside ±3%" leaves out that no value is certified inside by more than U (derivations.md:14686-14687), and "brought" implies cause.
   - The channel row (NO VERDICT, clip defect) is not mentioned.
   - The Sources list omits D81_derivation_rev11-13.md.
9. The D83 row's "collapse… at every oblique wavenumber" is the judge's own paper argument (finding 1), not the "may claim" text. The row should be labelled that way.

Numbers verified against the files: D80 −5.3%, 3750 points, σ ≤ 4; D83 0.6243/0.5643; D84 0.29-0.49 and 0.30-0.50; D81 six values from −2.66 to −1.80 with SD 0.33 (turbmom_d81_k2d.log); a₁ = 0.45; fact 64; the N0 label for the identities (d84 prior-art report, line 4). The 2026-12-18 owner rulings are cited correctly from goal.md:35 and 136-137.

WHAT IT MAY CLAIM: the per-entry table, once fixes 5-9 are applied, as a scoped index of judged claims, with D84 at the second-opinion scope.
WHAT IT MAY NOT CLAIM: any general statement about one-point closures; that pressure was treated exactly; that D81 scatter is a fact about any route; that a constant-free closure "would need" an exact limit (state-dependent coefficients are excluded from every judged scope).

REQUIRED FIXES
1. Reading 3: replace "pressure treated exactly" with "given A83.1 (free gradient part of f)".
2. Reading 1:
   - restrict it to the families and scope D84's second opinion allows;
   - drop or correct "not the ones κ depends on";
   - make the bold lead sentence a hedged reading.
3. Reading 2: state that it covers constant-coefficient closures only, and that state-dependent coefficients are outside every judged scope.
4. Reading 4: label it screen-grade. Remove "fact" and the advice about future routes, or move them out of the reading.
5. D82 row:
   - mark S1 and the "five numbers" statement as unjudged §12 text (S1 judged as D79 E7);
   - mark the DNS comparison as a reading;
   - add the high-Re limit.
6. D84 row and "open" section: add "σ* fixed" and "reduced tests", and add that whether L84 itself fixes κ is open.
7. D80 row: say drag error, not core mixing, and add state-dependent coefficients and other rows/Re to "may not".
8. D81 paragraph: add "uncertified (none inside by more than U)", mention the channel NO VERDICT, and cite the rev11-13 judge files.
9. Remove "Each statement carries the scope its judge allowed" until fixes 1-8 are applied.

NOT CHECKED: I did not run verify_logs, because the synthesis has no scripts of its own; I read the K2d log values directly. I did not check D82_derivation_rev1.md or D84_derivation_rev1/rev2.md beyond their "MAY CLAIM" sections, or the scout charters.
