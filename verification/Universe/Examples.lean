import Universe.Drift

namespace Universe

-- The triangular prism has two disjoint triangles and three rungs.
private def prismRow : Fin 6 → List (Fin 6)
  | 0 => [1, 2, 3]
  | 1 => [0, 2, 4]
  | 2 => [0, 1, 5]
  | 3 => [4, 5, 0]
  | 4 => [3, 5, 1]
  | 5 => [3, 4, 2]

def prism : Graph (Fin 6) where
  sites := List.finRange 6
  complete := List.mem_finRange
  unique := List.nodup_finRange 6
  nbr := prismRow
  simple := by decide
  loopless := by decide
  symm := by decide

private theorem prismConnected : prism.Connected := by
  intro s a ha step v
  have exhaustive (u : Fin 6) :
      u = 0 ∨ u = 1 ∨ u = 2 ∨ u = 3 ∨ u = 4 ∨ u = 5 := by omega
  have h0 : s 0 := by
    rcases exhaustive a with rfl | rfl | rfl | rfl | rfl | rfl
    · exact ha
    · exact step 1 0 ha (by decide)
    · exact step 2 0 ha (by decide)
    · exact step 3 0 ha (by decide)
    · exact step 1 0 (step 4 1 ha (by decide)) (by decide)
    · exact step 2 0 (step 5 2 ha (by decide)) (by decide)
  have h1 := step 0 1 h0 (by decide)
  have h2 := step 0 2 h0 (by decide)
  have h3 := step 0 3 h0 (by decide)
  have h4 := step 1 4 h1 (by decide)
  have h5 := step 2 5 h2 (by decide)
  rcases exhaustive v with rfl | rfl | rfl | rfl | rfl | rfl <;> assumption

theorem sharp : prism.Connected ∧ prism.sites.length = 6 ∧
    prism.inverses = 12 ∧ prism.directions = 18 ∧ gain (1/2) prism.fraction = 1/6 := by
  have legal : prism.inverses = 12 := by
    rw [prism.inverses_eq (by decide)]
    decide
  have total : prism.directions = 18 := by decide
  refine ⟨prismConnected, by decide, legal, total, ?_⟩
  rw [Graph.fraction, legal, total]
  simp only [gain, Rat.natCast_ofNat]
  grind

def pair : Graph Bool where
  sites := [false, true]
  complete := by decide
  unique := by decide
  nbr := fun b => [!b]
  simple := by decide
  loopless := by decide
  symm := by decide

theorem pair_exception : pair.Connected ∧ pair.sites.length = 2 ∧
    gain (1/2) pair.fraction = 0 := by
  refine ⟨?_, by decide, ?_⟩
  · intro s a ha step v
    cases a <;> cases v
    · exact ha
    · exact step false true ha (by decide)
    · exact step true false ha (by decide)
    · exact ha
  · have legal : pair.inverses = 2 := by
      unfold Graph.inverses
      rw [ite_eq_left (by decide)]
      decide
    have total : pair.directions = 2 := by decide
    rw [Graph.fraction, legal, total]
    simp only [gain, Rat.natCast_ofNat]
    grind

end Universe
