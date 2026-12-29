import Universe.Return

/-!
V-025. A ball need not be centered on a circuit. It sees an odd
walk precisely when a short enough odd return exists at its center.
The second characterization computes every return by reusing
searches from endpoints of marked edges.
-/
namespace Universe.Ball
open Return

variable {V : Type} {g : Graph V} {a : V → V → Bool}
variable {d : V → Nat} {p : V → Bool}
variable {h u v : V} {b c : Bool} {n r : Nat}

inductive Inside (g : Graph V) (a : V → V → Bool) (d : V → Nat) (r : Nat)
    (h : V) (b : Bool) : V → Bool → Nat → Prop where
  | here (ok : d h ≤ r) : Inside g a d r h b h b 0
  | step {x : V} {t : Bool} {j : Nat} {y : V}
      (path : Inside g a d r h b x t j) (link : y ∈ g.nbr x) (ok : d y ≤ r) :
      Inside g a d r h b y (t ^^ a x y) (j+1)

private theorem within (t : Tree g a h d p) (s : Route g a h false v c n)
    (short : n + d v ≤ 2*r+1) : Inside g a d r h false v c n ∧ d v ≤ n := by
  induction s with
  | here =>
    have := t.start
    exact ⟨.here (by omega), by omega⟩
  | @step x b j _ y link ih =>
    have f := t.lipschitz x y link
    have rev := t.lipschitz y x (g.symm link)
    obtain ⟨path, bound⟩ := ih (by omega)
    exact ⟨.step path link (by omega), by omega⟩

private theorem potential (s : Inside g a d r u false v c n)
    (flat : ∀ x y, y ∈ g.nbr x → d x ≤ r → d y ≤ r → (p x ^^ a x y) = p y) :
    d v ≤ r ∧ (p u ^^ c) = p v := by
  induction s with
  | here ok => exact ⟨ok, by simp⟩
  | @step x t j y _ link ok ih =>
    have e := flat x y link ih.1 ok
    exact ⟨ok, by rw [← Bool.xor_assoc, ih.2, e]⟩

theorem read (sym : Symmetric g a) (t : Tree g a h d p) (radius : Nat) :
    (∃ v m, Inside g a d radius v false v true m) ↔
    (∃ m, m ≤ 2*radius+1 ∧ Route g a h false h true m) := by
  constructor
  · rintro ⟨x, m, s⟩
    apply (certificate sym t _).mpr
    apply Classical.byContradiction
    intro missing
    have flat : ∀ u v, v ∈ g.nbr u → d u ≤ radius → d v ≤ radius →
        (p u ^^ a u v) = p v := by
      intro u v link du dv
      apply Classical.byContradiction
      intro different
      exact missing ⟨u,v,link,different,by omega⟩
    have parity := (potential s flat).2
    cases e : p x <;> simp [e] at parity
  · rintro ⟨m, bound, path⟩
    exact ⟨h,m,(within t path (by rw [t.start]; omega)).1⟩

private theorem marked (s : Route g a h false v c n) (odd : c = true) :
    ∃ u w j k, w ∈ g.nbr u ∧ a u w = true ∧ Route g a h false u false j ∧
      Route g a w true v true k ∧ n = j+1+k := by
  induction s with
  | here => contradiction
  | @step x b j path y link ih =>
    cases b with
    | false => exact ⟨x,y,j,0,link,by simpa using odd,path,.here,rfl⟩
    | true =>
      obtain ⟨u,w,f,k,l,e,s,t,eq⟩ := ih rfl
      have more := Route.step t link
      rw [odd] at more
      exact ⟨u,w,f,k+1,l,e,s,more,by omega⟩

theorem ends (sym : Symmetric g a) (root : V) (n : Nat) :
    Route g a root false root true n ↔
    (∃ u v j k, v ∈ g.nbr u ∧ a u v = true ∧
      Route g a u false root false j ∧ Route g a v false root false k ∧
      n = j+1+k) := by
  constructor
  · intro s
    obtain ⟨u,v,j,k,link,sign,f,b,eq⟩ := marked s rfl
    exact ⟨u,v,j,k,link,sign,reverse sym f,flip b,eq⟩
  · rintro ⟨u,v,j,k,link,sign,f,b,rfl⟩
    have prefixPath := Route.step (reverse sym f) link
    rw [sign] at prefixPath
    exact join prefixPath (flip b)

end Universe.Ball
