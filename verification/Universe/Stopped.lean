import Universe.Current

/-!
V-030. The exit-frequency identity for a stationary linear network.
Inputs are finite balance equations. The reduction of a random
stopping policy to these equations is a separate written argument.
-/
namespace Universe.Stopped
open Universe.Current

variable {V : Type} (g : MapData V) (wall : V → Prop)

inductive Reaches : V → Prop
  | done (i : V) (hit : wall i) : Reaches i
  | edge (i j : V) (joined : j ∈ g.nbr i) (tail : Reaches j) : Reaches i

structure Grounded : Prop where
  finite : ∃ xs : List V, ∀ i, i ∈ xs
  pos : ∀ i j, j ∈ g.nbr i → 0 < g.weight i j
  path : ∀ i, Reaches g wall i

def field (source p : V → Rat) :=
  (∀ i, wall i → p i = 0) ∧
  (∀ i, ¬wall i → div g (grad g p) i + source i = 0)

def count (l : List V) (f : V → Rat) := (l.map f).sum

def balance (start terminal u : V → Rat) :=
  (∀ i, wall i → u i = 0) ∧
  (∀ i, ¬wall i →
    start i + count (g.nbr i) (fun j => g.weight i j * u j) =
      terminal i + count (g.nbr i) (g.weight i) * u i)

private theorem maximum (xs : List V) (p : V → Rat) (i : V) :
    ∃ j, p i ≤ p j ∧ ∀ k ∈ xs, p k ≤ p j := by
  induction xs generalizing i with
  | nil => exact ⟨i, by simp, by simp⟩
  | cons x xs ih =>
    by_cases le : p x ≤ p i
    · obtain ⟨j, hi, rest⟩ := ih i
      exact ⟨j, hi, fun k hk => by simp only [List.mem_cons] at hk; grind⟩
    · obtain ⟨j, hx, rest⟩ := ih x
      exact ⟨j, by grind, fun k hk => by simp only [List.mem_cons] at hk; grind⟩

private theorem nonpos (xs : List V) (f : V → Rat)
    (sign : ∀ i ∈ xs, f i ≤ 0) :
    count xs f ≤ 0 ∧ (count xs f = 0 → ∀ i ∈ xs, f i = 0) := by
  induction xs with
  | nil => simp [count]
  | cons x xs ih =>
    have hx := sign x (by simp)
    obtain ⟨le, eq⟩ := ih (fun i hi => sign i (by simp [hi]))
    simp only [count, List.map_cons, List.sum_cons, List.mem_cons] at *
    grind

private theorem descend (h : Grounded g wall) (p : V → Rat)
    (vanish : ∀ i, wall i → p i = 0)
    (harmonic : ∀ i, ¬wall i → div g (grad g p) i = 0) (i : V)
    (path : Reaches g wall i) (high : ∀ j, p j ≤ p i) : p i = 0 := by
  induction path with
  | done j hit => exact vanish j hit
  | edge j k joined _ ih =>
    by_cases hit : wall j
    · exact vanish j hit
    have sign (m : V) (edge : m ∈ g.nbr j) : grad g p j m ≤ 0 := by
      have upper := Rat.mul_le_mul_of_nonneg_left (high m)
        (show 0 ≤ g.weight j m by have := h.pos j m edge; grind)
      unfold grad
      grind
    have hz := (nonpos _ _ sign).2 (harmonic j hit) k joined
    have same : p k = p j := by
      have pos := h.pos j k joined
      unfold grad at hz
      have := Rat.mul_eq_zero.mp hz
      grind
    exact same ▸ ih (by rw [same]; exact high)

theorem nonpositive (h : Grounded g wall) (p : V → Rat)
    (vanish : ∀ i, wall i → p i = 0)
    (harmonic : ∀ i, ¬wall i → div g (grad g p) i = 0) (i : V) : p i ≤ 0 := by
  obtain ⟨xs, cover⟩ := h.finite
  obtain ⟨j, le, high⟩ := maximum xs p i
  have := descend g wall h p vanish harmonic j (h.path j) (fun k => high k (cover k))
  grind

private theorem linear (p q : V → Rat) (i : V) :
    div g (grad g (fun j => p j - q j)) i =
      div g (grad g p) i - div g (grad g q) i := by
  unfold div
  induction g.nbr i with
  | nil => simp; grind
  | cons j js ih =>
    simp only [List.map_cons, List.sum_cons, grad] at *
    grind

theorem compare (h : Grounded g wall) (s p q : V → Rat)
    (a : field g wall s p) (b : field g wall s q) (i : V) : p i ≤ q i := by
  have vanish (j : V) (hit : wall j) : p j - q j = 0 := by
    rw [a.1 j hit, b.1 j hit]
    grind
  have harmonic (j : V) (inside : ¬wall j) :
      div g (grad g (fun k => p k - q k)) j = 0 := by
    rw [linear]
    have := a.2 j inside
    have := b.2 j inside
    grind
  have := nonpositive g wall h (fun k => p k - q k) vanish harmonic i
  grind

theorem unique (h : Grounded g wall) (s p q : V → Rat)
    (a : field g wall s p) (b : field g wall s q) : p = q := by
  funext i
  have := compare g wall h s p q a b i
  have := compare g wall h s q p b a i
  grind

private theorem split (u : V → Rat) (i : V) :
    div g (grad g u) i =
      count (g.nbr i) (fun j => g.weight i j * u j) -
      count (g.nbr i) (g.weight i) * u i := by
  unfold div count
  induction g.nbr i with
  | nil => simp; grind
  | cons j js ih =>
    simp only [List.map_cons, List.sum_cons, grad] at *
    grind

theorem terminal_field (s b p u : V → Rat)
    (start : field g wall s p) (visits : balance g wall s b u) :
    field g wall b (fun i => p i - u i) := by
  constructor
  · intro i hit
    simp [start.1 i hit, visits.1 i hit]
    grind
  · intro i inside
    rw [linear, split g u]
    have := start.2 i inside
    have := visits.2 i inside
    grind

theorem difference (h : Grounded g wall) (s b p q u : V → Rat)
    (start : field g wall s p) (dest : field g wall b q)
    (visits : balance g wall s b u) (i : V) : p i - q i = u i := by
  have eq := unique g wall h b q _ dest (terminal_field g wall s b p u start visits)
  rw [eq]
  grind

end Universe.Stopped
