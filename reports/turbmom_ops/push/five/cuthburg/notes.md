# Working notes (Cuthburg)
## 1. The identity, steps
Linear, inviscid, U(y). v-eq: (d_t + i k_x U) q - i k_x U'' v = 0, q = (d_yy - k^2) v, k^2 = k_x^2 + k_z^2. xi = k_x t gives d_xi q = -iUq + iU''v; as k_x->0, k^2 -> k_z^2.
x momentum: (d_t + i k_x U) u = -U' v - i k_x p, so d_xi (e^{iU xi} u) = -(U' v/k_x + i p) e^{iU xi}. The first term is O(1/k_x); u0 and p are O(1). Hence u = -(U'/k_x) e^{-iU xi} I + O(1).
With A = e^{iU xi} v = d_xi I: u v* = -(U'/k_x) I A*; Re = -(U'/2k_x) d|I|^2/dxi.
int dk_x (-Re u v*) = (1/t) int dxi (U' t/(2 xi)) d|I|^2/dxi = U' { [|I|^2/2xi] + int |I|^2/(2 xi^2) }. Boundary terms vanish (I -> I_inf; I ~ xi v(0) at 0).
Error at finite t: O(1/t^2) in the march.
## 2. The closed form for round births
Even shear, no wall: v = v0 k_perp^2/|k(xi)|^2, k(xi) = (0, k_y - xi, k_z). I = (1/|k_z|) Im log(1 - xi e^{-i th}) with k_perp (cos th, sin th), times v0 k_perp. f(s)=log(1-s e^{-i th}) is analytic in a half plane, so int (Im f/s)^2 = (1/2) int |f/s|^2; write f/s = -int_0^1 dt a/(1-a s t) and do the s integral by residues:
 int (i(s)/s)^2/2 ds = (pi/ sin th) [ln(2 sin th) + (pi/2 - th') cot th'] for the unit vector, th' = th folded into (0, pi/2). (th = pi/2 gives pi ln2, the known int (atan s/s)^2.)
Average over round births: angle integral 4 int_0^{pi/2} [sin ln(2 sin) + (pi/2 - th) cos] = 8 ln2, giving 3 ln2 <v0^2>.
## 3. One root with births leaning upstream
Births = round field sheared by -a: g_b(x) = g(x-a)/e(a), negative for x<a, positive after (g odd). Phi(l) = int_0^inf e^{-lx} g_b dx. e^{la}Phi(l) = int e^{-l(x-a)} g_b; its l-derivative is -int (x-a) e^{-l(x-a)} g_b <= 0. So where Phi>0 it falls with l (rises with r = 1/l), and any level 1/(1-m)-1 > 0 is crossed once.
For g_b >= 0 any survival function w(x/r) serves, not only the exponential.
## 4. Budget of the braked model
E = Q int e^{-beta t} e(St) dt = (Q/beta) H; -uv = (Q/beta) F with H = 1 + r F (parts, de/dx = g). Steady births Q = (1-m) beta E => H = 1/(1-m), S(-uv) = m beta E. With -uv = u_tau^2 = 1: E = r/m, beta = c sqrt(E)/y, S = r beta.
## 5. Route change, one line
I left "estimate each of four times": the four are not comparable clocks, because shear gives no end at all; the question became what the stress of one birth does for ever.
## Ledger lines searched
T1048, T1093 (unbounded drift: this lift-up growth is real; only the crowd ends it), T0768, T0769, T0726, T1095, T0118, T0600, T0621, Ada-0101-7, T0416, T0316, T0350.
## Earlier start
tear.py used and confirmed (its limit is the closed form). slip.py, gain.py not used; gain.py's expectations not checked.
