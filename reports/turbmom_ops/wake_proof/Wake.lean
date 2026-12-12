import Std

/- Lean 4.19.0, standard library only.
   Each word chooses signed harmonics at successive times.
   Units in the time integrals are 1/(nu k^2). -/
namespace Wake

def words : Nat → List (List Int)
  | 0 => [[]]
  | n + 1 => (words n).flatMap fun w => [1, -1, 3, -3].map fun k => k :: w

def highCount (w : List Int) : Nat := (w.filter fun k => k.natAbs == 3).length

def selected (w : List Int) : Bool := w.sum == 0 && highCount w % 2 == 1

def rate (w : List Int) : Nat :=
  (w.map fun k => k.natAbs ^ 2).sum + w.sum.natAbs ^ 2

def denominator : List Int → Nat
  | [] => 1
  | k :: w => rate (k :: w) * denominator w

def survivors (n : Nat) := (words n).filter selected

theorem short_words :
    survivors 0 = [] ∧ survivors 1 = [] ∧ survivors 2 = [] ∧ survivors 3 = [] := by
  decide

set_option maxRecDepth 8192
set_option maxHeartbeats 2000000

theorem fourth_order :
    (survivors 4).length = 8 ∧
    (survivors 4).all (fun w => highCount w == 1) = true := by
  decide

-- For each signed word the ordered integral at infinity is 1/denominator.
-- Opposite signs give factor 2, ordering gives 4!, Fourier factors give 1/16.
def common : Nat := 36288

theorem exact_memory :
    (survivors 4).all (fun w =>
        denominator w > 0 && common % denominator w == 0) = true ∧
    2 * 24 * ((survivors 4).map (fun w => common / denominator w)).sum * 1512
      = 13 * 16 * common := by
  decide

-- For any positive integer upper harmonic m, zero net frequency and
-- an odd number of upper modes require at least m+1 factors.
theorem first_possible (m p n r s : Nat)
    (balance : p + m * r = n + m * s) (odd : (r+s) % 2 = 1) :
    m + 1 ≤ p + n + r + s := by
  rcases Nat.lt_trichotomy r s with h | h | h
  · have le := Nat.mul_le_mul_left m (show r + 1 ≤ s by omega)
    rw [Nat.mul_add, Nat.mul_one] at le
    omega
  · omega
  · have le := Nat.mul_le_mul_left m (show s + 1 ≤ r by omega)
    rw [Nat.mul_add, Nat.mul_one] at le
    omega

-- Ratio of squared net frequency to remaining sum of squares, for all
-- suffixes of a fourth-order surviving word, including the empty suffix.
theorem brownian_bound :
    (survivors 4).all (fun w =>
      (List.range 5).all (fun j =>
        let tail := w.drop j
        tail.sum.natAbs ^ 2 ≤ 3 * (tail.map fun k => k.natAbs ^ 2).sum)) = true := by
  decide

theorem sign_margin : 45 * (8 * 4^4) < 3 * 200^2 := by decide

end Wake

namespace Wake

-- Exact finite recurrences for the positive series of each path integral.
-- If the remaining rates are r::rs, differentiation after multiplication
-- by exp(18 t) gives (18-r) times this state plus the shorter state.
def coeff : List Nat → Nat → Nat
  | [], n => 18 ^ n
  | _ :: _, 0 => 0
  | r :: rs, n+1 => (18-r) * coeff (r::rs) n + coeff rs n

theorem first_one (rs : List Nat) : coeff rs rs.length = 1 := by
  have zeroBefore : ∀ (xs : List Nat) (n : Nat), n < xs.length → coeff xs n = 0 := by
    intro xs n
    induction n generalizing xs with
    | zero => cases xs <;> simp [coeff]
    | succ n ih =>
      cases xs with
      | nil => simp
      | cons x xs =>
        simp only [List.length_cons]
        intro h
        rw [coeff, ih (x::xs) (by simp only [List.length_cons]; omega), ih xs (by omega)]
        simp
  induction rs with
  | nil => simp [coeff]
  | cons r rs ih =>
    rw [List.length_cons, coeff, zeroBefore (r::rs) rs.length (by simp), ih]
    simp

theorem rates_capped :
    (survivors 4).all (fun w =>
      (List.range 4).all (fun j => rate (w.drop j) ≤ 18)) = true := by
  decide

-- Bound the coefficients of an ordered integral by a simple majorant.
theorem coeff_bound (xs : List Nat) (n : Nat) : coeff xs n ≤ 19^n := by
  induction n generalizing xs with
  | zero => cases xs <;> simp [coeff]
  | succ n ih =>
    cases xs with
    | nil =>
      rw [coeff]
      exact Nat.pow_le_pow_left (by decide) _
    | cons r rs =>
      rw [coeff, Nat.pow_succ, Nat.mul_comm (19^n) 19]
      have bound := Nat.mul_le_mul (show 18-r ≤ 18 by omega) (ih (r::rs))
      have tail := ih rs
      omega

end Wake

namespace Wake

-- For tau=1/4, normalize every partial sum by 4^n n!.
-- Build all four path series simultaneously with one update per order.
def step : List Nat → List Nat → List Nat
  | r :: rs, c :: d :: cs => ((18-r)*c + d) :: step rs (d::cs)
  | _, _ => [0]

def pathCoeffs (rs : List Nat) : Nat → List Nat
  | 0 => [0,0,0,0,1]
  | n+1 => (step rs (pathCoeffs rs n)).take 4 ++ [18^(n+1)]

def memoryTerm (n : Nat) : Nat :=
  6 * (2*(pathCoeffs [12,12,6,2] n).head! +
         (pathCoeffs [12,12,14,2] n).head! +
         (pathCoeffs [12,12,14,18] n).head!)

def scaled (term : Nat → Nat) : Nat → Nat
  | 0 => term 0
  | n+1 => 4*(n+1)*scaled term n + term (n+1)

-- For both sums all ratios of successive majorant terms after order 32
-- are below 1/2. Bound the discarded tail by the last majorant term.
def numerator := scaled memoryTerm 32
def expSum := scaled (fun n => 18^n) 32

theorem finite_certificate :
    37586972 * 125 * (expSum + 18^32) < 10^9 * 27 * 256 * numerator ∧
    10^9 * 27 * 256 * (numerator + 24 * 19^32) < 37586974 * 125 * expSum := by
  decide

end Wake

namespace Wake

def schedules := (survivors 4).map fun w =>
  (List.range 4).map fun j => rate (w.drop j)

theorem schedule_counts :
    schedules.length = 8 ∧
    schedules.count [12,12,6,2] = 4 ∧
    schedules.count [12,12,14,2] = 2 ∧
    schedules.count [12,12,14,18] = 2 := by
  decide

theorem path_equivalence (a b c d n : Nat) :
    pathCoeffs [a,b,c,d] n =
      [coeff [a,b,c,d] n, coeff [b,c,d] n, coeff [c,d] n, coeff [d] n, 18^n] := by
  induction n with
  | zero => simp [pathCoeffs, coeff]
  | succ n ih => simp [pathCoeffs, ih, step, coeff, List.take]

end Wake
