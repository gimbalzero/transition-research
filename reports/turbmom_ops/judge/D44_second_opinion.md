# D44 second opinion

JUDGE REPORT mode=DERIVATION item=D44 commit=b37f7d048f5737c430bf09020f76c66ffa1b6739

**VERDICT: SOUND WITH LIMITS.** The tested R61 responses give a decisive incompatibility in the scanned regime. The alternative front forms are assessed on R61 solution profiles, and this is a diagnostic on known cases.

## Findings

1. **The strong result is the separation of the scanned responses.** In D44 §6b and the oracle JSON, the plane-jet upper bound is (c=1.039), against wall-jet lower bounds of 1.693 and 1.719. Removing the wall jet still leaves the (r=0) mixing layer above 1.039 on all its evaluated grids, including the coarsest (1.068). These are sampled branches with interpolated crossings. Of the 128 combinations, the similarity rows always use g1 and the g2 points are spot checks. The mixing-layer rates do not meet the 2% grid criterion, and the round jet cycles. These gaps leave the scoped negative intact but preclude an all-parameter, all-solution conclusion.
2. **T3 is an inverse comparison along the oracle branch.** `validation/turbmom_d44_groups.py:173` evaluates the proposed groups in the R61 solutions at band edges. An alternative closure may change the profile and the group evaluated on it. The inverted wake interval for G2 shows that endpoints alone need not give the image of the admissible interval. The high-speed-only evaluation also leaves the other mixing-layer front untested. Ledger #57 supports incompatibility of the tested prescriptions on the oracle profiles.
3. **The exact derivative is conditional.** For fixed shape factors and other inputs, (d\ln Y=d\ln\beta+\tfrac12 d\ln S), and (d\ln S=\phi\,d\ln Y) gives E3. A derivative measured along the scan also includes profile changes, so neither the inferred gain nor the logged “direct” secant identifies the partial gain at fixed shape. The wall jet lacks exact similarity. I checked the derivative algebra and the planar/round-jet stress scalings from continuity and momentum. The calibrated R61 constants are carried in, with β inherited from the ZPG fit. The scan variable is no new calibrated constant.
4. **Known cases and post hoc diagnostics.** D44 §7 discloses earlier exposure and scratch runs. T2 ran before its written declaration was committed. Its fixed-shape intervals and point-valued group order support the tied-group conflicts for G4/G5 on (Y_W) in those data estimates. The term comparison supports the stated qualification on #58. There is no frozen predictive number or independent validation.

**What I ran.** Inspected the three scripts, committed logs and arrays, and file history. Checked the binding intervals against the committed oracle array. The pinned replays of the data and groups scripts passed. The full pinned oracle replay is in progress.

**What the result may claim.** On the tested branches and bands, one R61 β fails across the seven rows. The plane jet conflicts with wall-jet spreading and with the zero-ratio mixing layer.

**What the result may not claim.** A class-wide impossibility, a converged round-jet miss, independent validation, or an identified physical cause.

**Not checked.** Other solution branches, the parameter range outside the scans, raw-source re-digitization, or independent solutions of alternate closures. I knew the public Slack summary and had access to the committed revision history. I wrote these findings before reading the first judge's reports.


## Differences from the first judge

The first judge's re-review of `27e3848` also found SOUND WITH LIMITS. I agree on the T1 separation, fixed-shape algebra, and the T2 and #58 limits. My reading of T3 is narrower. For a symmetric flow, an inverse comparison can constrain an alternative within the sampled solution family if the alternative maps onto that family and the admissible branch is covered. It does not establish what a re-solved alternative does in general, especially when treating both mixing-layer fronts. I also distinguish the logged scan secant from the fixed-shape partial derivative in E3. Shape drift precludes interpreting that secant as an independent measurement of the gain.
