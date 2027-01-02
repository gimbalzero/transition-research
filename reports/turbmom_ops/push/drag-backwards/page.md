# Turning the question round: one function V instead of averages (Cynethryth, 2 January 2027)

**JUDGED (Eanswith, 2 January 2027, [report](../../judge/push_drag_backwards_derivation.md)): SOUND WITH LIMITS, as identities and toys; no law and no prediction.** Withdrawn or narrowed: "no measurable V whatever" (a V of infinite variance isn't excluded); "anywhere between turbulent and laminar" (only for F > nu mu); "one V serves both" (rho(0) is a second unknown; it is a density per area); "the only free exact V's"; "the same program", "it is Malkus". The fixed-shape result needs every wave alive at the start and the shapes and loss rates as given inputs, ends in a steady state, and is a known theorem of competition. That a weak stir, box first, picks turbulence is argued only. T0820 and T0328 are near and weren't cited.

Unjudged, one hand. No flow simulated. [EXACT] follows from the equations named; [KNOWN] theorem from the literature, as I remember it
unless a search is named in notes.md; [ARGUED]; [GUESS].

**Claim (could be wrong), written before any program.** For the flow as it is (no stir) the equality f.grad V = d - D has no solution on a
chaotic state, not just at the laminar point. With a stir it has one, but solving it is solving the whole statistics backwards. The one
exact V that comes free is the logarithm of the disturbance's size, V = -ln r: singular at laminar flow, and a law for the SHAPE of the
disturbance only. **Expected:** in the smallest case (one complex wave on a mean flow) it gives d exactly; polynomial V gives only bounds
with laminar at one end; with many waves of changing shape it is the closure problem again.
(Came out as expected. Not expected: the stir enters as one contact term, and the many-wave case with fixed shapes closes exactly.)

## 1. What the equation says
V(u) = integral_0^inf [D(u(t)) - d] dt: the drag still owed, starting from u. Two exact limits on its existence.
- **Every invariant set inside the domain must have the same average.** Laminar flow, every unstable steady state and every unstable
  periodic orbit has its own drag. So no continuous V exists on a chaotic set that holds orbits of unlike drag [EXACT; KNOWN: Livsic].
- **Stronger, no V at all.** Then integral_0^T (D-d)dt = V(u(0)) - V(u(T)). In a statistically steady state both ends have one fixed law, so
  the right side stays of bounded spread. If the drag's fluctuations have power at zero frequency (spread of the left side grows as sqrt T),
  there is no measurable V whatever, smooth or rough [EXACT, given that hypothesis; not proven for Navier-Stokes].
  The only free exact V's are stored things: momentum, energy (drag by force minus dissipation).
- With a stir sqrt(2 eps Q) xi, f.grad V + eps Q:grad grad V = d - D is solvable (under ergodicity) [KNOWN: Poisson equation], and
  sigma^2 = 2 eps <|grad V|^2_Q>, sigma^2 the zero-frequency power of D [KNOWN: Green-Kubo]. So if sigma stays as eps -> 0, grad V grows as
  eps^(-1/2): V gets endlessly rough, as velocity gradients do for dissipation.

## 2. The trap, and what separates
A polynomial or inequality V holds for all invariant states at once, so its bounds keep laminar flow. Leaving laminar out is not enough:
other unstable states remain (3-mode case, notes.md: three steady states, three drags).
**The statement:** the average is that of a flow stirred from outside, however weakly, in a way that makes disturbances from nothing,
with the box taken large before the stir is taken to nothing.
- "From nothing": a stir proportional to the disturbance leaves laminar flow a stationary state [EXACT].
- "Box first": in a finite box where turbulence can die, a vanishing stir ends in laminar flow. In an unbounded flow above the speed where
  turbulent patches spread, one rare patch is enough [ARGUED, not proven].
- Open gap: with two lasting states in a finite system, the FORM of the stir can decide which wins [KNOWN: Freidlin-Wentzell].

## 3. Smallest case, worked out
Mean flow U, one wave a (complex), drive F, drag nu U:   U' = F - nu U - |a|^2,   a' = (U - mu - i om) a + sqrt(2 eps) noise.
Exchange conserves energy. Laminar: U = F/nu, a = 0. Wave state: U = mu, |a|^2 = F - nu mu (exists if F > nu mu). My own toy.
**No stir:** V = -ln|a|:   f.grad V = mu - U. So d = mu, on every motion that neither dies nor runs away. One line, no average of swirls.
**With stir:** for a plane wave ln|a| is harmonic except at a = 0: (drift + eps Laplacian) ln|a| = U - mu + 2 pi eps delta(a). Hence [EXACT, every eps]

    <U> = mu - 2 pi eps rho(a = 0)          rho = the probability density of the wave's amplitude

**One V serves both**: F > nu mu, rho(0) is tiny as eps -> 0 and d = mu. F < nu mu, rho piles up, 2 pi eps rho(0) -> mu - F/nu, d = F/nu.
Along a path the term is the rare close passes of a = 0 (the noise part of ln|a| has no finite mean size).
**Polynomial V of degree 2** gives only (nu d - F)(d - mu) <= 2 eps: at eps -> 0, d anywhere between turbulent and laminar. Higher degree
cannot give an equality that ln gives, and the laminar point stays.
**Other route** (toy.py, toy.txt; time marching of the toy): F=2, eps=.02: <U> = 1.0002, right side 0.9999; eps=.1: .941 against .937 and
still closing as the counting window shrinks. F=.5: .253 against .31 falling (.60, .46, .37, .31); eps=.02: .433 against .47 falling.
Both sit in the degree-2 band; <E> = F - nu<U> holds.

## 4. Does V need the whole state? (question changed here: from "find V" to "which shapes")
**Exact for Navier-Stokes.** Disturbance u' = u - U_lam, r = its energy norm, shape s = u'/r. Reynolds-Orr divided by energy:

    d ln r/dt = (1/nu) W(s) - nu |grad s|^2 ,   W(s) = the y-weighted stress of the shape (laminar shear IS the FIK weight, u_tau = 1)

No amplitude in it. So V = -ln r gives, for every motion that does not die: <W(s)>/nu = nu <|grad s|^2>. The drag needs <r^2 W(s)>: the same
thing weighted by energy. V = -ln r knows which shapes, not how strong; amplitude enters the shape's motion only as the speed of the
nonlinear shuffling. [EXACT; a rewriting of Orr, not a closure.]
**Many waves of FIXED shape** on a mean profile (toy): U' = F - U - sum b_k E_k,  E_k' = 2(b_k.U - mu_k)E_k. Here V does depend on few things:
V = |U-U*|^2/2 + sum (E_k - E*_k ln E_k)/2,   V' = -|U-U*|^2 - sum E_k (mu_k - b_k.U*) <= 0, where
**U* = the profile nearest to laminar on which no wave grows** (b_k.U <= mu_k). So the drag is exact: no averages of pairs, no number
[EXACT; 4 random cases of 6 waves agree to 4 digits]. Known shape: Malkus' marginal stability; MacArthur's and Goh's competing species
(waves are species, mean shear their food). Laminar flow is where V is infinite.
**Where it breaks.** Real shapes change (lift-up, Orr) and waves feed each other. Keep all shapes as allowed and the same program is the
energy-stability / background bound (far off: T1088). Keep only eigenshapes and it is Malkus, which turbulent wall profiles do not
obey (Reynolds & Tiederman 1967, from memory). **The whole unknown is the law of the shapes.** That is the closure problem in another
dress: polynomial V of degree p is exactly the dual of the moment ladder cut at that order, with positivity in place of closure [KNOWN:
convex duality]. For N = 1000 unknowns and degree 4 one matrix has side 5e5 (2e12 bytes). The Poisson equation is the backward
Fokker-Planck equation in N dimensions. No saving by itself.

## Choices and what forces them
Noise additive and isotropic: "from nothing" forces non-zero at laminar; the form is free (gap). Complex wave: a travelling wave has a
phase; with one real part ln|a| fails. Toy's shape: smallest with exchange, drive, drag, laminar; not derived from a flow. Energy norm for
r: the one in which the nonlinear term drops out.
**Would kill it:** a chaotic state with D - d a true time derivative of a bounded V (sigma = 0); an error in the contact term (density at
a=0 not smooth); a wall flow where W's two averages are confused.
**Not checked:** sigma > 0 for any flow; the box-first order; infinite-dimensional Navier-Stokes (ergodicity, uniqueness); whether the
contact formula generalises usefully beyond one wave (n real modes: <ln r law> + eps<[trQ - 2 s.Q s]/r^2> = 0); literature beyond search pages.
