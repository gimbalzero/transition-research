"""D56 sketch, information only (after the decisive screen; SCREEN-GRADE): beta scan of R1 on both jets, n 1001."""
import importlib.util, sys
from pathlib import Path
import contextlib, io
spec = importlib.util.spec_from_file_location("scr", Path(__file__).with_name("screen.py"))
src = Path(__file__).with_name("screen.py").read_text().split("for kind in (\"plane_jet\", \"round_jet\"):")[0]
ns = {"__file__": str(Path(__file__).with_name("screen.py"))}
exec(compile(src, "screen.py", "exec"), ns)
for beta in (0.5, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 56.3):
    p = ns["solve"]("plane_jet", beta, 1001); r = ns["solve"]("round_jet", beta, 1001)
    print(f"[screen] beta {beta:5.1f}: plane jet S {p[0]:.4f} (x_1% {p[3]:.3f}{'' if p[1] else ', NOT conv'})   "
          f"round jet S {r[0]:.4f} (x_1% {r[3]:.3f}{'' if r[1] else ', NOT conv'})")
