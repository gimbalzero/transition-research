import Std

namespace Generated

-- Clear denominators in the leading three-wave lower bound.
theorem triple_lower (d : Nat) :
    2 * (d^2 + 9*d + 12) > 2 * (d^2 + 5*d + 4) := by omega

-- Independent phases must balance separately. A force term with
-- a nonzero mean carrier and at least four random leaves has degree >= 5.
theorem four_inputs (p q r m n : Nat) (mass : n = 2*(p+q+r+m)+1)
    (random : 2*(p+q+r) ≥ 4) : n ≥ 5 ∧ n % 2 = 1 := by omega

-- Any two nonzero opposite horizontal modes that merge produce a mean.
-- Label signed horizontal components by integers.
theorem opposite_pair (x z a b : Int) (hx : x+a = 0) (hz : z+b = 0) :
    a = -x ∧ b = -z := by omega

-- With epsilon <= 10^-6 the coefficient tail ratios are <= 648/10^12.
theorem force_bound :
    1000 * 4 * 132 * 9^7 * 12 < 4 * 8 * (10^12 - 648) := by decide

theorem triple_bound :
    10000 * 42 * 9^6 * 12 < 3 * (10^12 - 648) := by decide

theorem total_bound :
    10^6 * 4 * 14 * 9^5 * 2 < 2 * 4 * (10^12 - 648) := by decide

-- On 1 <= n/d <= 10, the ratio D/(D+2)^2 is at least 10/144.
theorem interval (n d : Nat) (lo : d ≤ n) (hi : n ≤ 10*d) :
    10*(n + 2*d)^2 ≤ 144*n*d := by
  obtain ⟨u, hu⟩ := Nat.exists_eq_add_of_le lo
  have a := Nat.mul_le_mul_right u hi
  have expanded : n*n = n*d + n*u := by rw [← Nat.mul_add, ← hu]
  have expandedD : n*d = d*d + d*u := by rw [← Nat.mul_add, ← hu, Nat.mul_comm]
  have b := Nat.mul_le_mul_right d lo
  have c := Nat.mul_le_mul_right d hi
  rw [Nat.mul_assoc] at a
  simp only [Nat.pow_two, Nat.add_mul, Nat.mul_add, Nat.mul_assoc,
    Nat.mul_left_comm n 2, Nat.mul_left_comm d 2, Nat.mul_comm d n] at *
  omega

theorem positive_gap : 23 * 10 * 1000 > 8 * 144 * 100 ∧
    3 * 10 * 1000 > 8 * 144 * 4 := by decide

end Generated
