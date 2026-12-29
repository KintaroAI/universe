import Universe.Reselect

/-!
V-026. Weighted pressure against a compact list of changing witnesses.
Use the rescaling of local votes specified in the written result.
-/
namespace Universe.Weights

theorem opportunity (k f : Rat) (degree : 3 ≤ k) (charge : 2*(k-2) ≤ k*f) :
    2/3 ≤ f := by
  apply Rat.le_of_mul_le_mul_left _ (show 0 < k by grind)
  grind

theorem price (a b c : Rat) (enough : 2/3 ≤ a) (cap : 0 ≤ b)
    (exponent : c = 3*b+1) : a ≤ c*a-2*b := by
  subst c
  have := Rat.mul_le_mul_of_nonneg_left enough cap
  grind

theorem changed (a b n w : Rat) (enough : 2/3 ≤ a) (cap : 0 ≤ b)
    (number : 1 ≤ n) (charge : w ≤ n*a+2*b*(n+1)) :
    w ≤ (n+(n+1)*3*b)*a := by
  have p := Rat.mul_nonneg cap (show 0 ≤ n+1 by grind)
  have := Rat.mul_le_mul_of_nonneg_right enough p
  grind

theorem budget (a p w q gain : Rat) (rate : 0 ≤ a) (floor : 1/2 ≤ p)
    (pos : 1 ≤ q) (cover : w ≤ q*a) (drift : a*p ≤ gain) :
    w ≤ 2*q*gain := by
  have hp := Rat.mul_le_mul_of_nonneg_left floor rate
  have := Rat.mul_le_mul_of_nonneg_left (show a ≤ 2*gain by grind) (show 0 ≤ q by grind)
  grind

-- Once deep inside the strip, steps have sizes three and four.
-- Three-step links change residue by one, four-step links preserve it.
theorem interior (a b c d : Nat) (closed : 3*a+4*c = 3*b+4*d)
    (size : a+b+c+d ≤ 5) : a=b ∧ c=d := by
  omega

end Universe.Weights
