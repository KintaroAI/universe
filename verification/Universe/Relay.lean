/-!
V-017. Scalar certificates for the moving strip argument. These do
not encode a stochastic process or the passage to an infinite horizon.
-/
namespace Universe.Relay

def r : Rat := 19/20

private theorem square (a : Rat) : 0 ≤ a^2 := by
  by_cases h : 0 ≤ a
  · have := Rat.mul_nonneg h h
    grind
  · have m : 0 ≤ -a := by grind
    have := Rat.mul_nonneg m m
    grind

theorem ends (c : Rat) (rate : c ≤ 1/32) :
    r^5 + 1/r^5 + 2*r + c ≤ 4 ∧
    r^4 + 2/r + c ≤ 3 ∧ (2:Rat)*r^10 ≥ 1 := by
  have h : r^5 + 1/r^5 + 2*r + 1/32 ≤ 4 ∧
      r^4 + 2/r + 1/32 ≤ 3 ∧ (2:Rat)*r^10 ≥ 1 := by decide +kernel
  grind

-- y is one plus elapsed time and z the remaining distance.
-- The positive denominator for the derivative bound is y² w² (w² - 1).
theorem discount (y z w : Rat) (Y : 1 ≤ y) (Z : 1 ≤ z) (W : w = y+z) :
    y^2*(w^2/2+(2*z-1/2)*w+1) ≤ w^2*(w^2-1) := by
  subst w
  let w := y+z
  have wpos : 1 ≤ w := by unfold w; grind
  have ww := square w
  have yy := square y
  have sq := square (y-z)
  have zz := square z
  have a : y*(w/2+2*z) ≤ w^2 := by grind
  have yz : 1 ≤ w*z := by
    have := Rat.mul_le_mul_of_nonneg_left Z (show 0 ≤ w by grind)
    grind
  have b : y*w ≤ w^2-1 := by grind
  have yw : 0 ≤ y*w := Rat.mul_nonneg (by grind) (by grind)
  have small := Rat.mul_le_mul_of_nonneg_left (show 1 ≤ w/2 by grind) yy
  have large := Rat.mul_le_mul_of_nonneg_left a yw
  have top := Rat.mul_le_mul_of_nonneg_left b ww
  grind

-- A pointwise minorant averaged using the first two moments of K.
theorem initial (a k : Rat) (K : 0 ≤ k) :
    (6*a*k-k*(a+k))*(a+k) ≤ 9*a^2*k := by
  have := Rat.mul_nonneg K (square (2*a-k))
  grind

theorem decay (a b x y : Rat) (A : 0 ≤ a) (B : 0 ≤ b)
    (X : x ≤ r^200) (Y : y ≤ (5/6)^100) :
    a*x+2*b*y ≤ (a+b)/2 := by
  have h : r^200 ≤ 1/2 ∧ (5/6:Rat)^100 ≤ 1/4 := by decide +kernel
  have first := Rat.mul_le_mul_of_nonneg_left (Rat.le_trans X h.1) A
  have last := Rat.mul_le_mul_of_nonneg_left (Rat.le_trans Y h.2) B
  grind

theorem example_bound (p : Rat) (risk : p ≤ 4*(r^199+7681*(5/6)^100)) :
    p < 1/1000 := by
  have bound : 4*(r^199+7681*(5/6:Rat)^100) < 1/1000 := by decide +kernel
  exact Rat.not_le.mp (fun h => Rat.not_le.mpr bound (Rat.le_trans h risk))

end Universe.Relay
