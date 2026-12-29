import Std

/-!
V-038. Pointwise constraints after matching derivatives in a
smooth inventory balance. f is the static current coefficient,
df its field derivative. s,t are logarithmic derivatives of the
spatial and temporal kinetic coefficients. The match at order
p² is divided by their positive ratio.
-/
namespace Universe.Ledger

theorem matchSlope (f df s t : Rat)
    (space : 2*df = s*f)
    (time : 2*(t-s)*f + 2*df = t*f) :
    (t-s)*f = 0 := by
  grind

theorem equalSlope (f df s t : Rat) (nz : f ≠ 0)
    (space : 2*df = s*f)
    (time : 2*(t-s)*f + 2*df = t*f) :
    t = s := by
  have h := matchSlope f df s t space time
  have d := Rat.mul_eq_zero.mp h
  grind

theorem conformal (f df g : Rat) (nz : f ≠ 0)
    (space : 2*df = (g-1)*f)
    (time : 2*(3*g+1-(g-1))*f + 2*df = (3*g+1)*f) :
    g = -1 := by
  have h := equalSlope f df (g-1) (3*g+1) nz space time
  grind

def cost (b v w : Rat) : Rat := (2+b)*v - b*w

theorem allowed (b : Rat) :
    (∀ v w : Rat, 0 ≤ v → 0 ≤ w → 0 ≤ cost b v w) ↔
    -2 ≤ b ∧ b ≤ 0 := by
  constructor
  · intro h
    have ht := h 1 0 (by decide) (by decide)
    have hs := h 0 1 (by decide) (by decide)
    unfold cost at *
    grind
  · rintro ⟨lo, hi⟩ v w hv hw
    have t := Rat.mul_nonneg (show 0 ≤ 2+b by grind) hv
    have s := Rat.mul_nonneg (show 0 ≤ -b by grind) hw
    unfold cost
    grind

theorem equalPowers (b v : Rat) : cost b v v = 2*v := by
  unfold cost
  grind

end Universe.Ledger
