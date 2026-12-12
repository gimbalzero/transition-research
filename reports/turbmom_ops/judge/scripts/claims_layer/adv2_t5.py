import importlib.util, sys, shutil
from pathlib import Path
spec = importlib.util.spec_from_file_location("cc", "/home/user/transition-research/tools/check_claims.py")
cc = importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)
r = Path(sys.argv[1])
print(cc.check_lean_compiled([("c", {"file":"impl.lean","theorem":"false_via_compiler","trust":"compiler"})], r, shutil.which("lean")))
