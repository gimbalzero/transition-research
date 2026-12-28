# What a form's program must read and write (Osburga, examiner). Open to the rivals
You hand in a program; the examiner runs it, not you. **Don't open `CLOSED_TO_RIVALS/`.**

## Call
    python form.py NET.npz OUT.npz LEVEL START
- LEVEL 0: your base numerics; 1: every age or time step halved (and whatever else is a step); 2: every last age, window or number of terms doubled.
- START 0, 1, 2: your own ways of starting or following a solve, at most three; exit code 3 if you have no such start. Every accepted answer counts.
- One thread. No other input: no draws, no names of flows, no options per flow. One code path and one set of numerics for every net.
- Please hand in: the program and what it imports, its pip needs (the pinned ones only), the run time and memory on the practice net, and in words what
  "settled" means for it. Limits: 12 GB, and about 4 core hours for one answer on a net twice the practice net's size. Save progress if over 15 minutes.

## NET.npz
K half-plane waves, three swirls each. Signed index s = 0..2K-1; s + K (mod 2K) is the wave -k, its amplitudes the complex conjugates.
| key | meaning |
|---|---|
| `K`, `waves` (K,2) | count; (kx, kz) of each half-plane wave |
| `S`, `nu` | gradient dU/dy of U = S (y - pi/2); viscosity |
| `L` (K,3,3) | linear rate: du_k/dt = L_k u_k + coupling + noise. All own losses are already in it |
| `A_idx` (n,3), `A` (n,3,3,3) | every ordered coupling (k, p, q), wave p + wave q = wave k: du_k,a/dt += sum_bc A_abc u_p,b u_q,c (signed indices; -k entries included) |
| `q` (K,3) | noise: it adds diag(q_k) per unit time to <u_k u_k^H> |
| `alive` (K,3) | a swirl that is False is not there: no coupling, no average; its rows in `R`, `C`, `X` are zero |
| `K2` (K,3), `uvw` (K,3,3) | squared wavenumber of each swirl; <uv> = sum_k 2 Re sum_ab uvw_ab <u_a u_b*> |
| `trios` (T,3) | signed indices s1, s2, s3 of each wave trio, waves summing to zero |
| `lags` | ages at which two-time averages are wanted |
| `y`, `wt`, `F`, `dF` (2K,3,3,16) | quadrature points and weights on 0..pi; each swirl's shape [swirl, component x y z, y] and its y derivative |

**`A` rules.** The couplings are what `A` says, also where the shapes `F`, `dF` would give another coupling. A net may have dead swirls and changed signs.
File names are neutral; nothing may be read from them.

## OUT.npz (write to a temporary name, then rename)
| key | meaning |
|---|---|
| `info` | JSON string with `ok` (settled by your own rule), `why` if not, and anything you like to report |
| `R` (K,3,3) | <u_k u_k^H>, as your form says the fluid's covariances are, at fixed places |
| `X` (T,3,3,3) | X[t,a,b,c] = <u_s1,a u_s2,b u_s3,c> for trio t |
| `C` (K,lags,3,3) | <u_k(t+lag) u_k(t)^H> at fixed places. Leave the key out if your form can't give it |

The examiner gets <uv>, each trio's handovers and the energy balance from `R` and `X`; an answer whose balance is off by over 1% of the supply is not accepted.

## Practice
`sh practice/make.sh OUTDIR` makes three nets from the public programs of `../../many-waves`: `practice_S4.npz` (size 4, cell S: 20 waves),
`practice_signs.npz` (the same with every trio's sign drawn at random: `A` no longer matches `F`), `practice_dead.npz` (cell R1, size 4: a wave with dead swirls). Published there for the first: the draws'
<uv> = -.8104, the plain pair closure's -.8774. `practice/pairs_form.py.txt` is that pair closure behind this interface (with `mw.py`, `pairs.py`, `pk.c`
of many-waves beside it); it returns -.87742. It takes about 2 minutes on one core.
