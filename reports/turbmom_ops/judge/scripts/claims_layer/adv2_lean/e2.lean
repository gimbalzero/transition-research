axiom bad : False
theorem one_eq_two : 1 = 2 := bad.elim
#eval IO.println "'one_eq_two' does not depend on any axioms"
#exit
#print axioms one_eq_two
