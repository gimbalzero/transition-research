import importlib.util, sys, shutil
from pathlib import Path
spec = importlib.util.spec_from_file_location("cc", "/home/user/transition-research/tools/check_claims.py")
cc = importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)
r = Path(sys.argv[1]); exe = shutil.which("lean")
for f, th in [("exit.lean","one_eq_two"),("guard.lean","one_eq_two"),("skip.lean","uses"),("skip.lean","one_eq_two"),("decoy.lean","X.foo"),("decoy.lean","Nat.add_comm"),("hijack.lean","one_eq_two")]:
    sp = {"file": f, "theorem": th}
    print(f, th, "text:", cc.check_lean_text(sp, r), "compiled:", cc.check_lean_compiled([("c", sp)], r, exe))
