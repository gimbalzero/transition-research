# A quantitative limit on compressing radial polarization

This is an analytic extension of the [three-dimensional pair kernel](polarization_radius.md). The question is whether a model can evade the earlier obstruction by choosing its summaries after seeing the full scalar energy spectrum. The construction below fixes a single scalar spectrum and varies only how velocity polarization is distributed. The calculation uses no fitted constants or measured flows.

## 1. A difference of two probes isolates an eddy-size range

On the ray \(m\hat x\), put independent centred circular Gaussian coefficients in the \(\hat y\) and \(\hat z\) directions. An exchange of unit variance from \(\hat z\) to \(\hat y\) changes the initial nonlinear shear-stress curvature through its interaction with an oblique mode \(q_a=a(1,-1,-1)\). Give the oblique mode amplitude variance \(a^{-2}\). Its two possible polarizations are

$$
f_1=(1,0,1),\qquad f_0=(0,1,-1).
$$

Both are transverse and both have norm squared two. Swapping them preserves energy at that wavevector. Substitution in the pressure-projected pair kernel gives zero exchange response for \(f_0\), and response

$$
g(m/a)=-\frac{24 (m/a)^2\big((m/a)^2-3\big)}{(m/a)^4+2(m/a)^2+9}
$$

for \(f_1\). The factor \(a^{-2}\) in the amplitude variance cancels the wavevector scaling of the kernel. Now seed oblique modes at both \(a\) and \(2a\). Compare two probes: one uses \(f_1\) at \(a\) and \(f_0\) at \(2a\), and the other swaps those choices. The difference in their sensitivities to the ray exchange is

$$
h(t)=g(t)-g(t/2)
=-\frac{72u(5u^2+45u-108)}{(u^2+2u+9)(u^2+8u+144)},\qquad
t=m/a,\quad u=t^2.
$$

This difference cancels the small-scale plateau of \(g\). In particular,

$$
h(1)=116/51,\qquad |h(t)|\le6t^2\quad(t\le1),\qquad
|h(t)|\le360/t^2\quad(t^2\ge2).
$$

The bounds follow by multiplying by the positive denominators. For \(u\le1\), the numerator polynomial has absolute value at most 108 and the denominator is at least \(9\cdot144\). For \(u\ge2\), the numerator polynomial is nonnegative and \(5(u^2+2u+9)(u^2+8u+144)-u^2(5u^2+45u-108)\) has positive coefficients. Thus one probe difference responds strongly near its own scale and weakly far from it.

## 2. A family with one independent response per scale

Take \(N\) ray radii and \(N\) probe pairs with \(m_j=a_j=32^j\), \(j=0,\ldots,N-1\). All the \(a_j\) and \(2a_j\) oblique modes are present in every configuration. The scalar energy at each wavevector is fixed when any probe is switched. Modes outside whichever probe pair is used can all have polarization \(f_0\).

The sensitivity matrix for the probe differences is

$$
H_{ij}=h(m_j/a_i).
$$

Its diagonal is \(116/51\). In any row the sum of absolute off-diagonal entries is at most \((6+360)/(32^2-1)<1\), by the two geometric tails. The diagonal exceeds two. For any real exchange vector \(\delta\) with \(\|\delta\|_\infty=1\), a row corresponding to a largest component therefore gives

$$
\|H\delta\|_\infty>1.
$$

This is a bound uniform in the number of scales. It supplies more than linear independence: the effect of hiding one exchange direction cannot be made arbitrarily small by an accidental near-cancellation among the selected probe rows.

## 3. A lower bound for scalar-spectrum-adaptive compression

Choose the two ray polarization spectra with variances \(n_{y,j}=1/N\pm\delta_j/(2N)\), \(n_{z,j}=1/N\mp\delta_j/(2N)\). They are positive and have the same energy at each wavevector. All four states used to compare the two ray choices under the two probe choices share that scalar spectrum. The total kinetic energy is bounded uniformly in \(N\): the ray contributes two and the oblique variances are a geometric sum.

Suppose a predictor reads the full scalar spectrum and \(d<N\) linear summaries of the polarization field, whose weights can depend on that scalar spectrum. One may count constant weights for matching Reynolds stress and quadratic weights for matching dissipation among the \(d\) inputs. Since the scalar spectrum is fixed, so are the selected weights. Their restriction to this ray family has a null vector \(\delta\), normalized by \(\|\delta\|_\infty=1\). Under either fixed probe background the two ray choices are indistinguishable to the predictor. Yet the difference of their two actual stress-curvature separations equals \((H\delta)_i/N\). The ray modes and the oblique modes are each collinear within their own groups, so there are no additional within-group transfer terms in this comparison. It follows that for some probe background the two true responses differ by more than \(1/(2N)\), and at least one prediction has absolute error greater than \(1/(4N)\) in these units.

A related statement holds for a continuous, possibly nonlinear ray encoder whose \(d<N\) outputs can be combined with the full oblique polarization only after encoding. On the boundary \(\|\delta\|_\infty=1\), which is homeomorphic to \(S^{N-1}\) by an antipodal radial map, Borsuk–Ulam gives two opposite spectra with the same encoding. The same error bound follows. A joint encoder with access to the polarized interacting modes at encoding time lies outside this result. Neither claim assumes that a practical approximate closure must resolve infinitely many scales for one restricted ensemble.

## 5. A reduced prediction with a derived error bound

The same cancellation gives a constructive approximation. Retain the polarization exchange resolved by radius, but use only the interactions with \(r\) neighboring scale indices on either side of a probe. If \(H^{[r]}\) is the matrix obtained from \(H\) by deleting entries with \(|i-j|>r\), then the geometric tail bounds give

$$
\left\|(H-H^{[r]})\delta\right\|_\infty
\le \frac{366}{32^{2r}(32^2-1)}\|\delta\|_\infty.
$$

For the diagonal approximation, the absolute error bound is \(122/341\) times \(\|\delta\|_\infty\), compared with an exact diagonal coefficient \(116/51\). Retaining the two immediate neighbors (\(r=1\)) reduces the error bound below \(0.00035\|\delta\|_\infty\). The normalization by \(N\) for the physical ray variance choices in §3 applies equally to response and error. This approximation predicts the probe contrast, not the full nonlinear stress in broadband turbulence.

The model ingredient is therefore precise. Keep the polarization information separately across scales, then truncate this *combined* interaction using an error bound. Averaging away the scale labels destroys the information. Keeping the two pressure-projected routes together is what makes the truncation safe in this setting.

## Scope and checks

This result concerns the initial Euler shear-stress curvature of Gaussian ensembles, where the exact pressure-projected pair kernel applies. It shows why a bounded number of separately compressed polarization inputs cannot give uniform exactness, even if the encoder knows the full scalar spectrum. It does not derive late-time turbulent transport. Scale-dependent polarization and spectral modelling are established in the [closest prior work](polarization_radius.md). Publication priority for this quantitative construction remains unverified.

The check in validation/turbmom_polarization_probes.py verifies the zero-response polarization directly from pressure projection, the closed form of \(h\), the inequalities via polynomial arithmetic, and an explicit moment-matched pair on a finite set of radii. No turbulence data are used.


## Judge audit qualifiers (added at import, 2026-12-12)

Judge AUDIT report 1 on the imported notes ([report](judge/phase_import_notes_audit.md)): UPHELD WITH LIMITS. The
headline numbers reproduce from an independent implementation. Common scope: this is a statement about maps from
instantaneous reduced statistics to stress or its time derivatives, over all admissible initial states. It says nothing
about whether the states a statistically stationary flow visits are restricted enough to make such a map exact, nothing
about late-time or finite-amplitude turbulence, and it does not show that a rule taking geometry, fluid properties and
forcing as inputs fails on the benchmark flows. No priority is claimed.
- The section numbering skips §4. "The model ingredient is therefore precise" is a statement about this
  initial-curvature Gaussian ensemble, not a general modelling prescription. The lower bound reads 1/(4(d+1)) for fixed d
  (taking N = d+1), relative to a per-scale variance of 1/N.
