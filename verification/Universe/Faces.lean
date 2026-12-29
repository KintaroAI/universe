/-!
V-014. Scalar consequences of the local triangle restriction.
Elapsed is an upper bound for a finite experiment stopped at or
before a target. Changes below the target can depend on the history.
-/
namespace Universe.Faces

-- The common flag indicates that y is also adjacent to the other
-- endpoint. In that case there was at least one common neighbor.
theorem keep (c : Nat) (common : Bool) (legal : common = true → 0 < c) :
    1 + common.toNat = c+1 ↔ c = 0 ∨ (c = 1 ∧ common = true) := by
  cases common <;> simp_all <;> omega

theorem surplus (n b c : Nat) (size : 3 ≤ n) (two : c+2 ≤ b)
    (extra : c+2 ≤ n+(b-c)) : 2*c ≤ n*(b-c) := by
  have e : n*(b-c) = (n-2)*((b-c)-2)+2*n+2*(b-c)-4 := by
    have a : n-2+2 = n := by omega
    have d : b-c-2+2 = b-c := by omega
    have id : (n-2+2)*(b-c-2+2) = n*(b-c) := by rw [a,d]
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add] at id
    omega
  omega

def V (n : Nat) : Rat := if n = 1 then 3 else (n : Rat)^2

theorem step (n : Nat) (p : Rat)
    (rule : if n = 2 then p = 1/3 else 1/2 ≤ p) (size : 2 ≤ n) :
    V n+1 ≤ p*V (n+1)+(1-p)*V (n-1) := by
  by_cases h : n = 2
  · subst n
    simp only [ite_true] at rule
    rw [rule]
    decide +kernel
  · simp only [ite_eq_right h] at rule
    have hn : 0 ≤ (n : Rat) := Rat.natCast_nonneg
    have := Rat.mul_le_mul_of_nonneg_left rule hn
    have e : ((n-1 : Nat):Rat)+1 = n := by
      have hc := congrArg (fun k : Nat => (k : Rat)) (show n-1+1=n by omega)
      simpa only [Rat.natCast_add, Rat.natCast_ofNat] using hc
    simp only [V, ite_eq_right (show n ≠ 1 by omega), ite_eq_right (show n+1 ≠ 1 by omega),
      ite_eq_right (show n-1 ≠ 1 by omega), Rat.natCast_add, Rat.natCast_ofNat]
    rw [show ((n-1 : Nat):Rat) = (n:Rat)-1 by grind]; grind

inductive Trial (h : Nat) : Nat → Type where
  | stop {n : Nat} (bound : V n ≤ V h) : Trial h n
  | first (t : Trial h 2) : Trial h 1
  | live {n : Nat} (p : Rat) (size : 2 ≤ n) (lo : 0 ≤ p) (hi : p ≤ 1)
      (rule : if n = 2 then p = 1/3 else 1/2 ≤ p)
      (up : Trial h (n+1)) (down : Trial h (n-1)) : Trial h n
  | mix {n : Nat} (p : Rat) (lo : 0 ≤ p) (hi : p ≤ 1)
      (l r : Trial h n) : Trial h n

def Trial.mean {h n : Nat} (t : Trial h n) : Rat :=
  match t with
  | .stop _ => 0
  | .first a => 1+a.mean
  | .live p _ _ _ _ u d => 1+p*u.mean+(1-p)*d.mean
  | .mix p _ _ l r => p*l.mean+(1-p)*r.mean

theorem elapsed {h n : Nat} (s : Trial h n) : s.mean + V n ≤ V h := by
  induction s with
  | stop bound => rw [Trial.mean]; grind
  | first _ ih =>
    have : V 1+1 = V 2 := by decide +kernel
    rw [Trial.mean]
    grind
  | live p size lo hi rule _ _ iu id =>
    have l := Rat.mul_le_mul_of_nonneg_left iu lo
    have r := Rat.mul_le_mul_of_nonneg_left id (show 0 ≤ 1-p by grind)
    have h₁ := step _ p rule size
    rw [Trial.mean]
    grind
  | mix p lo hi _ _ il ir =>
    have l := Rat.mul_le_mul_of_nonneg_left il lo
    have r := Rat.mul_le_mul_of_nonneg_left ir (show 0 ≤ 1-p by grind)
    rw [Trial.mean]
    grind

-- Drift of 1/(n+1) at a state with n sites, after multiplying
-- through by n(n+1)(n+2) and the total number of votes.
theorem returning (b c n : Rat) (bias : 2*c ≤ n*(b-c)) :
    b*n*(n+1)+c*(n+1)*(n+2) ≤ (b+c)*n*(n+2) := by
  grind

end Universe.Faces
