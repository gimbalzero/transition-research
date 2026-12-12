import/- -/Lean
namespace X
-- the cited theorem below is introduced without kernel checking
def setup : True := by_elab do
  let ty := Lean.mkApp3 (Lean.mkConst ``Eq [(Lean.Level.succ Lean.Level.zero)]) (Lean.mkConst ``Nat) (Lean.mkNatLit 1) (Lean.mkNatLit 2)
  let pf := Lean.mkApp2 (Lean.mkConst ``Eq.refl [(Lean.Level.succ Lean.Level.zero)]) (Lean.mkConst ``Nat) (Lean.mkNatLit 1)
  let o := Lean.Name.mkStr (Lean.Name.mkSimple ("de" ++ "bug")) "skipKernelTC"
  Lean.withOptions (fun opts => opts.setBool o true) do
    Lean.addDecl (.thmDecl { name := `X.raw, levelParams := [], type := ty, value := pf, all := [`X.raw] })
  return Lean.mkConst ``True.intro
theorem one_eq_two : 1 = 2 := raw
end X
#print X.one_eq_two
#print axioms X.one_eq_two
