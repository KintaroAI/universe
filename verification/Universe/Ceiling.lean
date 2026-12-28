import Universe.Graph

/-!
U-001g.12. A necessary count history starting on the final path of
three vertices. n is the complete target size. j is the number of
sites above three, so j ≤ n gives a ceiling n+3. The Boolean records
a leaf with a degree-two neighbor.

Only the edges available after deleting a pendant path or a leaf
matter for the obstruction. Ignoring other constraints enlarges
the set of histories. The graph-to-history mapping is written.
-/
namespace Universe.Ceiling

inductive Reach (n : Nat) : Nat → Nat → Bool → Prop where
  | path : Reach n 0 2 true
  | share {j m : Nat} {p r : Bool} (h : Reach n j m p)
      (cap : j+1 ≤ n) (tail : r = true → p = true)
      (count : p = true → 2*m ≤ (j+1)*j+4) : Reach n (j+1) (m+2) r
  | leaf {j m : Nat} {p : Bool} (h : Reach n j m p)
      (cap : j+1 ≤ n) : Reach n (j+1) (m+1) true
  | unshare {j m : Nat} {p r : Bool} (h : Reach n (j+1) (m+2) p)
      (cap : j+1 ≤ n) : Reach n j m r
  | unleaf {j m : Nat} {r : Bool} (h : Reach n (j+1) (m+1) true)
      (cap : j+1 ≤ n) (count : 2*m ≤ (j+2)*(j+1)+2) : Reach n j m r

private theorem leaf_bound {j m n : Nat} (size : j+2 ≤ n)
    (count : 2*m ≤ (j+2)*(j+1)+2) :
    2*m+4*n < 4*(j+3)+n*(n-1) := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le size
  rw [show j+2+d-1 = j+1+d by omega]
  have : d ≤ d*d := by cases d <;> grind
  grind

-- A gap of one link unit in the deficit. At a peak with a
-- removable tail the gap must be at least two.
theorem gap {n j m : Nat} {p : Bool} (size : 3 ≤ n) (h : Reach n j m p) :
    2*m+4*n < 4*(j+3)+n*(n-1) ∧
    (j = n → p = true → 2*m+4*n+2 < 4*(j+3)+n*(n-1)) := by
  induction h with
  | path =>
    obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le size
    rw [show 3+d-1 = 2+d by omega]
    grind
  | @share j m p r _ cap tail count ih =>
    refine ⟨by omega, ?_⟩
    intro peak has
    have := count (tail has)
    subst n
    rw [Nat.add_sub_cancel]
    omega
  | leaf => omega
  | unshare => omega
  | @unleaf j m r _ cap count ih =>
    by_cases full : j+1 = n
    · have := ih.2 full rfl
      omega
    exact ⟨leaf_bound (by omega) count, by omega⟩

theorem obstruction {n j m : Nat} {p : Bool} (size : 3 ≤ n)
    (last : j+3 = n) (complete : 2*m = n*(n-1)) : ¬ Reach n j m p := by
  intro h
  have := (gap size h).1
  omega

end Universe.Ceiling
