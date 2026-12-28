import Universe.Local

/-! L-028. Growth with two sampling measures that pair inverse moves. -/
namespace Universe.Graph
variable {V : Type} [DecidableEq V] (g : Graph V)

def branches (v : V) : Nat := max 1 ((g.nbr v).length - 1)

-- One entry per direction on an ordinary link. At the pair use both.
def admits (v w : V) : Bool :=
  decide (g.sites.length = 2) || g.eligible w v

def offers (e : V × V) : Nat := g.branches e.1 + g.branches e.2
def returns (e : V × V) : Nat :=
  (if g.admits e.1 e.2 then 1 else 0) + (if g.admits e.2 e.1 then 1 else 0)
def matched (e : V × V) : Rat :=
  (if g.admits e.1 e.2 then 1 / (g.branches e.1 : Rat) else 0) +
  (if g.admits e.2 e.1 then 1 / (g.branches e.2 : Rat) else 0)

private theorem inv_le_one (n : Nat) (h : 1 ≤ n) : 1/(n : Rat) ≤ 1 := by
  have pos := Rat.natCast_pos.mpr h
  apply Rat.le_of_mul_le_mul_right _ pos
  rw [Rat.div_mul_cancel (Rat.ne_of_gt pos), Rat.one_mul]
  simpa using Rat.natCast_le_natCast.mpr h

-- A bidirectional contraction requires degree three at both ends.
theorem channel_bound (n : 3 ≤ g.sites.length) (e : V × V) :
    g.matched e ≤ 1 ∧ 2 * g.returns e ≤ g.offers e := by
  obtain ⟨u,v⟩ := e
  have hu : 1 ≤ g.branches u := Nat.le_max_left _ _
  have hv : 1 ≤ g.branches v := Nat.le_max_left _ _
  have both (a : g.admits u v = true) (b : g.admits v u = true) :
      g.branches u = 2 ∧ g.branches v = 2 := by
    simp only [admits, Bool.or_eq_true, eligible, decide_eq_true_eq] at a b
    have du : (g.nbr u).length = 3 := by omega
    have dv : (g.nbr v).length = 3 := by omega
    simp [branches, du, dv]
  have iu := inv_le_one _ hu
  have iv := inv_le_one _ hv
  simp only [matched, returns, offers]
  split <;> split
  · rename_i a b
    obtain ⟨du,dv⟩ := both a b
    rw [du,dv]
    decide +kernel
  all_goals grind

theorem channels (n : 3 ≤ g.sites.length) (edges : List (V × V)) :
    (edges.map g.matched).sum ≤ (edges.length : Rat) ∧
    2 * (edges.map g.returns).sum ≤ (edges.map g.offers).sum := by
  induction edges with
  | nil => simp
  | cons e _ ih =>
    have := g.channel_bound n e
    simp only [List.map_cons, List.sum_cons, List.length_cons, Rat.natCast_add, Rat.natCast_ofNat]
    grind

end Universe.Graph

namespace Universe
-- m links, b complete splits, c complete contractions, a matched weight.
theorem sampling_gains (m b c : Nat) (a : Rat)
    (pos : 0 < m) (born : 0 < b) (weighted : a ≤ (m : Rat)) (count : 2*c ≤ b) :
    1/4 ≤ 1/2 - a/(4*(m : Rat)) ∧
    1/3 ≤ ((b : Rat)-c)/(b+c) := by
  have hm := Rat.natCast_pos.mpr pos
  have hb := Rat.natCast_pos.mpr born
  have hc : 0 ≤ (c : Rat) := Rat.natCast_nonneg
  have hbc : 2 * (c : Rat) ≤ (b : Rat) := by
    simpa using Rat.natCast_le_natCast.mpr count
  constructor
  · have h : 0 < 4*(m : Rat) := by grind
    apply Rat.le_of_mul_le_mul_right _ h
    have cancel : a/(4*(m : Rat))*(4*m) = a := Rat.div_mul_cancel (Rat.ne_of_gt h)
    grind
  · have h : 0 < (b : Rat)+c := by grind
    apply Rat.le_of_mul_le_mul_right _ h
    rw [Rat.div_mul_cancel (Rat.ne_of_gt h)]
    grind

-- Algebraic obstruction for the four unmarked graphs in U-001g.08.
-- Transition probabilities are supplied by the separate graph enumeration.
theorem cycle_obstruction (a b c d : Rat) (ha : 0 < a)
    (ab : a*(1/4) = b*(1/4)) (bc : b*(1/4) = c*(5/32))
    (cd : c*(1/32) = d*(1/36)) (da : d*(1/12) = a*(1/8)) : False := by
  grind
end Universe
