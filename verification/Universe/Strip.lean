/-!
V-015. A mixture represents alternatives with the same tick count
and the mean population and scores of those alternatives. The
distinguished vote has its own updated scores. No independence of
the clock and changes in size is assumed.
-/
namespace Universe.Strip

def low (n q j : Rat) : Rat := n+(q+1)*j+j^2/5
def high (n s j : Rat) : Rat := n+(s+3)*j+j^2

-- With j+1 actual ticks remaining, d is the conditional probability
-- of this tick. The conditional mean on the silent branch is enough.
theorem next (j d n q s ny qy sy nn qn sn : Rat)
    (nonneg : 0 ≤ j) (hd : 0 ≤ d)
    (gain : d*(1+qy) ≤ d*ny+(1-d)*nn-n)
    (cost : d*ny+(1-d)*nn-n ≤ d*(sy+2))
    (raiseQ : 2*d/5 ≤ d*qy+(1-d)*qn-q)
    (raiseS : d*sy+(1-d)*sn-s ≤ 2*d) :
    low n q (j+1) ≤ d*low ny qy j+(1-d)*low nn qn (j+1) ∧
    d*high ny sy j+(1-d)*high nn sn (j+1) ≤ high n s (j+1) := by
  have hq := Rat.mul_le_mul_of_nonneg_left raiseQ (show 0 ≤ j+1 by grind)
  have hs := Rat.mul_le_mul_of_nonneg_left raiseS (show 0 ≤ j+1 by grind)
  unfold low high
  grind

inductive Study : Nat → Rat → Rat → Rat → Type where
  | done (j : Nat) (n q s : Rat) : Study j n q s
  | mix {j : Nat} {a b c u v w : Rat} (p : Rat) (lo : 0 ≤ p) (hi : p ≤ 1)
      (l : Study j a b c) (r : Study j u v w) :
      Study j (p*a+(1-p)*u) (p*b+(1-p)*v) (p*c+(1-p)*w)
  | move {j : Nat} {ny qy sy nn qn sn : Rat} (n q s d : Rat) (lo : 0 ≤ d) (hi : d ≤ 1)
      (gain : d*(1+qy) ≤ d*ny+(1-d)*nn-n)
      (cost : d*ny+(1-d)*nn-n ≤ d*(sy+2))
      (raiseQ : 2*d/5 ≤ d*qy+(1-d)*qn-q)
      (raiseS : d*sy+(1-d)*sn-s ≤ 2*d)
      (tick : Study j ny qy sy) (silent : Study (j+1) nn qn sn) :
      Study (j+1) n q s

def Study.mean {j : Nat} {n q s : Rat} (t : Study j n q s)
    (value : Rat → Rat → Rat → Rat → Rat) : Rat :=
  match t with
  | .done k a b c => value a b c k
  | .mix p _ _ l r => p*l.mean value+(1-p)*r.mean value
  | .move _ _ _ d _ _ _ _ _ _ t r => d*t.mean value+(1-d)*r.mean value

theorem finite {j : Nat} {n q s : Rat} (t : Study j n q s) :
    low n q j ≤ t.mean (fun a b _ k => low a b k) ∧
    t.mean (fun a _ c k => high a c k) ≤ high n s j := by
  induction t with
  | done => simp [Study.mean]
  | mix p lo hi _ _ il ir =>
    have hp : 0 ≤ 1-p := by grind
    have q₁ := Rat.mul_le_mul_of_nonneg_left il.1 lo
    have q₂ := Rat.mul_le_mul_of_nonneg_left ir.1 hp
    have s₁ := Rat.mul_le_mul_of_nonneg_left il.2 lo
    have s₂ := Rat.mul_le_mul_of_nonneg_left ir.2 hp
    rw [Study.mean, Study.mean]
    unfold low high at *
    grind
  | @move j ny qy sy nn qn sn n q s d lo hi gain cost raiseQ raiseS _ _ il ir =>
    have hp : 0 ≤ 1-d := by grind
    have q₁ := Rat.mul_le_mul_of_nonneg_left il.1 lo
    have q₂ := Rat.mul_le_mul_of_nonneg_left ir.1 hp
    have s₁ := Rat.mul_le_mul_of_nonneg_left il.2 lo
    have s₂ := Rat.mul_le_mul_of_nonneg_left ir.2 hp
    have bound := next j d n q s ny qy sy nn qn sn Rat.natCast_nonneg lo gain cost raiseQ raiseS
    rw [Study.mean, Study.mean]
    simp only [Rat.natCast_add, Rat.natCast_ofNat] at q₂ s₂ ⊢
    grind

theorem exposure (n s t d newN newS : Rat)
    (remain : d ≤ t) (growth : newN-n ≤ (s+2)*d)
    (runs : newS-s ≤ 2*d) :
    newN+(newS+2)*(t-d)+(t-d)^2+d^2 ≤ n+(s+2)*t+t^2 := by
  have := Rat.mul_le_mul_of_nonneg_left runs (show 0 ≤ t-d by grind)
  grind

end Universe.Strip
