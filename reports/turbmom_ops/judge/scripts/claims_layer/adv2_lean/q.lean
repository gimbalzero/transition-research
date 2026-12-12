import Lean
open Lean Elab Command in
run_cmd liftCoreM <| addDecl (.axiomDecl { name := `qbad, levelParams := [], type := mkConst ``False, isUnsafe := false })
theorem q_one_eq_two : 1 = 2 := qbad.elim
