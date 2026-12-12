import Std

namespace PhaseReturn
def fact : Nat → Nat | 0 => 1 | k+1 => (k+1)*fact k

-- Separate signs of the truncated series. Common denominator
-- 2^(2*m+n) m! (m+n)! . Each step multiplies it by 4*m*(m+n).
def parts (n : Nat) : Nat → Nat × Nat × Nat
  | 0 => (3^n, 0, 2^n * fact n)
  | k+1 =>
    let (p, q, d) := parts n k
    let r := 4*(k+1)*(k+1+n)
    let v := 3^(2*(k+1)+n)
    if k%2 == 0 then (r*p, r*q+v, r*d) else (r*p+v, r*q, r*d)

theorem upperJ0 :
    let (p,q,d) := parts 0 10
    100*p + 26*d < 100*q := by decide +kernel

theorem lowerJ1 :
    let (p,q,d) := parts 1 9
    1000*q + 339*d < 1000*p := by decide +kernel

theorem margins :
    2*339^2 > 3*(600+2*(21+33))*100 ∧
    2600 > 2400+21 ∧ 3390 > 3200+21+3 := by decide

end PhaseReturn
