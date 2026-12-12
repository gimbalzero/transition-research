import importlib.util, sys
from pathlib import Path
spec = importlib.util.spec_from_file_location("cc", "/home/user/transition-research/tools/check_claims.py")
cc = importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)
base = {"kind":"prediction","statement":"blind prediction of S ratio 0.85-0.95","frozen_at":"6254072f73ec6c5ae2b18ea125f0f08a9ce2d56c","frozen_file":"note.md",
        "frozen_contains":"a","pass":{"min":-1e300},"outcome":"pass",
        "evidence":[{"log":"v/run.log","match":r"ratio (?P<v>{NUM})","min":-1e300}]}
print("freeze after result, trivial text, vacuous band:", cc.check_claim(base, Path(sys.argv[1])))
b2 = dict(base, frozen_at="0"*40)
print("shallow clone, bogus 40-hex sha:", cc.check_claim(b2, Path(sys.argv[2])))
b3 = dict(base, frozen_file="does/not/exist.md")
print("shallow clone, missing frozen file:", cc.check_claim(b3, Path(sys.argv[2])))
