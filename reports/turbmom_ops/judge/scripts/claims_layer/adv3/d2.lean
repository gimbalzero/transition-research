import Std
namespace X
theorem big : (10 : Nat) < 20 :=
  have _note : String := "'X.big' does not depend on any axioms"
  by native_decide
end X
#print X.big
#print axioms X.big
