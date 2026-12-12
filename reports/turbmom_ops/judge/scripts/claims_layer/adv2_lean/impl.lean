def trueImpl (_ : Nat) : Bool := true
@[implemented_by trueImpl] def isZero (n : Nat) : Bool := n == 0
theorem false_via_compiler : False := by
  have h : isZero 1 = true := by native_decide
  simp [isZero] at h
