"""fp93c (DERIV_LRA_T 9.22.7, check D11): bit-identical checkpoint resume of fp67 MEMFORM=optriad (rival a8).
Code smoke from the converged a5 n48 state (states_a6/smoke_a5_n48_run.npz), production quadrature (NR 96, NPSI 8;
second amendment 17:10 UTC, before any D11 result: with the reduced NR 16 / NPSI 4 the cross-form GMRES converged too
slowly, iteration 0 not done after 55 min, while at full quadrature one angle solves in 7 s, fp93f), NT 8, TMAX5 40,
NSTEP5 2000, NTAU 16, SBP4 A7, Galerkin L, shear weight.  (Amended 16:15 UTC before any D11 result:
the n24 start of the first version blows up in the response, max m 190, as 9.17 found at n24, and its cross solve did
not finish; nothing is read from that.)
Run A: 2 iterations uninterrupted (CKPT=1).  Run B: 1 iteration (CKPT=1, which writes the checkpoint after it 0), then
the same command with 2 iterations and RESUME=1 (what tools/run_resumable.sh does after a kill).
Rule: final state arrays equal bit for bit (np.array_equal, NaN-equal), and the iteration lines of A equal those of B
(first part + resumed part) with the run time removed.  Prints the a8 smoke lines of run A for information
(GMRES residual, min eig, status); no kappa, I, P_tot or E.  R1 (ARPACK) is skipped in this smoke (NOARPACK=1,
first run of 15:11 killed after 12 min in R1 at n24): resume identity does not involve R1; the status line says so."""
import os, re, subprocess, sys, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); py = sys.executable
tmp = tempfile.mkdtemp(prefix="fp93c_")
env0 = dict(os.environ, NT="8", NPSI="8", NWORK="4", G7FORM="sbp4", LFORM="galerkin", SHEAR="1", TMAX5="40",
            NSTEP5="2000", NTAU="16", MEMFORM="optriad", CKPT="1", NOARPACK="1", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1",
            MKL_NUM_THREADS="1")
env0.pop("RESUME", None)
cmd = lambda its: [py, os.path.join(HERE, "fp67_a6m_solve.py"), "48", str(its), "1.0", "96", "0.256", "30", "0.01",
                   os.path.join(HERE, "states_a6", "smoke_a5_n48_run.npz")]
run = lambda its, out, **kw: subprocess.run(cmd(its), cwd=HERE, env=dict(env0, OUT=out, **kw), capture_output=True, text=True)
strip = lambda s: [re.sub(r"\[\d+s\]", "", l).rstrip() for l in s.splitlines() if not l.startswith("resumed from")]
A = run(2, os.path.join(tmp, "A")); assert A.returncode == 0, A.stderr[-3000:]
B1 = run(1, os.path.join(tmp, "B")); assert B1.returncode == 0, B1.stderr[-3000:]
B2 = run(2, os.path.join(tmp, "B"), RESUME="1"); assert B2.returncode == 0, B2.stderr[-3000:]
a, b = np.load(os.path.join(tmp, "A.npz")), np.load(os.path.join(tmp, "B.npz"))
same = a.files == b.files and all(np.array_equal(a[k], b[k], equal_nan=True) for k in a.files)
la = [l for l in strip(A.stdout) if l.startswith("it ") or l.startswith("a8 status")]
lb = [l for l in strip(B1.stdout) if l.startswith("it ")] + [l for l in strip(B2.stdout) if l.startswith("it ") or l.startswith("a8 status")]
print("run A output (n24 code smoke, information only):")
for l in strip(A.stdout):
    print("   " + l)
print(f"D11: state arrays {a.files} bit-identical {same}; iteration and status lines identical {la == lb} "
      f"({len(la)} lines) -> {'PASS' if same and la == lb else 'FAIL'}")
