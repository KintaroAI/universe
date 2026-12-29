import Std

/-!
V-044. Directional energy plus stress d_i is a nonnegative
weight. n_i is the squared index entering kinetic response.
Rest is their unweighted sum when total directional stress
integrates to zero. This checks the discrete consequence.
-/
namespace Universe.Inertia

def amount (d : α → Rat) (xs : List α) : Rat :=
  match xs with
  | [] => 0
  | x :: tail => d x + amount d tail

theorem mono (d n : α → Rat) (xs : List α)
    (hd : ∀ i ∈ xs, 0 ≤ d i) (hn : ∀ i ∈ xs, 1 ≤ n i) :
    amount d xs ≤ amount (fun i => n i*d i) xs := by
  induction xs with
  | nil => simp [amount]
  | cons a xs ih =>
    have hx := ih (by grind) (by grind)
    have h := Rat.mul_le_mul_of_nonneg_right (hn a (by simp)) (hd a (by simp))
    simp only [amount]
    grind

theorem strict (d n : α → Rat) (xs : List α)
    (hd : ∀ i ∈ xs, 0 ≤ d i) (hn : ∀ i ∈ xs, 1 ≤ n i)
    (hit : ∃ i ∈ xs, 0 < d i ∧ 1 < n i) :
    amount d xs < amount (fun i => n i*d i) xs := by
  induction xs with
  | nil => simp at hit
  | cons a xs ih =>
    simp only [amount]
    by_cases h : 0 < d a ∧ 1 < n a
    · have hx := mono d n xs (by grind) (by grind)
      have hm := Rat.mul_lt_mul_of_pos_right h.2 h.1
      grind
    · have hx := ih (by grind) (by grind) (by grind)
      have hm := Rat.mul_le_mul_of_nonneg_right (hn a (by simp)) (hd a (by simp))
      grind

theorem forceFlat (d n : α → Rat) (xs : List α)
    (hd : ∀ i ∈ xs, 0 ≤ d i) (hn : ∀ i ∈ xs, 1 ≤ n i)
    (same : amount d xs = amount (fun i => n i*d i) xs) :
    ∀ i ∈ xs, 0 < d i → n i = 1 := by
  intro i hi pos
  have lo := hn i hi
  by_cases h : 1 < n i
  · have contra := strict d n xs hd hn ⟨i, hi, pos, h⟩
    grind
  · grind

end Universe.Inertia
