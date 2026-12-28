# Pairs between two walls: the program (Wulfhild)
**Status:** check lines written, programs being written; linear part expected within 2 h, checked small solve and cost table within 5 h. Nothing odd yet.

## Check lines, written before any check runs
All on made-up nets or exact linear problems. No flow data.

| # | Check | Line |
|---|---|---|
| B1 | basis: u on both walls; divergence; energy Gram = 1 | < 1e-10 each |
| L1 | no mean flow: decay rates against the analytic Stokes rates, lowest 8 | relative 1e-9 |
| L2 | plane parabola, Re 10000, k_x = 1: least stable c = 0.23752649 + 0.00373967i (Orszag 1971, the linear equation's own answer) | 1e-7 |
| L3 | solver with coupling off and made-up stirring: G(a) against exp(La); <u u> against the Lyapunov equation | 1e-3 at the working age step, and falls when the step is halved |
| C1 | coupling: cyclic sum over the three legs; energy handed over, trio by trio, for made-up G, C | 1e-12 of the largest leg |
| C2 | exchange by transforms (heights x waves) against the straightforward sum over mode tensors | 1e-10 relative |
| C3 | on a tiny wall net with 3 modes a wave: the committed `many-waves/run/pairs.py.txt` (+ `pk.c.txt`) on the same couplings: exchange and one turn; then both solved | 1e-10; solved 1e-5 |
| C4 | exact savings (parity across the layer, mirror waves) on against off | 1e-10 |
| C5 | small stirred solve: age step halved; last age doubled | stress and energies move < 2% |
| C6 | same solve: mean momentum balance | 1e-8 |
