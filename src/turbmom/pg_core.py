"""Proving ground: the candidate interface and the one row type of its table.  Guide: reports/turbmom_ops/proving_ground.md.

A candidate is a Python file with NAME, CONSTANTS = {name: (value, "where it was set")} and either or both of

  wall(q, c)                      algebraic wall-layer law; returns {"nu_t": value}, {"l": length} or {"stress": value}
      q: y (wall distance), delta (half height, radius or delta99), nu, U (mean velocity), U_wall, dUdy, tau (total shear
         stress over density, signed), tau_wall (signed), Omega (frame rotation rate about the span), R_inner and R_outer
         (wall radii; inf for a flat wall), gap (distance to an opposite wall; inf without one), swirl_shear (r d(V/r)/dr).
         No name of the flow is given.  Any units.
      c: {name: value} from CONSTANTS, one number each.  l means nu_t = l^2 |dUdy|; "stress" is the turbulent shear stress
         over density, -<uv> for flow past a wall at y = 0, with the sign of tau.
      Local law (default): floats at one point.  With PROFILE = True in the file, the law is non-local: y, U, dUdy, tau and
      swirl_shear are arrays from the wall (y = 0) to delta, and it returns an array (integrals across the layer, eddies
      longer than the layer).
  TRANSPORT = "what is carried"   instead of wall(): a wall law with transport equations of its own, not testable here yet
  shear_start(R, eps, c)          state of a homogeneous turbulence with stresses R (3x3) and dissipation eps
  shear_rate(G, Om, state, c)     time derivative of the state.  G[i, j] = dU_i/dx_j in the frame used, Om the frame rotation
                                  as the tensor with Om @ x = Omega cross x.  State entries are floats (scalars) or 3x3
                                  arrays (tensors), written in the axes of the frame.
  shear_stress(G, Om, state, c)   optional: the stresses <u_i u_j> (3x3); default state["R"]
  NEEDS_DG = True                 shear_rate and shear_stress take a last argument dG, the rate of change of G
"""
from __future__ import annotations

import hashlib
import importlib.util
import math
from dataclasses import dataclass
from pathlib import Path

# MISSED is for theorems and calibration lines only; an expectation that is not a theorem reads AS_EXPECTED or DIFFERS
MET, MISSED, NA, CANT, SHOWN = "met", "MISSED", "not applicable", "cannot tell", "reported"
NOT_HERE, AS_EXPECTED, DIFFERS, WARNING = "not testable here", "as expected", "differs", "WARNING"


@dataclass
class Row:
    group: str      # EXACT, CALIBRATION, HINT
    check: str
    verdict: str
    detail: str
    proves: str = ""


class Candidate:
    def __init__(self, path):
        self.path = Path(path)
        data = self.path.read_bytes()
        self.digest = hashlib.sha256(data).hexdigest()[:8]
        spec = importlib.util.spec_from_file_location(f"pg_candidate_{self.digest}_{self.path.stem}", self.path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        self.name = getattr(mod, "NAME", self.path.stem)
        const = getattr(mod, "CONSTANTS", None)
        if const is None:
            raise ValueError(f"{self.path}: CONSTANTS is missing ({{name: (value, 'where it was set')}}; {{}} if none)")
        for key, entry in const.items():
            if not (isinstance(entry, (tuple, list)) and len(entry) == 2 and str(entry[1]).strip()):
                raise ValueError(f"{self.path}: constant {key!r} must be (value, 'where it was set')")
            if isinstance(entry[0], bool) or not isinstance(entry[0], (int, float)) or not math.isfinite(entry[0]):
                raise ValueError(f"{self.path}: constant {key!r} must be one finite number, the same in every flow")
        self.declared = dict(const)
        self.c = {k: v[0] for k, v in const.items()}
        self.wall = getattr(mod, "wall", None)
        self.shear_start = getattr(mod, "shear_start", None)
        self.shear_rate = getattr(mod, "shear_rate", None)
        self.shear_stress = getattr(mod, "shear_stress", None)
        self.transport = getattr(mod, "TRANSPORT", None)
        self.profile = bool(getattr(mod, "PROFILE", False))
        self.needs_dg = bool(getattr(mod, "NEEDS_DG", False))
        self.has_wall = self.wall is not None and not self.transport
        self.has_shear = self.shear_rate is not None
        if self.has_shear and self.shear_start is None:
            raise ValueError(f"{self.path}: shear_rate needs shear_start")
        if not (self.has_wall or self.has_shear or self.transport):
            raise ValueError(f"{self.path}: neither wall() nor shear_rate()")
