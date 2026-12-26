# Can a steady R of form 1c meet (T)? (Theobald, 26 December)
On paper with small checks on round turbulence, unjudged. (T) is the test of `ages.md`. D = net drain rate of a wave by the exchange (of its amplitude, so 2D for its energy), h = its late pressure fading. No mean flow was solved, no kappa printed.

**Judged and corrected:** `judge/memory_under_the_cap_derivation.md` (Severine, SOUND WITH LIMITS; its wordings bind). (1) An R that solves E1 can meet (T): upheld, also in the judge's own stirred, sheared box, where only the cap keeps the memory. (2) The shell of 3.2 is the case "grows by itself"; "for ever" holds for its last age and net only, since that net barely samples trios of three lasting waves. (3) The conditions of section 5 need det A > 0. (4) Edge, wedge and "pushed back" are hints. For wall flows all of it is open.

**Answer in five lines**
1. **Yes, it can. No bound follows from the exchange's form.** Below is a made-up round state that solves E1 with its cap, is fed by a linear term, is drained 1.5 times faster than it forgets, and keeps the memory of that wave for ever.
2. **It isn't the rule either.** Round turbulence fed over a broad range has D/h = 0.2 to 0.4, however strong the feed. With stirring instead of a linear feed (T) can never be met, whatever the drain.
3. Partner by partner: from smaller swirls the loss is about half of h or less, from equal ones about equal, from larger ones without limit. So a wave is drained faster than it forgets only if R changes sharply with k over the size of its larger partners.
4. **That points at streaks.** h_uu of a streak isn't zero, but it is made only by partners that vary along the stream. A streak whose energy lies within d = |k_x|/k < about 0.3 to 0.5 of k_x = 0 is drained faster than h_uu, in the counting below.
5. Lasting memory pushes back once the wave is strong: it raises its own h until D < h. A weak wave stays lasting. A steady state can sit at the edge or beyond it.

## 1. What a steady state says
(T) asks for g = R n with (L - h - N - mu R^-1) g = i s g, mu >= 0. Then along g the shear must feed at rate >= h + N (EXACT). Put in E1 along n:

    -Re n^H (Y + Y^H + stirring) n = 2 mu |n|² + 2 Re n^H h R n        (viscosity counted with L)                    (EXACT)

- *Only stirring, no shear:* L - h - N has no positive part, so (T) fails at any drain. The stirred round case tells us D/h and nothing about lasting. The case that copies shear is a **linear feed** L = a(k): it sits in G. For one number per wave (T) then reads a - nu k² >= h, and in a steady state a - nu k² = D. So lasting = drained faster than forgotten, exactly.
- *With shear:* a motion can last only where h + N < 1/(2y), roughly. So weak shear can't do it except on very long waves, where h goes as k².

## 2. Loss against fading, partner by partner (round, partner q, wave k)
Both are k² times int E(q) dq times an angle average times a time. th = int G_k G_p G_q (loss), t = int A² (fading); without feed A² = G.

| q/k | 0.1 | 0.3 | 0.7 | 1 | 1.5 | 3 | 100 |
|---|---|---|---|---|---|---|---|
| loss, no gain | 0.660 | 0.610 | 0.429 | 0.333 | 0.294 | 0.273 | 0.2667 |
| h | 0.0053 | 0.046 | 0.210 | 0.333 | 0.437 | 0.508 | 0.5333 |
| ratio at equal times | 124 | 13 | 2.0 | 1.0 | 0.67 | 0.54 | 0.50 |

(`d3_kernels.log`. The same factors give the endless-range constant 1.723; published: 1.72.)
- **q >> k (EXACT in the limit, for round partners).** Loss = eddy viscosity 4/15, h = 8/15. If th falls as q^-m the 4 becomes 4 + m (m = 2/3: 4.67). And th <= t if G <= A. So **pressure loss is larger, by at least 8/(4 + m) = 1.7**, and by 3.4 for exponentials. With a feed in G, th may exceed t: then no bound.
- **q = k:** equal angle factors, so the ratio is th/t. Below 1 while all three legs fade; for equal exponentials 1/3.
- **q << k:** the loss is carrying, and the gain cancels most of it. What is left is spreading by strain. Per wave, with W = int q² E dq:
  - h = (8/15) W t;   D = -(th W/15) (k² Q'' + 4k Q')/Q
  - For a power Q ~ k^-m: D = (th W/15) m (3 - m), at most 0.15 th W. So never above 0.28 th/t of h, and negative for m > 3.
  - For a bump of width w in ln k the drain at the top is (th W/15)/w². It beats h if w < sqrt(th/(8t)), at most 0.35.

## 3. Round turbulence solved (steady, cap on, `d3_bands.log`, `d3_sharp0..3.log`)
**3.1 One band that feeds itself.** D/h is a pure number set by the band's shape, since both rates scale with the swirls' own speed.

| width of band in ln k | 0.7 | 0.35 | 0.18 | 0.1 |
|---|---|---|---|---|
| stirred: D/h at the band | 0.21 | 0.22 | 0.28 | 0.35 |
| linear feed: D/h at the band | 0.23 | 0.32 | 0.42 | 0.51 |

Never above 1, so all these memories fade. The last age doubled changes the 0.35 case by 1%. The fed cases with width 0.7 are rough: the exchange sum misses zero by 13 to 20%, and a finer net moves D/h from 0.19 to 0.23.
**3.2 The made-up case that lasts.** Broad stirring at k = 1, viscosity 0.08, and one thin shell at k = 6 (width 0.06) with a weak linear feed. h0 = h there without feed.

| net feed / h0 | 0.5 | **1.5** | 3 | 5 |
|---|---|---|---|---|
| D/h | 0.49 | **1.48** | 0.76 | 0.55 |
| h/h0 | 1.00 | 1.01 | 3.9 | 9.1 |
| shell energy / without feed | 6 | 18 | 7.6e3 | 2.7e4 |
| G of the shell at the last age | 0 | **1.000** | 0 | 0 |

The lasting state is steady. Age 30 and 60 give the same D/h (1.479) and energies within 1%; a finer net gives 1.38 and still lasts. At k = 4 with less viscosity (0.02) the same trial gives no lasting state: small swirls add h there.
**So E1 plus cap does not forbid (T).** The shell and its feed are made up. They say that no proof can come from the exchange's form alone.
## 4. Feedback and the edge
- *A lasting G_k alone doesn't blow up the drain.* The trio needs its two other legs, and those fade. The loss factor rose from 8 h to 13 h and stopped. So the drain at fixed partners has a ceiling.
- *Feed below the ceiling:* the wave stays weak and lasts. *Feed above it:* the wave grows until its own swirls carry the drain. Partners of its own size then rule, for which D < h (3.1), and memory fades again. **So strong waves are pushed back to fading, weak ones aren't.**
- *An open wedge of lasting waves:* trios inside it have no fading leg, so their exchange grows with the last age. It spreads energy inside the wedge until gain = loss there. That smooths R, and a smooth R is what lowers D (section 2). HINT: this too pushes towards the edge, not away from it.
- *The edge itself:* D/h passes 1 smoothly as the feed rises (0.49 to 1.48). Nothing singular sits there and nothing holds the state there, as long as other legs fade.

## 5. Streaks, k_x = 0
- **h_uu isn't zero.** The pressure comes from (d_j u)(d_x u_j of the partner), so h_uu = 2 sum p_x² (k.J_p.k)/|k-p|² (EXACT, homogeneous). It needs partners that vary **along the stream**. If all partners have p_x = 0, then h_uu = h_u,phi = 0, and only viscosity ends the memory of u.
- **The drain needs no p_x.** For larger partners and a ridge R ~ exp(-k_x²/(2 d² k²)), strain gives D = th M/(2 d²) and h_uu = 2 t M with the **same** sum M = sum p_x² (k.R_p.k)/k². So

      D/h_uu = th/(4 d² t)                         (larger partners p << d k; first order in the strain)

  Check with round partners at equal times: q/k = 0.02, d = 0.1, 0.2, 0.5: 24.8, 6.24, 1.00 against 25, 6.25, 1. For q/k = 0.3: 9.3, 4.5, 0.95. For q = k: 1.7, 1.45, 0.68 (`d3_kernels.log`).
- **From D > h_uu to (T).** One height, one u, one phi; a = h_uu, b = h_phi,phi, c = h_u,phi, D_u the drain of u, -E R_uv = D_u R_uu. (T) holds if and only if X > 0 and X² >= 4 (ab - c(c + E)) det R, with

      X = (D_u - a) R_uu - b R_phi,phi - 2 c R_uv.

  So D_u > h_uu isn't enough. The streak must also be strong against its rolls, and the tilt c (opposite in sign to E, so c R_uv > 0) works against it. This is the "part of one wave" of the question: the trace gives X > 0, and the second line is what it misses.
- **A limit where it must happen (argument, cap off).** Swirls that don't vary along the stream, rolls stirred, in a uniform shear E. The rolls don't know E. R_uv ~ E, R_uu ~ E², a = c = 0. Then X ~ E² and det R ~ E². So (T) is met for strong enough shear at each wave that feeds u faster than viscosity takes it. Turning the cap on changes R; that state I haven't solved.
- *Near the wall* the ridge matters at y ~ 1/k. Whether R of the scale-free problem is that sharp in angle is an output. Nothing in E1 keeps it smooth.

## 6. For the solve
Print at k_x = 0, beside top(mu): D_u, h_uu, X, and the angular width d of r_uu. Resolve the angle near k_x = 0: a net with few directions smears the ridge, and so **hides** a lasting memory. One more net in angle belongs to the check.

**Not checked:** (T) in any sheared state that solves E1; the wedge argument; walls; ratios of times th/t under shear; the 1.5 case is for a feed with one number per wave, not for lift-up. Section 5's ridge formula leaves out how pressure turns u into v and w in the drain.
