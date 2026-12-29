import Std

/-!
V-039. Finite identities of a line of local energy a*r + b/r.
Division-free forms over rationals. For strength, t and w are
the tension and winding energies, p is c times radial momentum.
-/
namespace Universe.Loop

theorem minimum (a b r z e : Rat)
    (balance : b = a*z*z) (energy : r*e = a*r*r + b) :
    r*(e - 2*a*z) = a*(r-z)*(r-z) := by
  grind

theorem minimumBound (a b r z e : Rat) (tension : 0 < a) (radius : 0 < r)
    (balance : b = a*z*z) (energy : r*e = a*r*r + b) :
    2*a*z ≤ e := by
  have lo : 0 ≤ (r-z)*(r-z) := by
    by_cases h : 0 ≤ r-z
    · exact Rat.mul_nonneg h h
    · have q : 0 ≤ z-r := by grind
      have := Rat.mul_nonneg q q
      grind
  have h := Rat.mul_nonneg (show 0 ≤ a by grind) lo
  have eq := minimum a b r z e balance energy
  apply Rat.le_of_mul_le_mul_left _ radius
  grind

theorem virial (t w p e j v : Rat) (energy : e*e = p*p + (t+w)*(t+w))
    (source : e*j = 2*(p*p + w*(t+w)))
    (motion : e*v = p*p - (t-w)*(t+w))
    (pos : 0 < e) : j = e+v := by
  have eq : e*(j-(e+v)) = 0 := by grind
  have h := Rat.mul_eq_zero.mp eq
  grind

theorem integrated (xs : List (Rat × Rat × Rat)) (e : Rat)
    (hyp : ∀ p ∈ xs, p.1 = e + p.2.2 - p.2.1) :
    (xs.map (fun p => p.1)).sum =
      (xs.map (fun _ => e)).sum + (xs.map (fun p => p.2.2)).sum -
        (xs.map (fun p => p.2.1)).sum := by
  induction xs with
  | nil => simp; grind
  | cons x xs ih =>
    have q := hyp x (by simp)
    have h := ih (by intro p hp; exact hyp p (List.mem_cons_of_mem _ hp))
    simp only [List.map_cons, List.sum_cons]
    grind

theorem balanced (t w : Rat) (balance : t = w) : 2*w = t+w := by
  grind

end Universe.Loop
