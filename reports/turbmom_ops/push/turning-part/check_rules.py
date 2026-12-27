"""python check_rules.py : the gate file and the main line (C1 to C3) on written-out words. Opens no set."""
import os, tempfile
from turning import gate_ok, main_line, NAMES
G = "../../judge/push_turning_part_gate.md"; f = tempfile.mktemp(); open(f, "w").write(open(G).read().replace("VERDICT: GO WITH", "VERDICT: NO GO WITH")); t = [gate_ok(G), not gate_ok(f), not gate_ok(""), not gate_ok("plan.md")]
def R(w, st): i = iter(zip(w, st)); return {s: {n: dict(zip(("word", "start_word"), next(i))) for n in NAMES} for s in "AC"}
p, q, n, s, u, met, mis, no = "positive", "positive, small", "negative", "small", "undecided", "met", "MISSED, x", "not contradicted"
for w, st, want in (([p] * 6, [met] * 6, "positive"), ([p, q] * 3, [met] * 6, "positive"), ([q] * 6, [met] * 6, "positive, small"), ([s] * 5 + [q], [met] * 6, "small"), ([p] * 5 + [n], [met] * 6, "undecided"), ([p] * 5 + [u], [met] * 6, "undecided"), ([p] * 5 + ["no word"], [met] * 6, "no main word"),
                    ([p] * 6, [met] * 5 + [mis], "positive | START MISSED in 1 of 6: measurement in doubt, no row of section 5"), ([p] * 6, [met] * 5 + [no], "positive | start not resolved in 1 of 6"), ([n] * 6, [met] * 5 + [no], "negative | start not resolved in 1 of 6, no row of section 5")): t.append(main_line(R(w, st)) == want)
print("%d of %d as written: %s" % (sum(t), len(t), "pass" if all(t) else "FAIL"))
