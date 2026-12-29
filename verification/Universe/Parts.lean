import Universe.Graph

/-!
V-019. Which signs supported at one site are valid, and which
are undetectable on every loop? All statements are local to a
fixed simple graph. The second asks for a vertex potential.
-/
namespace Universe.Parts

variable {V : Type} {g : Graph V} {h : V} {f : V → Bool}

def EvenFaces (g : Graph V) (a : V → V → Bool) : Prop :=
  ∀ x y z, y ∈ g.nbr x → z ∈ g.nbr y → x ∈ g.nbr z →
    ((a x y ^^ a y z) ^^ a z x) = false

def Cut (g : Graph V) (a : V → V → Bool) : Prop :=
  ∃ p : V → Bool, ∀ x y, y ∈ g.nbr x → a x y = (p x ^^ p y)

def Compatible (g : Graph V) (h : V) (f : V → Bool) : Prop :=
  ∀ x y, x ∈ g.nbr h → y ∈ g.nbr h → y ∈ g.nbr x → f x = f y

def Extension (g : Graph V) (h : V) (f : V → Bool) : Prop :=
  ∃ p : V → Bool, (∀ x, x ∈ g.nbr h → p x = f x) ∧
    ∀ x y, x ≠ h → y ≠ h → y ∈ g.nbr x → p x = p y

variable [DecidableEq V]

def star (h : V) (f : V → Bool) (x y : V) : Bool :=
  if x = h then f y else if y = h then f x else false

omit [DecidableEq V] in
private theorem ne {x y : V} (adj : y ∈ g.nbr x) : y ≠ x := by
  intro he
  subst y
  exact g.loopless x adj

private theorem same (b c : Bool) : (b ^^ c) = false ↔ b = c := by
  cases b <;> cases c <;> decide

theorem valid (g : Graph V) (h : V) (f : V → Bool) :
    EvenFaces g (star h f) ↔ Compatible g h f := by
  constructor
  · intro even x y hx hy adj
    have := even h x y hx adj (g.symm hy)
    simpa [star, ne hx, ne hy, same] using this
  · intro ok x y z xy yz zx
    by_cases xh : x = h
    · subst x
      have eq := ok y z xy (g.symm zx) yz
      simp [star, ne xy, ne (g.symm zx), eq]
    by_cases yh : y = h
    · subst y
      have eq := ok z x yz (g.symm xy) zx
      simp [star, xh, ne yz, eq]
    by_cases zh : z = h
    · subst z
      have eq := ok x y zx (g.symm yz) xy
      simp [star, xh, yh, eq]
    simp [star, xh, yh, zh]

theorem trivial (g : Graph V) (h : V) (f : V → Bool) :
    Cut g (star h f) ↔ Extension g h f := by
  constructor
  · rintro ⟨p, use⟩
    refine ⟨fun x => p h ^^ p x, ?_, ?_⟩
    · intro x adj
      simpa [star] using (use h x adj).symm
    · intro x y xh yh adj
      have eq : (p x ^^ p y) = false := by simpa [star, xh, yh] using (use x y adj).symm
      exact congrArg (fun b => p h ^^ b) ((same _ _).mp eq)
  · rintro ⟨p, agree, equal⟩
    refine ⟨fun x => if x = h then false else p x, ?_⟩
    intro x y adj
    by_cases xh : x = h
    · subst x
      simp [star, ne adj, agree y adj]
    by_cases yh : y = h
    · subst y
      simp [star, xh, agree x (g.symm adj)]
    simp [star, xh, yh, equal x y xh yh adj]

inductive Path (g : Graph V) (s : V → Prop) (x : V) : V → Prop where
  | here (a : s x) : Path g s x x
  | step {u v : V} (prev : Path g s x u) (adj : v ∈ g.nbr u) (b : s v) : Path g s x v

omit [DecidableEq V] in
private theorem constant {s : V → Prop} {x y : V} (r : Path g s x y)
    (p : V → Bool) (ok : ∀ u v, s u → s v → v ∈ g.nbr u → p u = p v) :
    s y ∧ p x = p y := by
  induction r with
  | here a => exact ⟨a, rfl⟩
  | step _ adj b ih => exact ⟨b, ih.2.trans (ok _ _ ih.1 b adj)⟩

omit [DecidableEq V] in
theorem extend (g : Graph V) (h : V) (f : V → Bool) :
    Extension g h f ↔ ∀ x y, x ∈ g.nbr h → y ∈ g.nbr h →
      Path g (fun u => u ≠ h) x y → f x = f y := by
  classical
  constructor
  · rintro ⟨p, agree, compatible⟩ x y hx hy route
    rw [← agree x hx, ← agree y hy]
    exact (constant route p compatible).2
  · intro ok
    let seen := fun x => ∃ u, u ∈ g.nbr h ∧ f u = true ∧ Path g (fun v => v ≠ h) u x
    refine ⟨fun x => decide (seen x), ?_, ?_⟩
    · intro x adj
      have iff : seen x ↔ f x = true := by
        constructor
        · rintro ⟨u, hu, eq, r⟩
          exact (ok _ _ hu adj r).symm.trans eq
        · intro eq
          exact ⟨x, adj, eq, .here (ne adj)⟩
      simp [iff]
    · intro x y xh yh adj
      have iff : seen x ↔ seen y := by
        constructor
        · rintro ⟨u, hu, eq, r⟩
          exact ⟨u, hu, eq, .step r adj yh⟩
        · rintro ⟨u, hu, eq, r⟩
          exact ⟨u, hu, eq, .step r (g.symm adj) xh⟩
      simp [iff]

theorem witness (g : Graph V) (h : V) :
    (∃ f, EvenFaces g (star h f) ∧ ¬ Cut g (star h f)) ↔
    (∃ x y, x ∈ g.nbr h ∧ y ∈ g.nbr h ∧
      Path g (fun u => u ≠ h) x y ∧ ¬ Path g (fun u => u ∈ g.nbr h) x y) := by
  classical
  simp only [valid, trivial, extend]
  constructor
  · rintro ⟨f, ok, no⟩
    apply Classical.byContradiction
    intro fail
    apply no
    intro x y hx hy path
    have localPath : Path g (fun u => u ∈ g.nbr h) x y := by
      apply Classical.byContradiction
      exact fun bad => fail ⟨x, y, hx, hy, path, bad⟩
    exact (constant localPath f ok).2
  · rintro ⟨x, y, hx, hy, path, bad⟩
    let seen := Path g (fun u => u ∈ g.nbr h) x
    refine ⟨fun u => decide (seen u), ?_, ?_⟩
    · intro u v hu hv adj
      have iff : seen u ↔ seen v :=
        ⟨fun r => .step r adj hv, fun r => .step r (g.symm adj) hu⟩
      simp [iff]
    · intro ok
      have yes : seen x := .here hx
      have no : ¬ seen y := bad
      simpa [yes, no] using ok x y hx hy path

end Universe.Parts
