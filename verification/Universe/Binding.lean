import Std

/-!
V-043. Stationary virial balance as a finite implication.
m is the matter energy, f the scalar gradient energy, p the
integrated pressure trace, y the active energy read at infinity.
-/
namespace Universe.Binding

theorem residual (m f p y g : Rat)
    (field : y = m + g*p - (g-1)*f) :
    y - (m+f) = g*(p-f) := by
  grind

theorem mass (m f p y g : Rat)
    (field : y = m + g*p - (g-1)*f)
    (balance : p = f) :
    y = m+f := by
  grind

theorem shell (m f p y g w : Rat)
    (force : 2*f + (g-1)*w*f = (m+g*p)*w)
    (far : y*w = 2*f) (nz : w ≠ 0) :
    y = m + g*p - (g-1)*f := by
  have d : w*(y-(m + g*p - (g-1)*f)) = 0 := by grind
  have h := Rat.mul_eq_zero.mp d
  grind

theorem source (m f p y g w : Rat)
    (force : 2*f + (g-1)*w*f = (m+g*p)*w)
    (far : y*w = 2*f) (nz : w ≠ 0)
    (balance : p = f) :
    y = m+f ∧ (2-w)*p = m*w := by
  have a := mass m f p y g (shell m f p y g w force far nz) balance
  grind

end Universe.Binding
