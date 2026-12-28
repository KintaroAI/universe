import Universe.Clock

/-!
Finite experiment with k outstanding roles. A new switch fills one
role, while a repeated switch leaves k unchanged. A loss ends the
track. The local counting hypotheses are supplied by U-002a.03.
-/
namespace Universe.Turnover

inductive Trial : Nat → Type where
  | done : Trial 0
  | stop (k : Nat) : Trial k
  | mix {k : Nat} (p : Rat) (lo : 0 ≤ p) (hi : p ≤ 1)
      (l r : Trial k) : Trial k
  | live {j : Nat} (q fresh loss : Rat)
      (hf : 0 ≤ fresh) (hl : 0 ≤ loss) (total : fresh + loss ≤ 1)
      (rate : fresh ≤ 2 * ((j : Rat)+1)*q) (floor : 4*q ≤ loss)
      (success : Trial j) (retry : Trial (j+1)) : Trial (j+1)

def Trial.chance {k : Nat} (t : Trial k) : Rat :=
  match t with
  | .done => 1
  | .stop _ => 0
  | .mix p _ _ l r => p*l.chance + (1-p)*r.chance
  | .live _ a b _ _ _ _ _ s r => a*s.chance + (1-a-b)*r.chance

-- Keep the bound cross-multiplied, including k = 0.
theorem bound {k : Nat} (t : Trial k) :
    ((k : Rat)+1)*((k : Rat)+2)*t.chance ≤ 2 := by
  induction t with
  | done => decide +kernel
  | stop _ => simp [Trial.chance]; decide +kernel
  | mix p lo hi _ _ il ir =>
    have left := Rat.mul_le_mul_of_nonneg_left il lo
    have right := Rat.mul_le_mul_of_nonneg_left ir (show 0 ≤ 1-p by grind)
    rw [Trial.chance]
    grind
  | @live j q a b ha hb ht rate floor s r is ir =>
    simp only [Rat.natCast_add, Rat.natCast_ofNat] at ir ⊢
    have hn : 0 ≤ (j : Rat) := Rat.natCast_nonneg
    have pos : 0 < (j : Rat)+1 := by grind
    have cost : 2*a ≤ ((j : Rat)+1)*b := by
      have := Rat.mul_le_mul_of_nonneg_left floor (Rat.le_of_lt pos)
      grind
    have up := Rat.mul_le_mul_of_nonneg_left is
      (show 0 ≤ ((j : Rat)+3)*a from
        Rat.mul_nonneg (by grind) ha)
    have rest := Rat.mul_le_mul_of_nonneg_left ir
      (Rat.mul_nonneg (Rat.le_of_lt pos) (show 0 ≤ 1-a-b by grind))
    apply Rat.le_of_mul_le_mul_left _ pos
    rw [Trial.chance]
    grind

theorem three (t : Trial 3) : t.chance ≤ 1/10 := by
  have h := bound t
  simp only [Rat.natCast_ofNat] at h
  grind

end Universe.Turnover

namespace Universe.Turnover

/-!
j is population above three. Bound the chance of returning to the
boundary by the cutoff. Rejection and other history dependence are
allowed. The sole required bias is at least two births per loss in
conditional probability.
-/
inductive Return : Nat → Type where
  | hit : Return 0
  | stop (j : Nat) : Return j
  | mix {j : Nat} (p : Rat) (lo : 0 ≤ p) (hi : p ≤ 1)
      (l r : Return j) : Return j
  | move {j : Nat} (b c : Rat) (hb : 0 ≤ b) (hc : 0 ≤ c) (total : b+c ≤ 1)
      (gain : 2*c ≤ b) (up : Return (j+2)) (down : Return j) (stay : Return (j+1)) :
      Return (j+1)

def Return.chance {j : Nat} (t : Return j) : Rat :=
  match t with
  | .hit => 1
  | .stop _ => 0
  | .mix p _ _ l r => p*l.chance + (1-p)*r.chance
  | .move b c _ _ _ _ u d s => b*u.chance+c*d.chance+(1-b-c)*s.chance

theorem visit {j : Nat} (t : Return j) : t.chance ≤ (1/2 : Rat)^j := by
  have pos (i : Nat) : 0 ≤ (1/2 : Rat)^i := by
    induction i with
    | zero => decide +kernel
    | succ _ ih =>
      rw [Rat.pow_succ]
      exact Rat.mul_nonneg ih (by decide +kernel)
  induction t with
  | hit => decide +kernel
  | stop j => exact pos j
  | mix p lo hi _ _ il ir =>
    have left := Rat.mul_le_mul_of_nonneg_left il lo
    have right := Rat.mul_le_mul_of_nonneg_left ir (show 0 ≤ 1-p by grind)
    rw [Return.chance]
    grind
  | @move j b c hb hc total gain u d s iu id is =>
    have ub := Rat.mul_le_mul_of_nonneg_left iu hb
    have dc := Rat.mul_le_mul_of_nonneg_left id hc
    have stay := Rat.mul_le_mul_of_nonneg_left is (show 0 ≤ 1-b-c by grind)
    have drift := Rat.mul_le_mul_of_nonneg_right gain (pos j)
    rw [Return.chance]
    simp only [Rat.pow_succ] at ub stay ⊢
    grind

end Universe.Turnover
