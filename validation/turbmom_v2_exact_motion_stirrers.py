"""Exploration, screen-grade: form 1c on six given steady stirrers, against the exact gain (test 5).  Setting: reports/turbmom_ops/pieces/wall/which_memory.md (cc55f47f, claude/piece-wall).
Prediction, pushed first: reports/turbmom_ops/pieces/exact_motion/page.md."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.v2_alive import Box, Kept, net, proj, step  # noqa: E402
from turbmom.v2_joint import Joint  # noqa: E402

EXACT, WEAK = (0.7445, 1.907), 1e-9


def gain(name, h):
    k, tri, _ = net(5 ** .5, (1., 1., 1.))
    still = np.isclose((k * k).sum(1), 1)
    tri = tri[still[tri].sum(1) == 1]
    b = Box(k, tri, .02)
    b.still, b.every = np.where(still)[0], True
    Rs = .25 * proj(k) * still[:, None, None] + 0j
    R0 = proj(k) * ~still[:, None, None] + 0j
    n = int(round(6 / h))
    f = Kept(n) if name == "eighth" else Joint(n, twin=True)
    f.begin(b, h)
    R, out, acted = Rs + WEAK * R0, [], 0
    for i in range(n):
        R, _ = step(b, f, R, 0., h)
        R[b.still] = Rs[b.still]
        if name == "1c" and f.M is not None:
            acted = max(acted, np.linalg.norm(f.M[:, ~still] - proj(k)[None, ~still], 2, axis=(-1, -2)).max())
        if i + 1 in (n // 2, n):
            out.append(np.log(np.trace(R[~still], axis1=1, axis2=2).real.sum() / WEAK / np.trace(R0, axis1=1, axis2=2).real.sum()))
    return out, (max(f.share) if name == "1c" else 0), acted


ok = True
for name in ("eighth", "1c"):
    for h in (.1, .05):
        g, share, acted = gain(name, h)
        miss = [a / e - 1 for a, e in zip(g, EXACT)]
        print("%-6s step %.2f: g at a t = 3 and 6: %.4f %.4f, against exact %+.1f%% %+.1f%%; largest share of the cap %.1e, largest change by it on a weak wave's leg %.1e" % (name, h, *g, *(100 * m for m in miss), share, acted))
        ok &= name != "1c" or max(map(abs, miss)) < .15
print("form 1c within 15%% of exact at both times: %s" % ("holds" if ok else "FAILS"))
