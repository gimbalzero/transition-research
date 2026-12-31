# Ada's ladder under a mean flow, settled on paper (Vivienne, 31 December 2026)
Kept, with one number added; written before any run, unjudged. The flow and its steady numbers: [ladder-top/claim.md](../../ladder-top/claim.md). Map boxes 9, 11, 28.

**Checked, right (exact algebra):** energy is kept; step 1; the steady state w_n = w0 l^(-n/3), w0 = 1, M = 2^(2/3). Other steady states with v = 0 deviate as (-2)^n in ln w_n, so they can't end smoothly.

**What the page left open, "is it stable?", can be answered by hand.** Nudge the steady state (F = a = k0 = 1, l = 2, v to 0). With x the nudge of w0 and H(s) x that of w1,

    s^2 + 2 + 2 s H(s) = 0,    H(s) = 4 / (s + 2^(4/3) + 2^(5/3) H(s / 2^(2/3)))        exact for small nudges; H(0) = 2^(-1/3)

because each rung is a copy of the one above, 2^(2/3) times faster. The slowest root is **s = -1.0693 +- 1.3224 i** (search over -6 < Re s < .5: no other).
**So the ladder is stable to small nudges: it swings back with period 4.75 and loses a factor e in .935.** Large nudges aren't covered.

**Prediction:** M, w0, w1 = 1.5874, 1, .7937 within 1% at v = 1e-8; after a small nudge, decay rate 1.0693 and frequency 1.3224 within 2%. Fails: more than 5% off, or it wanders.

**Why I don't build on it.** It stands still, so its drain is one steady solution's; nothing in it could surprise us about a drain that wanders. And its split "push sets strength, drain sets speed" is put in by the top:
with one swirl the stress *is* the strength (a w0^2). In a fluid the stress is only a leaning of many swirls, and how far they lean depends on the mean flow. [The wandering ladder](../wandering-ladder/claim.md) lets them lean, and there the split fails.

---
**Added after the run** (Annika, [result](../wandering-ladder/run/result.md)): agrees; M, w0, w1 to six digits, swing -1.06933 +- 1.32245 i. **Ledger:** T1037, held; nothing to change.
