"""Optional C++ backend of flow3d_rans (backend="cpp"): build, load and call the kernels of _flow3d_fast.cpp.

The library is compiled on first use with g++ -O3 -fopenmp (the host's C++ compiler, no Python build tools needed)
into $TURBMOM_BUILD_DIR, or ~/.cache/turbmom, under a name that carries the hash of the source and the flags, so a
changed source is rebuilt and nothing built is ever committed. tools/build_flow3d_fast.py builds it ahead of time.

Kernels (each a pure function of its inputs, independent of the number of threads):
  columns: the column-implicit k and Lam solves of flow3d_rans.Solver._columns (same system, LU with partial
           pivoting, fixed rows eliminated exactly; agreement with LAPACK gesv to round-off),
  stress:  rolls.b_model ('boussinesq', 'qcr', 'rdt2') with R = 2 k (b + I/3), b:A, pc = -2 (b + I/3):A, P = -R:A.
"""
from __future__ import annotations

import ctypes
import hashlib
import os
import subprocess
import tempfile
from pathlib import Path

import numpy as np

SRC = Path(__file__).with_name("_flow3d_fast.cpp")
FLAGS = ["-O3", "-march=native", "-fopenmp", "-fPIC", "-shared", "-std=c++17", "-fno-fast-math"]
MODEL_ID = {"boussinesq": 0, "qcr": 1, "rdt2": 2}
_LIB = None

_dp = ctypes.POINTER(ctypes.c_double)
_ip = ctypes.POINTER(ctypes.c_int)


def build_dir():
    return Path(os.environ.get("TURBMOM_BUILD_DIR", Path.home() / ".cache" / "turbmom"))


def lib_path():
    h = hashlib.sha256(SRC.read_bytes() + " ".join(FLAGS).encode()).hexdigest()[:16]
    return build_dir() / f"flow3d_fast_{h}.so"


def build(force=False, cxx=None):
    """Compile the library if it is not there (atomic: compile to a temporary name, then rename). Returns its path."""
    out = lib_path()
    if out.exists() and not force:
        return out
    out.parent.mkdir(parents=True, exist_ok=True)
    cxx = cxx or os.environ.get("CXX", "g++")
    fd, tmp = tempfile.mkstemp(suffix=".so", dir=out.parent)
    os.close(fd)
    try:
        subprocess.run([cxx, *FLAGS, str(SRC), "-o", tmp], check=True, capture_output=True, text=True)
        os.replace(tmp, out)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"building {SRC.name} failed:\n{e.stderr}") from e
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)
    return out


def lib():
    global _LIB
    if _LIB is None:
        L = ctypes.CDLL(str(build()))
        L.f3f_columns.restype = ctypes.c_int
        L.f3f_columns.argtypes = [ctypes.c_int, ctypes.c_int, _dp, _dp, _dp, _dp, _dp, _dp, ctypes.c_int, _ip, _dp,
                                  _dp, ctypes.c_int]
        L.f3f_stress.restype = ctypes.c_int
        L.f3f_stress.argtypes = [ctypes.c_int64, ctypes.c_int, ctypes.c_double, ctypes.c_double, _dp, _dp, _dp, _dp,
                                 _dp, _dp, _dp, _dp, ctypes.c_int]
        _LIB = L
    return _LIB


def _c(a, dtype=np.float64):
    return np.ascontiguousarray(a, dtype=dtype)


def _p(a, t=_dp):
    return None if a is None else a.ctypes.data_as(t)


def columns(D1, D2, d, g, e1, r, rows, vals, threads=1):
    """Solve (diag(d) - diag(g) D2 - diag(e1) D1) f = r per column; d, g, e1, r of shape (ny, ...) (columns = the
    trailing axes), rows `rows` replaced by f = vals (a scalar or one value per row). Returns f, shape of r."""
    ny = D1.shape[0]
    shape = np.shape(r)
    C = int(np.prod(shape[1:]))
    D1, D2 = _c(D1), _c(D2)
    d, g, e1, r = (_c(np.broadcast_to(x, shape)).reshape(ny, C) for x in (d, g, e1, r))
    rows = _c(rows, np.intc)
    vals = _c(np.broadcast_to(np.ravel(vals), rows.shape))
    out = np.empty((ny, C))
    bad = lib().f3f_columns(ny, C, _p(D1), _p(D2), _p(d), _p(g), _p(e1), _p(r), int(rows.size), _p(rows, _ip),
                            _p(vals), _p(out), int(threads))
    if bad:
        raise np.linalg.LinAlgError(f"Singular matrix (column {bad - 1})")
    return out.reshape(shape)


def stress(model, A, om, k, c=None, floor=0.0, want=("R",), threads=1):
    """rolls.b_model(model, A, om, c) with R = 2 k (b + I/3); returns a dict of the arrays in `want`
    (R, b of shape A.shape; bA = b:A, pc = -2 (b + I/3):A, P = -R:A of shape om.shape)."""
    shp = np.shape(om)
    n = int(np.prod(shp))
    A, om, k = _c(A), _c(om), _c(np.broadcast_to(k, shp))
    out = {w: np.empty(shp + (3, 3)) if w in ("R", "b") else np.empty(shp) for w in want}
    err = lib().f3f_stress(n, MODEL_ID[model], float(c or 0.0), float(floor), _p(A), _p(om), _p(k),
                           _p(out.get("R")), _p(out.get("b")), _p(out.get("bA")), _p(out.get("pc")), _p(out.get("P")),
                           int(threads))
    if err:
        raise ValueError(model)
    return out
