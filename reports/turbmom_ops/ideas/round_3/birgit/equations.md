# Birgit: two forms of core 1, and what already exists (2026-12-25, unjudged)

## What is already ours or published (read after core.md)
- **Core 2 is not new.** "Exact linear motion in a memory that fades" is our [eighth form](../../v2_equation_8.md) and published (Cambon & Jacquin 1989; Mann 1994 uses rapid distortion with a fitted eddy lifetime). **I drop it as an offer of mine.**
- **Core 1** (the clock is the breaking of a swirl from inside): I found it in none of the pages I was sent to, and a text search of `reports/` found only other uses of the names. The instability is classical
  (Moore & Saffman; Pierrehumbert 1986; Bayly 1986; Craik 1989; review Kerswell 2002) and proposed as a cascade step (McKeown et al. 2020, arXiv:1908.01804). Two web searches found no closure using its rate as
  the memory time; that is not a full prior-art check. Fabijonas & Holm (arXiv:nlin/0208027) study the reverse: what closure models do to the instability.

## Shared step (exact where marked)
Swirl of size 1/k, own turning rate gamma. It feels strain from larger swirls only (assumption A1). Isotropic strain with <S_ij S_ij> = Q gives, in the plane across any tube axis, <e^2> = Q/5 (exact), and Q(k) = int_0^k q^2 E dq (exact for the larger sizes).
Its inner wave grows at sigma = (9/16) e in weak strain (exact linear theory). So **sigma(k) = (9/16) sqrt(Q(k)/5)**, lambda = 9/(16 sqrt5) = 0.2516 in sigma = lambda sqrt(Q).

## Form A: direct drain (the small swirls are the seeds)
The smaller swirls sitting in the tube are the waves. Flux past k: **Pi(k) = 2 sigma(k) int_k^inf E dq**.
- A2: all smaller energy is held at the growing phase. This is the strongest assumption: isotropic small swirls give no net transfer at the first instant.
- Choices: rms of e (not its mean); all smaller sizes (not a neighbouring band).
- Energy conserved (what leaves large sizes arrives in small ones); E stays positive; uniform carrying absent from Q; viscosity adds 2 nu k^2 E and nothing else.
- Stress under a mean flow: each size loses its memory at 2 sigma(k) (choice: energy rate), with the exact rapid motion feeding it.

## Form B: fading of three-swirl correlations (EDQNM with the damping derived)
The usual closure, theta_kpq = 1/(eta_k + eta_p + eta_q), with **eta_k = sigma(k) + nu k^2** where it usually has lambda sqrt(Q) with lambda fitted to Kolmogorov's constant.
- A1, plus A3: the joint correlation fades at the sum of the three rates; A4: Gaussian source (quasi-normal). Choices: amplitude rate sigma (not energy rate 2 sigma); rms.
- Conserves energy triad by triad; averages non-negative in steady state (Orszag 1970); uniform carrying absent.

| | Form A | Form B |
|---|---|---|
| Physical assumptions | 2 (A1, A2) | 3 (A1, A3, A4) |
| Choices | 3 (rms, which seeds, stress rate) | 2 (rms, amplitude or energy rate) |
| Fitted numbers | 0 | 0 |
| Numbers, and source | 9/16 (linear theory), 1/5 (isotropy), 2 (energy) | 9/16, 1/5 |

## Both forms: rotation, shear, walls, viscosity
- **Turning** acts through sigma: for a tube aligned with the frame rotation, R = Omega/gamma, sigma/e = (3+2R)^2 / (16 (1+R)^2) in weak strain, no resonance for -3/2 < R < -1/2. Tubes of all directions need an average not yet derived.
- **Shear:** the mean adds strain S/2 and turning S/2 to each tube, so tubes of opposite sense have different clocks. Not yet averaged.
- **Wall.** I correct core.md: the pumped wave can be far shorter than the tube, so a wall does not stop it from fitting. A wall acts only through which swirls exist to strain (Q) and through viscosity. **No wall law comes out of this core.**
- **Viscosity alone:** rate nu k^2 as required. A viscous threshold for breaking needs the tube's core profile: a choice, not made.

## Where it stops
The linear theory gives how fast a wave grows, not how much of the swirl it takes. A lifetime is (1/sigma) x ln(final/seed). Form A replaces the seed by A2, Form B by A3. Neither follows from the instability.
It also needs the strain to stay put for about 1/sigma, and needs e well below gamma; in round turbulence e/gamma is about sqrt(2/5) = 0.63 (exact rms ratio), not small.
