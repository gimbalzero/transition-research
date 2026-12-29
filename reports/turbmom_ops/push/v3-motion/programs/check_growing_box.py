"""If a field repeats along x with a length L(y) that changes with height, what does zero divergence ask?  Behind ../stretch_and_repeat.md, section 3."""
import sympy as sp

x, y, z = sp.symbols("x y z", real=True)
L = sp.Function("L")(y)
# any field of period L(y) in x is a function of the phase x/L(y), of period one; two waves and a mean stand for it, with free amplitudes in y and z
ph = 2 * sp.pi * x / L
f = {}
for c in "uvw":
    f[c] = sum((sp.Function(f"{c}c{m}")(y, z) * sp.cos(m * ph) + sp.Function(f"{c}s{m}")(y, z) * sp.sin(m * ph) for m in (1, 2)), sp.Function(f"{c}0")(y, z))
assert all(sp.simplify(sp.expand_trig(e.subs(x, x + L) - e)) == 0 for e in f.values())
div = sp.diff(f["u"], x) + sp.diff(f["v"], y) + sp.diff(f["w"], z)
jump = sp.simplify(sp.expand_trig(div.subs(x, x + L)) - div)
print("divergence one length further on, less divergence here, plus L' dv/dx:", sp.simplify(sp.expand_trig(jump + sp.diff(L, y) * sp.diff(f["v"], x))))
