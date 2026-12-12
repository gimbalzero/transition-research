import importlib.util, tempfile
from pathlib import Path
spec = importlib.util.spec_from_file_location("cc", "/home/user/transition-research/tools/check_claims.py")
cc = importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)
r = Path(tempfile.mkdtemp(dir="."))
(r/"v").mkdir(); (r/"v"/"a.py").write_text("print('model U+ 23.0')\n"); (r/"v"/"a.log").write_text("model U+ 23.0\n")
for m in [r"w?x?y?z?(?P<v>0)", r"[wxyz](?P<v>0)", r"(?!wxyz)(?P<v>0)", r"(?<!wxyz)(?P<v>0)", r"(?:wxyz)?(?P<v>0)", r"(?P<v>0)(?:wxyz)?"]:
    print(m, cc.check_evidence({"log":"v/a.log","match":m,"text":"0"}, r, text_only=True)[0])
