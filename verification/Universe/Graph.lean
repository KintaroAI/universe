import Std

/-!
Local adjacency semantics for L-018. Sites carry no order or geometry.
All incident links are represented exactly once at each endpoint.
The original lists can have any order.
-/
namespace Universe

structure Graph (V : Type) where
  sites : List V
  complete : ∀ u, u ∈ sites
  unique : sites.Nodup
  nbr : V → List V
  simple : ∀ u, (nbr u).Nodup
  loopless : ∀ u, u ∉ nbr u
  symm : ∀ {u v}, u ∈ nbr v → v ∈ nbr u

namespace Graph
variable {V : Type} [DecidableEq V] (g : Graph V)

-- Every nonempty set closed under adjacency contains every site.
def Connected : Prop :=
  ∀ (s : V → Prop) (a : V), s a →
    (∀ u v, s u → v ∈ g.nbr u → s v) → ∀ v, s v

-- Neighbors of the surviving v after absorbing the adjacent w.
def merged (v w u : V) : Prop :=
  u ≠ v ∧ u ≠ w ∧ (u ∈ g.nbr v ∨ u ∈ g.nbr w)

-- Split the quotient at v, reusing the label w for the new child.
-- Only edges incident to v or w can change. Require full recovery of
-- those two rows, including every edge retained by the parent.
def Recovers (v w : V) : Prop :=
  ∃ x, g.merged v w x ∧
    (∀ u, u ∈ g.nbr v ↔ u = w ∨ (g.merged v w u ∧ u ≠ x)) ∧
    (((∀ u, g.merged v w u → u = x) ∧
      (∀ u, u ∈ g.nbr w ↔ u = v ∨ u = x)) ∨
     ∃ y, g.merged v w y ∧ y ≠ x ∧
      (∀ u, u ∈ g.nbr w ↔ u = v ∨ u = x ∨ u = y))

def common (w v : V) : Nat :=
  (g.nbr w).countP fun u => decide (u ∈ g.nbr v)

-- For an incident v, the removed site w must have exactly one link
-- exclusive to it besides v. The other possible link is the shared one.
def eligible (w v : V) : Bool :=
  decide (((g.nbr w).length = 2 ∧ (g.nbr v).length = 1) ∨
          ((g.nbr w).length = 3 ∧ g.common w v = 1))

omit [DecidableEq V] in
theorem leaf {v w : V} (h : v ∈ g.nbr w) (d : (g.nbr v).length = 1) :
    g.nbr v = [w] := by
  obtain ⟨x, hx⟩ := List.length_eq_one_iff.mp d
  have hw := g.symm h
  rw [hx, List.mem_singleton] at hw
  exact hw ▸ hx

private theorem recovery_test {v w : V}
    (h : g.Recovers v w) : g.eligible w v = true := by
  obtain ⟨x, hx, parent, rest⟩ := h
  have hxv := hx.1
  have hxw := hx.2.1
  have hxout : x ∉ g.nbr v := by simp [parent x, hxw]
  simp only [eligible, decide_eq_true_eq]
  rcases rest with ⟨only, child⟩ | ⟨y, hy, hyx, child⟩
  · have pw : (g.nbr w).Perm [v, x] := by
      apply (List.perm_ext_iff_of_nodup (g.simple w) (by simp [Ne.symm hxv])).mpr
      simpa using child
    have pv : (g.nbr v).Perm [w] := by
      apply (List.perm_ext_iff_of_nodup (g.simple v) (by simp)).mpr
      intro u
      rw [parent, List.mem_singleton]
      exact ⟨fun h => h.elim id (fun t => False.elim (t.2 (only _ t.1))), Or.inl⟩
    exact Or.inl ⟨pw.length_eq, pv.length_eq⟩
  · have hvin : y ∈ g.nbr v := (parent y).mpr (.inr ⟨hy,hyx⟩)
    have pw : (g.nbr w).Perm [v, x, y] := by
      apply (List.perm_ext_iff_of_nodup (g.simple w)
        (by simp [Ne.symm hxv, Ne.symm hy.1, Ne.symm hyx])).mpr
      simpa using child
    refine Or.inr ⟨pw.length_eq, ?_⟩
    unfold common
    rw [pw.countP_eq]
    simp [g.loopless, hxout, hvin]

theorem listTwo {α : Type} {l : List α} (h : l.length = 2) :
    ∃ x y, l = [x,y] := by
  match l with
  | [x,y] => exact ⟨x,y,rfl⟩
  | [] | [_] | _ :: _ :: _ :: _ => simp at h

theorem listThree {α : Type} {l : List α} (h : l.length = 3) :
    ∃ x y z, l = [x,y,z] := by
  match l with
  | [x,y,z] => exact ⟨x,y,z,rfl⟩
  | [] | [_] | [_,_] | _ :: _ :: _ :: _ :: _ => simp at h

omit [DecidableEq V] in
private theorem shared {v w x y : V} (hv : v ∈ g.nbr w)
    (pw : (g.nbr w).Perm [v,x,y]) (out : x ∉ g.nbr v) (inside : y ∈ g.nbr v) :
    g.Recovers v w := by
  have child : ∀ u, u ∈ g.nbr w ↔ u = v ∨ u = x ∨ u = y := by
    intro u
    simpa using (pw.mem_iff (a := u))
  have hw := g.symm hv
  have distinct := pw.nodup_iff.mp (g.simple w)
  simp at distinct
  have nv := g.loopless v
  have nw := g.loopless w
  refine ⟨x, ?_, ?_, .inr ⟨y, ?_, ?_, child⟩⟩
  all_goals grind [merged]

-- A directed contraction can be inverted by an ordinary split iff
-- the local adjacency test accepts it. Singleton creation is separate.
theorem recovery_iff {v w : V} (hv : v ∈ g.nbr w) :
    g.Recovers v w ↔ g.eligible w v = true := by
  refine ⟨g.recovery_test, ?_⟩
  simp only [eligible, decide_eq_true_eq]
  have pw := List.perm_cons_erase hv
  have len := List.length_erase_of_mem hv
  rintro (⟨dw, dv⟩ | ⟨dw, commonOne⟩)
  · obtain ⟨x, hx⟩ := List.length_eq_one_iff.mp (show ((g.nbr w).erase v).length = 1 by omega)
    rw [hx] at pw
    have child : ∀ u, u ∈ g.nbr w ↔ u = v ∨ u = x := by
      intro u
      simpa using (pw.mem_iff (a := u))
    have distinct := pw.nodup_iff.mp (g.simple w)
    simp at distinct
    have nw := g.loopless w
    have par : ∀ u, u ∈ g.nbr v ↔ u = w := by simp [g.leaf hv dv]
    refine ⟨x, ?_, ?_, .inl ⟨?_, child⟩⟩
    all_goals grind [merged]
  · obtain ⟨x, y, hxy⟩ := listTwo (show ((g.nbr w).erase v).length = 2 by omega)
    rw [hxy] at pw
    unfold common at commonOne
    rw [pw.countP_eq] at commonOne
    by_cases hx : x ∈ g.nbr v
    · have hy : y ∉ g.nbr v := by
        intro hin
        simp [g.loopless, hx, hin] at commonOne
      exact g.shared hv (pw.trans (.cons v (List.Perm.swap y x []))) hy hx
    · have hy : y ∈ g.nbr v := by
        apply Classical.byContradiction
        intro hout
        simp [g.loopless, hx, hout] at commonOne
      exact g.shared hv pw hx hy

end Graph
end Universe
