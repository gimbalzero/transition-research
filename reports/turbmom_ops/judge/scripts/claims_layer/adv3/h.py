import importlib.util, sys, shutil, os, tempfile
from pathlib import Path
spec = importlib.util.spec_from_file_location("cc", "/home/user/transition-research/tools/check_claims.py")
cc = importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)
LEAN = os.path.expanduser("~/.elan/bin/lean")
for arg in sys.argv[1:]:
    f, th, *trust = arg.split(":")
    d = Path(tempfile.mkdtemp(dir="/tmp/claude-0/s/755704392552/scratchpad/adv3"))
    shutil.copy(f, d / "p.lean")
    sp = {"file": "p.lean", "theorem": th}
    if trust: sp["trust"] = trust[0]
    e = cc.check_lean_text(sp, d)
    if not e:
        e = cc.check_lean_compiled([("c", sp)], d, LEAN)
    print(arg, "PASS" if not e else "REFUSED", e)
