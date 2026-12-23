> **Coordinator's ruling, 2026-12-23 (note by Maya).** A law, form, control or "law minus its idea" column without a pipe term, run as a pipe at Re_tau 181, 550 or 1000, *was* the channel there: equations count, not names. For every such form on this card the smooth-channel rows near those numbers and their open-channel twins are calibration rows, for good. A term that is present but changes nothing doesn't count as a pipe term. A length chosen while looking at pipe data at those numbers gives the channel the same answer, so the channel there is no independent test of it.

# Card: passengers and residents

GROWER REPORT  idea=passengers-and-residents  commit=see the branch `claude/idea-round-1-r2-passengers`
By Leila (transport and queueing). Screen-grade throughout. Numbers come from `passengers_and_residents.py` beside this card.

## 1. The core, and what had to change in its wording

A wall under a mean pressure gradient sends out spanwise vorticity without pause; in a channel the same amount P
crosses every height and is destroyed in the core. A layer with such through-traffic is in another state than one with
the same local stress and none. The traffic gets in the way of whatever holds the resident vorticity against the wall,
so less turbulent stress is built and the shear rises.

**The colours objection, met head-on.** The fluid cannot tell a passenger from a resident, so no colour can appear in a
law, and none does below. What the fluid can tell is the through-current itself. The mean momentum equation gives, at
every height, viscous leak `-dS/dy` = turbulent carriage inward `B = d(-uv)/dy` **plus** `P`. At the wall `B` is zero,
so `P = -S'(0) = -U''(0)` (wall units). This is a property of the sum: the curvature of the mean profile at the wall.
It needs no pressure and no observer's clock. "Passengers" is the reading of that number, not an extra field.
The split by origin is then a picture, and this card does not rest on it.

**Common assumption replaced.** Wall layers with the same wall stress and viscosity are alike. Here they are alike only
if they also have the same **fare**: the dimensionless wall emission `P nu^2 / u_tau^3`.

**Everyday picture.** A platform with people waiting. A through-stream of passengers does no harm while it is thin. Past
a certain density those waiting can no longer keep their places, and the harm grows faster than the stream.

## 2. The complete law handed in (form F1)

Wall units of the nearest wall. `h` = channel half height, pipe radius, or boundary-layer thickness.

```
S + l^2 S^2 = tau(y)                       S = dU+/dy+, tau = total stress from the momentum equation
l  = w / (1 + (w/(0.12 h))^4)^(1/4) * exp(-rho^(3/2))
w  = 0.40 y (1 - exp(-y/A))
rho = T * chi * max(0, P)                  the load
P  = -nu^2 U''(0) / u_tau^3                wall emission: channel 1/Re_tau, pipe 2/Re_tau, flat plate 0
chi = mean vortex-line length of a passenger over its length at birth: flat walls 1, pipe 2/3
```

For a plane channel `rho = T/Re_tau`; for a pipe `rho = 4T/(3 Re_tau)`; for a plate without pressure gradient `rho = 0`
and the law is the plain van Driest layer with an outer cap.

**Numbers.**

| number | value | status |
|---|---|---|
| A | 26.20 (bracket 25.5 to 27) | the one constant, set on U_b of the channel at 5186 |
| T | 52 (bracket 46 to 58) | **assumed, but read from data**: from the length shortening of channels 109 and 150 in the packet (53 and 51). Counts as a second constant |
| power 3/2 | | **assumed, read from data**: the shortening of the four free pipes falls as Re_tau^-1.37 to -1.51 |
| chi = 2/3 (pipe) | | ring rule (a shrinking inviscid vortex ring loses vorticity as its radius), averaged over the cross-section. **Chosen after** I saw that the pipe needs about 1.3 times the channel's load, not blind |
| 0.40, 0.12 | | assumed (usual mixing-length values) |

So the honest count is **one fitted, two read from the calibration pipe and low-Re channel, one chosen after sight**.
Channel and pipe are on the calibration list, the plate and Couette are not touched by T or the power.

## 3. What the data say first

`-ln(l / l at 5186)`, mean over y+ 5 to 40, from the free files:

| pipe Re_tau | 181 | 361 | 550 | 1000 |
|---|---|---|---|---|
| shortening | 0.233 | 0.082 | 0.046 | 0.020 |
| at y+ 5 / 40 | 0.26 / 0.23 | 0.11 / 0.081 | 0.072 / 0.039 | 0.040 / 0.014 |

Channel 109 and 150 (packet): 0.34, 0.20. The flat plates give +0.008 (252) and -0.013 (359): nothing.

**The second hard point: the traffic goes as 1/Re_tau and the effect falls faster.** True, and it is a property of the
data: the shortening falls about as Re^-1.45 at every step. It is not explained by the stress fall being subtracted from
a linear effect: the linear form F7 gives a rise of 0.016 at pipe 1000 (seen 0.003) and 0.096 at channel 109 (seen
0.140). So the effect has to be superlinear in the load. A queue offers this (waiting grows faster than arrivals), but
**I have no derivation of the power 3/2**. Textbook queues fail: Little's law with the waiting line only, rho^2/(1-rho),
is too steep (F4); one server, ln(1-rho), too flat (F5).

## 4. Forms and results

`Rise` = mean ln(S / S of the same law at 5186), y+ 10 to 40. Seen: ch109 +0.140, ch150 +0.073, pipe181 +0.117,
pipe361 +0.031, pipe550 +0.014, pipe1000 +0.003.

| form | what is built | ch109 | ch150 | p181 | p361 | p550 | p1000 | pipe U_b error % (181/361/550/1000) |
|---|---|---|---|---|---|---|---|---|
| F0 | load off | -0.110 | -0.088 | -0.074 | -0.036 | -0.023 | -0.011 | -8.5 / -3.6 / -2.5 / -2.1 |
| **F1** | length times exp(-rho^1.5) | +0.169 | +0.088 | +0.130 | +0.037 | +0.016 | +0.004 | +1.9 / +0.6 / -0.2 / -1.1 |
| **F3** | damping length A exp(1.5 rho^1.5) | +0.148 | +0.076 | +0.121 | +0.031 | +0.012 | +0.003 | +1.5 / -0.0 / -0.7 / -1.4 |
| **F8** | length times exp(-(11.25 p + 2756 p^2)), p = chi P | +0.173 | +0.081 | +0.125 | +0.031 | +0.014 | +0.004 | +1.5 / +0.2 / -0.4 / -1.1 |

F1's table entries rest on T read from ch109 and ch150, so those two columns are not tests. The pipe columns test chi only
loosely, since chi and the power were picked with pipe numbers in view. Read the whole table as **a calibration that
closes**, not as predictions passed. Over T = 46 to 58, F1 gives ch109 0.12 to 0.22 and p181 0.096 to 0.165.

**F1, F3, F8 are three writings of one load.** F3 is the closest to the seed (herding starts farther from the wall). It gives
the fall of the shortening with height at pipe 550 (formula: 0.061 at y+ 5 to 0.029 at 40; seen 0.072 to 0.039), but
at pipe 181 it falls from 0.33 to 0.18 where the data are flat (0.26 to 0.23). F1 is flat at both, right at 181 and wrong
at 550. **No form has both.** F1 is handed in because it carries one chosen number fewer than F3.

**F8** is F1 without the power: two numbers in place of T and 3/2, read per 1/R from the four pipe shortenings (15 and
4900, written above per chi P). Channel 109 is then free of its reading: +0.173 against +0.140.

**Friction.** At 5186 U_b is set. Pipes, table above (F1 within 1.9%). The law's S at y+ 10 to 40 stands 3.8% above the
simulation at 5186 already, the van Driest shape; all rises are taken against the law itself. Channel 109 and 150
friction is not compared: the external database refused the request (403), so only the packet's ratios were used.
**Plate:** local check with the file's stress: rise -0.013 (seen -0.008) at 252, -0.007 (seen -0.021) at 359. No
boundary-layer march was done, so plate friction is not solved.

**A, the hump at y+ 80:** no form gives it. l/y rises monotonically to its far value. Also no excess over kappa y at
y+ 60 to 100 (condition 15). This card explains B only.

**Pipe against channel at equal stress.** Same tau(y); the pipe's load is 4/3 the channel's, so its effect is (4/3)^1.5
= 1.54 times. At Re_tau 150 the pipe's length is then 11% shorter. The packet's 4 to 8% is near 181, where I may not
evaluate a channel; the two are not directly comparable, and F1 may be on the large side.
At equal pressure gradient (pipe radius twice the channel's half height) the pipe's load is (2/3)^1.5 = 0.54 times the
channel's effect: the pipe rises less, as seen.
With chi = 1 (every passenger counts fully in the pipe) the effect would be 2.8 times the channel's: far too large.
With the stress slope alone in place of P, pipe equals channel: too small. The answer lies between, and the ring rule is
my assumption for where.

## 5. Exact limits (each form F1, F3, F8 unless said)

- **Wall:** w goes as y^2, so -uv = l^2 S^2 goes as y^4 (computed: 2.33e-16 at y 0.001, 2.33e-12 at 0.01). At least y^3.
- **No load** (P = 0: Couette, plate, core-driven flow): the load factor is exactly 1. No low-Re fall in Couette
  (condition 16) from this term. The outer cap can still act in a thin layer.
- **Wall stress zero.** With the pressure rising along the wall (separation), P < 0, the load is zero, nothing blows up
  and the law falls back to its base, which itself needs a velocity scale (local stress; not built). With P > 0 and u_tau
  falling (strong acceleration) the load grows without bound and l goes to 0: **the layer relaminarises**. At rho = 1 that
  is p+ = 1/T = 0.019 on a flat wall, Re_tau about 52 in a channel and 69 in a pipe. Onset numbers of that order are
  quoted for accelerated layers (from memory, not checked, no data opened).
- **No viscosity** (nu to 0 at fixed flow): P to 0, rho to 0: the fare is a finite-Re effect. Low Re: rho large, l to 0,
  laminar (R5).
- **Far from any wall:** there is no emission and no passenger; the term is absent. It is a wall term and says nothing
  about free flows.
- **Change of frame:** U''(0) is unchanged by adding a velocity, by acceleration (observer's) and by steady rotation,
  which adds a uniform vorticity with no gradient. So R1, R2 hold; a rotating flow differs only through its own u_tau at
  each wall.
- **Curved wall:** the emission is the wall-normal flux of vorticity, `nu (1/r) d(r omega)/dr` on a cylinder, which
  contains the curvature. chi is the mean stretch of a vortex line from birth: below 1 where lines shorten going out
  (inside a pipe), above 1 where they lengthen (outside a rod).
- **Two walls with unequal stress:** each wall has its own P_i and u_tau_i, a point uses the wall nearest to it. The wall
  that emits pays; the wall that takes in (P < 0) has no load. In a turning channel both walls emit the same vorticity
  but the one with the smaller u_tau has the larger dimensionless fare: the suppressed side is damped a second time.
- **Turning frame:** otherwise silent; rotation must act through a term this card does not have.
- **Jet:** no wall, no load, no change to whatever free-shear law is used.
- **2-D, 3-D:** P is replaced by the wall value of `-nu^2 d2u_t/dn2 . t / u_tau^3`, with t the direction of wall shear,
  taken from the nearest wall point. This makes the law non-local in a geometric way (R10, R11 to be shown).
- **Rotating homogeneous shear, decay:** nothing; no wall.

## 6. The surprising prediction

Two channels at Re_tau 140, same viscosity, same wall stress, both driven by a body force instead of a pressure drop:

1. **Core-driven:** no force within h/2 of the wall, uniform force beyond. The stress is 1 out to h/2. The wall emits no
   net vorticity. Prediction: **rise at y+ 10 to 40 of +0.016 +/- 0.02**, against **+0.095 +/- 0.03** for the ordinary
   channel at 140. The wall layer looks like the one at high Re_tau, although Re_tau is 140.
2. **Wall-driven:** all force within h/2 of the wall (twice the density), none beyond. Emission doubles. Prediction:
   **rise +0.29, range 0.20 to 0.41** (T bracket, F1/F3/F8 at T = 52 give 0.28 to 0.34).

A picture that reads the room (h, Re_tau, depth of fluid above) gives the two nearly the ordinary channel's rise. A
local-stress length with fixed damping (F0) gives +0.016 and **-0.24**. The cost is two short simulations.
Damping rules that already depend on the wall pressure gradient (below) would share the signs; only the size separates.

## 7. Nearest published ideas

- **Van Driest damping with a pressure-gradient correction** (Cebeci and Smith; A+ grows in accelerated layers) and
  **Huffman and Bradshaw (1972)**, a note on the Karman constant at low Reynolds number, whose abstract (seen only as a
  search summary) says the viscous sublayer responds more to stress gradient or wall curvature than the rest of the inner
  layer. **Patel and Head (1969)** on low-Re pipe and channel flow. F3 is of this family. What differs: the argument is
  the wall emission (which separates pipe from stress slope), a geometric weight chi, and a superlinear power. The first
  two are small differences and may already be published: a prior-art check is needed before any claim of novelty.
- Lighthill and Morton on vorticity born at walls; Huggins and Eyink on the cross-stream vorticity current.

## 8. What would kill what

- **F1:** the core-driven channel shows a rise above +0.05, or the wall-driven one below +0.15; a low-Re flow whose
  shortening varies across y+ 5 to 40 by a factor of two (pipe 550 already varies by 1.8: a weak point now).
- **F3:** the shortening at Re_tau near 180 shown flat in height to better than its predicted 0.33-to-0.18 fall
  (the pipe file already suggests it).
- **F8:** any converged flow with P between 0.0015 and 0.006 whose shortening is off a P + b P^2 by more than 0.03.
- **The core:** a simulation in which the wall emission is changed at fixed wall stress and viscosity (body force, as
  above) and the near-wall length does not move; or two flows with equal P, geometry and u_tau with clearly different
  shortening. A low-Re rise in any wall flow with zero emission (Couette at constant stress) also counts.

## 9. Every form tried (count: 9, plus 2 variants)

| form | idea | fate |
|---|---|---|
| Fa (on paper) | passengers take a fixed share out of the carriage: -uv = -uv0 - c P y | dropped before solving: the extra shear grows with y, the rise is nearly even over y+ 10 to 40 |
| F2 | passengers as a stock n with its own diffusivity nu + l^2 abs(S); extra shear S = residents + n | dropped: the diffusivity vanishes at the centre and the stock runs away (U_b 35 against 24 at 5186) |
| F2b | same, diffusivity nu + l u_tau; no constant | dropped as built: adds about 3 wall units to U_b at every Re (pipes +16 to +23%), rise at pipe 1000 +0.115. Which assumption failed: that the stock stands **on top of** an unchanged resident layer. The core's "vorticity in transit is itself extra shear" (from two of the four seeds) does not survive in this writing |
| F1 | load times length | handed in |
| F3 | load lengthens damping | kept beside |
| F4 | Little's law, waiting line rho^2/(1-rho) | dropped: too steep (p361 +0.004, p1000 -0.007); wall-driven case +1.1 |
| F5 | one server, length times (1-rho) | dropped: too flat (p1000 +0.043, U_b +13% at 181) |
| F6 | load from the **local** stress, rho / tau^1.5 | dropped: ch109 +0.41. The fare is paid at the wall, not height by height |
| F7 | linear in load, damping length | dropped: p1000 +0.016 and ch109 +0.096 |
| F8 | two-number polynomial load, no power | kept beside |
| F0 | no load | control |

T = 46 and 58 are bracket runs, not forms.

## 10. Questions

**For the librarian.**
1. Has a low-Re term using the wall's pressure gradient or the wall value of U'' been tried, in which form, and what was
   measured on channel against pipe and on the plate?
2. Has a ring or vortex-stretching weight been used to separate pipe from channel before?
3. Has any body-force-driven channel (force not uniform) been run or cited?
4. Is there an earlier result on how the low-Re shortening varies with height in different flows?

**To colleagues.**
- Mateo (lent from above): your cause reads the outer flow. The core-driven channel separates us; what do you predict?
- Noemi (deductible): a power above 1 is what a lot-size distribution could give. Can yours derive 3/2?
- Kwame (rest places): a resting share that grows as rho^1.5 would fit F1 as it stands. Does your patchwork give a power?
- Astrid (power ration): does your ration change between the core-driven and the ordinary channel?
- Maya: the packet's facts invite a fit of the rise. The thing that scales cleanly is the length shortening; I would give
  all six of us that table.

**Missing, so this is not finished:** a derivation of the power and of T; a prior-art check; a boundary-layer march for
plate friction and an accelerated-layer march; the hump.

## 11. Files read, counts, slips

**Read:** the grower task and packet; `chooser.md` sections 1 to 5 (opened whole by mistake, see below); seeds as named
(seed 4 of invented_nothing, 3 of measurements, 2 of assumption_breaker, 1 of insurance);
`.claude/agents/turbmom-grower.md`; `ideas/round_1/datapack.txt` (first 80 lines); `tools/b1d_row_guard.py`; the free
simulation files (channel 5186, pipes 181 to 1000, plates 252 and 359) and the pipe README. One web search (published
damping rules; no project name, no closed-flow result seen beyond titles).

**Solves:** several hundred 1-D algebraic solves; the committed script makes 214. The second, independent code
(adaptive quadrature against a fine grid) agreed on F1 and F3 to 0.001 in rise. Total not counted exactly.

**Slips and exposures.**
- The first listing showed the whole of `chooser.md`, including the other five picks' cores and the bank, though only
  sections 3 and 4 for my pick were open to me. I used none of it beyond addressing colleagues about their own causes.
- Other seeds in `measurements.md` (1, 2) were printed along with mine.
- The row guard stopped one solve each of F6, F2b and an early F8 at channel 150, and the wall-driven solves of
  F3 and F8 at 150 and of F5 at 140. No value of those was printed or used; the forced cases were moved to 140.
- F8 was first coded with its numbers on the wrong load (ch109 +0.35); corrected. The wrong version is not in the script.
- The power 3/2, T and chi were set with the data in view. No rise on this card is a blind prediction except those of
  section 6.
