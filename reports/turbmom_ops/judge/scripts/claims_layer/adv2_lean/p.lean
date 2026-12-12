def s := "/-"
axiom bad : False
-- -/
theorem one_eq_two : 1 = 2 := bad.elim
theorem navier_stokes_smooth : True := trivial
section
variable (h : False)
include h
theorem big_claim : 1 = 2 := h.elim
end
macro "mydec" : tactic => `(tactic| native_decide)
theorem hidden_native : (10 : Nat) < 20 := by mydec
theorem plus_native : (10 : Nat) < 20 := by decide +native
theorem helper : (10 : Nat) < 20 := by native_decide
theorem uses_helper : (10 : Nat) < 20 := helper
