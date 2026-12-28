import Universe.Graph

/-! L-019. Count choices by the site that would be removed. -/
namespace Universe.Graph
variable {V : Type} (g : Graph V)

def directions : Nat := (g.sites.map fun w => (g.nbr w).length).sum

theorem degree_pos (conn : g.Connected) (n : 3 ≤ g.sites.length) (w : V) :
    0 < (g.nbr w).length := by
  apply Nat.pos_of_ne_zero
  intro zero
  have all : ∀ u, u = w := conn (· = w) w rfl (by
    rintro _ _ rfl hu
    simp [List.length_eq_zero_iff.mp zero] at hu)
  have sub : g.sites.Perm [w] :=
    (List.perm_ext_iff_of_nodup g.unique (by simp)).mpr
      (fun u => by simp [g.complete, all u])
  have heq : g.sites.length = 1 := sub.length_eq
  omega

-- A connected graph with at least three sites has a proposal.
theorem directions_pos (conn : g.Connected) (n : 3 ≤ g.sites.length) :
    0 < g.directions := by
  unfold directions
  cases h : g.sites with
  | nil => simp [h] at n
  | cons w ws =>
    have hw := g.degree_pos conn n w
    rw [List.map_cons, List.sum_cons]
    omega

variable [DecidableEq V]

def row (w : V) : Nat := (g.nbr w).countP (g.eligible w)

def accepted : Nat := (g.sites.map g.row).sum

-- In the ordinary split case, common counts at the three neighbors
-- are the degrees of a simple graph on those three sites.
private theorem triple {w x y z : V} (h : g.nbr w = [x,y,z]) :
    g.row w ≠ (g.nbr w).length := by
  intro full
  have ok := List.countP_eq_length.mp full
  have one (u : V) (hu : u ∈ [x,y,z]) : g.common w u = 1 := by
    have t := ok u (h.symm ▸ hu)
    simpa [eligible, h] using t
  have hx := one x (by simp)
  have hy := one y (by simp)
  have hz := one z (by simp)
  have xy : x ∈ g.nbr y ↔ y ∈ g.nbr x := ⟨g.symm, g.symm⟩
  have xz : x ∈ g.nbr z ↔ z ∈ g.nbr x := ⟨g.symm, g.symm⟩
  have yz : y ∈ g.nbr z ↔ z ∈ g.nbr y := ⟨g.symm, g.symm⟩
  simp only [common, h, List.countP_cons, List.countP_nil, decide_eq_true_eq,
    g.loopless, xy, xz, yz] at hx hy hz
  grind

theorem three_row (w : V) (d : (g.nbr w).length = 3) : g.row w ≤ 2 := by
  obtain ⟨x,y,z,h⟩ := listThree d
  have ne := g.triple h
  have le : g.row w ≤ (g.nbr w).length := List.countP_le_length
  omega

-- A center with two leaf neighbors violates the row bound by itself.
-- Connectedness then forces the entire graph to be the three-site path.
private def TwoLeaves : Prop :=
  ∃ w x y, g.nbr w = [x,y] ∧ g.nbr x = [w] ∧ g.nbr y = [w]

private theorem row_bound (no : ¬g.TwoLeaves) (w : V) :
    3 * g.row w ≤ 2 * (g.nbr w).length := by
  have le : g.row w ≤ (g.nbr w).length := List.countP_le_length
  by_cases two : (g.nbr w).length = 2
  · have ne : g.row w ≠ (g.nbr w).length := by
      intro full
      have ok := List.countP_eq_length.mp full
      obtain ⟨x,y,h⟩ := listTwo two
      have both (v : V) (hv : v ∈ g.nbr w) : g.nbr v = [w] :=
        g.leaf hv (by simpa [eligible, two] using ok v hv)
      exact no ⟨w,x,y,h,both x (by simp [h]),both y (by simp [h])⟩
    omega
  by_cases three : (g.nbr w).length = 3
  · have := g.three_row w three
    omega
  have zero : g.row w = 0 := List.countP_eq_zero.mpr (by simp [eligible, two, three])
  omega

private theorem sum_perm {a b : List Nat} (p : a.Perm b) : a.sum = b.sum := by
  induction p with
  | nil => rfl
  | cons _ _ ih => simp [ih]
  | swap => simp [Nat.add_left_comm]
  | trans _ _ i j => exact i.trans j

omit [DecidableEq V] in
private theorem path_vertices (conn : g.Connected) {w x y : V}
    (hw : g.nbr w = [x,y]) (hx : g.nbr x = [w]) (hy : g.nbr y = [w]) :
    g.sites.Perm [w,x,y] := by
  have separate : [w,x,y].Nodup := by
    apply List.nodup_cons.mpr
    rw [← hw]
    exact ⟨g.loopless w, g.simple w⟩
  have all := conn (fun u => u ∈ [w,x,y]) w (by simp) (by
    intro u v hu hv
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hu
    rcases hu with rfl | rfl | rfl <;> simp_all)
  exact (List.perm_ext_iff_of_nodup g.unique separate).mpr
    (fun u => ⟨fun _ => all u, fun _ => g.complete u⟩)

-- L-030. Even a ledger charged to the removed identity has a spare
-- birth direction at every site, except possibly in the small states.
theorem spare (conn : g.Connected) (n : 4 ≤ g.sites.length) (w : V) :
    g.row w + 1 ≤ (g.nbr w).length := by
  have no : ¬g.TwoLeaves := by
    rintro ⟨a,x,y,ha,hx,hy⟩
    have eq : g.sites.length = 3 := (g.path_vertices conn ha hx hy).length_eq
    omega
  have := g.row_bound no w
  have pos := g.degree_pos conn (by omega) w
  omega

private theorem path_bound (conn : g.Connected) (p : g.TwoLeaves) :
    3 * g.accepted ≤ 2 * g.directions := by
  obtain ⟨w,x,y,hw,hx,hy⟩ := p
  have perm := g.path_vertices conn hw hx hy
  unfold accepted directions
  rw [sum_perm (perm.map g.row), sum_perm (perm.map (fun u => (g.nbr u).length))]
  simp [row, eligible, hw, hx, hy]

-- This version counts ordinary inverses only. At size two the
-- additional singleton boundary rule has to be considered separately.
theorem ordinary_bound (conn : g.Connected) :
    3 * g.accepted ≤ 2 * g.directions := by
  by_cases p : g.TwoLeaves
  · exact g.path_bound conn p
  unfold accepted directions
  induction g.sites with
  | nil => simp
  | cons w _ ih =>
    simp only [List.map_cons, List.sum_cons]
    have := g.row_bound p w
    omega

end Universe.Graph
