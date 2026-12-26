# The test bench: equations, interface, method (Emmeline, 2026-12-26)
Unjudged. Nothing solved when this was written. Units: half gap 1, friction velocity 1, nu = 1/Re_tau.

## 1. What every pair-average closure has in common
Per wave k = (kx, kz), in a basis F_a(y) of solenoidal no-slip fields, orthonormal in energy (`src/turbmom/v2_plane.py`): R_k = <c c^H>, L_k[U] the exact linear operator, b the exact products.
A closure is **a rule for the memory G_k(tau)**, given U and R of all waves. With C_k(tau) = G_k(tau) R_k the steady form of [equation.md](../../pieces/exact_motion/equation.md) (1) to (3) is

    0 = L R + R L^H + Y + Y^H,     Y_k = int_0^inf dtau [ F_k(tau) + S_k(tau) R_k ] G_k(tau)^H                  (E1)
    F_k = 2 sum_pq  b_k [C_p x C_q] b_k^H        push of the partners now with their push then (given)
    S_k = 4 sum_pq  b_k [C_q ; G_p] b_p           what k gives comes back through p (taken)
    nu U' - <uv> = -y                             (y from -1 to 1)                                              (E2)

The third term of the source is the second with p and q exchanged; hence 2 and 4. Energy: the sum of tr Y over all waves is zero **at every age by itself**, whatever G and R are. That is the first check of any partner sum.

**Form 1c:** dG/dtau = [L - h(tau)] G, G -> M G at every age with M the least change that keeps G R G^H <= R, and

    h_k(tau) = 2 sum_p  D_ij D*_i'j' g_{k-p}(y,y')  int_0^tau dr [A_p(r) R_p A_p(r)^H]_jj'(y,y'),    dA/dr = -(1/2)(h(r) + Stokes) A     (E3)

*(Corrected 2026-12-26: this said g_{k+p}. Beside R_p(y,y') the pressure belongs to wave k-p; k+p goes with its complex conjugate. Found by Aurelio's second program. `v2_bench.py` had it right, check C1 included, so no result changes.)*

g_q is the inverse of -Laplacian with zero normal gradient, D_ij its second derivatives. This equals the h of walls.md after two partial integrations; a and v vanish at the walls, so nothing is left there. q = 0 (pressure that depends on y only) is kept, as the equation says "all p".

## 2. The interface
Three replaceable parts:

| Part | Gets | Returns |
|---|---|---|
| **Net** | - | wave nodes kx (0 first), kz (0 first), their weights, and four real matrices per direction: nodes -> points and points -> nodes, for even and odd functions |
| **Partner sum** | C_k, G_k of one age on the nodes | F_k, S_k on the nodes |
| **Memory** | U, R, ages | G_k(tau_j) on the nodes; h and the cap live here |

Nodes are a product net kx >= 0 times kz >= 0. The other three quarters follow from symmetry: R(-k) = conj R(k), and R(kx,-kz) = D R(kx,kz) D with D = +1 on the v-type and -1 on the vorticity-type fields (left-right symmetry of a plain channel).
Mirror symmetry about the middle splits every matrix into two blocks. Both symmetries are assumed of the averages; a state that breaks them isn't seen.

**For Fitzwilliam.** All transforms are plain matrix products over kx and over kz, so a sum on waves spaced by ratio enters by giving other matrices, or by replacing the partner sum whole. What it must keep: with W the node weights, sum over nodes of W tr Y = 0 at each age.
One way that does so by itself: spread the nodes' R and G to a finer net by weights that add up to one, sum there, and collect with the transposed weights.

**First net: evenly spaced,** that is a channel periodic in x and z. There the sum over partners is exact to rounding, energy included, so a failure can't be blamed on it. Ratio-spaced waves come second.

## 3. How the steady state is sought
One evaluation: from (U, R) the ages are gone through once (h, A, G, cap, then F and S). Then R is renewed with F, S, G held but **R in (E1) implicit**, one linear system per wave, together with 1/dt times the change; U by an implicit step of the mean-flow equation. dt is a pseudo time: the end state doesn't depend on it.
A steady state so found solves the equation. **It may be unstable in real time;** this method can't tell.
