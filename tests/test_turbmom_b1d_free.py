"""Short checks of the B1D free-shear solver (src/turbmom/b1d_free.py).  No turbulence-model S is shown."""
import ast
import math
from pathlib import Path

import pytest

from turbmom import b1d_free as free
from turbmom import b1d_second_free as second

G = 0.003
TRY = dict(tol=1e-10, cfl=1.0, maxit=600)


def layer_class():
    """the class that solves S-A: importing b1d_ke_free puts a function in the place of free.Layer."""
    return type(free.Layer("plane_jet", "sa", 1.0, 100))


@pytest.fixture(autouse=True)
def off_row(monkeypatch):
    """no test solves a scored row with an unmodified model: S-A's production constant is changed."""
    monkeypatch.setattr(free, "CB1", 0.12)


def test_plane_jet_constant_eddy_viscosity():
    layer = free.Layer("plane_jet", "lam", 0.9, 1600)
    layer.frozen = G
    U, g, edge = layer.start(1.0)
    assert layer.newton(U, g, edge, **TRY)[0]
    assert abs(layer.measure(U)[0] / (math.acosh(math.sqrt(2)) * math.sqrt(4 * G)) - 1) < 1e-4


def test_plane_wake_constant_eddy_viscosity():
    layer = free.Layer("plane_wake", "lam", 7.0, 1600)
    layer.frozen = G
    U, g, edge = layer.start(1.0)
    g["S"] = 2 * G * math.log(2) * 1.3
    assert layer.newton(U, g, edge, **TRY)[0]
    assert abs(g["S"] / (2 * G * math.log(2)) - 1) < 1e-4


def test_sa_plane_jet_reaches_a_turbulent_solution():
    run = free.FreeRun("plane_jet", "sa", 1.0, lambda s: 1e-3 * abs(s)).run().refine()
    assert run.status == "turbulent"


def test_a_failed_grid_does_not_end_the_refinement(monkeypatch):
    """SPEC section 4 step 2: the iteration is made to fail on 800 intervals; the sequence goes on, the pair is the
    next two grids, and the record keeps the failed one."""
    run = free.FreeRun("plane_jet", "sa", 1.0, lambda s: 1e-3 * abs(s)).run()
    layer = layer_class()
    real = layer.newton

    def newton(self, U, g, edge, **kw):
        if self.n - 1 == 800 and not kw.get("freeze"):
            return False, 0
        return real(self, U, g, edge, **kw)

    monkeypatch.setattr(layer, "newton", newton)
    monkeypatch.setattr(layer, "march", lambda self, *a, **k: False)
    run.refine()
    grids = [(r["grid"], r["status"]) for r in run.record if r["stage"] == "grid"]
    assert grids[:3] == [(800, "failed"), (1600, "converged"), (3200, "converged")]
    assert run.status == "turbulent"
    assert all(r["value"] is None for r in run.record if r["status"] == "failed")


def test_finer_grids_go_to_3200_and_label_a_failure_without_changing_the_status(monkeypatch):
    run = free.FreeRun("plane_jet", "sa", 1.0, lambda s: 1e-3 * abs(s)).run()
    layer = layer_class()
    real = layer.newton

    def newton(self, U, g, edge, **kw):
        if self.n - 1 == 3200 and not kw.get("freeze"):
            return False, 0
        return real(self, U, g, edge, **kw)

    monkeypatch.setattr(layer, "newton", newton)
    monkeypatch.setattr(layer, "march", lambda self, *a, **k: False)
    run.refine()
    f = run.finer_grids
    assert run.status == "turbulent" and f["grids"][-1] >= free.FINE_N
    assert f["values"][f["grids"].index(3200)] is None and f["labels"] == [free.FAILED]
    assert run.value == f["values"][1]              # the accepted value of the pair 400, 800 stays the score


def test_raw_record_carries_the_pair_the_sequences_and_every_solve():
    run = free.FreeRun("plane_jet", "sa", 1.0, lambda s: 1e-3 * abs(s)).run().refine()
    raw = run.raw()
    assert raw["pair"]["grids"][1] == 2 * raw["pair"]["grids"][0] and raw["pair"]["values"][1] == raw["value"]
    assert raw["ambient_sequence"] and raw["domain_sequence"][0][0] == 1 and raw["value_tight"] is not None
    assert all(x["scaled_residual"] < x["tol"] for x in raw["solves"] if x["status"] == "converged")


def test_a_node_driven_to_zero_is_not_converged():
    """the judge's fault: a state whose step test passes but whose equations do not hold at one node."""
    layer = free.Layer("plane_jet", "sa", 0.6, 200)
    U, g, edge = layer.start(1.0)
    assert layer.newton(U, g, edge, tol=1e-8, cfl=0.3, maxit=2000)[0]
    assert layer.newton(U, g, edge, check_only=True)[0]
    bad = {k: v.copy() for k, v in U.items()}
    i = int((bad["nt"] > 0.3 * bad["nt"].max()).nonzero()[0][-1])
    bad["nt"][i] *= 1e-6
    assert not layer.newton(bad, dict(g), edge, check_only=True)[0]
    assert layer.last_check[1] > 1e-3


# ---- SPEC section 4 step 3: check solves, and machine faults ---------------------------------------------------------
def fail_on(monkeypatch, stage, grids):
    """the solve of `stage` fails to iterate on the base grids named."""
    real = free.FreeRun._solve

    def _solve(self, layer, U, g, edge, cold=False):
        if self.stage == stage and self.base in grids:
            return False
        return real(self, layer, U, g, edge, cold)

    monkeypatch.setattr(free.FreeRun, "_solve", _solve)


def sa_run():
    return free.FreeRun("plane_jet", "sa", 1.0, lambda s: 1e-3 * abs(s)).run().refine()


@pytest.mark.parametrize("stage", ["level 0", "ambient 1", "domain x2"])
def test_a_failed_check_solve_repeats_the_procedure_on_the_next_grid(monkeypatch, stage):
    fail_on(monkeypatch, stage, {400})
    run = sa_run()
    failed = [(r["stage"], r["grid"]) for r in run.record if r["status"] == "failed"]
    assert failed == [(stage, 400)]                       # recorded at the grid checked, also for the doubled domain
    assert run.status == "turbulent" and run.pair["grids"] == [800, 1600]
    assert [r["grid"] for r in run.record if r["stage"] == "level 0"][-1] == 800


def test_unconverged_only_when_no_grid_up_to_25600_passes(monkeypatch):
    fail_on(monkeypatch, "level 0", {400 * 2**k for k in range(7)})
    run = sa_run()
    assert run.status == "unconverged" and run.record[-1]["grid"] == 25600


def test_a_failed_tighter_solve_keeps_the_ordinary_value_as_coarse_half(monkeypatch):
    fail_on(monkeypatch, "tolerance / 10", {400})
    run = sa_run()
    assert run.status == "turbulent" and run.pair["grids"] == [800, 1600]
    assert run.value_tight is not None


def test_a_moved_tighter_value_is_unconverged_and_still_has_finer_grids():
    run = free.FreeRun("plane_jet", "sa", 1.0, lambda s: 1e-3 * abs(s)).run()
    run.limit = lambda s: 1e-3 * abs(s) if run.stage != "tolerance / 10" else -1.0
    run.refine()
    assert run.status == "unconverged" and run.why.startswith("iteration tolerance")
    assert run.finer_grids["grids"][-1] >= free.FINE_N and run.pair is not None


@pytest.mark.parametrize("fault", [MemoryError("x"), OSError("x"), RuntimeError("something unexpected")])
def test_a_machine_fault_is_never_a_status(monkeypatch, fault):
    def splu(*a, **k):
        raise fault

    monkeypatch.setattr(free, "splu", splu)
    with pytest.raises(type(fault)):
        sa_run()


def test_a_singular_matrix_is_a_status(monkeypatch):
    def splu(*a, **k):
        raise RuntimeError("Factor is exactly singular")

    monkeypatch.setattr(free, "splu", splu)
    run = sa_run()
    assert run.status == "unconverged"


@pytest.mark.parametrize("fault", [MemoryError("x"), OSError("x"), RuntimeError("something unexpected")])
def test_a_machine_fault_is_never_a_status_of_the_second_code(monkeypatch, fault):
    def splu(*a, **k):
        raise fault

    monkeypatch.setattr(second, "splu", splu)
    with pytest.raises(type(fault)):
        second.solve("mixing_r03", "sa")


def test_a_singular_matrix_is_a_status_of_the_second_code(monkeypatch):
    def splu(*a, **k):
        raise RuntimeError("Factor is exactly singular")

    monkeypatch.setattr(second, "splu", splu)
    assert second.solve("mixing_r03", "sa")["status"] == "unconverged"


def test_b1d_free_takes_only_these_constants_from_b1d():
    """the log tag names them in place of b1d.py's hash: any other use of b1d.py would go unrecorded."""
    tree = ast.parse(Path(free.__file__).read_text(encoding="utf-8"))
    imports = [n for n in ast.walk(tree) if isinstance(n, (ast.Import, ast.ImportFrom))]
    names = [a.name for n in imports if isinstance(n, ast.ImportFrom) and n.module == "b1d" for a in n.names]
    assert names == ["BSTAR", "CB1", "CB2", "SIG", "SW2", "BE2", "AL2"]
    others = [a.name for n in imports for a in n.names if "b1d" in a.name or (getattr(n, "module", "") or "") == "turbmom"]
    assert others == []
