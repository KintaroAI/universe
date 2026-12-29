import Std

/-!
V-042. In units c=1 let tau denote a step time and length.
S is the time 4 pi G M/c^3, f is the response per step.
The optional mass and inlet budgets are separate assumptions.
-/
namespace Universe.Site

theorem strength (n tau m p k s : Rat)
    (period : p = n*tau) (clock : 0 < p)
    (count : m*n*n*tau*tau*tau*k = s*p) :
    m*p*(k*tau) = s := by
  have a : p*(m*p*(k*tau)-s) = 0 := by grind
  have h := Rat.mul_eq_zero.mp a
  grind

theorem storage (m mass f station stock : Rat) (pos : 0 < mass)
    (used : m*station = f*mass)
    (holds : mass ≤ stock*station) (marks : 0 < m) :
    m ≤ stock*f := by
  have a := Rat.mul_le_mul_of_nonneg_left holds (show 0 ≤ m by grind)
  have b := congrArg (fun x => stock*x) used
  apply Rat.le_of_mul_le_mul_left _ pos
  grind

theorem capacity (m f s p tau b : Rat)
    (count : m*p*f = s) (holds : m*tau*tau ≤ b*p*p*f)
    (marks : 0 < m) :
    m*m*tau*tau ≤ b*p*s := by
  have a := Rat.mul_le_mul_of_nonneg_left holds (show 0 ≤ m by grind)
  have h := congrArg (fun x => b*p*x) count
  grind

theorem inlet (n m bonds : Nat) (sites : 0 < n)
    (cycle : n ≤ bonds) (flux : m*n + 2*bonds ≤ 6*n) :
    m ≤ 4 := by
  by_cases h : m ≤ 4
  · exact h
  have u := Nat.mul_le_mul_right n (show 5 ≤ m by omega)
  omega

end Universe.Site
