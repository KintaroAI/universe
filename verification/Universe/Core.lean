import Universe.Descendants

/-!
V-016. The end potential at an exposed run has two states. Divide
local changes by the same power of the buffer factor. A terminal
exposure costs one. Test is the finite mixture tree from V-012.
-/
namespace Universe.Core

def rho : Rat := 3/5
def u : Rat := 13/15

theorem end_step (next : Rat) (cap : next ≤ 1/rho) :
    rho+next+2*u ≤ 4 ∧ rho+2 ≤ 3*u ∧ rho ≤ u := by
  unfold rho u at *
  grind

-- Minimal possible geometric factor with constant weights one
-- for singletons and v for longer end runs under these worst cases.
theorem optimal (r v : Rat) (pos : 0 < r)
    (one : r+1/r+2*v ≤ 4) (many : r+2 ≤ 3*v) : rho ≤ r := by
  have e : 1/r*r = 1 := Rat.div_mul_cancel (Rat.ne_of_gt pos)
  have a := Rat.mul_le_mul_of_nonneg_right one (Rat.le_of_lt pos)
  have b := Rat.mul_le_mul_of_nonneg_right many (Rat.le_of_lt pos)
  unfold rho
  by_cases h : 3/5 ≤ r
  · exact h
  · have h₁ : 0 < 3-5*r := by grind
    have h₂ : 0 < 1-r := by grind
    have := Rat.mul_pos h₁ h₂
    grind

theorem risk (l r : Nat) (a b : Rat) (left : a ≤ 1) (right : b ≤ 1)
    (t : Descendants.Test 1 (a*rho^l+b*rho^r)) :
    t.chance ≤ (3/5:Rat)^l+(3/5:Rat)^r := by
  have nonneg (k : Nat) : 0 ≤ rho^k := by
    induction k with
    | zero => decide +kernel
    | succ k ih =>
      rw [Rat.pow_succ]
      exact Rat.mul_nonneg ih (by decide +kernel)
  have first := Rat.mul_le_mul_of_nonneg_right left (nonneg l)
  have last := Rat.mul_le_mul_of_nonneg_right right (nonneg r)
  have bound := Descendants.spend t
  change t.chance ≤ rho^l+rho^r
  grind

-- Expected gain of the length of an internal run in vote units.
-- Waiting for the next vote involving the run gives these odds.
theorem run_length (k : Rat) : k*(k+1)+(k-1)*(k-1) = (2*k-1)*k+1 := by
  grind

end Universe.Core
