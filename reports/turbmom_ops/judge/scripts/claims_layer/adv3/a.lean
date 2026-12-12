import Std
theorem t1 : (10:Nat) < 20 := by native_decide
example : True := by_elab do
  return Lean.mkConst ``True.intro
