"""Run the frozen blind cases of LINSHAPE_FREEZE.md (planes from the file headers only) at the frozen resolutions."""
import json, os, sys
import fp26_linear_shape as f
HERE = os.path.dirname(os.path.abspath(__file__))
cases = json.load(open(os.path.join(HERE, "fp26_cases.json")))
c = f.orszag_check()
print(f"self-check 1, Orr-Sommerfeld: c = {c.real:.8f} {c.imag:+.8f} i", flush=True)
for re, cs in cases.items():
    for N, ngeo in cs["runs"]:
        out = f.run(int(re), N, ngeo, cs["planes"], cs["alp"], cs["bet"], cs["nx1"], cs["nz1"])
        json.dump(out, open(os.path.join(HERE, f"fp26_blind_Re{re}_N{N}_g{ngeo}.json"), "w"), indent=1)
        print(f"Re {re} N {N} ngeo {ngeo}: Re_tau {out['ret']:.1f}, Lyapunov residual {out['lyap_residual']:.1e}", flush=True)
        for yp, r in zip(out["planes"], out["rows"]):
            print(f"  y/h {yp:.4f} y+ {yp*out['ret']:6.1f}: a_uv {r['a_uv']:.4f} m_uv {r['m_uv']:.3f} | a_vv {r['a_vv']:.3f} "
                  f"m_vv {r['m_vv']:.2f} a_uu {r['a_uu']:.3f} m_uu {r['m_uu']:.2f} -uv/vv {-r['uv_over_vv']:.3f}", flush=True)
