# Version 2, fifth form: small swirls in weak shear

Paper test, screen-grade, 2026-12-24. Script: `validation/turbmom_v2_weak_shear.py`. No channel run is started (owner: more paper tests first).

**Judged UNSOUND as a test that the form fails; the arithmetic is sound** ([report](../judge/version2_weak_shear_audit.md)). **Withdrawn:** the first version of this page said
"about three times too much momentum at small sizes" and "wrong sign". Neither follows.

**What may be said (the judge's words):** "Without walls and viscosity, in an endless range of sizes, the fifth form has one steady first-order solution proportional to
k^(-13/3), with A = -0.223 and B = +0.352. These differ from values measured in short ranges. The equation also has an unforced solution that falls off more slowly
(exponent -11/3 - 0.584), so these numbers don't describe a finite range, and the comparison decides nothing about the form."

**What was wrong**
1. *Unlike things were compared.* The measured A and B come from ranges of sizes only 4 to 5 wide. Their authors say not to compare them with an endless range, and their own
   theory misses both demands there too. That warning was already in [v2_round_pieces.md](v2_round_pieces.md) and was overlooked.
2. *A second solution was left out.* Lopsidedness handed down from the large swirls fades more slowly than the part the shear makes, so it wins at small sizes.
3. *Assumptions not stated:* no viscosity, an endless range at both ends, steady, no unforced part.
4. The demands came in the same commit as the result, so that they weren't changed can't be checked. From now on they are pushed first.

**Not a pass either.** In short ranges the judge finds B of about -0.43 to -0.60, the measured sign, but after seeing the data and with a crude lower edge. A and the momentum
depend on the large swirls.

**Open.** In the judge's wide ranges the momentum falls with k and changes sign. Not compared with data yet. A fair test needs a finite range with its large swirls stated beforehand.

The script's "FAILS" lines are the author's demands as written; they are no verdict on the form.
