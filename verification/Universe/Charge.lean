import Universe.Graph

/-!
Rational link-weight reduction and the remaining witness equations.
Only edges with an endpoint of degree at least two occur above the pair.
-/
namespace Universe.Charge

def site (h : Nat → Nat → Rat) (i : Nat) := h 2 i - h 2 2/2
def value (h : Nat → Nat → Rat) (i : Nat) := (i : Rat)*site h i

theorem separate (h : Nat → Nat → Rat) (symm : ∀ i j, h i j = h j i)
    (flat : ∀ c d, 2 ≤ c → 1 ≤ d → h (c+1) d-h c d = h (c+1) 2-h c 2)
    (i j : Nat) (hi : 2 ≤ i) (hj : 1 ≤ j) :
    h i j = site h i + site h j := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hi
  clear hi
  induction k with
  | zero =>
    unfold site
    grind
  | succ k ih =>
    have diff := flat (2+k) j (by omega) hj
    have a := symm (2+k) 2
    have b := symm (2+k+1) 2
    unfold site at *
    change h (2+k+1) j = h 2 (2+k+1) - h 2 2 / 2 + (h 2 j - h 2 2 / 2)
    grind

-- After separation the graph fixtures give three families of linear
-- equations. The length-four path, triangle with one leaf, and second
-- action on that same triangle supply the two exceptional terms.
theorem unique (f : Nat → Rat) (tri bridge : Rat)
    (tree : ∀ c, 1 ≤ c → f 3+f (c+1)-f c+tri-bridge = 0)
    (cycle : f 3+f 3-f 2+tri = 0)
    (broken : f 3+f 2-f 1-bridge = 0) :
    tri = 0 ∧ bridge = 0 ∧ ∀ k, 1 ≤ k → f k = (4-(k : Rat))*f 3 := by
  have two := tree 2 (by decide)
  have one := tree 1 (by decide)
  have a : tri = 0 := by grind
  have b : bridge = 0 := by grind
  refine ⟨a, b, ?_⟩
  intro k hk
  obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hk
  clear hk
  induction j with
  | zero =>
    simp only [Nat.add_zero, Rat.natCast_ofNat]
    grind
  | succ j ih =>
    have t := tree (1+j) (by omega)
    change f (1+j+1) = (4-((1+j+1 : Nat) : Rat))*f 3
    rw [Rat.natCast_add, Rat.natCast_ofNat]
    grind

theorem fallback (f : Nat → Rat) (form : ∀ k, 1 ≤ k → f k = (4-(k : Rat))*f 3)
    (leaf : f 2 = 0) (k : Nat) (hk : 1 ≤ k) : f k = 0 := by
  have h := form 2 (by decide)
  simp only [Rat.natCast_ofNat] at h
  rw [form k hk]
  grind

end Universe.Charge
