import importlib.util, sys, shutil
from pathlib import Path
spec = importlib.util.spec_from_file_location("cc", "/home/user/transition-research/tools/check_claims.py")
cc = importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)
r = Path(sys.argv[1]); exe = shutil.which("lean")
for f, th in [("p.lean","one_eq_two"),("p.lean","navier_stokes_smooth"),("p.lean","big_claim"),("p.lean","hidden_native"),("p.lean","plus_native"),("p.lean","uses_helper"),("q.lean","q_one_eq_two")]:
    sp = {"file": f, "theorem": th}
    e = cc.check_lean_compiled([("c", sp)], r, exe)
    print(f"{th:22s}", "PASSES" if not e else "rejected: " + e[0][:110])
