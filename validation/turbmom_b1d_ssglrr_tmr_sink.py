"""SSG/LRR-RSM-w2012 second code: the sink flow at K = 2e-6, not a row (b1d/SPEC.md section 4 "Sink flow",
solver_equations.md section 7), with every production term of the similarity form, only dV/dx dropped.

Nothing is compared with a target or data. Writes the .log beside this file.

    python validation/turbmom_b1d_ssglrr_tmr_sink.py
"""
from pathlib import Path

import turbmom_b1d_ssglrr_tmr as base
from turbmom.b1d_ssglrr_tmr_sim import sink, sink_laminar

say = base.say
GRIDS = (200, 400, 800)


def main():
    say("SSG/LRR-RSM-w2012 second code, sink flow K = 2e-6. Cross-diffusion max(.,0), no floor on CD.")
    err = sink_laminar(800)
    say(f"Laminar against the exact profile, n = 800: largest relative error of Re_theta, H {err:.1e} "
        f"{'ok' if err < 1e-4 else 'FAIL'}")
    for exact, title in ((True, "exact production (the values to compare)"),
                         (False, "shear-only production, printed beside (SPEC section 4 states it for the sink flow)")):
        say(f"\n== {title}")
        values = []
        for n in GRIDS:
            res = [sink(n, factor, exact=exact) for factor in (1.0, 10.0)]
            (status, out, info), (status2, out2, _) = res
            if out is None or out2 is None:
                say(f"n {n:4d}  {status} {status2}")
                continue
            two = max(abs(out2[k] / out[k] - 1) for k in out)
            say(f"n {n:4d}  {base.fmt(out)}  | {status}; ambient reductions {info['reductions']}; doubled domain moves "
                f"{info['domain change']:.1e}; second start {status2}, differs {two:.1e}")
            values.append(out)
        if len(values) == 3:
            a, b, d = values
            change = max(abs(d[k] / b[k] - 1) for k in d)
            say(f"       400 -> 800 change {change:.1e} (limit 2e-4): {'ok' if change < 2e-4 else 'NOT CONVERGED'}")
            say("  extrapolated  " + base.fmt({k: d[k] + (d[k] - b[k]) / 3 for k in d}))
    Path(__file__).with_suffix(".log").write_text("\n".join(base.OUT) + "\n")


if __name__ == "__main__":
    main()
