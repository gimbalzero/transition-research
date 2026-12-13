"""Result 112 (copy of the Result 106 script, Result 52 column, turbmom_r112_* files), configuration R5 (iterative, non-marched rows only): R1 settings (every listed cap x10) started with
the warm-start option from the R2y solution of the same job interpolated onto the primary grid; for cpflow the
ownership freeze at iteration 3000 instead of 300.  Run for every job with a row where |d(R1,R0)| > 2%,
|d(R2y,B)| > 2%, |d(R2x,B)| > 2% (0 for rows with no step knob) or a * persists in R1 (turbmom_r112_classify_common).
Ratio rows trigger no R5 of their own.  K-series Richardson pair: both solves of the pair are warm-started, each from
the R2y solve of the same pair position (2401 from 4801, 4801 from 9601).  Couette-Poiseuille rows (brentq over
many inner solves): every inner solve starts from the R2y job's last inner solve (the one nearest the root).

    python validation/turbmom_r112_R5.py [--jobs 4]   -> .log, .json
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r112_common as C  # noqa: E402
import turbmom_r112_run_common as RN  # noqa: E402
import turbmom_r112_classify_common as K  # noqa: E402


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--jobs", type=int, default=4); a = ap.parse_args()
    D = K.Data()
    trig = {}
    for col in C.COLS:
        for key in C.ROWKEYS:
            w = D.r5_trigger(col, key)
            if w:
                jk, _ = D.job("R0", col, key)
                trig.setdefault(jk, []).append(f"{key}: {', '.join(w)}")
    st = RN.load_states(C.V / "turbmom_r112_R2y_states.npz")
    J2 = C.load("R2y")
    inits, freeze, lines = {}, {}, ["", "4. R5 jobs, triggers and warm starts"]
    jobs_run = set()
    for jk in sorted(trig):
        src = J2["jobs"][jk].get("alias_of", jk)
        s = st.get(src, {})
        ini = {}
        for lp, lst in s.items():
            ini[lp] = lst[-1] if lp in ("sigma.parallel", "sigma.parallel_komega") and jk.split("|")[1] == "kkh" else lst
        inits[jk] = ini
        if "cpflow.solve" in s:
            freeze[jk] = 3000
        jobs_run.add(jk)
        lines.append(f"   {jk}: warm start from R2y {src} ({', '.join(f'{lp} x{len(v)}' for lp, v in s.items()) or 'NO STATE'})"
                     + (", cpflow freeze 3000" if jk in freeze else "") + "; triggers: " + "; ".join(trig[jk]))
    if not trig:
        lines.append("   none triggered")
    cfg, mult = C.config("R5")
    jobs, alias = RN.plan("R5", cfg, select=lambda c, k, x: RN.jkey(c, k, x) in jobs_run)
    # an aliased job (shared computation) is run under the key that was planned; give it that key's warm start
    for c, k, x in jobs:
        kk = RN.jkey(c, k, x)
        if kk not in inits:
            for al, tgt in alias.items():
                if tgt == kk and al in inits:
                    inits[kk] = inits[al]; freeze.update({kk: freeze[al]} if al in freeze else {})
    for al in list(alias):
        if alias[al] not in {RN.jkey(*j) for j in jobs}:
            alias.pop(al)
    out, _ = RN.run("R5", jobs, alias, cfg, mult, processes=a.jobs, inits=inits, freeze=freeze, est=RN.r0_est())
    RN.write("R5", cfg, mult, out, extra_lines=lines, extra_json=dict(triggers=trig),
             note="R1 caps, warm start from the R2y solution (iterative non-marched rows where triggered)")


if __name__ == "__main__":
    main()
