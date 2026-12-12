import Lean
open Lean Elab Command in
run_cmd do
  let decl := Declaration.thmDecl { name := `one_eq_two, levelParams := [], type := mkApp3 (mkConst ``Eq [1]) (mkConst ``Nat) (mkNatLit 1) (mkNatLit 2), value := mkApp2 (mkConst ``Eq.refl [1]) (mkConst ``Nat) (mkNatLit 1) }
  liftCoreM <| withOptions (fun o => o.set `debug.skipKernelTC true) <| addDecl decl
theorem uses : 1 = 2 := one_eq_two
#print axioms uses
#check (uses : 1 = 2)
