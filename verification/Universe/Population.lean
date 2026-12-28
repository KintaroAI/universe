import Universe.Drift

/-!
A finite probability tree, indexed by the current site count and the
number of attempts left. Each ordinary node supplies a connected graph
of the right size. The graph at a descendant is otherwise unrestricted.
Mixtures at fixed count and horizon allow different continuations after
the same change in count, for example different choices of split edge.
-/
namespace Universe.Population

inductive Run : Nat → Nat → Type 1 where
  | done (n : Nat) : Run n 0
  | single {t : Nat} (birth : Run 2 t) (stay : Run 1 t) : Run 1 (t+1)
  | pair {t : Nat} (birth : Run 3 t) (loss : Run 1 t) : Run 2 (t+1)
  | ordinary {n t : Nat} {V : Type} (g : Graph V) (conn : g.Connected)
      (size : g.sites.length = n+3)
      (birth : Run (n+4) t) (loss : Run (n+2) t) (stay : Run (n+3) t) :
      Run (n+3) (t+1)
  | mix {n t : Nat} (p : Rat) (lo : 0 ≤ p) (hi : p ≤ 1)
      (left right : Run n t) : Run n t

variable {n t : Nat}

noncomputable def Run.mean {n t : Nat} (s : Run n t) (f : Nat → Rat) : Rat :=
  match s with
  | .done k => f k
  | .single birth stay => (birth.mean f + stay.mean f) / 2
  | .pair birth loss => (birth.mean f + loss.mean f) / 2
  | .ordinary g _ _ birth loss stay =>
    (birth.mean f + g.fraction * loss.mean f + (1-g.fraction) * stay.mean f) / 2
  | .mix p _ _ left right => p * left.mean f + (1-p) * right.mean f

-- Propagate a bound on a scaled terminal statistic through every node.
-- The scale can be negative to give lower bounds.
private theorem compare (f : Nat → Rat) (a : Rat) (u : Nat → Nat → Rat)
    (base : ∀ k, a * f k ≤ u k 0)
    (one : ∀ j, (u 2 j + u 1 j) / 2 ≤ u 1 (j+1))
    (two : ∀ j, (u 3 j + u 1 j) / 2 ≤ u 2 (j+1))
    (many : ∀ k j (r : Rat), 3*r ≤ 2 →
      (u (k+4) j + r * u (k+2) j + (1-r) * u (k+3) j) / 2 ≤ u (k+3) (j+1))
    (s : Run n t) : a * s.mean f ≤ u n t := by
  induction s with
  | done k => exact base k
  | @single j _ _ ih1 ih2 =>
    rw [Run.mean]
    have := one j
    grind
  | @pair j _ _ ih1 ih2 =>
    rw [Run.mean]
    have := two j
    grind
  | @ordinary k j V g conn size _ _ _ ih1 ih2 ih3 =>
    rw [Run.mean]
    have count : 3 ≤ g.sites.length := by omega
    have lo : 0 ≤ g.fraction := by
      have pos := Rat.natCast_pos.mpr (g.directions_pos conn count)
      apply Rat.le_of_mul_le_mul_right _ pos
      rw [Rat.zero_mul, Graph.fraction, Rat.div_mul_cancel (Rat.ne_of_gt pos)]
      exact Rat.natCast_nonneg
    have hi := g.fraction_bound conn count
    have loss := Rat.mul_le_mul_of_nonneg_left ih2 lo
    have stay := Rat.mul_le_mul_of_nonneg_left ih3 (show 0 ≤ 1-g.fraction by grind)
    have := many k j g.fraction hi
    grind
  | mix p lo hi _ _ ih1 ih2 =>
    rw [Run.mean]
    have left := Rat.mul_le_mul_of_nonneg_left ih1 lo
    have right := Rat.mul_le_mul_of_nonneg_left ih2 (show 0 ≤ 1-p by grind)
    grind

-- Offset by a constant so the corrected count is at most the true count.
private def corrected (n : Nat) : Rat := if n = 1 then 1 else n - (1/3 : Rat)

theorem mean_bound (s : Run 1 t) :
    1 + (t : Rat)/6 ≤ s.mean (fun k => k) := by
  have bound := compare (fun k => k) (-1) (fun k j => -(corrected k + j/6))
    (by intro k; by_cases h : k = 1 <;> simp [corrected, h] <;> grind)
    (by intro j; simp [corrected]; grind)
    (by intro j; simp [corrected]; grind)
    (by intro k j r hi; simp [corrected]; grind) s
  simp [corrected] at bound
  grind

-- Use a decreasing geometric weight to control the lower tail.
-- At one site use exponent 4 instead of 3 for the same correction.
private def d : Rat := (63/64)^3
private def q : Rat := 143/144
private def weight (k : Nat) : Rat := if k = 1 then (63/64)^4 else d^k

private theorem powers_decrease {x : Rat} (lo : 0 ≤ x) (hi : x ≤ 1)
    {i j : Nat} (h : i ≤ j) : x^j ≤ x^i := by
  induction h with
  | refl => exact Rat.le_refl
  | @step j _ ih =>
    rw [Rat.pow_succ]
    have := Rat.mul_le_mul_of_nonneg_left hi (Rat.pow_nonneg (n := j) lo)
    grind

private theorem terminal (k h : Nat) :
    d^h * (if k < h then 1 else 0) ≤ weight k * q^0 := by
  have dlo : 0 ≤ d := by unfold d; grind
  have dhi : d ≤ 1 := by unfold d; grind
  simp only [weight, Rat.pow_zero, Rat.mul_one]
  by_cases hk : k < h
  · rw [ite_eq_left hk, Rat.mul_one]
    split
    · apply Rat.le_trans (powers_decrease dlo dhi (show 2 ≤ h by omega))
      unfold d
      grind
    · exact powers_decrease dlo dhi (Nat.le_of_lt hk)
  · rw [ite_eq_right hk, Rat.mul_zero]
    split
    · grind
    · exact Rat.pow_nonneg dlo

-- The terminal statistic is an indicator, so its expectation is a probability.
theorem lower_tail (s : Run 1 t) (h : Nat) :
    ((63/64:Rat)^3)^h * s.mean (fun k => if k < h then 1 else 0) ≤ (143/144:Rat)^t := by
  have dlo : 0 ≤ d := by unfold d; grind
  have qlo : 0 ≤ q := by unfold q; grind
  suffices d^h * s.mean (fun k => if k < h then 1 else 0) ≤ weight 1 * q^t by
    have le : weight 1 ≤ 1 := by simp [weight]; grind
    have up := Rat.mul_le_mul_of_nonneg_right le (Rat.pow_nonneg (n := t) qlo)
    exact Rat.le_trans this (by rw [Rat.one_mul] at up; exact up)
  apply compare _ _ (fun k j => weight k * q^j) (fun k => terminal k h) _ _ _ s
  · intro j
    have := Rat.pow_nonneg (n := j) qlo
    simp [weight, Rat.pow_succ]
    unfold d q at *
    grind
  · intro j
    have := Rat.pow_nonneg (n := j) qlo
    simp [weight, Rat.pow_succ]
    unfold d q at *
    grind
  · intro k j r hi
    have nonneg := Rat.mul_nonneg (Rat.pow_nonneg (n := k) dlo) (Rat.pow_nonneg (n := j) qlo)
    have := Rat.mul_le_mul_of_nonneg_left hi nonneg
    simp [weight, Rat.pow_succ]
    unfold d q at *
    grind

-- Exponentiate a small exact comparison in blocks. This avoids computing
-- any of the large numerator and denominator powers at the test horizon.
private theorem block {x y : Rat} (lo : 0 ≤ x) (hi : 0 ≤ y)
    {m : Nat} (h : x^m ≤ y) (j : Nat) : x^(m*j) ≤ y^j := by
  induction j with
  | zero => simp
  | succ j ih =>
    have add (u v : Nat) : x^(u+v) = x^u * x^v := by
      induction v with
      | zero => simp
      | succ v ihv => simp only [Nat.add_succ, Rat.pow_succ, ihv, Rat.mul_assoc]
    rw [Nat.mul_succ, add, Rat.pow_succ]
    have a := Rat.mul_le_mul_of_nonneg_right ih (Rat.pow_nonneg (n := m) lo)
    have b := Rat.mul_le_mul_of_nonneg_left h (Rat.pow_nonneg (n := j) hi)
    exact Rat.le_trans a b

-- At eight attempts per target site the bound decays geometrically.
theorem eight_per_site {h : Nat} (s : Run 1 (8*h)) :
    s.mean (fun k => if k < h then 1 else 0) ≤ (118/119:Rat)^h := by
  have factor : (d * (118/119))^h = d^h * (118/119)^h := by
    clear s
    induction h with
    | zero => simp
    | succ h ih => rw [Rat.pow_succ, ih, Rat.pow_succ d, Rat.pow_succ]; grind
  have rate : q^8 ≤ d * (118/119) := by unfold q d; grind
  have b := block (show 0 ≤ q by unfold q; grind)
    (show 0 ≤ d * (118/119) by unfold d; grind) rate h
  rw [factor] at b
  apply Rat.le_of_mul_le_mul_left _ (Rat.pow_pos (n := h) (show 0 < d by unfold d; grind))
  exact Rat.le_trans (lower_tail s h) b

theorem budget_bound (s : Run 1 524288) :
    s.mean (fun k => if k < 65536 then 1 else 0) ≤ (1/10:Rat)^240 := by
  have b := eight_per_site (h := 65536) s
  have lo : 0 ≤ (118/119:Rat) := by decide +kernel
  have small := powers_decrease lo (by decide +kernel) (show 273*240 ≤ 65536 by decide)
  have rate : (118/119:Rat)^273 ≤ 1/10 := by decide +kernel
  exact Rat.le_trans b (Rat.le_trans small (block lo (by decide +kernel) rate 240))

-- Check that every positive starting count and horizon admit a tree.
-- Cliques furnish witnesses for the abstract nodes, with no claim that
-- the graph rewrite generates cliques from a singleton.
private def clique (k : Nat) : Graph (Fin k) where
  sites := List.finRange k
  complete := List.mem_finRange
  unique := List.nodup_finRange k
  nbr := fun i => (List.finRange k).erase i
  simple := fun i => (List.nodup_finRange k).erase i
  loopless := fun _ => (List.nodup_finRange k).not_mem_erase
  symm := by
    intro u v h
    exact (List.nodup_finRange k).mem_erase_iff.mpr
      ⟨Ne.symm ((List.nodup_finRange k).mem_erase_iff.mp h).1, List.mem_finRange _⟩

private theorem clique_connected (k : Nat) : (clique k).Connected := by
  intro s a ha step v
  by_cases h : v = a
  · exact h.symm ▸ ha
  · exact step a v ha ((List.nodup_finRange k).mem_erase_iff.mpr ⟨h, List.mem_finRange _⟩)

example (k t : Nat) (hk : 0 < k) : Nonempty (Run k t) := by
  induction t generalizing k with
  | zero => exact ⟨.done k⟩
  | succ j ih =>
    let branch (n : Nat) (hn : 0 < n) := Classical.choice (ih n hn)
    match k with
    | 0 => omega
    | 1 => exact ⟨.single (branch 2 (by decide)) (branch 1 (by decide))⟩
    | 2 => exact ⟨.pair (branch 3 (by decide)) (branch 1 (by decide))⟩
    | n+3 => exact ⟨.ordinary (clique (n+3)) (clique_connected _) List.length_finRange
        (branch (n+4) (by omega)) (branch (n+2) (by omega)) (branch (n+3) (by omega))⟩

-- The first two horizons include a rejection and a possible return.
example : (Run.single (.done 2) (.done 1)).mean (fun k => k) = 3/2 := by
  simp [Run.mean]
  grind

example :
    (Run.single (.pair (.done 3) (.done 1)) (.single (.done 2) (.done 1))).mean
    (fun k => k) = 7/4 := by
  simp [Run.mean]
  grind

end Universe.Population
