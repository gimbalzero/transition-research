import importlib.util, sys, json
from pathlib import Path
spec = importlib.util.spec_from_file_location("cc", "/home/user/transition-research/tools/check_claims.py")
cc = importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)
R = Path("/home/user/transition-research")
ext = sys.argv[1]
c = {"kind":"observation","statement":"s","data":["data/../tools"],"evidence":[{"log":ext,"match":r"ratio (?P<v>{NUM})","min":0}]}
print("abs log outside repo, data/../tools:", cc.check_claim(c, R))
import tempfile, os
d = {"id":"Z","source":"README.md","coverage":{"status":"full","judge":"reports/turbmom_ops/judge/claims_layer_audit.md"},
     "claims":[{"id":"Z.1","kind":"exact","proof":"paper","statement":"Navier-Stokes regularity"}]}
p = Path(tempfile.mkdtemp())/"Z.json"; p.write_text(json.dumps(d))
e, meta, rows, _ = cc.check_file(p, R); print("full coverage citing a NOT UPHELD report:", e)
d["coverage"]["judge"]="README.md"; p.write_text(json.dumps(d)); print("full coverage citing README.md:", cc.check_file(p, R)[0])
print(cc.index_text([("Z", meta, rows)]).splitlines()[9])
