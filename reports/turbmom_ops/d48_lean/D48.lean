import Std

/- D48 §§4–5. Real arithmetic interface, with no global axioms. -/
namespace D48
variable {K : Type} [LT K] [LE K] [OfNat K 0] [OfNat K 1]
  [Add K] [Sub K] [Mul K] [Div K]

class Scalar (K : Type) [LT K] [LE K] [OfNat K 0] [OfNat K 1]
    [Add K] [Sub K] [Mul K] [Div K] : Prop where
  refl : ∀ x : K, x ≤ x
  le : ∀ {a b : K}, a < b → a ≤ b
  casesLE : ∀ {a b : K}, a ≤ b → a < b ∨ a = b
  split : ∀ a b : K, a < b ∨ b ≤ a
  excl : ∀ {a b : K}, a < b → b ≤ a → False
  trans : ∀ {a b c : K}, a ≤ b → b ≤ c → a ≤ c
  ltle : ∀ {a b c : K}, a < b → b ≤ c → a < c
  lelt : ∀ {a b c : K}, a ≤ b → b < c → a < c
  dense : ∀ {a b : K}, a < b → ∃ m, a < m ∧ m < b
  prod : ∀ {a b : K}, 0 < a → 0 < b → 0 < a*b
  mulL : ∀ {a b c : K}, 0 < c → a < b → c*a < c*b
  mulStrictR : ∀ {a b c : K}, 0 < c → a < b → a*c < b*c
  mulR : ∀ {a b c : K}, 0 < c → a ≤ b → a*c ≤ b*c
  addL : ∀ {a b c : K}, a < b → c+a < c+b
  addR : ∀ {a b c : K}, a ≤ b → a+c ≤ b+c
  twice : ∀ {a b : K}, a ≤ b → a+a ≤ b+b
  subpos : ∀ {a b : K}, b < a → 0 < a-b
  gap : ∀ {a b : K}, 0 ≤ a-b ↔ b ≤ a
  same : ∀ a : K, a-a = 0
  quot : ∀ {a b c : K}, 0 < c → (a/c < b/c ↔ a < b)
  reciprocal : ∀ {a b : K}, 0 < a → a < b → 1/b < 1/a
  inversePos : ∀ {a : K}, 0 < a → 0 < 1/a
  ratio : ∀ {a b : K}, 0 < b → b < a → 1 < a/b
  diff : ∀ a b c d : K, (a-b)-(c-d) = (a-c)-(b-d)
  sign : ∀ {a b : K}, a-b < 0 ↔ a < b

open Scalar
variable [Scalar K]

def Interior (h q : K) := 0 < q ∧ q ≤ h

def Between (a x b : K) := a ≤ x ∧ x ≤ b

/-- Joint continuity relative to the domain, using open boxes. -/
def Joint (T : K → K → K) (h : K) :=
  ∀ f p, Between h f 1 → 0 ≤ p → ∀ ε : K, 0 < ε → ∃ δ : K, 0 < δ ∧
    ∀ g r, Between h g 1 → 0 ≤ r →
    f < g+δ → g < f+δ → p < r+δ → r < p+δ →
    T f p < T g r + ε ∧ T g r < T f p + ε

structure Cf (K : Type) [LT K] [LE K] [OfNat K 0] [OfNat K 1]
    [Add K] [Sub K] [Mul K] [Div K] (h : K) where
  T : K → K → K
  continuous : Joint T h
  zero : ∀ f, Between h f 1 → T f 0 = 0
  increasing : ∀ f, Between h f 1 → ∀ a b, 0 ≤ a → a < b → T f a < T f b
  unbounded : ∀ f, Between h f 1 → ∀ M, ∃ p, 0 ≤ p ∧ M < T f p

def sec (u : K → K) (x y : K) := (u x - u y)/(x-y)

/-- Left limit of secants, in order form. No derivative required at zero. -/
def Left (u : K → K) (x d : K) :=
  (∀ m, d < m → ∃ a, a < x ∧ ∀ y, a < y → y < x → sec u x y < m) ∧
  (∀ m, m < d → ∃ a, a < x ∧ ∀ y, a < y → y < x → m < sec u x y)

/-- Only the compact maximum consequence of continuity is required. -/
def Peaks (u v : K → K) (h : K) :=
  ∀ t, Interior h t → ∃ x, Between 0 x t ∧
    ∀ y, Between 0 y t → u y - v y ≤ u x - v x

theorem compare {u v du dv : K → K} {h : K}
    (start : u 0 = v 0) (peak : Peaks u v h)
    (der : ∀ x, Interior h x → Left u x (du x) ∧ Left v x (dv x))
    (fall : ∀ x, Interior h x → v x ≤ u x → du x < dv x)
    (t : K) (ht : Interior h t) : u t < v t := by
  rcases split (u t) (v t) with done | bad
  · exact done
  exfalso
  obtain ⟨z,hz,hmax⟩ := peak t ht
  have top : ∃ x, Interior h x ∧ v x ≤ u x ∧
      ∀ y, 0 ≤ y → y < x → u y - v y ≤ u x - v x := by
    rcases casesLE hz.1 with pos | eq
    · exact ⟨z, ⟨pos, trans hz.2 ht.2⟩,
        gap.mp (trans (gap.mpr bad) (hmax t ⟨le ht.1, refl _⟩)),
        fun y hy lt => hmax y ⟨hy,trans (le lt) hz.2⟩⟩
    · subst z
      refine ⟨t, ht, bad, fun y hy lt => ?_⟩
      have a := hmax y ⟨hy,le lt⟩
      rw [start, same] at a
      exact trans a (gap.mpr bad)
  obtain ⟨x,hx,ord,mx⟩ := top
  obtain ⟨m,lo,hi⟩ := dense (fall x hx ord)
  obtain ⟨a,ha,sa⟩ := (der x hx).1.1 m lo
  obtain ⟨b,hb,sb⟩ := (der x hx).2.2 m hi
  have both : ∃ c, a ≤ c ∧ b ≤ c ∧ c < x := by
    rcases split a b with h1 | h1
    · exact ⟨b,le h1,refl _,hb⟩
    · exact ⟨a,refl _,h1,ha⟩
  obtain ⟨c,ac,bc,cx⟩ := both
  have pick : ∃ y, 0 ≤ y ∧ c < y ∧ y < x := by
    rcases split c 0 with h1 | h1
    · exact ⟨0,refl _,h1,hx.1⟩
    obtain ⟨y,cy,yx⟩ := dense cx
    exact ⟨y,trans h1 (le cy),cy,yx⟩
  obtain ⟨y,hy,cy,yx⟩ := pick
  have s := ltle (sa y (lelt ac cy) yx) (le (sb y (lelt bc cy) yx))
  have pos := subpos yx
  have small := sign.mpr ((quot pos).mp s)
  rw [diff] at small
  exact excl (sign.mp small) (mx y hy yx)

/-- q = 1 − f. X is inverse position, p = −df/dξ at X, R = g/f.
    dX and dR are left derivatives with respect to q. -/
structure Profile {h : K} (law : Cf K h) where
  S : K
  X : K → K
  R : K → K
  p : K → K
  dX : K → K
  dR : K → K
  rate : 0 < S
  axisX : X 0 = 0
  axisR : R 0 = 0
  halfX : X h = 1
  slope : ∀ q, Interior h q → 0 < p q
  stress : ∀ q, Interior h q → law.T (1-q) (p q) = (1-q)*R q
  inverseSlope : ∀ q, Interior h q → dX q = 1 / p q
  leftX : ∀ q, Interior h q → Left X q (dX q)
  leftR : ∀ q, Interior h q → Left R q (dR q)

variable {h : K} {law : Cf K h}

theorem slopeOrder (A B : Profile law) (q : K) (hq : Interior h q)
    (dom : Between h (1-q) 1) (pos : 0 < 1-q)
    (ord : A.R q < B.R q) : A.p q < B.p q := by
  have stress := mulL pos ord
  rw [← A.stress q hq, ← B.stress q hq] at stress
  rcases split (A.p q) (B.p q) with ok | no
  · exact ok
  exfalso
  apply excl stress
  rcases casesLE no with lt | eq
  · exact le (law.increasing _ dom _ _ (le (B.slope q hq)) lt)
  · rw [eq]
    exact refl _

/-- Similarity ODEs in inverse coordinates, with the factors of two cleared.
    theta is the round disc average. Its strict excess is the analytic
    input from averaging a strictly decreasing profile. -/
structure Similarity (P R : Profile law) (theta : K → K) : Prop where
  half : h+h = 1
  positiveHalf : 0 < h
  rangeF : ∀ q, Interior h q → Between h (1-q) 1
  discAverage : ∀ q, Interior h q → 1-q < theta q
  plane : ∀ q, Interior h q →
    P.dR q + P.dR q = (P.S*(1-q))*P.dX q
  round : ∀ q, Interior h q →
    (R.dR q + R.dR q) + (R.S*theta q)*R.dX q =
      (R.S*(1-q))*R.dX q + (R.S*(1-q))*R.dX q
  compactR : Peaks R.R P.R h
  compactX : Peaks P.X R.X h

theorem round_faster (P R : Profile law) {theta : K → K}
    (H : Similarity P R theta) : 1 < R.S / P.S := by
  apply ratio P.rate
  rcases split P.S R.S with ok | slow
  · exact ok
  exfalso
  have fp := fun q hq => ltle H.positiveHalf (H.rangeF q hq).1
  have below : ∀ q, Interior h q → R.R q < P.R q := by
    apply compare (du := R.dR) (dv := P.dR) (R.axisR.trans P.axisR.symm)
      H.compactR (fun q hq => ⟨R.leftR q hq,P.leftR q hq⟩)
    intro q hq ord
    have dx : R.dX q ≤ P.dX q := by
      rw [R.inverseSlope q hq, P.inverseSlope q hq]
      rcases split (P.p q) (R.p q) with lt | ge
      · exact le (reciprocal (P.slope q hq) lt)
      rcases casesLE ge with lt | eq
      · have bad := law.increasing _ (H.rangeF q hq) _ _ (le (R.slope q hq)) lt
        rw [P.stress q hq, R.stress q hq] at bad
        rcases casesLE ord with less | sameR
        · exact False.elim (excl bad (le (mulL (fp q hq) less)))
        · rw [sameR] at bad
          exact False.elim (excl bad (refl _))
      rw [eq]
      exact refl _
    have rx : 0 < R.dX q := by
      rw [R.inverseSlope q hq]
      exact inversePos (R.slope q hq)
    have disc := mulStrictR rx (mulL R.rate (H.discAverage q hq))
    have bound : (R.S*(1-q))*R.dX q ≤ P.dR q + P.dR q := by
      rw [H.plane q hq]
      apply trans (mulR rx (mulR (fp q hq) slow))
      rcases casesLE dx with lt | eq
      · exact le (mulL (prod P.rate (fp q hq)) lt)
      rw [eq]
      exact refl _
    rcases split (R.dR q) (P.dR q) with done | rev
    · exact done
    have order := trans bound (twice rev)
    have err := ltle (addL (c := (R.S*(1-q))*R.dX q) disc)
      (addR (c := (R.S*theta q)*R.dX q) order)
    rw [H.round q hq] at err
    exact False.elim (excl err (refl _))
  have less : ∀ q, Interior h q → P.X q < R.X q := by
    apply compare (du := P.dX) (dv := R.dX) (P.axisX.trans R.axisX.symm)
      H.compactX (fun q hq => ⟨P.leftX q hq,R.leftX q hq⟩)
    intro q hq _
    rw [P.inverseSlope q hq,R.inverseSlope q hq]
    exact reciprocal (R.slope q hq) (slopeOrder R P q hq (H.rangeF q hq) (fp q hq) (below q hq))
  have impossible := less h ⟨H.positiveHalf,refl _⟩
  rw [P.halfX,R.halfX] at impossible
  exact excl impossible (refl _)

#print axioms round_faster
end D48
