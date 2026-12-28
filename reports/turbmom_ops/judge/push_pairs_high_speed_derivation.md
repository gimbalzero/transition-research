JUDGE REPORT  mode=DERIVATION  item=`push/pairs-high-speed/page.md`  commit=262336fa  (Liutgard, 28 December 2026)

# VERDICT: SOUND WITH LIMITS as a conditional scaling plus one small proof. UNSOUND as worded: the escape ("if it drags, slips die"), the cost powers, "B decides"
Tests 0 and B can't run as written; A can once amended. [H] by hand, [K] own program, [R] rerun.

## (a) Section 1
- **Follows [H]:** given V² = A u_tau² ln(h/y) and strong ride, y U' = c1 u_tau/sqrt(ln(h/y)), rise as sqrt(ln). Small partners' sums converge; the no-slip formula is right. Programs replay identically, table matches [R].
- **Kind:** balance scaling; slip per e-fold and "slip follows the mean" guesses; r made up. No part is proof.
- **Direction:** secure if energies stay ~u_tau², structure stays of order one, and the limit problem has a solution with stress. None is shown.
- **[limits]** "Too weak" means falling against itself. c1 is unknown, so it says nothing against experiment.
- **[limits] No slip:** at fixed wall distance the drift is only ln ln. At the bottom (r = 1) the shear falls 7% from 1e3 to 1e5, at mid-layer 19% [R]. Headline 1 omits this.
- **[limits] Swirls uniform along the stream** forget only by spanwise slip. If that doesn't grow, waves with k_x y below u_tau/V keep long memory: a share u_tau/V of waves, exchanging V/u_tau times faster, so they count at leading order.
- Slip near the wall is assumed for the closure, not derived.

## (b) The escape
**By hand.** A steady slip a gives the stress sum_k int dtau i k.a (C G^H - G C^H).
1. C = G R: zero at every height. Ride and linear motion alone keep C = G R; own trios break it.
2. **[decides] Net force is always zero:** trios conserve momentum and v = 0 at both ends. Only stress at a height shows drag.
3. Uniform shear without walls: zero, by reversing all directions. Unevenness in height is needed.
4. **[decides] Sign.** Near the wall c0 a + c1 y a' is constant. If c0 carries momentum *to* the wall, uniform slip is the regular solution and lives on. Slips die only if c0 pushes momentum *away*.
5. Under strong ride c0/c1 = c (u_tau/V)². With W = V²/u_tau² and the dying sign, **dW/dl = A - 2c.** For 2c < A the square root survives; for 2c >= A slips stay bounded and the wall layer is back. So "strong ride pulls C to G R" doesn't settle it; a number does.

**By program** (size 4 net, free-slip planes, gradient 1, viscosity .04, stirring .02, loop closed):

| V/rms | net force | streamwise slip, stress over mixing | spanwise |
|---|---|---|---|
| 0 | 0 | .038 | -.050 |
| .32 | 0 | .025 | -.029 |
| .60 | 0 | .016 | -.016 |

C = G R put in: 1e-16. Opposite signs: one slip dies towards the planes, the other grows; one lifting swirl a wave forces that here.
**Ruling:** the false stress is real, a few per cent of mixing here, and falls with ride. Whether 2c reaches A near a wall is **open**. The power 2 is by hand only; loop closed, V >= 2 didn't settle.

## (c) Section 2
- **Proof: SOUND.** The waves add to zero, so a common ride leaves the trio alone; no leg's averages see it. Shares repeat [R].
- **[limits] Reach:** only rules that see just the legs' own C and G. Rules that also read the long wave's averages, cross averages or paths aren't barred. "Must read who disturbs whom" is one way out, not the only one.
- **"Everything that grows is ride": not right.** "Carrying" is, nearly, as scaling. Slip energy grows in the exact flow too. Without slip at the wall, slip times its own shear sums to ln(L/l), which grows and isn't in the table [H].

## (d) Section 3
- **Not complete.** Missing: the mean as plane average (what counts as mean, what as ride); bare corners as separate from second order.
- **Both named choices bar it as final.** Fixed places are unforced and break an exact demand; "which solution" is an open gap. The first row, "see below", bars it too: independence is false for a ride and for rings.
- **The sentence** is right but not sufficient: an unrelated past, and disturbances built from the same averages, are needed too.

## (e) Section 4
- **[decides] Powers UNSOUND.** "Waves Re²" counts every wave. The record's table needs 14 waves a direction at 180, 22 at 1000, 27 at 5000, and counts 6 / 32 / 175 core hours at 1000 (`push/fast-sum/report.md`). The page's powers give about 900 to 900,000. That count is for another closure and untimed, but the conflict isn't mentioned.
- So the steady rows, and headline 5 where it rests on them, aren't shown. Copies rows agree with their inputs. No count has a program.

## (f) Section 5: needed before a run
**Test 0: not decisive.**
1. Score stress by height against mixing; a net force passes always.
2. The state must be sheared, uneven in height, settled, with more than one lifting swirl a wave.
3. Both slips, with sign, at several V; 2c against A. "Not dragging" has no line, and "small" isn't enough.
4. Controls: C = G R gives zero; a state known to have the stress shows it.
5. "Section 1 stands" is too much: its other guesses remain.

**Test A: fair but narrow** (ride weakens exchange; nothing on walls).
1. **The .7 line sits on the expected answer:** the page's own trio gives p = .80 from 4 to 8, .70 from 2 to 4 [K]. Say so beforehand.
2. A status for "not settled"; mine at V >= 2 weren't, at step .1.
3. A control that must give p = 0: the trio carried whole.
4. Step and last age refined at each V.

**Test B: does not decide.**
1. **"The same waves repeated each octave" has almost no ride:** carrying k by a small p needs k - p in the set, and a few octaves apart it isn't. B could report a false wall layer.
2. At depth 4, y = 2 y_b is mid-depth: K(4) feels the top, and the twin may void the test.
3. This fluid can't have no slip (`log-layer/derivation.md` 5.4), so B is silent on that version.
4. "Must fail" is a must-show. A control that must give a wall layer without a dividing size is missing.

## (g) Words
**May be said**
- "If large swirls keep their slip near the wall, scaling says the pair closure has no 1/distance shear; the speed rise would grow as sqrt(ln Re)."
- "The three legs' own two-time averages can't tell a common ride from three separate ones."
- "Pairs put a false stress on a uniform slip; its net force is zero. Whether it can stop slips near a wall is open."

**May not be said**
- That pairs lack a wall layer, as a finding; "too weak" against experiment.
- That strong ride removes the escape, or that drag of either sign kills slips.
- That everything growing is ride; that no choice-free way exists; Re^3.2 to Re^6; that B decides.

**For the owner:** "At low speed the pair closure is a useful yardstick with known errors; at high speed there is a serious but unproven argument that it loses the wall law, and because it treats being carried along as forgetting, it can't be the final equation as it stands."

**Lab book:** enter as HINT, changed. *Outcome:* "No, if" becomes "by scaling, no, if", with ln ln at fixed wall distance. *Taught* (2): the claim "includes" independent disturbers. (3): "check the stress by height, its sign and size; the net force is always zero".

## Not checked
The limit problem; a real wall; c and A; papers; novelty; `verify_logs.py` (.txt programs, I ran copies). I looked at no stress of the flow, so test A stays blind. One wait passed two minutes and went to the background; its output wasn't opened, nor were long printouts the shell saved. Nothing refused, no closed file opened, repository unchanged. Programs and logs lie beside this file.
