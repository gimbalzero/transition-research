# Putting your exchange into the alive test
Program: `src/turbmom/v2_alive.py`. Marks and results so far: [alive_test.md](alive_test.md). It has not been checked by a second code or a judge. **For wall flow every word it gives is a warning, never a kill:** life in uniform shear is neither necessary nor sufficient between walls ([ruling](../../judge/version2_wall_first_page_derivation.md)).

1. **Your form is closed for T with memories G of the three swirls?** Copy the class `Kept`. Only its fading changes: in `advance` and `response`, replace `b.curve(R, k, self.s)[1]` by your own matrix per age and wave, F[age, wave, 3, 3], positive, acting on velocity. The exact motion with shear is already in.
2. **Something else?** Write a class with `begin(box, dt)`, `exchange(R, k)` giving dR/dt of every wave, `advance(R, k, kmid, dt)`, `remap(m)` (empty if you store nothing). `box.coef`, `box.source`, `box.receive` give the exact triad coefficients, the exact Gaussian source and the return to R.
3. **First** add your class to `validation/turbmom_v2_alive_checks.py`: energy zero (P1) and the short-time gain from a streak (P3). P3 found a real error of mine; don't skip it.
4. **Test 1**, seconds: add a branch in `growth()` of `validation/turbmom_v2_alive_streak.py`. **Test 2**, one to ten minutes: `run()` in `validation/turbmom_v2_alive_shear.py`.
5. Write your prediction and push it before you run. Use your own copies of the two scripts, so that the logs here still replay.

R[k]^{ab} = <u^a u^b*>; a mirror wave holds the conjugate; triads are stored once with k + p + q = 0.

**Since the ruling:** set `box.every = True` (or `run(job, every=True)`) so that fading runs over all stirrers, as the forms are written. Run viscosity 1/20 from start energy 1 beside 1/100. For telling memories apart use [which_memory.md](which_memory.md), not this test.
