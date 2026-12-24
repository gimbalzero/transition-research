"""turbmom_b1d_solver_free_residual for k-omega.  Round wake is left out: it has no accepted k-omega solve on any grid
(the SPEC run), so there is nothing to evaluate."""
import turbmom_b1d_solver_free_residual as R

if __name__ == "__main__":
    R.FLOWS = tuple(f for f in R.FLOWS if f != "round_wake")
    R.main(("kw",))
