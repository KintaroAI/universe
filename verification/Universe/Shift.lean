import Std

/-!
V-045. Double the two g0i coefficients before matching.
a is transverse response, b longitudinal response, and
s is the squared inverse speed ratio. Eta is in thirds.
-/
namespace Universe.Shift

def coefficientMatch (a b s p q : Rat) : Prop :=
  s-a-b = -(7+p-q) ∧ -(s+a-b) = -(1+q)

theorem coefficients (a b s p q : Rat) :
    coefficientMatch a b s p q ↔ p = 2*a-8 ∧ q = s+a-b-1 := by
  unfold coefficientMatch
  grind

theorem binding (a b s p q : Rat) (h : coefficientMatch a b s p q) :
    24+2*(s-1)-2*(2*a+b) = -3*p+2*q := by
  unfold coefficientMatch at h
  grind

theorem repaired (a b s : Rat) :
    coefficientMatch a b s 0 0 ↔ a = 4 ∧ b = s+3 := by
  unfold coefficientMatch
  grind

theorem staticChoice (a s : Rat) :
    coefficientMatch a a s 0 0 ↔ a = 4 ∧ s = 1 := by
  unfold coefficientMatch
  grind

theorem stableCost (a stored current : Rat)
    (solution : a*current + stored = 0)
    (positive : 0 ≤ stored) (unit : 0 < current) :
    a ≤ 0 := by
  apply Rat.le_of_mul_le_mul_right _ unit
  grind

end Universe.Shift
