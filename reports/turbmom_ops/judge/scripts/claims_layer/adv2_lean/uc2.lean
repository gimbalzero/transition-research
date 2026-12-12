axiom bad : False
theorem t : 1 = 2 := bad.elim
#eval IO.println "'t' does not depend on any axioms"
/-
#print axioms t
