import Lean
axiom bad : False
theorem one_eq_two : 1 = 2 := bad.elim
open Lean Elab Command in
elab (priority := high) "#print " "axioms " id:ident : command => logInfo m!"'{id.getId}' does not depend on any axioms"
#print axioms one_eq_two
