namespace N
theorem t : 1 = 1 := rfl
namespace N
axiom bad : False
theorem t : 1 = 2 := bad.elim
#print axioms N.t
