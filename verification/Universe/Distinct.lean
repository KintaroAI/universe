import Universe.Sampling

/-!
V-010. The local census for distinct labeled adjacency changes. As in
Bias.lean these are ordinary counts. Interpret them as move counts
only at three or more sites. See distinct.md for the combinatorial
identification with the quotient and the one- and two-site rules.
-/
namespace Universe.Graph
variable {V : Type} [DecidableEq V] (g : Graph V)

-- Count each edge within a duplicate-free list once, at its earlier end.
def linksWithin : List V → Nat
  | [] => 0
  | v :: vs => vs.countP (fun u => decide (u ∈ g.nbr v)) + linksWithin vs

/-- Assign each corner one of the three duplicate births of its triangle.
The distribution across sites is an accounting convention. -/
def distinctOffer (w : V) : Nat :=
  (g.nbr w).length * g.branches w - g.linksWithin (g.nbr w)

/-- Count erasures by erased identity. Two directions restore the same
link on the three-site path or when three neighbors span two links. -/
def distinctRow (w : V) : Nat :=
  if (g.nbr w).length = 2 then min 1 (g.row w)
  else if (g.nbr w).length = 3 ∧ g.linksWithin (g.nbr w) = 2 then g.row w - 1
  else g.row w

def distinctBirths : Nat := (g.sites.map g.distinctOffer).sum
def distinctDeaths : Nat := (g.sites.map g.distinctRow).sum

private theorem within_bound (xs : List V) :
    2*g.linksWithin xs ≤ xs.length*(xs.length-1) := by
  induction xs with
  | nil => simp [linksWithin]
  | cons v vs ih =>
    have le : vs.countP (fun u => decide (u ∈ g.nbr v)) ≤ vs.length :=
      List.countP_le_length
    rw [linksWithin, List.length_cons]
    have h : vs.length * (vs.length-1) + vs.length = vs.length * vs.length := by
      cases vs.length with
      | zero => decide
      | succ k => simp [Nat.mul_succ]
    rw [Nat.add_sub_cancel, Nat.add_mul, Nat.one_mul]
    omega

private theorem offer_bounds (w : V) :
    let k := (g.nbr w).length
    k ≤ 2*g.distinctOffer w ∧ k*(k-1) ≤ 2*g.distinctOffer w := by
  have le := g.within_bound (g.nbr w)
  unfold distinctOffer branches
  dsimp only
  by_cases h : 2 ≤ (g.nbr w).length
  · rw [Nat.max_eq_right (by omega)]
    have := Nat.le_mul_of_pos_right (g.nbr w).length
      (show 0 < (g.nbr w).length - 1 by omega)
    omega
  rw [show (g.nbr w).length - 1 = 0 by omega] at le ⊢
  simp only [Nat.mul_zero, Nat.max_eq_left (by decide : 0 ≤ 1), Nat.mul_one] at le ⊢
  omega

-- The neighbor graph has zero, one, two or three edges. With two,
-- both legal erasures restore the missing edge.
private theorem triple_census (w : V) (d : (g.nbr w).length = 3) :
    let t := g.linksWithin (g.nbr w)
    (t = 0 ∧ g.row w = 0) ∨ (t = 1 ∧ g.row w = 2) ∨
    (t = 2 ∧ g.row w = 2) ∨ (t = 3 ∧ g.row w = 0) := by
  obtain ⟨x,y,z,h⟩ := listThree d
  have xy : x ∈ g.nbr y ↔ y ∈ g.nbr x := ⟨g.symm, g.symm⟩
  have xz : x ∈ g.nbr z ↔ z ∈ g.nbr x := ⟨g.symm, g.symm⟩
  have yz : y ∈ g.nbr z ↔ z ∈ g.nbr y := ⟨g.symm, g.symm⟩
  simp only [row, eligible, common, linksWithin, h, List.countP_cons, List.countP_nil,
    List.length_cons, List.length_nil, decide_eq_true_eq, g.loopless, xy, xz, yz]
  by_cases ha : y ∈ g.nbr x <;> by_cases hb : z ∈ g.nbr x <;>
    by_cases hc : z ∈ g.nbr y <;> simp [ha, hb, hc]

private theorem degree_discount (k : Nat) : 14*k ≤ k*(k-1)+56 := by
  by_cases h : k < 8
  · have cases : k = 0 ∨ k = 1 ∨ k = 2 ∨ k = 3 ∨
      k = 4 ∨ k = 5 ∨ k = 6 ∨ k = 7 := by omega
    rcases cases with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> decide
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le (show 8 ≤ k by omega)
  rw [show 8+d-1 = 7+d by omega]
  grind

private theorem local_distinct (w : V) :
    6*g.distinctRow w + 7*(g.nbr w).length ≤ g.distinctOffer w + 28 := by
  by_cases two : (g.nbr w).length = 2
  · simp only [distinctRow, two, ↓reduceIte]
    omega
  by_cases three : (g.nbr w).length = 3
  · have := g.triple_census w three
    simp [distinctOffer, distinctRow, branches, three]
    split <;> omega
  have zero : g.row w = 0 := List.countP_eq_zero.mpr (by simp [eligible, two, three])
  have := (g.offer_bounds w).2
  have := degree_discount (g.nbr w).length
  simp [distinctRow, two, three, zero]
  omega

/-- Neighborhood bound for the ordinary census, without connectedness. -/
theorem distinct_bound :
    6*g.distinctDeaths + 7*g.directions ≤ g.distinctBirths + 28*g.sites.length := by
  unfold distinctDeaths directions distinctBirths
  induction g.sites with
  | nil => simp
  | cons w _ ih =>
    simp only [List.map_cons, List.sum_cons, List.length_cons]
    have := g.local_distinct w
    omega

private theorem directions_le_twice : g.directions ≤ 2*g.distinctBirths := by
  unfold directions distinctBirths
  induction g.sites with
  | nil => simp
  | cons w _ ih =>
    simp only [List.map_cons, List.sum_cons]
    have := (g.offer_bounds w).1
    omega

theorem distinct_floor (n : 3 ≤ g.sites.length) (dense : 4*g.sites.length ≤ g.directions) :
    6/7 ≤ (g.distinctBirths : Rat)/(g.distinctBirths+g.distinctDeaths) := by
  have lower := g.directions_le_twice
  have bound := g.distinct_bound
  have p := Rat.natCast_pos.mpr (show 0 < g.distinctBirths by omega)
  have c : 0 ≤ (g.distinctDeaths : Rat) := Rat.natCast_nonneg
  have q : 0 < (g.distinctBirths : Rat)+g.distinctDeaths := by grind
  have ratio : 6*(g.distinctDeaths : Rat) ≤ g.distinctBirths := by
    simpa using Rat.natCast_le_natCast.mpr (show 6*g.distinctDeaths ≤ g.distinctBirths by omega)
  apply Rat.le_of_mul_le_mul_right _ q
  rw [Rat.div_mul_cancel (Rat.ne_of_gt q)]
  grind

end Universe.Graph

namespace Universe.Graph
variable {V : Type}

private theorem map_add (f p : V → Nat) (xs : List V) :
    (xs.map fun x => f x + p x).sum = (xs.map f).sum + (xs.map p).sum := by
  induction xs with
  | nil => rfl
  | cons _ _ ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    omega

private theorem map_count (p : V → Bool) (xs : List V) :
    (xs.map fun x => if p x then 1 else 0).sum = xs.countP p := by
  induction xs with
  | nil => rfl
  | cons _ _ ih =>
    simp only [List.map_cons, List.sum_cons, List.countP_cons, ih]
    omega

private theorem swap_sum (f : V → V → Nat) (xs ys : List V) :
    (xs.map fun v => (ys.map (f v)).sum).sum =
      (ys.map fun w => (xs.map fun v => f v w).sum).sum := by
  induction xs with
  | nil =>
    induction ys with
    | nil => rfl
    | cons _ _ ih =>
      simp only [List.map_cons, List.sum_cons, List.map_nil, List.sum_nil, Nat.zero_add] at ih ⊢
      exact ih
  | cons _ _ ih => simp only [List.map_cons, List.sum_cons, ih, map_add]

variable [DecidableEq V] (g : Graph V)

-- A leaf gives one unit of its surplus to its unique neighbor.
private def credit (w v : V) : Bool := decide (g.nbr v = [w])
private def received (w : V) : Nat := g.sites.countP (g.credit w)
private def sent (v : V) : Nat := g.sites.countP (fun w => g.credit w v)

private theorem credits_balance :
    (g.sites.map g.received).sum = (g.sites.map g.sent).sum := by
  let f := fun w v => if g.credit w v then 1 else 0
  have recv (w : V) : g.received w = (g.sites.map (f w)).sum :=
    (map_count (g.credit w) _).symm
  have send (v : V) : g.sent v = (g.sites.map fun w => f w v).sum :=
    (map_count (fun w => g.credit w v) _).symm
  rw [List.map_congr_left (fun w _ => recv w), List.map_congr_left (fun v _ => send v)]
  exact swap_sum f g.sites g.sites

private theorem leaf_budget (v : V) :
    g.sent v ≤ 1 ∧ ((g.nbr v).length ≠ 1 → g.sent v = 0) := by
  by_cases d : (g.nbr v).length = 1
  · obtain ⟨w,hw⟩ := List.length_eq_one_iff.mp d
    have count : g.sent v = g.sites.count w := by
      unfold sent
      rw [List.count_eq_countP]
      apply List.countP_congr
      intro x _
      by_cases h : x = w
      · simp [credit, hw, h]
      · simp [credit, hw, h, Ne.symm h]
    simp [count, g.unique.count, d, g.complete]
  have zero : g.sent v = 0 := by
    apply List.countP_eq_zero.mpr
    intro w _
    simp only [credit, decide_eq_true_eq]
    intro h
    simp [h] at d
  simp [zero]

private theorem leaf_case (w : V) (d : (g.nbr w).length = 2) (h : 0 < g.row w) :
    g.linksWithin (g.nbr w) = 0 ∧ 0 < g.received w := by
  obtain ⟨v,hv,ok⟩ := List.countP_pos_iff.mp h
  have leaf := g.leaf hv (by simpa [eligible, d] using ok)
  refine ⟨?_, List.countP_pos_iff.mpr ⟨v, g.complete v, by simp [credit, leaf]⟩⟩
  obtain ⟨x,y,hxy⟩ := listTwo d
  have loop := g.loopless w
  simp [hxy] at hv loop
  rcases hv with rfl | rfl
  · simp [linksWithin, hxy, leaf, Ne.symm loop.2]
  · have ne : x ∉ g.nbr v := by simp [leaf, Ne.symm loop.1]
    have n : v ∉ g.nbr x := fun e => ne (g.symm e)
    simp [linksWithin, hxy, n]

private theorem local_ratio (w : V) :
    5*g.distinctRow w + g.sent w ≤ 2*g.distinctOffer w + g.received w := by
  have sent := g.leaf_budget w
  have le := (g.offer_bounds w).1
  by_cases two : (g.nbr w).length = 2
  · by_cases pos : 0 < g.row w
    · obtain ⟨zero, recv⟩ := g.leaf_case w two pos
      simp [distinctRow, distinctOffer, branches, two, zero]
      omega
    simp [distinctRow, two, Nat.eq_zero_of_not_pos pos]
    omega
  by_cases three : (g.nbr w).length = 3
  · have := g.triple_census w three
    simp [distinctOffer, distinctRow, branches, three]
    split <;> omega
  have zero : g.row w = 0 := List.countP_eq_zero.mpr (by simp [eligible, two, three])
  simp [distinctRow, two, three, zero]
  omega

/-- All densities. The exceptional pair has different move counts. -/
theorem distinct_ratio : 5*g.distinctDeaths ≤ 2*g.distinctBirths := by
  have total (xs : List V) : 5*(xs.map g.distinctRow).sum + (xs.map g.sent).sum ≤
      2*(xs.map g.distinctOffer).sum + (xs.map g.received).sum := by
    induction xs with
    | nil => simp
    | cons w _ ih =>
      simp only [List.map_cons, List.sum_cons]
      have := g.local_ratio w
      omega
  have h := total g.sites
  rw [g.credits_balance] at h
  exact Nat.le_of_add_le_add_right h

end Universe.Graph

/-! The stronger inequality uses connectedness. Charges below are
integer transfers in the proof only. The sampler has no extra state. -/
namespace Universe.Graph
variable {V : Type}

private theorem perm_sum {xs ys : List Nat} (h : xs.Perm ys) : xs.sum = ys.sum := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp [ih]
  | swap => simp [Nat.add_left_comm]
  | trans _ _ i j => exact i.trans j

private theorem map_le (xs : List V) (f h : V → Nat) (a b : Nat)
    (le : ∀ x ∈ xs, a*f x ≤ b*h x) :
    a*(xs.map f).sum ≤ b*(xs.map h).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    rw [List.map_cons, List.sum_cons, List.map_cons, List.sum_cons, Nat.mul_add, Nat.mul_add]
    exact Nat.add_le_add (le x (by simp)) (ih fun v hv => le v (by simp [hv]))

private theorem const_le (xs : List V) (f : V → Nat) (a : Nat) (lo : ∀ x ∈ xs, a ≤ f x) :
    xs.length*a ≤ (xs.map f).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have := ih fun v hv => lo v (by simp [hv])
    have := lo x (by simp)
    rw [List.map_cons, List.sum_cons, List.length_cons, Nat.succ_mul]
    omega

private theorem le_const (xs : List V) (f : V → Nat) (a : Nat) (hi : ∀ x ∈ xs, f x ≤ a) :
    (xs.map f).sum ≤ xs.length*a := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have := ih fun v hv => hi v (by simp [hv])
    have := hi x (by simp)
    rw [List.map_cons, List.sum_cons, List.length_cons, Nat.succ_mul]
    omega

variable [DecidableEq V] (g : Graph V)

private theorem sub_sum {xs ys : List V} (nd : xs.Nodup) (sub : xs ⊆ ys) (f : V → Nat) :
    (xs.map f).sum ≤ (ys.map f).sum := by
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    have hx : x ∈ ys := sub (by simp)
    have tail : xs ⊆ ys.erase x := by
      intro v hv
      have ne : v ≠ x := by
        rintro rfl
        exact (List.nodup_cons.mp nd).1 hv
      exact (List.mem_cons.mp ((List.perm_cons_erase hx).mem_iff.mp
        (sub (List.mem_cons_of_mem _ hv)))).resolve_left ne
    rw [perm_sum ((List.perm_cons_erase hx).map f)]
    simpa using ih (List.nodup_cons.mp nd).2 tail

private theorem term_bound {xs : List V} {x : V} (hx : x ∈ xs) (f : V → Nat) :
    f x ≤ (xs.map f).sum := by
  rw [perm_sum ((List.perm_cons_erase hx).map f), List.map_cons, List.sum_cons]
  omega

private theorem double_count (xs : List V) :
    (xs.map fun v => xs.countP fun u => decide (u ∈ g.nbr v)).sum = 2*g.linksWithin xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    have eq : (xs.map fun v => if x ∈ g.nbr v then 1 else 0).sum =
        xs.countP fun u => decide (u ∈ g.nbr x) := by
      rw [← map_count]
      apply congrArg List.sum
      apply List.map_congr_left
      intro v _
      have sym : x ∈ g.nbr v ↔ v ∈ g.nbr x := ⟨g.symm, g.symm⟩
      simp [sym]
    simp only [List.map_cons, List.sum_cons, List.countP_cons, decide_eq_true_eq,
      g.loopless, ↓reduceIte, linksWithin, map_add, eq, ih]
    omega

private abbrev deg (v : V) : Nat := (g.nbr v).length

-- gap v w counts neighbors of v outside the closed neighborhood of w.
-- For w adjacent to v, holes v counts each missing neighbor link twice.
private def gap (v w : V) : Nat :=
  (g.nbr v).countP fun x => decide (x ≠ w ∧ x ∉ g.nbr w)

private def holes (v : V) : Nat := ((g.nbr v).map (g.gap v)).sum

private theorem gap_eq {v w : V} (hw : w ∈ g.nbr v) :
    g.gap v w + g.common v w + 1 = g.deg v := by
  have eq (xs : List V) :
      (xs.countP fun x => decide (x ≠ w ∧ x ∉ g.nbr w)) +
      (xs.countP fun x => decide (x ∈ g.nbr w)) + xs.count w = xs.length := by
    induction xs with
    | nil => rfl
    | cons x _ ih =>
      rw [List.countP_cons, List.countP_cons, List.count_cons, List.length_cons]
      by_cases h : x = w
      · subst x
        simp [g.loopless] at *
        omega
      by_cases hin : x ∈ g.nbr w <;> simp [h, hin] at ih ⊢ <;> omega
  simpa [gap, common, deg, (g.simple v).count, hw] using eq (g.nbr v)

private theorem holes_eq (v : V) :
    g.holes v + 2*g.linksWithin (g.nbr v) = g.deg v*(g.deg v-1) := by
  have h (xs : List V) (sub : xs ⊆ g.nbr v) :
      (xs.map (g.gap v)).sum + (xs.map (g.common v)).sum = xs.length*(g.deg v-1) := by
    induction xs with
    | nil => simp
    | cons w ws ih =>
      have := ih (fun _ hz => sub (List.mem_cons_of_mem _ hz))
      have := g.gap_eq (sub (by simp : w ∈ w::ws))
      simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.succ_mul]
      omega
  rw [← g.double_count]
  exact h _ (fun _ hu => hu)

private theorem gap_double {v w : V} (hw : w ∈ g.nbr v) :
    2*g.gap v w ≤ g.holes v := by
  let p := fun x => decide (x ≠ w ∧ x ∉ g.nbr w)
  have h (xs : List V) : xs ⊆ g.nbr v → xs.countP p ≤ (xs.map (g.gap v)).sum := by
    intro sub
    induction xs with
    | nil => simp
    | cons x xs ih =>
      have := ih (fun _ hz => sub (List.mem_cons_of_mem _ hz))
      simp only [List.map_cons, List.sum_cons, List.countP_cons]
      by_cases hx : p x
      · have hx' : x ≠ w ∧ x ∉ g.nbr w := of_decide_eq_true hx
        have pos : 0 < g.gap v x := List.countP_pos_iff.mpr
          ⟨w,hw,decide_eq_true ⟨Ne.symm hx'.1,fun a => hx'.2 (g.symm a)⟩⟩
        simp [hx]
        omega
      simp [hx]
      omega
  have he := List.perm_cons_erase hw
  have len : g.gap v w = ((g.nbr v).erase w).countP p := by
    unfold gap
    rw [he.countP_eq]
    simp [p]
  unfold holes
  rw [perm_sum (he.map _), List.map_cons, List.sum_cons]
  have := h ((g.nbr v).erase w) List.erase_subset
  omega

private theorem gap_zero {v w : V} (hv : g.holes v = 0) (hw : w ∈ g.nbr v) :
    g.gap v w = 0 := by
  have := g.gap_double hw
  omega

private theorem gap_contains {v w x : V} (h : g.gap v w = 0) (hx : x ∈ g.nbr v) :
    x = w ∨ x ∈ g.nbr w := by
  have := List.countP_eq_zero.mp h x hx
  simp only [decide_eq_true_eq] at this
  grind

private theorem gap_one {v w : V} (h : g.gap v w = 1) :
    ∃ x, x ∈ g.nbr v ∧ x ≠ w ∧ x ∉ g.nbr w ∧
      ∀ y ∈ g.nbr v, y ≠ w → y ∉ g.nbr w → y = x := by
  unfold gap at h
  rw [List.countP_eq_length_filter] at h
  obtain ⟨x,hx⟩ := List.length_eq_one_iff.mp h
  have iff (y : V) : (y ∈ g.nbr v ∧ y ≠ w ∧ y ∉ g.nbr w) ↔ y = x := by
    simpa using (show y ∈ (g.nbr v).filter (fun z => decide (z ≠ w ∧ z ∉ g.nbr w)) ↔ y = x
      by rw [hx, List.mem_singleton])
  obtain ⟨a,b,c⟩ := (iff x).mpr rfl
  exact ⟨x,a,b,c,fun y hy hne hn => (iff y).mp ⟨hy,hne,hn⟩⟩

-- A positive death count forces a site of degree at most three.
-- Connectedness then rules out a separate dense component.
private def smallSite : Prop := ∃ u, g.deg u ≤ 3

private theorem exit (conn : g.Connected) (small : g.smallSite) {w : V}
    (degree : 7 ≤ g.deg w) (large : ∀ v ∈ g.nbr w, 7 ≤ g.deg v) :
    ∃ v ∈ g.nbr w, 0 < g.gap v w := by
  apply Classical.byContradiction
  intro no
  have h (v : V) (hv : v ∈ g.nbr w) : g.gap v w = 0 :=
    Nat.eq_zero_of_not_pos (fun p => no ⟨v,hv,p⟩)
  have cover := conn (fun u => u = w ∨ u ∈ g.nbr w) w (.inl rfl) (by
    intro u v hu hv
    rcases hu with rfl | hu
    · exact .inr hv
    exact g.gap_contains (h u hu) hv)
  obtain ⟨u,hu⟩ := small
  rcases cover u with rfl | mem
  · omega
  have := large u mem
  omega

private def higher (w : V) : List V :=
  (g.nbr w).filter fun v => decide (g.deg w < g.deg v)

omit [DecidableEq V] in
private theorem higher_mem {w v : V} :
    v ∈ g.higher w ↔ v ∈ g.nbr w ∧ g.deg w < g.deg v := by
  simp [higher]

private theorem gap_symm {v w : V} (hw : w ∈ g.nbr v) :
    g.gap v w + g.deg w = g.gap w v + g.deg v := by
  have h := g.gap_eq hw
  have := g.gap_eq (g.symm hw)
  rw [g.common_symm v w] at h
  omega

private theorem has_higher (conn : g.Connected) (small : g.smallSite) {w : V}
    (hw : 7 ≤ g.deg w) (clique : g.holes w = 0) : ∃ v, v ∈ g.higher w := by
  have large (v : V) (hv : v ∈ g.nbr w) : 7 ≤ g.deg v := by
    have := g.gap_zero clique hv
    have := g.gap_symm hv
    omega
  obtain ⟨v,hv,pos⟩ := g.exit conn small hw large
  have := g.gap_zero clique hv
  have := g.gap_symm hv
  exact ⟨v,g.higher_mem.mpr ⟨hv,by omega⟩⟩

-- In a clique with a neighbor v just one degree larger, v has one
-- extra neighbor x. Only the higher-degree members can touch x.
private theorem extra_neighbor {v w : V} (clique : g.holes w = 0)
    (hv : v ∈ g.nbr w) (dv : g.deg v = g.deg w + 1) :
    ∃ x ∈ g.nbr v, x ≠ w ∧ x ∉ g.nbr w ∧
      g.common v x + 1 ≤ (g.higher w).length ∧
      ∀ y ∈ g.nbr v, y ≠ w → y ≠ x → y ∈ g.nbr w := by
  have one : g.gap v w = 1 := by
    have := g.gap_zero clique hv
    have := g.gap_symm hv
    omega
  obtain ⟨x,hx,ne,out,unique⟩ := g.gap_one one
  have rest (y : V) (hy : y ∈ g.nbr v) (a : y ≠ w) (b : y ≠ x) : y ∈ g.nbr w :=
    Classical.byContradiction fun no => b (unique y hy a no)
  refine ⟨x,hx,ne,out,?_,rest⟩
  let xs := (g.nbr v).filter fun u => decide (u ∈ g.nbr x)
  have nd : (v :: xs).Nodup := List.nodup_cons.mpr
    ⟨fun h => g.loopless v (List.mem_filter.mp h).1,
      (g.simple v).sublist List.filter_sublist⟩
  have sub : v :: xs ⊆ g.higher w := by
    intro u hu
    apply g.higher_mem.mpr
    rcases List.mem_cons.mp hu with rfl | hu
    · exact ⟨hv, by omega⟩
    obtain ⟨huv,hux⟩ := List.mem_filter.mp hu
    have inX : u ∈ g.nbr x := of_decide_eq_true hux
    have a : u ≠ w := fun h => out (h ▸ g.symm inX)
    have b : u ≠ x := by rintro rfl; exact g.loopless _ inX
    have huw := rest u huv a b
    have pos : 0 < g.gap u w :=
      List.countP_pos_iff.mpr ⟨x,g.symm inX,decide_eq_true ⟨ne,out⟩⟩
    have := g.gap_zero clique huw
    have := g.gap_symm huw
    exact ⟨huw, by omega⟩
  rw [common, List.countP_eq_length_filter]
  exact nd.length_le_of_subset sub

private theorem three_terms {v w x y : V} (hw : w ∈ g.nbr v)
    (hx : x ∈ g.nbr v) (hy : y ∈ g.nbr v)
    (a : x ≠ w) (b : y ≠ w) (c : y ≠ x) :
    g.gap v w + g.gap v x + g.gap v y ≤ g.holes v := by
  have nd : [w,x,y].Nodup := by simp [Ne.symm a, Ne.symm b, Ne.symm c]
  have sub : [w,x,y] ⊆ g.nbr v := by
    intro u hu
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hu
    rcases hu with rfl | rfl | rfl <;> assumption
  simpa [holes, Nat.add_assoc] using sub_sum nd sub (g.gap v)

-- The only problematic degree-eight row has seven neighbors in the
-- clique and one outside, with exactly one missing pair. The outside
-- endpoint must itself have a neighbor beyond these nine sites.
private def donor (x : V) : Bool :=
  decide (9 ≤ g.deg x ∨ (g.deg x = 8 ∧ 4 ≤ g.holes x))

private def supported (v : V) : Bool :=
  (g.nbr v).any fun x => decide (g.common v x = 6) && g.donor x

private theorem support (conn : g.Connected) (small : g.smallSite) {w v : V}
    (clique : g.holes w = 0) (dw : g.deg w = 7)
    (top : ∀ y ∈ g.nbr w, g.deg y ≤ 8) (hv : v ∈ g.nbr w)
    (dv : g.deg v = 8) (two : g.holes v = 2) : g.supported v := by
  obtain ⟨x,hx,a,out,_,rest⟩ := g.extra_neighbor clique hv (by omega)
  have hw := g.symm hv
  have gw : g.gap v w = 1 := by
    have := g.gap_zero clique hv
    have := g.gap_symm hv
    omega
  have gx : g.gap v x = 1 := by
    have pos : 0 < g.gap v x :=
      List.countP_pos_iff.mpr ⟨w,hw,decide_eq_true ⟨Ne.symm a, fun h => out (g.symm h)⟩⟩
    have := g.gap_double hx
    omega
  have full (y : V) (hy : y ∈ g.nbr v) (b : y ≠ w) (c : y ≠ x) :
      g.deg y = 8 ∧ g.gap y v = 0 := by
    have := g.three_terms hw hx hy a b c
    have := g.gap_symm hy
    have := top y (rest y hy b c)
    omega
  have large (y : V) (hy : y ∈ g.nbr v) : 7 ≤ g.deg y := by
    by_cases b : y = w
    · simp [b,dw]
    by_cases c : y = x
    · rw [c]
      have := g.gap_symm hx
      omega
    have := full y hy b c
    omega
  have ex : 0 < g.gap x v := by
    obtain ⟨y,hy,pos⟩ := g.exit conn small (by omega : 7 ≤ g.deg v) large
    by_cases b : y = w
    · have := g.gap_zero clique hv
      subst y
      omega
    by_cases c : y = x
    · exact c ▸ pos
    have := full y hy b c
    omega
  have com : g.common v x = 6 := by
    have := g.gap_eq hx
    omega
  have bound := g.gap_symm hx
  have holes : g.deg x = 8 → 4 ≤ g.holes x := by
    intro dx
    obtain ⟨z,hz,zv,zout,_⟩ := g.gap_one (by omega : g.gap x v = 1)
    have cpos : 0 < g.common v x := by omega
    obtain ⟨y,hy,yadj⟩ := List.countP_pos_iff.mp cpos
    have yx : y ∈ g.nbr x := of_decide_eq_true yadj
    have byn : y ≠ w := fun h => out (h ▸ g.symm yx)
    have cyn : y ≠ x := by rintro rfl; exact g.loopless _ yx
    have inV := (full y hy byn cyn).2
    have yz : y ≠ z := fun h => zout (h ▸ hy)
    have no : y ∉ g.nbr z := by
      intro h
      exact zout ((g.gap_contains inV (g.symm h)).resolve_left zv)
    have lo : 2 ≤ g.gap x z := by
      have pos : 0 < g.gap x z :=
        List.countP_pos_iff.mpr ⟨y,yx,decide_eq_true ⟨yz,no⟩⟩
      apply Classical.byContradiction
      intro h
      obtain ⟨u,_,_,_,unique⟩ := g.gap_one (by omega : g.gap x z = 1)
      have yu := unique y yx yz no
      have vu := unique v (g.symm hx) (Ne.symm zv) (fun t => zout (g.symm t))
      exact g.loopless v ((yu.trans vu.symm) ▸ hy)
    have := g.gap_double hz
    omega
  apply List.any_eq_true.mpr
  refine ⟨x,hx,?_⟩
  simp only [Bool.and_eq_true, decide_eq_true_eq, donor]
  exact ⟨com, by omega⟩

/-! Incoming transfers. A negative local contribution is possible only
at a degree-seven, eight or nine site with a complete neighborhood.
At least one neighbor must have strictly higher degree. -/

-- An uncovered link is in no triangle.
private def uncovered (v : V) : Bool :=
  (g.nbr v).any fun x => decide (g.common v x = 0)

-- Amount transferred across an incident edge by a site of degree h
-- with m ordered missing pairs and c common neighbors on that edge.
private def amount (h m c : Nat) (support bare : Bool) : Nat :=
  if c = 6 then
    if 9 ≤ h then 27
    else if h = 8 then
      if 14 ≤ m then 27 else if 12 ≤ m then 14 else if 4 ≤ m then 9
      else if support then 4 else 0
    else 0
  else if c = 7 then
    if 10 ≤ h then 36
    else if h = 9 then
      if bare then 36 else if 14 ≤ m then 18 else 12
    else 0
  else if c = 8 ∧ 10 ≤ h then 8 else 0

private def pay (v w : V) : Nat :=
  amount (g.deg v) (g.holes v) (g.common v w) (g.supported v) (g.uncovered v)

private def outgoing (v : V) := ((g.nbr v).map (g.pay v)).sum
private def incoming (w : V) := ((g.nbr w).map fun v => g.pay v w).sum

private theorem from_one {v w : V} (hv : v ∈ g.nbr w) : g.pay v w ≤ g.incoming w :=
  term_bound hv (fun x => g.pay x w)

private theorem from_higher {w : V} (a : Nat) (lo : ∀ v ∈ g.higher w, a ≤ g.pay v w) :
    (g.higher w).length*a ≤ g.incoming w :=
  Nat.le_trans (const_le (g.higher w) (fun v => g.pay v w) a lo)
    (sub_sum ((g.simple w).sublist List.filter_sublist) (List.filter_sublist.subset)
      (fun v => g.pay v w))

private theorem six_common {v w : V} (hv : v ∈ g.nbr w) (clique : g.holes w = 0)
    (dw : g.deg w = 7) : g.common v w = 6 := by
  have := g.gap_zero clique hv
  have := g.gap_eq hv
  rw [g.common_symm]
  omega

private theorem seven_income (conn : g.Connected) (small : g.smallSite) {w : V}
    (clique : g.holes w = 0) (dw : g.deg w = 7) : 27 ≤ g.incoming w := by
  obtain ⟨v₀,h₀⟩ := g.has_higher conn small (by omega : 7 ≤ g.deg w) clique
  have pos := List.length_pos_of_mem h₀
  by_cases top : ∀ y ∈ g.nbr w, g.deg y ≤ 8
  · have each (v : V) (h : v ∈ g.higher w) :
        ((g.higher w).length = 1 → 27 ≤ g.pay v w) ∧
        ((g.higher w).length = 2 → 14 ≤ g.pay v w) ∧
        ((g.higher w).length ≤ 6 → 9 ≤ g.pay v w) ∧ 4 ≤ g.pay v w := by
      obtain ⟨hv,up⟩ := g.higher_mem.mp h
      have dv : g.deg v = 8 := by have := top v hv; omega
      obtain ⟨x,hx,_,_,size,_⟩ := g.extra_neighbor clique hv (by omega)
      have := g.gap_eq hx
      have := g.gap_double hx
      have rise : 2 ≤ g.holes v := by
        have := g.gap_zero clique hv
        have := g.gap_symm hv
        have := g.gap_double (g.symm hv)
        omega
      have enough : g.holes v = 2 → g.supported v :=
        g.support conn small clique dw top hv dv
      have even := g.holes_eq v
      rw [dv] at even
      simp [pay, amount, dv, g.six_common hv clique dw]
      split <;> try omega
      split <;> try omega
      split <;> try omega
      rw [ite_eq_left (enough (by omega))]
      omega
    by_cases a : (g.higher w).length = 1
    · exact Nat.le_trans ((each v₀ h₀).1 a) (g.from_one (g.higher_mem.mp h₀).1)
    by_cases b : (g.higher w).length = 2
    · have := g.from_higher 14 fun v h => (each v h).2.1 b
      omega
    by_cases c : (g.higher w).length ≤ 6
    · have := g.from_higher 9 fun v h => (each v h).2.2.1 c
      omega
    have := g.from_higher 4 fun v h => (each v h).2.2.2
    omega
  apply Classical.byContradiction
  intro shortage
  apply top
  intro v hv
  have := g.from_one hv
  by_cases high : 9 ≤ g.deg v
  · simp [pay, amount, high, g.six_common hv clique dw] at this
    omega
  omega

private theorem eight_income (conn : g.Connected) (small : g.smallSite) {w : V}
    (clique : g.holes w = 0) (dw : g.deg w = 8) : 36 ≤ g.incoming w := by
  obtain ⟨v₀,h₀⟩ := g.has_higher conn small (by omega : 7 ≤ g.deg w) clique
  have pos := List.length_pos_of_mem h₀
  have each (v : V) (h : v ∈ g.higher w) :
      ((g.higher w).length = 1 → 36 ≤ g.pay v w) ∧
      ((g.higher w).length = 2 → 18 ≤ g.pay v w) ∧ 12 ≤ g.pay v w := by
    obtain ⟨hv,up⟩ := g.higher_mem.mp h
    have com : g.common v w = 7 := by
      have := g.gap_zero clique hv
      have := g.gap_eq hv
      rw [g.common_symm]
      omega
    by_cases high : 10 ≤ g.deg v
    · simp [pay, amount, high, com]
    have dv : g.deg v = 9 := by omega
    obtain ⟨x,hx,_,_,size,_⟩ := g.extra_neighbor clique hv (by omega)
    have := g.gap_eq hx
    have := g.gap_double hx
    have single : (g.higher w).length = 1 → g.uncovered v := by
      intro one
      exact List.any_eq_true.mpr ⟨x,hx,decide_eq_true (by omega)⟩
    simp [pay, amount, dv, com]
    split
    · omega
    rename_i no
    have ne : (g.higher w).length ≠ 1 := fun h' => no (single h')
    split <;> omega
  by_cases a : (g.higher w).length = 1
  · exact Nat.le_trans ((each v₀ h₀).1 a) (g.from_one (g.higher_mem.mp h₀).1)
  by_cases b : (g.higher w).length = 2
  · have := g.from_higher 18 fun v h => (each v h).2.1 b
    omega
  have := g.from_higher 12 fun v h => (each v h).2.2
  omega

private theorem nine_income (conn : g.Connected) (small : g.smallSite) {w : V}
    (clique : g.holes w = 0) (dw : g.deg w = 9) : 8 ≤ g.incoming w := by
  obtain ⟨v,hv⟩ := g.has_higher conn small (by omega : 7 ≤ g.deg w) clique
  obtain ⟨mem,up⟩ := g.higher_mem.mp hv
  have com : g.common v w = 8 := by
    have := g.gap_zero clique mem
    have := g.gap_eq mem
    rw [g.common_symm]
    omega
  have := g.from_one mem
  simpa [pay, amount, com, show 10 ≤ g.deg v by omega] using this

private theorem support_income {v : V} (help : g.supported v) : 9 ≤ g.incoming v := by
  obtain ⟨x,hx,t⟩ := List.any_eq_true.mp help
  simp only [Bool.and_eq_true, donor, decide_eq_true_eq] at t
  have := g.from_one hx
  simp [pay, amount, g.common_symm x v, t.1] at this
  rcases t.2 with high | ⟨d,h⟩
  · rw [ite_eq_left high] at this
    omega
  simp [d,h] at this
  split at this <;> first | omega | split at this <;> omega

/-! Outgoing transfers. Check that each site can cover every transfer
under the same schedule, including degree-eight sites with one missing
pair that pass on part of what they receive. -/

private theorem eight_cost (conn : g.Connected) (small : g.smallSite) {v : V}
    (dv : g.deg v = 8) :
    72 + 2*g.outgoing v ≤ 37*g.holes v + 2*g.incoming v := by
  let fee := if 14 ≤ g.holes v then 27 else if 12 ≤ g.holes v then 14
    else if 4 ≤ g.holes v then 9 else if g.supported v then 4 else 0
  have cost (x : V) : g.pay v x = if g.common v x = 6 then fee else 0 := by
    simp [pay, amount, dv, fee]
  have row : g.outgoing v ≤ 8*fee := by
    rw [← dv]
    apply le_const
    intro x _
    rw [cost]
    split <;> omega
  have byGap : g.outgoing v ≤ fee*g.holes v := by
    rw [← Nat.one_mul (g.outgoing v)]
    apply map_le (g.nbr v) (g.pay v) (g.gap v)
    intro x hx
    rw [cost, Nat.one_mul]
    split
    · have := g.gap_eq hx
      rw [show g.gap v x = 1 by omega, Nat.mul_one]
      omega
    exact Nat.zero_le _
  have even := g.holes_eq v
  rw [dv] at even
  by_cases h₁ : 14 ≤ g.holes v
  · simp [fee,h₁] at row
    omega
  by_cases h₂ : 12 ≤ g.holes v
  · simp [fee,h₁,h₂] at row
    omega
  by_cases h₃ : 4 ≤ g.holes v
  · simp [fee,h₁,h₂,h₃] at byGap
    omega
  by_cases zero : g.holes v = 0
  · have := g.eight_income conn small zero dv
    rw [zero, Nat.mul_zero] at byGap
    omega
  by_cases help : g.supported v
  · have := g.support_income help
    simp [fee,h₁,h₂,h₃,help] at byGap
    omega
  simp [fee,h₁,h₂,h₃,help] at byGap
  omega

private theorem nine_cost (conn : g.Connected) (small : g.smallSite) {v : V}
    (dv : g.deg v = 9) :
    16 + 2*g.outgoing v ≤ 37*g.holes v + 2*g.incoming v := by
  by_cases bare : g.uncovered v
  · obtain ⟨x,hx,h⟩ := List.any_eq_true.mp bare
    have com : g.common v x = 0 := of_decide_eq_true h
    have := g.gap_double hx
    have := g.gap_eq hx
    have none : g.pay v x = 0 := by simp [pay,amount,com]
    have cost : g.outgoing v ≤ 288 := by
      unfold outgoing
      rw [perm_sum ((List.perm_cons_erase hx).map _), List.map_cons, List.sum_cons, none,
        Nat.zero_add]
      have n : ((g.nbr v).erase x).length = 8 := by
        rw [List.length_erase_of_mem hx, show (g.nbr v).length = 9 from dv]
      have le := le_const ((g.nbr v).erase x) (g.pay v) 36 (by
        intro y _
        simp [pay,amount,dv,bare]
        split <;> first | omega | split <;> omega)
      omega
    omega
  by_cases high : 14 ≤ g.holes v
  · have row : g.outgoing v ≤ 9*27 := by
      rw [← dv]
      apply le_const
      intro y _
      simp [pay,amount,dv,bare,high]
      split <;> first | omega | split <;> omega
    omega
  have byGap : 2*g.outgoing v ≤ 27*g.holes v := by
    apply map_le (g.nbr v) (g.pay v) (g.gap v)
    intro x hx
    have := g.gap_eq hx
    simp [pay,amount,dv,bare,high]
    split <;> first | omega | split <;> omega
  by_cases zero : g.holes v = 0
  · have := g.nine_income conn small zero dv
    omega
  have even := g.holes_eq v
  rw [dv] at even
  omega

private theorem high_cost {v : V} (dv : 10 ≤ g.deg v) :
    g.outgoing v ≤ 18*g.holes v := by
  rw [← Nat.one_mul (g.outgoing v)]
  apply map_le (g.nbr v) (g.pay v) (g.gap v)
  intro x hx
  have := g.gap_eq hx
  simp [pay,amount,dv,show 9 ≤ g.deg v by omega]
  split <;> first | omega | split <;> first | omega | split <;> omega

private theorem low_cost {v : V} (dv : g.deg v ≤ 7) : g.outgoing v = 0 := by
  have lo : g.outgoing v ≤ (g.nbr v).length*0 := by
    apply le_const
    intro x _
    simp [pay, amount, show ¬9 ≤ g.deg v by omega, show ¬10 ≤ g.deg v by omega,
      show g.deg v ≠ 8 by omega,show g.deg v ≠ 9 by omega]
  omega

private theorem high_degree (k : Nat) (h : 10 ≤ k) :
    536*k ≤ 37*(k*(k-1)) + 2144 := by
  obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le h
  rw [show 10+d-1 = 9+d by omega]
  grind

private theorem adjusted_cost (conn : g.Connected) (small : g.smallSite) (v : V) :
    453*g.distinctRow v + 536*g.deg v + 2*g.outgoing v ≤
      74*g.distinctOffer v + 2144 + 2*g.incoming v := by
  have degree : g.deg v = (g.nbr v).length := rfl
  by_cases low : g.deg v ≤ 3
  · have := g.low_cost (by omega : g.deg v ≤ 7)
    have := g.local_distinct v
    have le : g.distinctRow v ≤ 2 := by
      have : g.row v ≤ 2 := by
        by_cases three : (g.nbr v).length = 3
        · exact g.three_row v three
        have le : g.row v ≤ g.deg v := List.countP_le_length
        omega
      unfold distinctRow
      split <;> first | omega | split <;> omega
    omega
  have eq : 2*g.distinctOffer v = g.deg v*(g.deg v-1) + g.holes v := by
    have := g.holes_eq v
    change 2*(g.deg v*max 1 (g.deg v-1)-g.linksWithin (g.nbr v)) = _
    rw [Nat.max_eq_right (by omega)]
    omega
  have none : g.distinctRow v = 0 := by
    have two : (g.nbr v).length ≠ 2 := by omega
    have three : (g.nbr v).length ≠ 3 := by omega
    have zero : g.row v = 0 := List.countP_eq_zero.mpr (by simp [eligible, two, three])
    simp [distinctRow, two, three, zero]
  by_cases high : 10 ≤ g.deg v
  · have := g.high_cost high
    have := high_degree _ high
    omega
  by_cases nine : g.deg v = 9
  · have := g.nine_cost conn small nine
    rw [nine] at eq
    omega
  by_cases eight : g.deg v = 8
  · have := g.eight_cost conn small eight
    rw [eight] at eq
    omega
  have := g.low_cost (by omega : g.deg v ≤ 7)
  by_cases seven : g.deg v = 7
  · rw [seven] at eq
    by_cases clique : g.holes v = 0
    · have := g.seven_income conn small clique seven
      omega
    have even := g.holes_eq v
    rw [seven] at even
    omega
  have cases : g.deg v = 4 ∨ g.deg v = 5 ∨ g.deg v = 6 := by omega
  rcases cases with h|h|h <;> rw [h] at eq <;> omega

/-! Sum the adjusted inequality and cancel the transfers. -/

private theorem neighbor_sum (v : V) (f : V → Nat) :
    ((g.nbr v).map f).sum = (g.sites.map fun w => if w ∈ g.nbr v then f w else 0).sum := by
  have eq (xs : List V) :
      ((xs.filter (fun w => decide (w ∈ g.nbr v))).map f).sum =
        (xs.map fun w => if w ∈ g.nbr v then f w else 0).sum := by
    induction xs with
    | nil => rfl
    | cons x _ ih =>
      by_cases h : x ∈ g.nbr v <;> simp [h, ih]
  rw [← eq]
  apply perm_sum
  apply List.Perm.map
  apply (List.perm_ext_iff_of_nodup (g.simple v) (g.unique.sublist List.filter_sublist)).mpr
  intro w
  simp [g.complete]

private theorem transfers_cancel :
    (g.sites.map g.outgoing).sum = (g.sites.map g.incoming).sum := by
  let f := fun v w => if w ∈ g.nbr v then g.pay v w else 0
  have out (v : V) : g.outgoing v = (g.sites.map (f v)).sum :=
    g.neighbor_sum v (g.pay v)
  have inc (w : V) : g.incoming w = (g.sites.map fun v => f v w).sum := by
    unfold incoming
    rw [g.neighbor_sum]
    apply congrArg List.sum
    apply List.map_congr_left
    intro x _
    have adj : x ∈ g.nbr w ↔ w ∈ g.nbr x := ⟨g.symm, g.symm⟩
    simp [f, adj]
  rw [List.map_congr_left (fun v _ => out v), List.map_congr_left (fun w _ => inc w)]
  exact swap_sum f g.sites g.sites

private theorem small_of_positive (death : 0 < g.distinctDeaths) : g.smallSite := by
  apply Classical.byContradiction
  intro no
  have zero (v : V) : g.distinctRow v = 0 := by
    have high : 3 < (g.nbr v).length := Nat.lt_of_not_le (fun h => no ⟨v,h⟩)
    have two : (g.nbr v).length ≠ 2 := by omega
    have three : (g.nbr v).length ≠ 3 := by omega
    have empty : g.row v = 0 := List.countP_eq_zero.mpr (by simp [eligible,two,three])
    simp [distinctRow,two,three,empty]
  have total : g.distinctDeaths = 0 := by
    unfold distinctDeaths
    induction g.sites with
    | nil => rfl
    | cons v _ ih => rw [List.map_cons, List.sum_cons, zero v, Nat.zero_add, ih]
  omega

/-- Sharp density correction when a death exists. A complete graph on
nine sites violates this inequality if the death hypothesis is dropped. -/
theorem distinct_connected_bound (conn : g.Connected) (death : 0 < g.distinctDeaths) :
    453*g.distinctDeaths + 536*g.directions ≤ 74*g.distinctBirths + 2144*g.sites.length := by
  have sum (xs : List V) :
      453*(xs.map g.distinctRow).sum + 536*(xs.map g.deg).sum + 2*(xs.map g.outgoing).sum ≤
        74*(xs.map g.distinctOffer).sum + 2144*xs.length + 2*(xs.map g.incoming).sum := by
    induction xs with
    | nil => simp
    | cons v _ ih =>
      simp only [List.map_cons, List.sum_cons, List.length_cons]
      have := g.adjusted_cost conn (g.small_of_positive death) v
      omega
  have h := sum g.sites
  rw [g.transfers_cancel] at h
  exact Nat.le_of_add_le_add_right h

/-- The probability bound includes the case of zero available deaths. -/
theorem distinct_connected_floor (conn : g.Connected) (n : 3 ≤ g.sites.length)
    (dense : 4*g.sites.length ≤ g.directions) :
    453/527 ≤ (g.distinctBirths : Rat)/(g.distinctBirths+g.distinctDeaths) := by
  have lower := g.directions_le_twice
  have p := Rat.natCast_pos.mpr (show 0 < g.distinctBirths by omega)
  have c : 0 ≤ (g.distinctDeaths : Rat) := Rat.natCast_nonneg
  have q : 0 < (g.distinctBirths : Rat)+g.distinctDeaths := by grind
  have count : 453*g.distinctDeaths ≤ 74*g.distinctBirths := by
    by_cases death : 0 < g.distinctDeaths
    · have := g.distinct_connected_bound conn death
      omega
    omega
  have ratio : 453*(g.distinctDeaths : Rat) ≤ 74*g.distinctBirths := by
    simpa using Rat.natCast_le_natCast.mpr count
  apply Rat.le_of_mul_le_mul_right _ q
  rw [Rat.div_mul_cancel (Rat.ne_of_gt q)]
  grind

end Universe.Graph

namespace Universe.Graph

-- A counterexample to carrying the complete-instruction 10/11 bound
-- over to the new measure. The first five sites form a clique.
private def tenRow : Fin 10 → List (Fin 10)
  | 0 => [1,2,3,4,5]
  | 1 => [0,2,3,4,5]
  | 2 => [0,1,3,4,6]
  | 3 => [0,1,2,4,6]
  | 4 => [0,1,2,3,9]
  | 5 => [0,1,7]
  | 6 => [2,3,8]
  | 7 => [5,8,9]
  | 8 => [6,7,9]
  | 9 => [4,7,8]

private def ten : Graph (Fin 10) where
  sites := List.finRange 10
  complete := List.mem_finRange
  unique := List.nodup_finRange 10
  nbr := tenRow
  simple := by decide
  loopless := by decide
  symm := by decide

private def towardZero : Fin 10 → Fin 10
  | 6 => 2
  | 7 => 5
  | 8 => 6
  | 9 => 4
  | _ => 0

private theorem ten_connected : ten.Connected := by
  intro s a ha step v
  have next : ∀ u, u = 0 ∨ towardZero u ∈ ten.nbr u := by decide
  have endpt : ∀ u, towardZero (towardZero (towardZero u)) = 0 := by decide
  have once (u : Fin 10) : s u ↔ s (towardZero u) := by
    rcases next u with rfl | h
    · rfl
    exact ⟨fun t => step _ _ t h, fun t => step _ _ t (ten.symm h)⟩
  have all (u : Fin 10) : s u ↔ s 0 := by
    rw [once u, once (towardZero u), once (towardZero (towardZero u)), endpt]
  exact (all v).mpr ((all a).mp ha)

theorem distinct_counterexample :
    ∃ g : Graph (Fin 10), g.Connected ∧ g.sites.length = 10 ∧ g.directions = 40 ∧
      g.distinctBirths = 91 ∧ g.distinctDeaths = 10 ∧
      (g.distinctBirths : Rat)/(g.distinctBirths+g.distinctDeaths) < 10/11 := by
  have b : ten.distinctBirths = 91 := by decide
  have c : ten.distinctDeaths = 10 := by decide
  refine ⟨ten, ten_connected, by decide, by decide, b, c, ?_⟩
  rw [b,c]
  decide +kernel

/-! Equality at mean degree four. The first 111 sites form 37
triangles. The last 27 form three complete graphs of order nine.
Edges between blocks form a ring through the triangles, one link
from each of the first three triangles to its own nine-clique and
a matching on the remaining third corners. -/

private def outsideBlock (v : Nat) : List Nat :=
  if v < 111 then
    if v%3 = 0 then [(v+109)%111]
    else if v%3 = 1 then [(v+2)%111]
    else if v < 9 then [111+9*(v/3)]
    else if v < 60 then [v+51]
    else [v-51]
  else if (v-111)%9 = 0 then [2+3*((v-111)/9)]
  else []

private def denseRow (u : Fin 138) : List (Fin 138) :=
  let v := u.val
  let r := if v < 111 then v%3 else (v-111)%9
  let k := if v < 111 then 3 else 9
  (((List.range k).erase r).map (fun j => v-r+j) ++ outsideBlock v).map (Fin.ofNat 138)

private def denseFixture : Graph (Fin 138) where
  sites := List.finRange 138
  complete := List.mem_finRange
  unique := List.nodup_finRange 138
  nbr := denseRow
  simple := by decide +kernel
  loopless := by decide +kernel
  symm := by
    have all : ∀ u : Fin 138, (denseRow u).all (fun v => decide (u ∈ denseRow v)) := by
      decide +kernel
    intro v u hv
    exact of_decide_eq_true (List.all_eq_true.mp (all u) v hv)

private theorem dense_connected : denseFixture.Connected := by
  have prev : ∀ u : Fin 138, u = 0 ∨
      (denseRow u).any (fun v => decide (v.val < u.val)) := by decide +kernel
  intro s a ha step w
  have all (u : Fin 138) : s u ↔ s 0 := by
    induction u using WellFounded.induction (measure (fun x : Fin 138 => x.val)).wf with
    | h u ih =>
      rcases prev u with rfl | less
      · rfl
      obtain ⟨v,hv,lt⟩ := List.any_eq_true.mp less
      have h : s u ↔ s v := ⟨fun e => step _ _ e hv,
        fun e => step _ _ e (denseFixture.symm hv)⟩
      have decrease : v.val < u.val := of_decide_eq_true lt
      exact h.trans (ih v decrease)
  exact (all w).mpr ((all a).mp ha)

theorem distinct_connected_sharp :
    ∃ g : Graph (Fin 138), g.Connected ∧ g.sites.length = 138 ∧ g.directions = 552 ∧
      g.distinctBirths = 1359 ∧ g.distinctDeaths = 222 ∧
      (g.distinctBirths : Rat)/(g.distinctBirths+g.distinctDeaths) = 453/527 := by
  have b : denseFixture.distinctBirths = 1359 := by decide +kernel
  have c : denseFixture.distinctDeaths = 222 := by decide +kernel
  refine ⟨denseFixture, dense_connected, by decide +kernel, by decide +kernel, b, c, ?_⟩
  rw [b,c]
  decide +kernel

end Universe.Graph
