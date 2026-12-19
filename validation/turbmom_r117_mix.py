"""Result 117, decisive part: P86b'' on the marched mixing layers r 0.6 and 0.9 (D86 §13.3, R117 §3, §4b, §10).

Models: T = principle (today), L = principle_lea (D86 item 9'), M = rival M (today's anchor, c' = 2c - 1).
Levels (R117 §4): B = FULL (decision), R2y (mix_n 1601), R2x (mix_dx 0.005), both with Result 106's cap multipliers;
skill-grid check: 'mixn' n 2401 / 4801, Richardson order 1 (R117 §10 item 6). No held-out data, no other row.
    python validation/turbmom_r117_mix.py   -> .log, .json
"""
import json
import sys
from pathlib import Path

import numpy as np

V = Path(__file__).resolve().parent
sys.path.insert(0, str(V))
import turbmom_r117_common as K  # noqa: E402

LO, HI = 1.614, 1.635
out = []


def P(s=""):
    out.append(s)
    print(s, flush=True)


def S_of(res):
    return float(res["raw"]["S"])


def window_S(hist, r, lo, hi):
    x = np.array([q["x"] for q in hist]); dd = np.array([q["y09"] - q["y01"] for q in hist])
    k = (dd >= lo * dd[-1]) & (dd <= hi * dd[-1])
    return float(0.5 * (1 + r) / (1 - r) * np.polyfit(x[k], dd[k], 1)[0])


def remesh_in_window(anc):
    ex = anc["extents"]
    if not ex:
        return None
    span_end = ex[-1][1]
    n = 0
    for (e0, s0), (e1, s1) in zip(ex[:-1], ex[1:]):
        if e1 != e0 and 0.5 * span_end <= s1 <= span_end:
            n += 1
    return n


def main():
    jobs = []
    for r in (0.6, 0.9):
        for mk in ("T", "L"):
            for lev in ("B", "R2y", "R2x"):
                jobs.append((mk, "mix", r, lev))
            for n in (2401, 4801):
                jobs.append((mk, "mixn", (r, n), "conv"))
        for lev in ("B", "R2x"):
            jobs.append(("M", "mix", r, lev))
    R = K.run_all(jobs)
    g = lambda mk, r, lev: R[f"{mk}|mix|{r}|{lev}"]  # noqa: E731
    P("Result 117, P86b'' (decisive): marched mixing layers, T = principle, L = principle_lea (item 9'), M = rival M")
    P(f"source hash {K.src_hash()}; levels B = FULL (mix_n 801, mix_dx 0.01), R2y mix_n 1601, R2x mix_dx 0.005")
    P()
    stop = False
    for r in (0.6, 0.9):
        sT = S_of(g("T", r, "B")); rel = abs(sT / K.S_COMMITTED[r] - 1)
        word = "S_TODAY MATCH" if rel <= 1e-6 else "S_TODAY MISMATCH"
        P(f"control r {r}: fresh S_today {sT:.10f}, committed {K.S_COMMITTED[r]:.10f}, |rel| {rel:.1e}: {word}")
        stop |= word != "S_TODAY MATCH"
    if stop:
        P("STOP: S_today mismatch; nothing is scored (R117 §10 item 2)")
        V.joinpath("turbmom_r117_mix.log").write_text("\n".join(out) + "\n")
        return
    P()
    summary = {}
    for r in (0.6, 0.9):
        S = {mk: {lev: S_of(g(mk, r, lev)) for lev in ("B", "R2y", "R2x")} for mk in ("T", "L")}
        eX = {mk: max(abs(S[mk]["R2x"] / S[mk]["B"] - 1), abs(S[mk]["R2y"] / S[mk]["B"] - 1)) for mk in S}
        eR = eX["T"] + eX["L"]
        Rb = S["L"]["B"] / S["T"]["B"]; R2x = S["L"]["R2x"] / S["T"]["R2x"]; R2y = S["L"]["R2y"] / S["T"]["R2y"]
        Rext = 2 * R2x - Rb
        P(f"r {r}: S_T  B {S['T']['B']:.6f}  R2y {S['T']['R2y']:.6f}  R2x {S['T']['R2x']:.6f}   e_T {eX['T'] * 100:.3f}%")
        P(f"r {r}: S_L  B {S['L']['B']:.6f}  R2y {S['L']['R2y']:.6f}  R2x {S['L']['R2x']:.6f}   e_L {eX['L'] * 100:.3f}%")
        P(f"r {r}: R_B {Rb:.5f}  R_R2y {R2y:.5f}  R_R2x {R2x:.5f}  R_ext = 2 R_R2x - R_B {Rext:.5f}  e_R {eR * 100:.3f}%")
        if max(eX.values()) > 0.02:
            verdict = "NO VERDICT (e_X above 2%)"
        elif LO <= Rb <= HI:
            verdict = "PASS"
        elif Rb < LO * (1 - eR) or Rb > HI * (1 + eR):
            verdict = "FAIL"
        else:
            verdict = "NO VERDICT"
        P(f"r {r}: P86b'' {verdict}  (PASS band {LO}-{HI}; FAIL outside {LO * (1 - eR):.4f}-{HI * (1 + eR):.4f})")
        vf = S["L"]["R2y"] + S["L"]["R2x"] - S["L"]["B"]
        mark = "inside" if 0.06 <= S["L"]["B"] <= 0.11 else "outside"
        P(f"r {r}: mark: S_L at B {S['L']['B']:.4f} ({mark} 0.06-0.11); Result 106 form Vf = R2y + R2x - B {vf:.4f}")
        # D2 rival M
        RM = {lev: S["L"][lev] / S_of(g("M", r, lev)) for lev in ("B", "R2x")}
        P(f"r {r}: D2 rival M: S_M B {S_of(g('M', r, 'B')):.6f}  R2x {S_of(g('M', r, 'R2x')):.6f};  R_L/R_M B {RM['B']:.5f}"
          f"  R2x {RM['R2x']:.5f}")
        # D3, D4, controls
        ancB = g("L", r, "B")["anchors"]
        nd = sum(g("L", r, lev)["anchors"]["ndip"] for lev in ("B", "R2y", "R2x"))
        nc = sum(g("L", r, lev)["anchors"]["calls"] for lev in ("B", "R2y", "R2x"))
        P(f"r {r}: D3 n_dip {nd} of {nc} edge calls (B, R2y, R2x)")
        dr = {}
        for mk in ("T", "L"):
            h = g(mk, r, "B")["hist"]
            s1, s2 = window_S(h, r, 0.5, 0.75), window_S(h, r, 0.75, 1.0)
            dr[mk] = s2 / s1 - 1
            P(f"r {r}: D4 {mk}: S on dd/dd_end [0.5, 0.75] {s1:.6f}, [0.75, 1] {s2:.6f}; drift d_{mk} {dr[mk] * 100:+.3f}%;"
              f" full window {window_S(h, r, 0.5, 1.0):.6f}")
        P(f"r {r}: D4 d_L - d_T {(dr['L'] - dr['T']) * 100:+.3f} points")
        for mk in ("T", "L", "M"):
            for lev in (("B", "R2y", "R2x") if mk != "M" else ("B", "R2x")):
                q = g(mk, r, lev)
                P(f"r {r}: control {mk} {lev}: Picard at-cap {q['atcap']}; min(u) - umin {q['umin_margin']:+.4f}"
                  + (f"; remesh events in the fit window {remesh_in_window(q['anchors'])}" if mk == "L" else ""))
        # skill-grid check
        conv = {}
        for mk in ("T", "L"):
            a, b = (S_of(R[f"{mk}|mixn|({r}, {n})|conv"]) for n in (2401, 4801))
            conv[mk] = 2 * b - a
            P(f"r {r}: MIX_CONV {mk}: n 2401 {a:.6f}, n 4801 {b:.6f}, Richardson (order 1) {conv[mk]:.6f}")
        Rc = conv["L"] / conv["T"]
        cw = "within" if LO * (1 - eR) <= Rc <= HI * (1 + eR) else "OUTSIDE"
        P(f"r {r}: R_conv {Rc:.5f}: {cw} [{LO * (1 - eR):.4f}, {HI * (1 + eR):.4f}] (check only; the decision is on B)")
        win = {0.6: (1.6226, 1.6266), 0.9: (1.6244, 1.6264)}[r]          # rival A's frozen R_ext (R117 §4b)
        rb_words = "rival B (numerics) named" if verdict.startswith("NO VERDICT") and win[0] <= Rext <= win[1] else "-"
        P(f"r {r}: write-up rule (R117 §4b): {rb_words}")
        summary[r] = dict(S=S, eX=eX, eR=eR, R_B=Rb, R_R2x=R2x, R_R2y=R2y, R_ext=Rext, verdict=verdict, R_LM=RM,
                          ndip=nd, drift=dr, conv=conv, R_conv=Rc, Vf_L=vf)
        P()
    allv = [summary[r]["verdict"] for r in summary]
    word = "PASS" if all(v == "PASS" for v in allv) else ("FAIL" if any(v == "FAIL" for v in allv) else "NO VERDICT")
    P(f"VERDICT P86b'': {word} (r 0.6 {allv[0]}; r 0.9 {allv[1]})")
    V.joinpath("turbmom_r117_mix.log").write_text("\n".join(out) + "\n")
    V.joinpath("turbmom_r117_mix.json").write_text(json.dumps(K._js(summary), indent=1))


if __name__ == "__main__":
    main()
