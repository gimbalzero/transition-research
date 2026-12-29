JUDGE REPORT  mode=DERIVATION  item=`push/rival-square/page.md` (rival 12)  commit=7f74bf2b  (Eadgyth, 29 December 2026)

# VERDICT: SOUND WITH LIMITS. No equation; F1's failure is real
UNSOUND as worded: "no such rule ends a foursome's memory", "never finite, for every M", "a pure number comes with them", "fixed only at the edge, where <q²> = 0".
[H] by hand, [K] own program, [L] their log.

## (a) Statement C
- **Proof right for a finite net [H].** The linear part of k_(M+1) is forced to zero. The rest is the exact operator cut off, antisymmetric there.
- **Premises.** Smoothness isn't physics. "Any axes" is fair only for a rule blind to couplings; in a fluid, wave numbers and walls *are* the couplings. Without it, u -> -u still pairs the rates, +s and -s. Shear isn't covered.
- **[decides] Only near equal energies.** A driven state has trios, and there terms like T R^-1 k_4 act on foursomes. Judged counterexample (`judge/push_rings_derivation.md`, claim 4): smooth, energy kept, no loss, seven of eight rates negative. Not mentioned.
- **[decides] Many swirls.** Imaginary rates don't mean lasting memory; the exact motion has them too. Own nets [K]:

| cut at 4, nets of | 7 | 9 | 13 |
|---|---|---|---|
| trio memory left, ages 25 to 50 (energies held) | .23 | .03 | .016 |

  Exchange still goes to zero there; at M = 5 it is endless and a lasting part stays (.36, .51 for 7, 9).
- **"Never finite, for every M" fails for endless nets.** Ring of N swirls, trios (i, i+1, i+3), M = 3, energies free: if N grows before the loss vanishes, exchange per push stays finite: .147 [H], .149 at N = 20001, e = .001 [K, couplings in `p3`].
- **Draw tests.** They follow energies, not foursomes, and don't tell the cut at 5 from the truth.
- *Excluded:* only the third sentence in (h). *Not excluded:* driven states, mixing, couplings, two times, moving memories, displacement.
- **Record:** paired rates (judged), zero or endless for a cut ladder (lab book, 25 December). New: the linear part must vanish, for any M.

## (b) The number lam
- Odd and unscaled, so not continuous at zero coupling: right [H].
- **[decides] "Free" is argued.** The listed demands don't see lam; that none can isn't shown.
- **Missed:** the next weak order fixes the foursome's loss from fives near equal energies, c² V'N5^-1 V, coefficient one [H]. It sets X where losses rule, not where couplings rule, unless a form ties the two.
- ".67 to 1.56" belongs to another form's ratio, in a random-coupling system that isn't the fluid.

## (c) Statement A, (6), (7), F1
- (6), (7), 2.35 (equal pushers): right [H]. Own F1, z = .5, 1, 2, 2.3: .74992, .52354, .13178, .019017; none alive at 2.5; plain set .9999 [K]. (6) also holds for three slaved swirls with two pairs each; not if a slaved swirl itself pushes [K].
- **[limits] A is shown for one number.** For matrices the balance tests the rule only on beta.
- **[limits] F1 was already dead,** judged on 26 December, with positive energies proved only for fed swirls. Page and brief don't say so. New: the starving.

## (d) Statement B
- **Right [H].** The sixth average bounds the step's rest, and the cut handles the seventh and eighth.
- *Left out:* the mean must stay zero; the possible set isn't closed (rare strong events).
- **[limits] In practice a condition, no form.** Whether such a rule exists for many swirls is open (page, section 9), so "cheap" is too strong.
- **[limits] Edge.** Fives are free inside: right. But for three or more swirls the edge has points with no such q: some positive quartics aren't sums of squares (Hilbert) [H].

## (e) (8)
Two terms, two-value and slaved values: right [H]. Three slaved nets repeat (0, .670, 4.940) [K]. Shown: wrong fives there. Not shown: that averages then go impossible.

## (f) Checks
- 1 passes [L]; 3 decides; 2 tests energies only, not possible averages. **Not told:** F1 also gives more than twice the plain value for 15, 21, 21 unstirred swirls [their log].
- Check 1's control reaches power 3.86 for trio 0, over its line of 3.5; not told.
- Other misses: disclosed fairly. Sections 1 to 6 are unchanged since 289fcf2a (not "289fcf20").

## (g) Choices, novelty
- *Missing from the table:* smoothness, any axes, zero means, equal energies as reference, a sixth average.
- *Old:* F1, Nagumo, zero or endless. *New to our record, as far as I read:* (6), (7), A, (8)'s counterexamples.
- **Two separate demands: yes.** That they exclude each other isn't shown.

## (h) Wording
**May be said**
- "F1 starves slaved swirls: .52 of the right energy at equal damping, none beyond 2.35 times (equal pushers)."
- "Fives taken from a real law keep averages possible, with shear; no such rule is known for many swirls."
- "In a finite net without loss or shear, a smooth rule on one-time averages that doesn't see the couplings gives no decay to equal energies."

**May not:** "one-time averages can't end a foursome's memory"; "zero or endless" for a fluid; "lam is free".

**For the owner:** "Keeping energies positive with a square starves some swirls, so that form is out. How a group of four swirls forgets is still open: this closes one narrow way only."

**Lab book.** *Reasoning:* add "finite net, no shear"; not "lam free" but "not fixed by the demands listed". *Outcome:* "The foursome's end: not near equal energies, by smooth rules blind to couplings; else open (judge)"; "F1 was already dead". *Taught, add:* "imaginary rates aren't lasting memory: many swirls can mix".

## Not checked
Checks 1, 2, 6 and draws rerun (logs only); F4; section 5; Junk; literature; M above 5; endless nets above M = 3; `verify_logs.py` can't take .txt. Nothing refused, no closed file opened. Programs beside this.
