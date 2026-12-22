"""Short checks of the B1D free-shear solver (src/turbmom/b1d_free.py).  No turbulence-model S is shown."""
import math

from turbmom import b1d_free as free

G = 0.003
TRY = dict(tol=1e-10, cfl=1.0, maxit=600)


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
    real = free.Layer.newton

    def newton(self, U, g, edge, **kw):
        if self.n - 1 == 800 and not kw.get("freeze"):
            return False, 0
        return real(self, U, g, edge, **kw)

    monkeypatch.setattr(free.Layer, "newton", newton)
    monkeypatch.setattr(free.Layer, "march", lambda self, *a, **k: False)
    run.refine()
    grids = [(r["grid"], r["status"]) for r in run.record if r["stage"] == "grid"]
    assert grids[:3] == [(800, "failed"), (1600, "converged"), (3200, "converged")]
    assert run.status == "turbulent"
    assert all(r["value"] is None for r in run.record if r["status"] == "failed")


def test_finer_grids_go_to_3200_and_label_a_failure_without_changing_the_status(monkeypatch):
    run = free.FreeRun("plane_jet", "sa", 1.0, lambda s: 1e-3 * abs(s)).run()
    real = free.Layer.newton

    def newton(self, U, g, edge, **kw):
        if self.n - 1 == 3200 and not kw.get("freeze"):
            return False, 0
        return real(self, U, g, edge, **kw)

    monkeypatch.setattr(free.Layer, "newton", newton)
    monkeypatch.setattr(free.Layer, "march", lambda self, *a, **k: False)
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
