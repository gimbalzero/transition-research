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

namespace Coupled

-- Coefficients at velocity time order n are multiplied by 12^n n!.
-- Use a balanced base-16 code for the four initial phase counts.
structure Term where
  wave : V
  phase : Int
  value : V

def base (m : Int) : List Term :=
  let h : List Term := [⟨p,1,a⟩, ⟨q,16,b⟩, ⟨r,256,c⟩, ⟨s,4096,sm m d⟩]
  h ++ h.map (fun t => ⟨sm (-1) t.wave, -t.phase, t.value⟩)

local instance : Monad List where
  pure a := [a]
  bind xs f := xs.flatMap f
local instance : Alternative List where
  failure := []
  orElse a b := a ++ b ()

def allowed (k : V) := dot k k > 0 && 12 % dot k k == 0

def first (h : List Term) (small : Bool) : List Term := do
  let x ← h
  let y ← h
  let k := add x.wave y.wave
  guard (x.phase < y.phase && allowed k && (!small || h.any (·.wave == k)))
  return ⟨k, x.phase + y.phase, proj k x.value y.value⟩

def second (h u : List Term) (target : V) : List Term := do
  let x ← h
  let y ← u
  guard (add x.wave y.wave == target)
  return ⟨target,x.phase + y.phase,proj target x.value y.value⟩

-- The root of an order-three tree is a target. Its order-two child
-- must be target minus a leaf, hence also of squared length 2, 4 or 6
-- unless zero or collinear (the latter cannot simply be discarded).
-- Use an extra scale for the collinear length squared 8.
def second24 (h u : List Term) (target : V) : List Term := do
  let x ← h
  let y ← u
  guard (add x.wave y.wave == target && dot target target > 0)
  let w := add (sm (dot target x.value) y.value) (sm (dot target y.value) x.value)
  return ⟨target,x.phase + y.phase,
    add (sm 24 w) (sm (-(24 / dot target target)*dot target w) target)⟩

def third (h u : List Term) (target : V) (small : Bool) : List Term :=
  let one : List Term := do
    let x ← h
    let k := add target (sm (-1) x.wave)
    guard (!small || h.any (·.wave == k))
    let y ← second24 h u k
    pure (Term.mk target (x.phase+y.phase) (proj target x.value y.value))
  let two : List Term := do
    let x ← u
    let y ← u
    guard (add x.wave y.wave == target)
    pure (Term.mk target (x.phase+y.phase) (sm 2 (proj target x.value y.value)))
  one ++ two

-- Convert to common scale 12*12^n at each n, where the extra 12
-- covers n! and the factor two used in third.
def arr (h u : List Term) (target pol : V) (small : Bool) (n : Nat) :=
  let ts : List Term := match n with
    | 0 => h.filter (fun t : Term => t.wave == target)
    | 1 => u.filter (fun t : Term => t.wave == target)
    | 2 => second h u target
    | _ => third h u target small
  let scale : Int := if n < 2 then 12 else if n == 2 then 6 else 1
  ts.map (fun t => (t.phase,scale * dot pol t.value))

def cubic (m : Int) (small : Bool) : Int :=
  let h := base m
  let u := first h small
  let vs : List Int := do
    let i ← List.range 4
    let j ← List.range (4-i)
    let k := 3-i-j
    let x ← arr h u p a small i
    let y ← arr h u q b small j
    let z ← arr h u r c small k
    guard (x.1 + y.1 == z.1)
    return (if k % 2 == 0 then 1 else -1)*x.2*y.2*z.2
  vs.sum

theorem cubic_values :
    [0,1,2].map (fun n => cubic n false) =
    [440,218,-448].map (fun z : Int => z*81*12^6) ∧
    [0,1,2].map (fun n => cubic n true) =
    [160,160,160].map (fun z : Int => z*81*12^6) := by native_decide

def delta := 10^16 - 16*85^2
theorem sweep :
    8*30^2 < 85^2 ∧ 0 < delta ∧
    9000*(42*85^3*36*delta + 429*85^5*10^14) < 2*10^14*delta ∧
    222*7^2 + 2*25 < 440*25 ∧ 440*4 + 2*4 < 222*3^2 := by decide +kernel
end Coupled
