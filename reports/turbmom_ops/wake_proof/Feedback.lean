import Std

namespace Feedback

structure Vec where
  x : Int
  y : Int
  z : Int
  deriving DecidableEq

def add (a b : Vec) : Vec := ⟨a.x+b.x, a.y+b.y, a.z+b.z⟩
def scale (c : Int) (a : Vec) : Vec := ⟨c*a.x,c*a.y,c*a.z⟩
def dot (a b : Vec) : Int := a.x*b.x + a.y*b.y + a.z*b.z
def norm2 (a : Vec) := dot a a
def product (k a b : Vec) := add (scale (dot k a) b) (scale (dot k b) a)
def projNum (k u : Vec) := add (scale (norm2 k) u) (scale (-(dot k u)) k)

def p : Vec := ⟨1,1,0⟩
def q : Vec := ⟨0,1,1⟩
def r : Vec := ⟨-1,0,-1⟩
def a : Vec := ⟨1,-1,0⟩
def b : Vec := ⟨0,1,-1⟩
def c : Vec := ⟨0,1,0⟩
def K : Vec := ⟨0,2,0⟩

theorem inputs : add (add p q) r = K ∧ dot p a = 0 ∧ dot q b = 0 ∧
    dot r c = 0 ∧ norm2 p = 2 ∧ norm2 q = 2 ∧ norm2 r = 2 := by decide

-- The outer pressure projection leaves the x component at K unchanged.
-- A route contributes the first entry divided by the second entry.
def route (i j u v w : Vec) : Int × Int :=
  let k := add i j
  let intermediate := projNum k (product k u v)
  (-(product K intermediate w).x, norm2 k)

theorem projected_paths : route q r b c a = (0,2) ∧
    route p r a c b = (-4,2) ∧ route p q a b c = (-16,6) := by decide

-- Net signed counts in the initial K,p,q,r modes. Only odd degrees reach K.
theorem parity (m i j l : Int) (n : Nat)
    (x : i-l = 0) (y : 2*m+i+j = 2) (z : j-l = 0)
    (counts : (n : Int) % 2 = (m+i+j+l) % 2) : n % 2 = 1 := by omega

theorem cubic_choice (m i j l : Int)
    (x : i-l = 0) (y : 2*m+i+j = 2) (z : j-l = 0)
    (odd : l % 2 = 1) (length : m.natAbs+i.natAbs+j.natAbs+l.natAbs ≤ 3) :
    m = 0 ∧ i = 1 ∧ j = 1 ∧ l = 1 := by omega

def shell := ([-1,0,1] : List Int).flatMap fun i =>
  ([-1,0,1] : List Int).flatMap fun j =>
    ([-1,0,1] : List Int).map fun l => Vec.mk i j l

theorem shell_pairs :
    (shell.filter fun v => norm2 v == 2 && norm2 (add K (scale (-1) v)) == 2) =
    [⟨-1,1,0⟩,⟨0,1,-1⟩,⟨0,1,1⟩,⟨1,1,0⟩] := by decide

-- 16^4 * 10^5 * 10^(-12)/(1 - 160*10^(-6)) < 7/1000.
theorem tail_constant :
    1000 * 16^4 * 10^5 < 7 * 10^6 * (10^6 - 160) := by decide

end Feedback

namespace Feedback

def neg (u : Vec) := scale (-1) u
def ex : Vec := ⟨1,0,0⟩

-- Six paths with one mean carrier. Divide by norm^4 for Stokes inversion
-- and by four for the imposed mean polarization amplitude.
def steadyPath (i u : Vec) : Int × Int :=
  let k := add K (neg i)
  let middle := projNum k (product k ex u)
  (-(product K middle u).x, 4*(norm2 k)^2)

theorem steady_paths : [steadyPath p a, steadyPath q b, steadyPath r c,
       steadyPath (neg p) a, steadyPath (neg q) b, steadyPath (neg r) c] =
    [(0,16),(-8,16),(-16,144),(-16,400),(-40,400),(-16,144)] := by decide

theorem steady_sum :
    8 * 225 + 16 * 25 + 16 * 9 + 40 * 9 + 16 * 25 = 194 * 16 ∧
    4 * 9 + 16 = 13 * 4 := by decide

-- A zero-mean perturbation dissipates if the steady velocity norm is < 1.
-- Given a residual e and an approximate norm s with 2s+4e < 1/2,
-- the fixed point image of the radius 2e ball lies inside it.
-- Clear denominators using a common positive scale d.
theorem residual_ball (e s d : Nat) (small : 4*s + 8*e ≤ d) :
    e*d + (2*s+2*e)*(2*e) ≤ 2*e*d := by
  have h := Nat.mul_le_mul_left e (show 4*s+4*e ≤ d by omega)
  have heq : (2*s+2*e)*(2*e) = e*(4*s+4*e) := by
    rw [← Nat.mul_add, ← Nat.mul_add, show (4 : Nat) = 2*2 by decide]
    ac_rfl
  rw [heq, Nat.mul_assoc 2 e d]
  omega

end Feedback

namespace Feedback

-- 10^3 times the value at c = -m/1000, with positive denominator
-- 225*9*2500*83587140000*1837080000 and eps^2 = n/2500.
def scaleDen : Int := 225*9*2500*83587140000*1837080000

def endpoint (m n : Int) : Int :=
  (-194*1000*9 + 13*m*225) * 2500 * 83587140000 * 1837080000 +
  n * 225*9 * (154723248919*1000*1837080000 - 6390357331*m*83587140000)

theorem crossover_endpoints :
    2 * endpoint 602 0 > 13*scaleDen ∧ 2 * endpoint 602 1 > 13*scaleDen ∧
    2 * endpoint 592 0 < -13*scaleDen ∧ 2 * endpoint 592 1 < -13*scaleDen ∧
    100 * (13*2500*1837080000 - 9*6390357331 : Int) > 132*9*2500*1837080000 := by
  decide

theorem derivative_weight (n : Nat) (h : 7 ≤ n) : 2*(n+1)^2 < 3*n^2 := by
  have a := Nat.mul_le_mul_left n h
  rw [Nat.pow_two, Nat.pow_two, Nat.add_mul, Nat.one_mul, Nat.mul_add n n 1, Nat.mul_one]
  rw [Nat.mul_comm n 7] at a
  omega

end Feedback
