import Std
namespace Spectrum

-- 96 * n! * [t^n] of the full six-leaf term after multiplying by exp(14t).
def moment (n : Nat) : Int :=
  1454*8^n - 8004*6^n + 5643*4^n + 11772*(n:Int)*4^(n-1) -
  1904*2^n + 5856*(n:Int)*2^(n-1) -
  2592*(n:Int)*((n:Int)-1)*2^(n-2) + 2811*0^n

theorem initial :
    [0,1,2,3,4].map moment = [0,0,0,-34272,73152] ∧
    moment 5 > 96*8^5 ∧ moment 6 > 96*8^6 := by decide +kernel

-- The normalized negative terms decrease from n=7.
theorem decreasing (n : Nat) (hn : 7 ≤ n) :
    (n+1)*n ≤ 4*(n*(n-1)) := by
  have h : n+1 ≤ 4*(n-1) := by omega
  rw [Nat.mul_left_comm 4 n (n-1), Nat.mul_comm (n+1)]
  exact Nat.mul_le_mul_left n h

theorem seventh :
    (1454-96)*4^7 > 8004*3^7 + 1904 + 648*7*6 := by decide +kernel

-- Coefficient tail after dividing by epsilon^6. All signs cleared.
theorem tails :
    8*27^2 < 77^2 ∧
    20000*429*27^8 < 3*(10^18 - 16*27^2) ∧
    100*429*27^3*77^5 < 3*(10^18 - 16*77^2) ∧
    4*55*125*(5+8+15) < 127*20000 := by decide +kernel

-- Late lower bound using exp(4) > 54.
theorem late_sign :
    5*(48*(1+4+8)+16*64+3*119) < 4*54*48 := by decide +kernel

end Spectrum
