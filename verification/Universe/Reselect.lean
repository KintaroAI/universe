import Universe.Footprint

/-!
V-024. If a birth removes a fraction x of minimum circuits,
multiplying the score by q^c, with q at least 1+x, pays c*x.
The finite score argument is independent of the graph census.
-/
namespace Universe.Reselect

theorem ratio (m n q x : Rat) (left : 0 < n) (reduced : n ≤ m)
    (inverse : q*n = m) (drop : x*m = m-n) (nonnegative : 0 ≤ x) :
    1+x ≤ q := by
  have := Rat.mul_le_mul_of_nonneg_left reduced nonnegative
  apply Rat.le_of_mul_le_mul_right _ left
  grind

theorem power (q x : Rat) (c : Nat) (nonnegative : 0 ≤ x)
    (factor : 1+x ≤ q) : 1+(c:Rat)*x ≤ q^c := by
  induction c with
  | zero => simp [Rat.pow_zero] <;> grind
  | succ c ih =>
    have pc : (0:Rat) ≤ (c:Rat) := by exact_mod_cast Nat.zero_le c
    have px := Rat.mul_nonneg pc nonnegative
    have pxx := Rat.mul_nonneg px nonnegative
    have a := Rat.mul_le_mul_of_nonneg_right ih (show 0 ≤ q by grind)
    have b := Rat.mul_le_mul_of_nonneg_left factor (show 0 ≤ 1+(c:Rat)*x by grind)
    rw [Rat.pow_succ]
    grind

theorem jump (x c p r : Rat) (full : x ≤ 1) (pos : 0 ≤ c)
    (budget : (c+1)*p ≤ r) (one : 0 ≤ p) :
    c*x*p ≤ r-p := by
  have a := Rat.mul_le_mul_of_nonneg_left full pos
  have b := Rat.mul_le_mul_of_nonneg_right a one
  grind

-- The sum of the fractions dropped over births is at least two.
theorem gain (drop cost h c : Rat) (births : 2 ≤ drop)
    (deaths : cost ≤ 2*h) (exponent : h+1 ≤ c) (sites : 0 ≤ h) :
    2 ≤ c*drop-cost := by
  have := Rat.mul_le_mul_of_nonneg_left births (show 0 ≤ c by grind)
  grind

theorem average (p z endSum : Rat) (floor : 1/2 ≤ p)
    (relative : (z+2)*p ≤ endSum) : z*p+1 ≤ endSum := by
  grind

end Universe.Reselect
