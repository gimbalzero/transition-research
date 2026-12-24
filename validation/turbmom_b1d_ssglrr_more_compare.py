"""SSG/LRR-omega on annulus, open channel, Couette-Poiseuille and injection/suction: first code against the second code
written from the TMR text, at off-row inputs. Pass line 0.1% (SPEC section 8).

Run:  python validation/turbmom_b1d_ssglrr_more_compare.py
Reads the committed logs of the two codes (turbmom_b1d_ssglrr_more, turbmom_b1d_ssglrr_tmr_offrow): the first code's
1600-cell values against the second code's extrapolated ones. Each line starts with the flow's name in the row files.
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
# first code's case name: (row flow, second code's case name)
CASES = {"annulus": ("annulus_axial", "annulus alpha 0.3"), "annulus_thin_core": ("annulus_axial", "annulus alpha 0.01"),
         "open_channel": ("open_channel", "open_channel 30000"),
         "open_channel_high_re": ("open_channel", "open_channel 500000"),
         "cp_kkh": ("couette_poiseuille", "cp_kkh P 0.0025"),
         "cp_kkh_near_zero": ("couette_poiseuille", "cp_kkh P 0.0012"),
         "cp_flowrate": ("couette_poiseuille", "cp_flowrate"), "cp_cpqs": ("couette_poiseuille", "cp_cpqs"),
         "cp_cheng": ("couette_poiseuille", "cp_cheng"), "injection": ("injection_suction", "injection")}
PAIR = re.compile(r"(Cf_inner|Cf_outer|Ub_plus|Retau_fixed|Retau_moving|Retau_fpg|Retau_top|Cf_blown|Cf_suction) "
                  r"([0-9.eE+-]+)")


def first():
    out, name = {}, None
    with open(os.path.join(HERE, "turbmom_b1d_ssglrr_more.log")) as fh:
        for line in fh:
            if not line.startswith(" ") and line.split()[0] in CASES:
                name = line.split()[0]
            elif name and "800/1600" in line:
                out[name] = {k: float(v) for k, v in PAIR.findall(line.split("800/1600")[0])}
    return out


def second():
    with open(os.path.join(HERE, "turbmom_b1d_ssglrr_tmr_offrow.log")) as fh:
        text = fh.read()
    out = {}
    for block in text.split("\n== ")[1:]:
        for line in block.splitlines():
            if line.strip().startswith("extrapolated"):
                out[block.split(":")[0]] = {k: float(v) for k, v in PAIR.findall(line)}
    return out


if __name__ == "__main__":
    a, b = first(), second()
    worst = 0.0
    for name, (flow, theirs) in CASES.items():
        mine, other = a[name], b[theirs]
        assert set(mine) == set(other), (name, mine, other)
        d = max(abs(mine[k] / other[k] - 1) for k in mine)
        worst = max(worst, d)
        print("%-18s %-20s %s  difference %.1e" % (flow, name, " ".join(
            "%s %.7g / %.7g" % (k, mine[k], other[k]) for k in mine), d))
    print("largest difference %.1e over %d cases: %s" % (worst, len(CASES), "PASS" if worst <= 1e-3 else "FAIL"))
