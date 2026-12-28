import Universe.Clock

/-! Complete legal choices with no split coin, U-001g.10. -/
namespace Universe.Graph
variable {V : Type} [DecidableEq V] (g : Graph V)

def births : Nat := (g.sites.map fun w => (g.nbr w).length * g.branches w).sum

private theorem degree_cost (k : Nat) :
    14*k ≤ k*max 1 (k-1)+56 := by
  by_cases h : k < 8
  · have cases : k = 0 ∨ k = 1 ∨ k = 2 ∨ k = 3 ∨
      k = 4 ∨ k = 5 ∨ k = 6 ∨ k = 7 := by omega
    rcases cases with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> decide
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le (show 8 ≤ k by omega)
  rw [show max 1 (8+d-1) = 7+d by omega]
  grind

private theorem local_cost (w : V) :
    10*g.row w + 14*(g.nbr w).length ≤ (g.nbr w).length * g.branches w + 56 := by
  unfold branches
  by_cases two : (g.nbr w).length = 2
  · have le : g.row w ≤ (g.nbr w).length := List.countP_le_length
    rw [two]
    omega
  by_cases three : (g.nbr w).length = 3
  · have le := g.three_row w three
    rw [three]
    omega
  have zero : g.row w = 0 := List.countP_eq_zero.mpr (by simp [eligible, two, three])
  simpa [zero] using degree_cost (g.nbr w).length

theorem birth_bound :
    10*g.accepted + 14*g.directions ≤ g.births + 56*g.sites.length := by
  unfold accepted directions births
  induction g.sites with
  | nil => simp
  | cons w _ ih =>
    simp only [List.map_cons, List.sum_cons, List.length_cons]
    have := g.local_cost w
    omega

theorem split_floor (n : 3 ≤ g.sites.length) (dense : 4*g.sites.length ≤ g.directions) :
    10/11 ≤ (g.births : Rat)/(g.births+g.accepted) := by
  have bound := g.birth_bound
  have hb : 0 < g.births := by
    have lower : g.directions ≤ g.births := by
      unfold directions births
      induction g.sites with
      | nil => simp
      | cons w _ ih =>
        simp only [List.map_cons, List.sum_cons]
        exact Nat.add_le_add (Nat.le_mul_of_pos_right _ (Nat.le_max_left _ _)) ih
    omega
  have p := Rat.natCast_pos.mpr hb
  have c : 0 ≤ (g.accepted : Rat) := Rat.natCast_nonneg
  have q : 0 < (g.births : Rat)+g.accepted := by grind
  have ratio : 10*(g.accepted : Rat) ≤ g.births := by
    simpa using Rat.natCast_le_natCast.mpr (show 10*g.accepted ≤ g.births by omega)
  apply Rat.le_of_mul_le_mul_right _ q
  rw [Rat.div_mul_cancel (Rat.ne_of_gt q)]
  grind

end Universe.Graph
