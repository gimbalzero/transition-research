# Viscosity on the wrinkles of a carried swirl (Roswin, 28 December 2026)
**JUDGED (Ermintrud, [report](../../judge/push_wrinkles_derivation.md), whose wordings bind): right for ink; equation (5), G = F Ĝ, is UNSOUND for a swirl, and the wall test of section 6 can't be run as written.**
**Before the ruling: one hand, candidates and no evidence.** Read at 7ec19e60. Made-up averages, screen-grade, no line fixed beforehand, no flow solved.

1. **The factor 2 or 4 was a symptom.** A partner stretches the parting two walkers had *when it was met*, not the one they have now. One equation then gives 2 for lasting partners, 4 for short-lived ones, and all between.
2. Shear is exact in labels of the mean flow, **k being the wave at birth**: 12, 6, 24 come out.
3. **High speed:** on a net with a smallest partner the end recedes like ln(1/nu). With partners at all sizes down to the viscous ones it settles (form 1).
4. **Not proved: that it beats a feeding h.** One number, c_q, drives both. A partner that feeds through h also brings the walkers together.
5. Wrinkles do wear out the viscous part of the held wave between walls; whether faster than h feeds it is open. **The cap stays.**

## 1. Exact
Birth s, now t, a = t-s. Follow back from one point the fluid's path and a walker also shaken by viscosity nu; rho = t-r is how far back. delta(rho) is their parting in labels carried by the mean flow alone, V that flow's metric (grad label)(grad label)^T; for U = S y, V = [[1+S²(r-s)², -S(r-s)], [-S(r-s), 1]].

On marked fluid viscosity is nu d_i(g_ij d_j W), g the metric of the *whole* flow; wrinkles are g - V. Ink of wave k keeps **F_k = <exp(i k.delta(a))>**, never above 1 (known). To second order in the partners, any memory, any nu, any uniform gradient (by hand):

    ln F_k = -½ k.D0(a).k - int_0^a drho int_0^rho drho' sum_q κ_q [ 1 - e^(-X/2-Y) - e^(-X'/2+Y') + e^(-(X-X')/2-(Y-Y')) ]     (1)
    D0(rho) = 2 nu int_0^rho V,   X = q.D0(rho).q,   Y = k.D0(rho).q,   ' = at rho'
    κ_q = k.C_q(r,r').k,   C_q(r,r') the partner's two-time average at wave q, in labels (q fixed)

## 2. Three forms
**Form 1, two walkers, Gaussian parting.** D(rho) = <delta delta>, D(0) = 0:

    dD/drho = 2 nu V + 2 int_0^rho drho' sum_q C_q [ 1 - e^(-x/2) - e^(-x'/2) + e^(-(x-x')/2) ],   F_k = exp(-½ k.D(a).k)     (2)
    x = q.D(rho).q,   x' = q.D(rho').q         (small x: the bracket is x', the parting at the meeting)

*Exact:* D at second order. *Assumed:* Gaussian parting; motion after a meeting doesn't know the parting before it.

**Form 2, waves with memory** (without main flow):

    dF_k/drho = -nu k² F_k - int_0^rho drho' sum_q κ_q [ F_k(rho) - F_k+q(rho) - F_k(rho-rho') F_k-q(rho') + F_k+q(rho-rho') F_k(rho') ]     (3)

*Exact:* (1) at second order. *Assumed:* legs multiply. *Chosen:* F itself as inner leg (viscosity alone also tried). Relative: Kraichnan 1966, for pairs.

**Form 3, hops.** The old piece hops between waves; viscosity kills it where it stands:

    dF_k/drho = -nu (k.V.k) F_k - 2 sum_q g_q (F_k - F_k+q),     g_q = int_0^rho drho' κ_q (q.D0(rho').q)/(q.D0(rho).q)     (4)

*Exact:* partners without memory; else second order to first power in nu. *Chosen:* this weight at all orders. If every g_q >= 0, then 0 <= F <= 1 by proof; with drifting waves the sign isn't guaranteed.

**In the answer (box),** viscosity once only:   dĜ/dt = (L + nu k(t)² - h) Ĝ,   **G = F_k Ĝ**     (5)
*Assumed:* pressure and wrinkling work independently. **Constants:** none fitted or measured.

## 3. Checks
**Second order** (`order.py`; eight partner waves, two dimensions, nu .02, a = 2; change of ln F over strength). Over all 36 cases walkers and (1) agree within three sampling errors.

| S, memory, wave | walkers | (1) | form 1 | form 3 | old 3A, 2 / 4 |
|---|---|---|---|---|---|
| 0, .1, (1,0) | -.067 ± .002 | -.069 | -.071 | -.069 | -.039 / -.078 |
| 0, lasting, (1,0) | -.51 ± .01 | -.51 | -.52 | -.51 | -.52 / -1.04 |
| 1, 1, (1,1) | -2.09 ± .03 | -2.05 | -2.12 | -2.06 | -1.54 / -3.08 |
| 1, 1, (1,-1) | -.54 ± .03 | -.51 | -.66 | -.52 | -.50 / -1.01 |

At nu .2 in shear form 1 has the **wrong sign** for (1,-1): -5.4, where (1) says +6.5, walkers 7.6 ± .6, form 3 +5.5. There partners *undo* the shear's wrinkles, so memory gets longer.

**Full strength** (mean square gradient 1, nu .02, S = 0; F of (1,0) at ages 4 and 8; viscosity alone .92 .85):

| partners' memory | walkers | form 1 | form 2 | form 3 |
|---|---|---|---|---|
| .2 | .89 .74 | .89 .72 | not run | .90 .75 |
| 1 | .83 .53 | .79 .27 | .79 .38 | .80 .41 |
| lasting | .78 .48 | .64 .02 | .58 .04 | .62 .05 |

With lasting partners all forget **far too early**.

**Consequence only:** Kaneda's constant with form 1 is 1.804 and 1.806 at two resolutions (1.72 without), memory 15% shorter. Not worked out for forms 2 and 3.

## 4. Late age, viscosity going to zero
Age at which F of wave 1 falls to one half (`late.py`; round, no main flow):

| nu | .05 | .01 | .002 | .0004 |
|---|---|---|---|---|
| eight partners: walkers | 5.8 | 10.5 | 15.8 | 21.8 |
| form 1 / form 3 | 4.6 / 5.1 | 7.3 / 8.4 | 10.0 / 12.0 | 12.6 / 15 (net not converged) |

| nu | 1e-1 | 1e-2 | 1e-3 | 1e-4 | 1e-5 |
|---|---|---|---|---|---|
| k^(-5/3) partners down to viscosity, form 1 | 1.74 | 2.18 | 2.32 | 2.37 | 2.38 |
| none smaller than q = 2, form 1 | 2.2 | 3.8 | 5.5 | 7.1 | 8.7 |

**This can be the killer on any small net:** a wave fed at rate gam first grows by e^(gam age), a power of 1/nu. The range's memory shape is made up, and walkers weren't run on it.

**Against h,** by hand, short-lived partners, no drift, round D, c_q = int κ_q over age:

    h_q = 2 c_q M_q,  0 <= M_q <= 1;     late loss, form 1:  2 c_q (1 - e^(-q.D.q/2));     M_q <= (1 - e^(-q.D.q/2)) / (1 - e^(-k.D.k/2))

So once walkers have parted by the swirl's own size, wrinkles weigh about as much as h, partner by partner. **But if c_q < 0 both feed.** The end needs the *sum* of c_q (M_q + 1 - e^(..)) to be positive. **Missing:** a proof of that in a settled sheared state.

## 5. Between walls
Heights y (path) and y' (walker), F_k(y,y';rho) starting on y = y', 𝒰 = u(y).grad + u(y').grad':

    dF/drho = [ nu(d²/dy'² - k²) + main flow at both heights ] F + int_0^rho drho' < 𝒰(rho) E0(rho-rho') 𝒰(rho') > F(rho')     (6)

E0 moves the pair by main flow and viscosity alone. F = 0 for y' on a wall, as velocity is zero there ("no flux" in 3A was wrong for velocity). No distance, no label. **Not programmed. Missing:** for k_z not 0, L's pressure acts on the walker's side, so (5) has no wall form yet.

**The held wave** (spanwise velocity, k_z = 0) has no pressure in its linear motion, so (6) covers its viscous part. Exact walkers, made-up flow U = 2y, k_x = 1 (`wall.py`), what is left at ages 6 and 12 (± .01):

| nu | no partners | partners |
|---|---|---|
| .002 | .55 .01 | .43 .08 |
| .0002 | .94 .62 | .78 .26 |

**So yes, at small viscosity, more than half of it through partners.** At .002 they slow the late loss. h isn't in this run, and the judge's +.44 belongs to another flow: no comparison is possible.

## 6. The six demands
1. Partners' memory: met. 2. Shear: met; form 1 fails at thick viscosity. 3. End: shown for ink, **open against h**.
4. No double count with h, which is pressure only. S and Z already hold viscosity, -nu(w²-k²) in next-form's (8): use F with linear + h only.
5. Energy per trio, first slope: intact. Second order: F adds ink's viscous part; S's other parts and **the cross term pressure x viscosity stay missing**. Possible averages: **cap or inner limit still needed**.
6. Walls: (6) for F, not yet for G.

**Cost** over linear + h + cap (counted): form 1 almost nothing in a box; form 3 about one more sum per age; form 2 and (6) a sum per *pair* of ages, like S and Z.
**Kills.** *Form 1:* thick viscosity in shear (already there). *Form 2:* F outside -1 to 1 at converged step. *Form 3:* negative g_q in a settled sheared state. *Core:* exact marked swirls whose memory stays the same without viscosity's work on fine wrinkles.
**Cheapest test, for somebody else:** (6) for the one wave (1,0) in the judge's held cell (N1, 5 motions, nu .005), R given, line first. If the answer still grows at the last age, wrinkles don't end the wave they were called for.

## 7. Sources, not checked
[Drivas & Eyink I](https://arxiv.org/abs/1606.00729), [II, walls](https://arxiv.org/abs/1703.08133); [Kraichnan 1966](https://scilit.com/publications/a04ab6005600e35af8a5713fc54b8aca); [Eyink & Benveniste](https://arxiv.org/abs/1306.6388): search summaries only. No novelty claimed.
**Searched here:** wrinkle, ink, spread, viscous term, two walkers, spontaneous, Richardson, Constantin, metric, stretched filament, hop, pair dispersion. Near: who-pays 3A to 3C (form 3 works out 3C), spread-of-paths.
**Not checked:** a second hand; (5) against any exact swirl; three dimensions beyond algebra; (3) with shear; (6) in any run; forms 2, 3 in a full range. `kaneda.py` takes h and flux from the judge's `kan.py`.
**Programs:** `forms.py` holds all forms; the others have logs beside them. Form 2 blew up where the step was too long: the lasting rows of `two.log` are such failures, `lasting.log` replaces them. Nothing refused, repository untouched.

## Lab book entry: viscosity on the wrinkles of a carried swirl (Roswin, 28 December 2026)
**Question.** How does viscosity act on a carried swirl's wrinkles, with no chosen factor, exact shear, and an end that can be shown?
**Reasoning.** Old ink keeps F = <exp(i k.delta)>, delta the parting of a path and a shaken walker followed back. A partner stretches the parting there was when it was met: (2) of the page. In waves, the old piece hops from k to k+q and viscosity kills it at nu k². Pressure's loss is 2 c_q M_q, 0 <= M_q <= 1, with the same c_q.
**Outcome.** Second order agrees with exact walkers for three memories, with and without shear. At full strength all forms forget too early when partners last. The end recedes as ln(1/nu) on a net with a smallest partner; in form 1 it settles when partners reach down to viscosity.
**Label.** HINT, one hand, unjudged.
**What broke.** Any fixed factor. Gaussian parting in shear at thick viscosity. "Wrinkles only take". "No flux" at a wall. The hope that wrinkles surely beat a feeding h.
**What it taught.** Ask what the parting was at the meeting. A net without small partners can't show an end at high speed.
