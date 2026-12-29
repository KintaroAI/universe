/-!
V-013. The inequalities for the weighted degree potential and a finite
waiting bound. The graph inputs are local per-neighbor bounds and
sums of changes over votes. The finite mixtures below need not be
independent of the waiting event. No measure-theoretic limits here.
-/
namespace Universe.Unbounded

def harmonic : Nat → Rat
  | 0 => 0
  | n+1 => harmonic n + 1 / ((n:Rat)+1)

def weight (L i : Nat) : Rat := i * (1 + harmonic L - harmonic i)

theorem discount (L i : Nat) :
    weight L (i+1) - weight L i = harmonic L - harmonic i ∧
    weight L i - i*(harmonic L - harmonic i) = i := by
  have hi : 0 ≤ (i : Rat) := Rat.natCast_nonneg
  have hd : (i : Rat)+1 ≠ 0 := by grind
  have eq : 1/((i : Rat)+1)*((i : Rat)+1) = 1 := Rat.div_mul_cancel hd
  simp only [weight, harmonic, Rat.natCast_add, Rat.natCast_ofNat]
  grind

-- Of i neighbors, a have strictly higher degree. Their links
-- carry Q votes. R is the number of births sharing this site.
theorem charge (a i Q R : Rat) (lo : 0 ≤ a) (hi : a ≤ i)
    (tall : a*i ≤ Q) (all : R ≤ Q+(i-a)*i) : a*R ≤ i*Q := by
  have h := Rat.mul_le_mul_of_nonneg_left all lo
  have h' := Rat.mul_le_mul_of_nonneg_left tall (show 0 ≤ i-a by grind)
  grind

-- The term that might be unbounded per move cancels exactly.
theorem drift (z b s d a ds born died : Rat)
    (nz : 0 < z) (dh : 1 ≤ d) (births : b ≤ z) (degrees : s ≤ 4*b)
    (gain : ds ≤ 10*z+8*a)
    (up : born ≤ 9*d*b-a) (down : died ≤ 2*d*s) :
    ds + 8*(born+died) ≤ 146*d*z := by
  have e : 0 ≤ d := by grind
  have h₁ := Rat.mul_le_mul_of_nonneg_left degrees e
  have h₂ := Rat.mul_le_mul_of_nonneg_left births e
  have h₃ := Rat.mul_le_mul_of_nonneg_right dh (Rat.le_of_lt nz)
  grind

-- For an event A and a strictly positive rational variable Y, each
-- triple is (Pr A, E Y, E[1_A / Y]) on a finite probability tree.
inductive Observation : Rat → Rat → Rat → Prop where
  | outside (y : Rat) (h : 0 < y) : Observation 0 y 0
  | inside (y : Rat) (h : 0 < y) : Observation 1 y (1/y)
  | mix {p u v q x y : Rat} (r : Rat) (lo : 0 ≤ r) (hi : r ≤ 1)
      (l : Observation p u v) (k : Observation q x y) :
      Observation (r*p+(1-r)*q) (r*u+(1-r)*x) (r*v+(1-r)*y)

private theorem square (z : Rat) : 0 ≤ z*z := by
  by_cases h : 0 ≤ z
  · exact Rat.mul_nonneg h h
  have h' : 0 ≤ -z := by grind
  have := Rat.mul_nonneg h' h'
  grind

theorem quadratic {p u v : Rat} (sample : Observation p u v) (z : Rat) :
    2*z*p - z*z*u ≤ v := by
  induction sample with
  | outside y h =>
    have h₁ := square z
    have h₂ := Rat.mul_nonneg h₁ (Rat.le_of_lt h)
    grind
  | inside y h =>
    apply Rat.le_of_mul_le_mul_right _ h
    have eq : 1/y*y = 1 := Rat.div_mul_cancel (Rat.ne_of_gt h)
    have hn := square (z*y-1)
    grind
  | mix r lo hi _ _ il ir =>
    have left := Rat.mul_le_mul_of_nonneg_left il lo
    have right := Rat.mul_le_mul_of_nonneg_left ir (show 0 ≤ 1-r by grind)
    grind

theorem cauchy {p u v : Rat} (sample : Observation p u v) (pos : 0 < u) :
    p*p*(1/u) ≤ v := by
  have eq : 1/u*u = 1 := Rat.div_mul_cancel (Rat.ne_of_gt pos)
  have h := quadratic sample (p*(1/u))
  rw [show p*(1/u)*(p*(1/u))*u = (1/u*u)*(p*p*(1/u)) by grind, eq] at h
  grind

-- Append pairs without requiring any independence. The same event
-- of probability p must be used throughout a given horizon.
inductive Pairs (p : Rat) : Rat → Rat → Prop where
  | empty : Pairs p 0 0
  | next {d cost u v : Rat} (tail : Pairs p d cost)
      (sample : Observation p u v) (pos : 0 < u) : Pairs p (d+1/u) (cost+v)

theorem waiting {p d cost j : Rat} (t : Pairs p d cost) (cap : cost ≤ j) :
    p^2*d ≤ j := by
  suffices h : p*p*d ≤ cost by grind
  clear cap
  induction t with
  | empty => grind
  | next _ sample pos ih =>
    have := cauchy sample pos
    grind

end Universe.Unbounded
