import Std
namespace Coupled

structure V where
  x : Int
  y : Int
  z : Int
  deriving DecidableEq

def add (a b : V) : V := ⟨a.x+b.x, a.y+b.y, a.z+b.z⟩
def sm (n : Int) (a : V) : V := ⟨n*a.x,n*a.y,n*a.z⟩
def dot (a b : V) := a.x*b.x+a.y*b.y+a.z*b.z
def sym (a b : V) := a.x*b.y+a.y*b.x
def p : V := ⟨1,1,0⟩
def q : V := ⟨-1,0,1⟩
def r : V := ⟨0,1,1⟩
def s : V := ⟨1,-1,0⟩
def a : V := ⟨2,-2,-1⟩
def b : V := ⟨0,3,0⟩
def c : V := ⟨1,-2,2⟩
def d : V := ⟨2,2,-1⟩

def valid (k u : V) := (dot k k == 2 && dot u u == 9 && dot k u == 0)
theorem inputs : [valid p a,valid q b,valid r c,valid s d] = [true,true,true,true]
    ∧ add p q = r := by decide +kernel

-- 12 times the projected sum of the two orderings.
def proj (k u v : V) : V :=
  let w := add (sm (dot k u) v) (sm (dot k v) u)
  add (sm 12 w) (sm (-(12 / dot k k) * dot k w) k)

def branch (k l u v : V) (j : Int) : Int :=
  let h := add k (sm j l)
  let w := proj h u v
  if 12 % dot h h != 0 || dot h h == 0 then 1000000000 else
    sym w w - sym (proj k w v) u - j * sym (proj l w u) v

def pair (k l u v : V) := branch k l u v 1 + branch k l u v (-1)

set_option maxRecDepth 10000
set_option maxHeartbeats 2000000
theorem coefficients :
    [pair p q a b, pair p r a c, pair p s a d,
     pair q r b c, pair q s b d, pair r s c d] =
    [54,-6,0,-8,-54,-18].map (fun x : Int => 144*x) := by decide +kernel

theorem triad :
    [dot c (proj r a b), dot a (proj p b c), dot b (proj q a c)] =
    [360,216,144] := by decide +kernel

def stress (x y z : Int) := 36*x - 60*y - 8*z
def triple (x y z : Int) := 30*x - 12*y - 18*z

theorem averages :
    stress 17 8 8 = 68 ∧ stress 8 17 8 = -796 ∧
    triple 17 8 8 = 270 ∧ triple 8 17 8 = -108 := by decide +kernel

-- 2 sqrt(2)*36 < 102 and the two normalized errors.
def den := 10^12 - 16*102^2
theorem tail :
    8*36^2 < 102^2 ∧ 0 < den ∧
    36^2*(5*102^2*16*den + 42*102^4*10^12) < 6*10^12*den ∧
    36^3*(5*102*16*den + 42*102^3*10^12) < 3*10^12*den := by decide +kernel

end Coupled
