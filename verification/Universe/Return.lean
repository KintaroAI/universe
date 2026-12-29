import Universe.Graph

/-!
V-018. An odd return is a path between the two copies of a
root in the parity lift. An ordinary distance certificate
and one path per vertex suffice to compute the answer.
-/
namespace Universe.Return

variable {V : Type} {g : Graph V} {a : V → V → Bool}

inductive Route (g : Graph V) (a : V → V → Bool) (h : V) (b : Bool) :
    V → Bool → Nat → Prop where
  | here : Route g a h b h b 0
  | step {v : V} {p : Bool} {n : Nat} (path : Route g a h b v p n)
      {w : V} (link : w ∈ g.nbr v) : Route g a h b w (p ^^ a v w) (n+1)

def Symmetric (g : Graph V) (a : V → V → Bool) : Prop :=
  ∀ v w, w ∈ g.nbr v → a v w = a w v

structure Tree (g : Graph V) (a : V → V → Bool) (h : V) (d : V → Nat) (p : V → Bool) :
    Prop where
  start : d h = 0
  origin : p h = false
  lipschitz : ∀ u v, v ∈ g.nbr u → d v ≤ d u + 1
  paths : ∀ v, Route g a h false v (p v) (d v)

variable {h u v : V} {b c : Bool} {n : Nat}

theorem join (r : Route g a h b u c n) {e : Bool} {m : Nat}
    (s : Route g a u c v e m) : Route g a h b v e (n+m) := by
  induction s with
  | here => exact r
  | step _ link ih => exact .step ih link

theorem reverse (sym : Symmetric g a) (r : Route g a h b v c n) :
    Route g a v c h b n := by
  induction r with
  | here => exact .here
  | @step v p n _ w link ih =>
    have eq : ((p ^^ a v w) ^^ a w v) = p := by
      rw [sym v w link]
      cases p <;> cases a w v <;> rfl
    have one : Route g a w (p ^^ a v w) v p 1 := by
      have t := Route.step (a := a) (b := p ^^ a v w) .here (g.symm link)
      rw [eq] at t
      exact t
    rw [Nat.add_comm]
    exact join one ih

theorem flip (r : Route g a h b v c n) :
    Route g a h (!b) v (!c) n := by
  induction r with
  | here => exact .here
  | @step v p _ _ w link ih =>
    have eq : (!(p ^^ a v w)) = ((!p) ^^ a v w) := by
      cases p <;> cases a v w <;> rfl
    rw [eq]
    exact .step ih link

def gauge (a : V → V → Bool) (f : V → Bool) (v w : V) : Bool := f v ^^ a v w ^^ f w

theorem transform (f : V → Bool) (r : Route g a h b v c n) :
    Route g (gauge a f) h (b ^^ f h) v (c ^^ f v) n := by
  induction r with
  | here => exact .here
  | @step v p _ _ w link ih =>
    have eq : ((p ^^ a v w) ^^ f w) = ((p ^^ f v) ^^ gauge a f v w) := by
      unfold gauge
      cases p <;> cases a v w <;> cases f v <;> cases f w <;> rfl
    rw [eq]
    exact .step ih link

variable {d : V → Nat} {p : V → Bool}

private theorem lower (t : Tree g a h d p) (r : Route g a h false v c n) :
    d v ≤ n ∧ (c ≠ p v → ∃ x y, y ∈ g.nbr x ∧
      (p x ^^ a x y) ≠ p y ∧ d x + 1 + d y ≤ n + d v) := by
  induction r with
  | here =>
    constructor
    · exact Nat.le_of_eq t.start
    · simp [t.origin]
  | @step u b n _ v link ih =>
    obtain ⟨du, pre⟩ := ih
    have dv := t.lipschitz u v link
    refine ⟨by omega, ?_⟩
    intro different
    by_cases e : b = p u
    · subst b
      exact ⟨u, v, link, different, by omega⟩
    · obtain ⟨x, y, adj, sign, bound⟩ := pre e
      have := t.lipschitz v u (g.symm link)
      exact ⟨x, y, adj, sign, by omega⟩

theorem certificate (sym : Symmetric g a) (t : Tree g a h d p) (k : Nat) :
    (∃ m, m ≤ k ∧ Route g a h false h true m) ↔
    (∃ x y, y ∈ g.nbr x ∧ (p x ^^ a x y) ≠ p y ∧ d x + 1 + d y ≤ k) := by
  constructor
  · rintro ⟨m, bound, path⟩
    obtain ⟨x, y, adj, sign, le⟩ := (lower t path).2 (by simp [t.origin])
    rw [t.start] at le
    exact ⟨x, y, adj, sign, by omega⟩
  · rintro ⟨x, y, adj, sign, bound⟩
    have eq : (p x ^^ a x y) = !(p y) := by
      cases hx : (p x ^^ a x y) <;> cases hy : p y <;> simp_all
    have out := Route.step (t.paths x) adj
    rw [eq] at out
    exact ⟨_, bound, join out (reverse sym (flip (t.paths y)))⟩

end Universe.Return
