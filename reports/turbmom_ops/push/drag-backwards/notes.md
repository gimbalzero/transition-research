# Working notes
## Fixed-shape waves, proof
F-U = (F-U*) - (U-U*) = B^T E* - (U-U*) (U* = projection, E* >= 0 its multipliers, E*_k (b_k.U* - mu_k) = 0).
d/dt [|U-U*|^2/2] = (U-U*).B^T(E*-E) - |U-U*|^2 ;  d/dt sum(E-E* ln E)/2 = sum (E_k-E*_k)[b_k.(U-U*) + b_k.U* - mu_k].
Sum: -|U-U*|^2 + sum E_k(b_k.U* - mu_k) <= 0. V bounded below, so the time average of |U-U*|^2 -> 0 for any start with all E_k > 0.
## Degree-2 band, one wave
<dE>=0: <(U-mu)E> = -2 eps. <dU>=0: <E> = F - nu d. <d(U^2)>=0: nu<U^2> = F d - mu(F - nu d) + 2 eps >= nu d^2.
## Three steady states
x' = (U-mu)x - 2y^2, y' = (x-kap)y (two alike modes), U' = F - nu U - x^2. States: (U,x,y) = (F/nu,0,0); (mu, sqrt(F-nu mu), 0);
((F-kap^2)/nu, kap, sqrt((U-mu)kap/2)). -ln x excludes only the first.
## Contact term, small-eps check by hand (F < nu mu)
Linear wave, rate mu-U: <|a|^2> = 2 eps/(mu-U), density of E=|a|^2 at 0 is 1/<E>, so mu - 2 eps p_E(0) = U.
## Literature (search result pages and abstracts only, no PDFs opened)
- Fantuzzi, Goluskin, Huang, Chernyshenko 2016 (arXiv 1512.05599): SOS bounds; unstable states spoil them; vanishing noise as a remedy.
  So the vanishing stir as selector is THEIRS, not mine.
- Tobasco, Goluskin, Doering 2018 (arXiv 1705.07096): auxiliary functions give arbitrarily sharp bounds (dual to maximal orbits).
- Goluskin (arXiv 1610.05335): Lorenz moment bounds, attained by unstable orbits.
From memory, unchecked: Livsic 1971; Poisson equation / Green-Kubo; Doering-Constantin background; Fukagata-Iwamoto-Kasagi 2002;
Orr 1907; Khasminskii (log of norm, Lyapunov exponent); Malkus 1956; Reynolds-Tiederman 1967; MacArthur 1969; Goh 1977; Freidlin-Wentzell.
## Ledger lines found
T1088, T0338, T0608, T0729, T0830 (one-instant bounds), Eormengyth page (her lam is the first-order, quadratic-level V) and its judge note.
