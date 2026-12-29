import Std

/-!
V-028. Bounds after reducing the continuum transport hypotheses
to inequalities at specified shells. Quantities here are rational.
-/
namespace Universe.Radial

private theorem square_bound (a b : Rat) (ha : 0 ≤ a) (hab : a ≤ b) :
    a*a ≤ b*b := by
  have := Rat.mul_le_mul_of_nonneg_right hab ha
  have := Rat.mul_le_mul_of_nonneg_left hab (show 0 ≤ b by grind)
  grind

-- r, h*r, h*h*r. u,v,w are inward speeds. The inequalities require
-- q/r not to rise on the first interval and q not to fall on the second.
theorem drops (h u v w : Rat) (scale : 1 ≤ h) (nonneg : 0 ≤ v)
    (first : h*v ≤ u) (second : v ≤ h*h*w) :
    h*h*h*h*(v*v-w*w) ≤ (h*h+1)*(u*u-v*v) := by
  have p : 0 ≤ h := by grind
  have a := square_bound _ _ (Rat.mul_nonneg p nonneg) first
  have b := square_bound _ _ nonneg second
  have hh : 0 ≤ h*h := Rat.mul_nonneg p p
  have := Rat.mul_le_mul_of_nonneg_left a (show 0 ≤ h*h+1 by grind)
  grind

-- Normalize the inner radius to one. x,y,z are r*u^2 at 1, 2H/3, H.
-- The work assumption integrates a lower bound m for r^2*g.
theorem spread (h m x y z k : Rat) (scale : 3 ≤ 2*h)
    (outer : m ≤ 2*z) (work : 2*z+2*m ≤ 3*y)
    (inner : 2*h*y ≤ 3*x) (slope : x ≤ k) :
    2*h*m ≤ 3*k := by
  have lower : m ≤ y := by grind
  have := Rat.mul_le_mul_of_nonneg_left lower (show 0 ≤ h by grind)
  grind

-- k is the outer-envelope maximum relative to a chosen calibration
-- for unit mass. The largest mass multiplies it by another factor b.
theorem calibration (h b k e : Rat) (strength : 0 ≤ b)
    (lo : 2*h*(1-e) ≤ 3*k) (hi : b*k ≤ 1+e) :
    2*h*b-3 ≤ (2*h*b+3)*e := by
  have := Rat.mul_le_mul_of_nonneg_left lo strength
  grind

-- The deficit and its derivative scale with the number of independent
-- identical sources. The normalized acceleration then scales linearly.
theorem mass_error (q change b e : Rat) (pos : 0 < b)
    (weak : 1-e ≤ q*(2*q-change)) (strong : b*q*(2*(b*q)-b*change) ≤ b*(1+e)) :
    b-1 ≤ (b+1)*e := by
  have scaled := Rat.mul_le_mul_of_nonneg_left weak (show 0 ≤ b by grind)
  have hi : b*(q*(2*q-change)) ≤ 1+e := by
    apply Rat.le_of_mul_le_mul_left _ pos
    grind
  grind

end Universe.Radial
