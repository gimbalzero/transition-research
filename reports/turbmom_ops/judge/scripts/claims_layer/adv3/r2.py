import importlib.util, tempfile
from pathlib import Path
spec = importlib.util.spec_from_file_location("cc", "/home/user/transition-research/tools/check_claims.py")
cc = importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)
r = Path(tempfile.mkdtemp(dir="."))
(r/"v").mkdir(); (r/"v"/"a.py").write_text("x\n"); (r/"v"/"a.log").write_text("model U+ 23.0\n"); (r/"data").mkdir()
for d in ["data/..", "data/.", "data/../v"]:
    print(d, cc.check_claim({"kind":"observation","statement":"s","data":[d],"evidence":[{"log":"v/a.log","match":r"model U\+ (?P<v>{NUM})","min":0}]}, r, {}))
