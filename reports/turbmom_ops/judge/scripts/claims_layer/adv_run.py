import importlib.util, json, subprocess, sys
from pathlib import Path
spec = importlib.util.spec_from_file_location("cc", "/home/user/transition-research/tools/check_claims.py")
cc = importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)
r = Path(sys.argv[1])
def show(name, c):
    print(f"{name:34s}", cc.check_claim(dict({"statement": "s"}, **c), r))
L = lambda th, **k: {"kind": "exact", "proof": "lean", "lean": dict({"file": "p.lean", "theorem": th}, **k)}
show("A lean axiom hidden by string", L("one_eq_two"))
show("B lean trivial statement", L("navier_stokes_smooth"))
show("C lean include False hyp", L("big_claim"))
show("D native via macro, no trust", L("hidden_native"))
show("E decide +native, no trust", L("plus_native"))
show("F helper native, no trust", L("uses_helper"))
show("G elaborator axiom", {"kind": "exact", "proof": "lean", "lean": {"file": "q.lean", "theorem": "q_one_eq_two"}})
show("H symbolic label on model number", {"kind": "exact", "proof": "symbolic", "evidence": [{"log": "v/model.log", "match": r"model U\+ (?P<v>{NUM})", "min": 0}]})
show("I vacuous regex+bound", {"kind": "exact", "proof": "symbolic", "evidence": [{"log": "v/model.log", "match": r"(?P<v>\d)", "min": -1e308}]})
show("J text bound echoing regex", {"kind": "exact", "proof": "symbolic", "evidence": [{"log": "v/model.log", "match": r"(?P<v>0)", "text": "0"}]})
show("K observation from model output", {"kind": "observation", "evidence": [{"log": "v/model.log", "match": r"model U\+ (?P<v>{NUM})", "equals": 23.4}]})
show("L observation, empty script", {"kind": "observation", "evidence": [{"log": "v/empty.log", "match": r"S_round (?P<v>{NUM})", "min": 0}]})
show("M exact numeric conjecture", {"kind": "exact", "proof": "paper"})
