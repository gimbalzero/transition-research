## 12-27, which test between walls would tell the forms apart? (Kunhild)

**Question.** Between no-slip walls with a held, curved mean flow, what is the smallest exact flow in which the candidate and its rivals print different things?

**Reasoning.** Exact swirls and closures live on the same modes f and share one product N_k(p,q) = <f_k, (f_p.grad)f_q + (f_q.grad)f_p>, so partners make no energy in either. Averages change by Y = R(T) - linear motion. Y mixes the source, common to all forms, with the memory. To see memory alone, restart half way as strangers:

    K = R(T | going on) - R(T | new Gaussian swirls with the same R(T/2))

K = 0 if nothing is remembered, and no path has to be followed. For a single trio m = k + q the path kernel needs its own share of the plane averages: T_ij = int <eta*_i u_j> in place of (1/2)<eta_i eta_j>, with matching shares in d, F and Z. The sum over q and -q is the judged kernel.

**Outcome.** *HINT, one hand, closures only.* On small nets, one lifetime, distance from the full form: linear + h .05 to .09 in Y and .27 to .50 in K; fixed places the same; memory off with cap .22 to .30 and 1.2 to 2.0. A design with lines is in `design.md`; not gated, not run.
**Broke on.** (a) "Drop a trio with a leg outside" can't be done with the kernel as printed: with half shares it misses by .38 to .78 on made-up cases; in time order by 1e-6. (b) The momentum reading doesn't see memory: with 6 modes memory off is hardly farther from the full form (.42) than linear + h (.33).
**Taught.**
- Averages after a sudden start are a weak witness of memory; the difference between going on and starting anew is a strong one, and favours no way of reading.
- Cutting in height does no harm to the kernel, cutting in waves does.
- On a small net the full candidate costs only about four times linear + h. Its price is a matter of the wall solve.
- With few waves and low speed, fixed places do as well as paths. Such a test can't justify paths.

**Unsure.** Whether the shares hold under a second hand; whether the box really hides them (by hand: averages there are real); how large ring errors are with 26 trios; whether anything seen in one lifetime carries over to a settled state.
**Files.** `design.md`, `tiny.py`, `see.py`, `runs.py`, `dist.py`, `noise.py`, `early.py`, `one2.py`, `kcheck.py`, logs.
