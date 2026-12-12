import/- x -/Lean
example : True := by_elab do
  return Lean.mkConst ``True.intro
