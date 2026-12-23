> **Coordinator's ruling, 2026-12-23 (note by Maya).** A law, form, control or "law minus its idea" column without a pipe term, run as a pipe at Re_tau 181, 550 or 1000, *was* the channel there: equations count, not names. For every such form on this card the smooth-channel rows near those numbers and their open-channel twins are calibration rows, for good. A term that is present but changes nothing doesn't count as a pipe term. A length chosen while looking at pipe data at those numbers gives the channel the same answer, so the channel there is no independent test of it.

# Card v2: passengers and residents

By Leila. Beside v1, which stays. Screen-grade. Numbers: `passengers_and_residents_v2.py` (solves only through `starter.py`).

## 0. Two corrections to v1

1. **Bea is right.** `S + (-uv) = 1 - y/Re` with `-uv ~ y^3` gives `U''(0) = -1/Re_tau` in channel AND pipe. v1 wrote
   `P = -U''(0) = 2/Re_tau` for the pipe. That is false. The load v1 computed is the **wall flux of mean spanwise
   vorticity**, `nu (1/r) d(r omega)/dr` at the wall, which equals the pressure gradient and has the curvature term.
2. v1 said damping rules keyed on p+ would share the signs on the forced channels. **They do not** (F14 below).

## 1. What the through-traffic is, and why the pipe factor cannot be derived from it

The conserved thing is vorticity, and its mean current across a surface (viscous plus turbulent) is, in Huggins' form,
the mean force density along the flow: `J(r) = -dp/dx = 2/R` at **every** radius. Count rings: each ring crossing the
cylinder of radius r carries its circulation outward; circulation crossing per unit length and time is the same at all
r. In wall coordinates the current splits as `J = -dtau/dy + tau/(R - y) = 1/R + 1/R`. **The traffic is J, the whole
2/R. From the through-traffic the pipe's load is twice the channel's.**

A local ring weight r/R gives 2 r/R, between 1.94 (y+ 5) and 1.56 (y+ 40) at R = 181. The measured equivalent divisor
is 1.13 to 1.33. **So the core, taken at its word, overshoots the pipe, and my 4/3 (a cross-section average of r/R) was
not derived: a near-wall passenger has no reason to care about the average. It is a number chosen after sight.**

| pipe key (load relative to channel) | factor | pipe 181 rise (seen +0.117) | pipe 181 -ln l (seen 0.22 to 0.26) | cylinder radius 21, length factor at T 52 |
|---|---|---|---|---|
| F12: current J, as the core says | 2 | +0.295 | 0.44 | 1 (no flux along it) |
| F1: J with chosen ring average | 4/3 | +0.129 | 0.24 | 1 |
| F13: size of grad(mean vorticity) at the wall | sqrt 2 | +0.148 | 0.26 | 0.001 |
| F11: stress slope -U''(0) (borrowed: Kwame's key) | 1 | +0.059 | 0.15 | 0.02 |

F13 needs no average and no chosen number and is near the data in the pipe, but it is **not** the traffic, and on a thin
cylinder it shuts turbulence off, which the judged cylinder fact contradicts. I did not choose a key on that fact: the
law keeps the current, as v1 did before I saw it.

## 2. Does a shared server give a power? No, not 3/2

Herders are one server pool; residents and passengers both use it; passengers arrive at rate lambda.
- Capacity shared: residents get `C - lambda`. Their loss is **linear** in the load.
- Residents hurt only when passengers have to wait: waiting line, **power 2** (with c servers, power c).
- Service that slows with load, batches, variable service: they change coefficients. In any birth-death queue
  `pi_n = pi_0 lambda^n / (mu_1 ... mu_n)`, analytic in lambda, so **light traffic gives integer powers only**.
A 3/2 would need something non-analytic (a diffusive square root), which I cannot motivate. **What the queue does give is
linear plus quadratic**, which is F8:

```
-ln(l / l_base) = 11.25 p + 2756 p^2        (= 11.25 p (1 + 245 p);  sqrt 2756 = 52.5 wall time units)
```

The two numbers were read from the four pipes. Then channel 109 gives 0.335 (seen 0.33 to 0.36) and 150 gives 0.197
(seen 0.20 to 0.22). The ring factor, which links pipe to channel, was chosen knowing both, so this is not blind. Their
ratio (large) would mean very variable service; I have no way to derive either.

## 3. The law handed in: F8 (replaces F1)

```
S + l^2 S^2 = tau(y)
l = w / (1 + (w/(0.12 h))^4)^(1/4) * exp(-(11.25 p + 2756 max(0,p)^2))
w = 0.40 y (1 - exp(-y/A)),  A = 26.09 (set on U_b of channel 5186)
p = chi J nu^2 / u_tau^3,  J = wall flux of mean vorticity toward the fluid (= -dp/ds),  chi = 1 flat, 2/3 pipe
```

The linear term is now **signed** (v1 clipped it). Where the stress rises outward (p < 0) the length gets longer, the
direction Bea's facts report; the size is untested. The quadratic term is a waiting line and has no sign-reversed form.

**Count:** fitted 1 (A); read from data 2 (11.25, 2756); chosen after sight 1 (chi); assumed 0.40, 0.12, the base form.
F1 has the same count with a power I cannot motivate; F8's powers are the queue's.

## 4. One common server: the evenness (question 3)

The residents thin fifty-fold from y+ 5 to 40 and the loss is the same, **if the loss belongs to the server and not to
the customer**: one wall structure serves all these heights, passengers take a share of its time, and every height it
serves loses that share. With a server at each height the load would go as J / (local herding) and vary by the same
fifty-fold. The single server is an assumption; I borrow it from **Viktor's** book (the wall layer is creased as one).

**Where the data break it.** -ln l at y+ 5 over y+ 40: 1.0 at channel 109 and 150, 1.2 at pipe 181, 1.4 at 361, 1.8 at
550, 2.8 at 1000. Evenness is a property of the lowest Re only. F1 and F8 are exactly even, so they miss the slope above
181 (by up to 0.02). **F10** puts the linear term on the damping length (where residents are born) and the square on the
common server, with two numbers refitted on the pipes (19.2, 50.7): pipe rms 0.005 to 0.012 against F8's 0.010 to 0.015,
but it slopes at channel 109 (0.38 to 0.30) where the data are flat (rms 0.034). No form has both.

## 5. Tables

`Rise` = mean ln(S / S of the same law at channel 5186), y+ 10 to 40. "Minus the idea" is F0, the load off.

| | ch109 | ch150 | p181 | p361 | p550 | p1000 |
|---|---|---|---|---|---|---|
| seen | +0.140 | +0.073 | +0.117 | +0.031 | +0.014 | +0.003 |
| F0 (minus the idea) | -0.110 | -0.088 | -0.074 | -0.036 | -0.023 | -0.011 |
| **F8** | +0.173 | +0.081 | +0.125 | +0.031 | +0.014 | +0.004 |
| F1 | +0.169 | +0.088 | +0.129 | +0.037 | +0.016 | +0.004 |
| F10 | +0.156 | +0.074 | +0.118 | +0.030 | +0.013 | +0.004 |
| F14 (p+ damping, published kind) | -0.083 | -0.067 | -0.038 | -0.019 | -0.012 | -0.005 |

rms of -ln l against the seven heights, F8: 0.010, 0.015, 0.015, 0.015, 0.014, 0.010 (same order as the columns).
**Friction:** channel 5186 set. Pipe U_b, F8: +1.5, +0.2, -0.4, -1.1% (181 to 1000); F0: -8.5, -3.6, -2.5, -2.1%. No
channel 109/150 bulk velocity is in the repository. **Plate:** J = 0, the factor is exactly 1; the data's l ratio is
0.94 to 1.03. **Pipe against channel at equal stress:** comes only from chi (load 4/3).

**The forced cases** (mean ln S ratio, y+ 10 to 40; E3 at y+ 15 and 25):

| | E1 | E2 | E3 |
|---|---|---|---|
| F8 | +0.014 | +0.343 | 0.000, 0.000 |
| F1 | +0.015 | +0.282 | 0.000, 0.000 |
| F10 | +0.014 | +0.318 | 0.000, 0.000 |
| F11, F13 (other wall keys) | +0.015 | +0.282 | 0.000, 0.000 |
| F14 (A+ = 26 / sqrt(1 - 11.8 p+), from memory) | +0.016 | -0.191 | 0.000, 0.000 |
| F0 | +0.016 | -0.237 | 0.000, 0.000 |

E3 is exactly zero: the wall current does not change and y+ 15 and 25 lie outside the dip. A law that reads stress at a
distance cannot give that. **E3 is this card's sharpest item against the other five.**

## 6. What separates this from p+ damping rules (question 4)

- **F14, the Cebeci kind:** linear and weak. It lengthens A by under 10% at these p, so the stress fall wins: E2 -0.19
  against +0.34, and it has no low-Re rise at all. **Clearly separated.**
- **A damping length with a large coefficient on the wall slope, A/(1 + B dtau/dy)** (Bea's fact): on flat walls slope
  and current are one key, so E1 and E3 separate **nothing**, and with B large it has its own superlinearity near the
  pole. Without its B I cannot say E2 separates them. It differs on a pipe (no chi) and on a thin cylinder (strong
  shortening there, none here) and in shape (it shortens more near the wall, F8 evenly).
- **Against any wall-keyed rule, E1 is not a test.** It separates wall-keyed from room-keyed and stress-at-a-distance.

## 7. Limits (question 6)

- **Zero wall stress:** p is in units of u_tau and grows without bound. Strong acceleration: l to 0 (relaminarisation).
  Separation (p to minus infinity): the signed linear term makes l explode. **Not handled;** a second velocity scale is
  needed and I have none.
- **Thin cylinder, flow along it, no pressure gradient:** J = 0, so the law says the length is that of a high-Re channel.
  The judged fact says probably shorter by 0.1 to 0.15. **A miss of that size,** if the reading holds. Nothing was tuned
  on it.
- **Stress rising outward:** longer length, size untested.
- **Wall:** -uv as y^4. **No load:** the base law. **Frame:** J is a wall-normal derivative of vorticity, unchanged by a
  velocity shift, acceleration or steady rotation. **Far from walls:** no term.

## 8. What would kill what

- **The core (traffic):** already strained: as counted it gives the pipe twice the channel's load, data give 1.13 to
  1.33. It falls if no derivation of a near-wall weight on the traffic exists.
- **F8:** E2 below +0.2; E3 different from zero by more than 0.02; a flat-wall flow with p in 0.003 to 0.01 whose
  shortening is off the two-term curve by 0.04.
- **The common server:** E2 with a shortening that varies by more than 1.3 between y+ 5 and 40.

**Forms:** v1's nine and two variants, plus F10, F11, F12, F13, F14 (the last a control). F8 promoted.

## 9. Questions, counts, files

- **Kwame:** your slope key is my F11. It gives pipe 181 only 0.15. What supplies your pipe excess, and what does your
  law do at radius 21?
- **Viktor:** I borrowed your one page as the common server. Does a page give the slope with y that appears above 181?
- **Librarian:** the B of A/(1 + B dtau/dy) and the data it was fitted to, so E2 can be compared.
- **Formula times condition comparisons with data, both rounds:** about 200; not logged exactly. Forced cases use no data.
- **Read in this round:** `second_round.md`, `starter.py`, the packet's changes. The other five cards were **not** opened.
  The librarian folder was not opened.
- **Missing:** a derivation of the pipe weight and of the two queue numbers; a scale at zero wall stress; plate and
  accelerated-layer marches; the hump (A).
