/-!
V-021. Conditional algebra of short exposures with high-degree
neighbors. Real exponentials, graph traces and the probabilistic
coupling are outside the rational contracts.
-/
namespace Universe.Alarm

-- Jensen splits an exponent into four slots per vote.
theorem rates (a b c m hot cold other : Rat)
    (gain : 0 ≤ a) (balance : a ≤ b) (count : 0 ≤ c ∧ c ≤ 16*m^2)
    (one : hot ≤ 1/3) (two : cold ≤ -1/3) (rest : other ≤ 2) :
    (a*hot+b*cold+c*other)/4 ≤ 8*m^2 := by
  have := Rat.mul_le_mul_of_nonneg_left one gain
  have := Rat.mul_le_mul_of_nonneg_left two (show 0 ≤ b by grind)
  have := Rat.mul_le_mul_of_nonneg_left rest count.1
  grind

theorem closure (a b c m p : Rat) (size : 1024 ≤ m) (sites : 1 ≤ p)
    (events : a+b+c = m*p) (bound : b ≤ p*m/64+3*p+c) :
    3*p*m/4 ≤ a-2*b+4*c := by
  have := Rat.mul_le_mul_of_nonneg_left size (show 0 ≤ p by grind)
  grind

theorem cost (r p m : Rat) (alarm : 3*p*m/4 ≤ r) :
    8*m*p/1024-r/16 ≤ -5*p*m/128 := by
  grind

-- Multiply the total rate bound by k/u = k*z. The rise rebate
-- is R-E when the rim has few exterior incidences, zero otherwise.
theorem discount (k e z rebate : Rat) (size : 0 ≤ k)
    (count : 0 ≤ e) (base : 1 ≤ z) :
    (-25*e+400*k+4*(2*e+k))*(4*z)+2*(8*e+4*k)-rebate ≤
      (-13*e+406*k)*(4*z)-rebate := by
  have := Rat.mul_le_mul_of_nonneg_left base (show 0 ≤ 8*e+4*k by grind)
  grind

theorem large (k e z : Rat) (size : 0 ≤ k)
    (base : 100 ≤ z) (many : k*z ≤ e) :
    -13*e+406*k ≤ -(k*z) := by
  have := Rat.mul_le_mul_of_nonneg_left base size
  grind

theorem remote (k e r z : Rat) (size : 0 ≤ k) (count : 0 ≤ e)
    (base : 100 ≤ z) (few : e ≤ k*z) (big : k*z^3 ≤ r) :
    (-13*e+406*k)*(4*z)-(r-e) ≤ -(k*z)*(4*z) := by
  have pos : 0 ≤ z := by grind
  have x := Rat.mul_le_mul_of_nonneg_left base pos
  have y := Rat.mul_le_mul_of_nonneg_left x pos
  have a := Rat.mul_le_mul_of_nonneg_left x size
  have b := Rat.mul_le_mul_of_nonneg_left y size
  have := Rat.mul_nonneg count pos
  grind

end Universe.Alarm
