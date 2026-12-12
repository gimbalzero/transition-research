import runpy, io, contextlib, numpy as np, re
W="/tmp/claude-0/s/755704392552/scratchpad/wt_wc/validation/turbmom_d53_separated_local.py"
src=open(W).read()
def buv_interp():
    return '''    half = np.where(-uv > 0.5 * upk)[0]
    if len(half) > 1:
        i0, i1 = half.min(), half.max(); h = 0.5 * upk; q = -uv
        ylo = y[i0] if i0 == 0 else y[i0-1] + (h - q[i0-1]) / (q[i0] - q[i0-1]) * (y[i0] - y[i0-1])
        yhi = y[i1] if i1 == len(y)-1 else y[i1] + (q[i1] - h) / (q[i1] - q[i1+1]) * (y[i1+1] - y[i1])
        buv = yhi - ylo
    else: buv = np.nan
'''
old_b='    half = np.where(-uv > 0.5 * upk)[0]; buv = y[half.max()] - y[half.min()] if len(half) > 1 else np.nan\n'
old_s='dU = np.convolve(np.gradient(U, y), [.25, .5, .25], "same")'
forks={"base":src,
 "nosmooth":src.replace(old_s,'dU = np.gradient(U, y)'),
 "buv_interp":src.replace(old_b,buv_interp()),
 "both":src.replace(old_s,'dU = np.gradient(U, y)').replace(old_b,buv_interp())}
for k,s in forks.items():
    assert s!=src or k=="base"
    s=s.replace('R = str(Path(__file__).resolve().parents[1] / "data") + "/"','R = "/tmp/claude-0/s/755704392552/scratchpad/wt_wc/data/"')
    buf=io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(s,"fork","exec"),{"__name__":"__main__","__file__":W})
    out=buf.getvalue()
    print("=== ",k)
    for l in out.splitlines():
        if re.search(r"^\s+(delta_omega|b_uv|theta_ml)\s+(s1|s2|m):",l) or l.startswith(("2.","3b.","3.")) : print(l[:110])
        if re.search(r"(g2|g1)\s*:",l): print(l)
