/-!
V-023. Distinct occupied sites. Input inequalities count birth charges
and erasures. A binary tree allows arbitrary finite stopped experiments
with conditional expected costs. The graph counts and limit argument
are separate.
-/
namespace Universe.Footprint

theorem charges (s a b c inside outside f : Nat)
    (incidences : b+2*c ≤ s) (unpaired : 2*s+a ≤ 2*f)
    (vertices : inside+b ≤ s+a) (boundary : outside ≤ 2*(b+c)) :
    inside+outside ≤ 2*f ∧ s ≤ f := by
  omega

theorem gain (f h p : Rat) (coverage : 1 ≤ f)
    (charge : h ≤ 2*f) (floor : 1 ≤ p) :
    2 ≤ f*(3*p-p)+h*(1-p) := by
  have := Rat.mul_le_mul_of_nonneg_right charge (show 0 ≤ p-1 by grind)
  grind

theorem bare (k p : Rat) (size : 4 ≤ k) (score : 1 ≤ p) :
    8 ≤ 2*k*(2*p-p) := by
  have := Rat.mul_le_mul_of_nonneg_right size (show 0 ≤ p by grind)
  grind

-- At each actual step charge 1/z. An auxiliary binary choice
-- just distributing a weighted sum can charge zero.
theorem price (cap before afterSum next z credit : Rat)
    (growth : z*before + 2 ≤ afterSum) (votes : 0 < z)
    (average : next*z = afterSum) (unit : credit*z = 1) :
    2*credit + (cap-next) ≤ cap-before := by
  apply Rat.le_of_mul_le_mul_right _ votes
  grind

inductive Trial : Rat → Type where
  | stop {w : Rat} (ok : 0 ≤ w) : Trial w
  | choice {w a b : Rat} (p cost : Rat) (lo : 0 ≤ p) (hi : p ≤ 1)
      (pay : 2*cost+p*a+(1-p)*b ≤ w)
      (left : Trial a) (right : Trial b) : Trial w

def Trial.expected {w : Rat} (t : Trial w) : Rat :=
  match t with
  | .stop _ => 0
  | .choice p c _ _ _ a b => c+p*a.expected+(1-p)*b.expected

theorem ticks (w : Rat) (t : Trial w) : 2*t.expected ≤ w := by
  induction t with
  | stop ok => rw [Trial.expected]; grind
  | choice p cost lo hi pay _ _ left right =>
      have l := Rat.mul_le_mul_of_nonneg_left left lo
      have r := Rat.mul_le_mul_of_nonneg_left right (show 0 ≤ 1-p by grind)
      rw [Trial.expected]
      grind

end Universe.Footprint
