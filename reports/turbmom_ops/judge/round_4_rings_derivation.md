# JUDGE REPORT  mode=DERIVATION  item=round_4/mathilde/rings.md  commit=5a51004  (Clemence)

| # | Claim | Verdict | In one line |
|---|---|---|---|
| 1 | Identity; Ring = -1/2 Square | **SOUND WITH LIMITS** | exact for the stated weight; the "not touched" list is too long |
| 2 | True ring weight can't be removed | **SOUND WITH LIMITS** | confirmed by a second route and a short argument; the set of uses was not complete |
| 3 | Invariant volume | **SOUND WITH LIMITS** | exact without viscosity, for carried fields; not for a trio that also bends its stirrer |
| 4 | Sizes | **SOUND WITH LIMITS** | "not one number" and "not small" hold; "rings often add to own losses" has the wrong sign |
| 5 | Closing | **SOUND WITH LIMITS** | right for the first ring order from a Gaussian start; "road closed" and "never" are too wide |

Overall: **SOUND WITH LIMITS.** The negative stands. Own scripts: `a1.py` to `a4.py`, logs beside them.
The author's `rings.py`, `rings3.py`, `rings4.py` reproduce their logs exactly. `rings2.py` was not rerun (3 min 23 s); `a3.py` replaces it.

## 1. Identity
- Rederived: curl(curl(a x b) x c) summed over the three orders is zero (commutators of flows). Own waves, 300 quartets: miss 1.2e-13. Partner sign and square confirmed, 3e-15.
- The identity needs the inner spin to enter *oddly*. With an even spin weight the same sum misses by 2.3 times its largest term.
- The -1/2 also needs the sum over all d, g, and a round field (else the square keeps a part with the outer spin flipped). The page says the second.
- **[limits] First wrong statement (section 2, "Not touched"):** weights with the energy of the inner wave e *are* touched if they are odd in e and in the wave opposite e.
  Call the three channels X, Y, Z, each with its m, so X + Y + Z = 0. Then XY = (Z² - X² - Y²)/2 for **any** dependence on the energies of both inner waves (checked, 1.9e-13).
  Price: the squares then carry a weight that depends on the angle between the two trios. No integral is saved and no number appears.
- MAY: "For weights m_e W, W free of e and even under the swap, Ring = -1/2 Square in a round field."
- MAY NOT: "any weight with the energy of e is out of the rule's reach."
- Known (from knowledge): the wave form is Waleffe's; the ring rule is the textbook Jacobi reduction of a triangle, where 3/2 is half the Casimir of su(3).

## 2. Non-removal
- **Weight:** own expansion gives the same 1920 terms. A different method (Taylor recursion on numbers, exact Gaussian quadrature) agrees to 12 digits at 3 random points. Energy, helicity and equal energies give zero, as they must.
- **Short argument, no measure of length.** Every use of the identity makes only ring terms that are odd in the m of some wave carrying no energy and no test weight.
  228 of the 1920 terms have no such wave, e.g. -8 m2² m3² E2 E3 E4 h0. No combination of uses can produce or cancel them. That alone proves it.
- **Rank test, exact arithmetic,** with all uses at this order and not only those reached from P: rank 193 against the author's 74. P is not in the set. Length left is 0.751, the same number.
- **Was the author's set complete?**
  - All four trios and relabellings: yes (each inner wave, all 24 relabellings).
  - Repeated use: yes, as linear combinations. Both spins: yes, through odd powers of m.
  - Squares that become rings: the same relation read backwards; on a square's paired waves the rule gives squares only.
  - **Missing [limits]:** (a) uses where the third channel's wave length enters through geometry (left: 0.716); (b) the odd-odd conversion of item 1, which reaches 1056 of the 1920 terms (left with (a) and (b): 0.594).
  - With both added, P is still outside: 168 terms are out of reach of every use I know.
- **Controls:** the author's one control is real but small (rank 3). Mine: 200 random uses mixed are found inside; the same plus one out-of-reach term is found outside.
- MAY: "The renaming rule can't turn the first ring sum, for free energies and test weights, into squares. Shown twice."
- MAY NOT: "0.75 of the ring sum is left" (depends on the measure of length and on which uses are allowed); "no fluid identity can do it" (only this rule was tested).
- Known: that rings survive is the known gap between the true equations and Kraichnan's random-coupling model. I know no source for this membership test.

## 3. Invariant
- Volume of three fields carried by one flow: change 4e-15. For that statement, true for all flows and fields, "this is the renaming rule" is right: it is the four-wave identity with one wave as the carrier. It is not all of the symmetry (Kelvin's theorem also needs vorticity to be the carried field).
- The weight formula is right up to a constant factor.
- **[limits]** "never fades, whatever stirs it" needs: no viscosity, a sum over all trios, and fields that are only carried. When the three swirls also bend the stirrer, the trio volume changes by a median 0.79 of the largest single change. So "the fading *is* that difference" holds for the "carried only" column, not for "full action".
- MAY: "Without viscosity the summed volume of three carried fields is constant; the energy hand-down is that volume times a wave-number weight."
- MAY NOT: "A trio average in a turbulent flow doesn't fade."  Known: frozen-in fields keep their determinant (Cauchy, Arnold): textbook.

## 4. Sizes
- Own sampling, much less noise. Rings/squares, one hump: **+0.675 ± 0.052, +0.251 ± 0.006, +0.042 ± 0.003**. Narrow band: **+0.464 ± 0.008, +0.294 ± 0.005, +0.197 ± 0.004**. Long stirrer 10 and 30 times: -0.961 and -0.991, each ± about 0.013. "Not one number" is now firm. The author's values agree within 1.7 of their errors.
- A changing ratio shows no fixed factor for the whole sum. It doesn't by itself show that the rule fails; item 2 does.
- r² growth holds up to r about 0.3 (few draws). At r = 1 the left-over is of order one in every draw I made: 0.26 to 1.33 carried only, 0.73 to 8.6 full action.
- **[limits] Wrong sentence:** "with the full action they often add to them [own losses]". Own parts are negative (fading) in all 108 cases I drew. A left-over of +1.2 to +4.2 then means rings of +2.2 to +5.2 times the own loss, of *opposite* sign: they overcompensate and the hand-down grows. Rings add to losses only below -1, seen at r = 3 only.
- The table hides the sign (-2.6 is printed as 2.6). At r = 3, full action, values run from -300 to +72 over draws; "2.6 to 8.9" isn't a size. "In a real field" should not be read as a real flow: spectra, trio averages and stirrers are made up.
- MAY: "In made-up round fields the ratio varies at least 16-fold, and the left-over is of order one at like sizes."  MAY NOT: anything about a settled flow, or "rings add to own losses".

## 5. Closing
- Right: the rule alone has no energy and no time, so alone it gives no lifetime and no spectrum constant.
- **Too wide:** (i) "can never set a lifetime" and the lab book's "Closed. Getting a number ... from the renaming rule": the rule *together with* the dynamics can still tie lifetimes to each other. The page's own long-stirrer cancelling, one shared lifetime for nine terms, is such a tie. (ii) Only the first ring order from a Gaussian start was tested; a settled flow was not.
- **Too narrow:** it lists as conditions only the rule "as stated"; the result also survives the two uses the author left out.
- Missing conditions: round field without walls, Gaussian start, spectra equal for both spins in the parity argument.
- STRICTEST WORDING: "At the order where rings first enter, from a Gaussian start in a round field with free spectra, the renaming rule doesn't reduce the ring sum to squares, and by itself it supplies no number and no lifetime."
- MAY NOT: "rings are unimportant"; "no closure can get a number with the rule's help"; "the road is closed" without these conditions.
- **Stays open:** the whole ring series; settled or special (power-law) spectra; walls; the rule used with the dynamics or with pressure identities; whether the odd-odd conversion is of any use; computing rings directly.

## Not checked
The Ogura statement (from memory there and here); the wide-band case (too noisy for me too); K-equation term counts beyond the twelve; literature. The worktree head moved during my work; I judged 5a51004.
