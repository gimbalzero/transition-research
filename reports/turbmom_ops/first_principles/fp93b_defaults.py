"""fp93b (DERIV_LRA_T 9.22.7, check D5): the default (MEMFORM unset) and a5 (MEMFORM=operator) paths of fp67 are
bit-identical to fp67 before the a8 code (commit e53ff51).  One iteration at n24 (NR 32, NPSI 4, NT 4, TMAX5 10,
NSTEP5 200, SBP4 A7, Galerkin L, shear weight), from the built-in start.  Rule: the saved state arrays (r, gtab)
are equal bit for bit (np.array_equal), and the iteration lines agree with the run time removed.  MIRROR is not
implemented, so its D5 part does not apply.  No kappa, I, P_tot or E."""
import os, re, subprocess, sys, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = "e53ff51"
py = sys.executable
tmp = tempfile.mkdtemp(prefix="fp93b_")
base = os.path.join(tmp, "fp67_base.py")
with open(base, "w") as f:
    f.write(subprocess.run(["git", "show", f"{BASE}:reports/turbmom_ops/first_principles/fp67_a6m_solve.py"], cwd=HERE,
                           capture_output=True, text=True, check=True).stdout)
args = ["24", "1", "1.0", "32", "0.256", "30", "0.01"]
env0 = dict(os.environ, NT="4", NPSI="4", NWORK="4", G7FORM="sbp4", LFORM="galerkin", SHEAR="1", TMAX5="10",
            NSTEP5="200", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
env0.pop("CKPT", None); env0.pop("RESUME", None)
strip = lambda s: [re.sub(r"\[\d+s\]", "", l).rstrip() for l in s.splitlines()]
allok = True
for mf in ("", "operator"):
    outs = {}
    for tag, script in (("base", base), ("new", os.path.join(HERE, "fp67_a6m_solve.py"))):
        env = dict(env0, OUT=os.path.join(tmp, f"{tag}_{mf or 'default'}"))
        if mf:
            env["MEMFORM"] = mf
        else:
            env.pop("MEMFORM", None)
        p = subprocess.run([py, script] + args, cwd=HERE, env=env, capture_output=True, text=True)
        assert p.returncode == 0, p.stderr[-2000:]
        outs[tag] = (np.load(env["OUT"] + ".npz"), strip(p.stdout))
    (a, la), (b, lb) = outs["base"], outs["new"]
    same = all(np.array_equal(a[k], b[k]) for k in a.files) and a.files == b.files
    lines = la == lb
    allok &= same and lines
    print(f"D5 MEMFORM={mf or 'unset'}: arrays {a.files} bit-identical {same}; output lines identical {lines} "
          f"-> {'PASS' if same and lines else 'FAIL'}")
print(f"fp93b: {'PASS' if allok else 'FAIL'}")
