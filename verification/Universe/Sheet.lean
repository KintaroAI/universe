import Std

/-!
V-035. A finite source that vanishes on two branches of a quadratic
relation over a product of infinite sets must vanish at (1,1,1)
under the stated conditions. No topology, Fourier analysis or analytic
continuation is assumed here. Multiply Laurent polynomials by monomials
before applying the lemma. The proof works over a commutative ring
with cancellation of nonzero factors.
-/
namespace Universe.Sheet
open Lean.Grind

variable {R : Type} [CommRing R]

def Domain (R : Type) [CommRing R] :=
  ∀ a b : R, a * b = 0 → a = 0 ∨ b = 0

-- A power series cut off after n coefficients.
def terms : Nat → (R → R) → Prop
  | 0, f => ∀ x, f x = 0
  | n+1, f => ∃ a g, terms n g ∧ ∀ x, f x = a + x * g x

def poly (f : R → R) := ∃ n, terms n f

private theorem zero_terms (n : Nat) : terms n (fun _ : R => (0 : R)) := by
  induction n with
  | zero => intro x; rfl
  | succ n ih => exact ⟨0, _, ih, by intro x; grind⟩

private theorem pad {n : Nat} {f : R → R} (h : terms n f) (k : Nat) :
    terms (n+k) f := by
  induction n generalizing f with
  | zero =>
    have a : f = fun _ => (0 : R) := funext h
    rw [a]; exact zero_terms _
  | succ n ih =>
    obtain ⟨a,g,hg,hf⟩ := h
    rw [Nat.succ_add]
    exact ⟨a,g,ih hg,hf⟩

private theorem add_terms {n : Nat} {f g : R → R} (a : terms n f) (b : terms n g) :
    terms n (fun x => f x + g x) := by
  induction n generalizing f g with
  | zero =>
    intro x
    have u : f x = 0 := a x
    have v : g x = 0 := b x
    grind
  | succ n ih =>
    obtain ⟨p,h,hp,ep⟩ := a
    obtain ⟨q,k,hq,eq⟩ := b
    refine ⟨p+q, _, ih hp hq, ?_⟩
    intro x
    dsimp only
    rw [ep x, eq x]
    grind

private theorem scale_terms {n : Nat} {f : R → R} (a : terms n f) (b : R) :
    terms n (fun x => b * f x) := by
  induction n generalizing f with
  | zero =>
    intro x
    have u : f x = 0 := a x
    grind
  | succ n ih =>
    obtain ⟨p,h,hp,ep⟩ := a
    refine ⟨b*p, _, ih hp, ?_⟩
    intro x
    dsimp only
    rw [ep x]
    grind

theorem plus {f g : R → R} (a : poly f) (b : poly g) :
    poly (fun x => f x + g x) := by
  obtain ⟨n,u⟩ := a
  obtain ⟨m,v⟩ := b
  have other := pad v n
  rw [Nat.add_comm] at other
  exact ⟨n+m, add_terms (pad u m) other⟩

theorem times {f g : R → R} (a : poly f) (b : poly g) :
    poly (fun x => f x * g x) := by
  obtain ⟨n,u⟩ := a
  induction n generalizing f with
  | zero =>
    refine ⟨0, ?_⟩
    intro x
    have t : f x = 0 := u x
    grind
  | succ n ih =>
    obtain ⟨p,h,hp,ep⟩ := u
    obtain ⟨m,t⟩ := ih hp
    obtain ⟨l,v⟩ := b
    have shift : poly (fun x => x * (h x * g x)) :=
      ⟨m+1, 0, _, t, by intro x; grind⟩
    have main : poly (fun x => p * g x) := ⟨l, scale_terms v p⟩
    have e : (fun x => f x * g x) = fun x => p * g x + x * (h x * g x) := by
      funext x; rw [ep x]; grind
    rw [e]
    exact plus main shift

private theorem factor {n : Nat} {f : R → R} (h : terms (n+1) f) (a : R) :
    ∃ q, terms n q ∧ ∀ x, f x - f a = (x-a)*q x := by
  induction n generalizing f with
  | zero =>
    obtain ⟨p,g,hg,e⟩ := h
    refine ⟨_, zero_terms _, ?_⟩
    intro x
    have u : g x = 0 := hg x
    have v : g a = 0 := hg a
    rw [e x, e a]
    grind
  | succ n ih =>
    obtain ⟨p,g,hg,e⟩ := h
    obtain ⟨r,hr,u⟩ := ih hg
    refine ⟨fun x => g a + x*r x, ⟨g a, r, hr, fun _ => rfl⟩, ?_⟩
    intro x
    rw [e x, e a]
    have gel := congrArg (fun b => x*b) (u x)
    grind

def abundant (s : R → Prop) :=
  ∀ xs : List R, ∃ x, s x ∧ x ∉ xs

theorem identity (d : Domain R) {s : R → Prop} (hs : abundant s)
    {f : R → R} (h : poly f) (z : ∀ x, s x → f x = 0) :
    ∀ x, f x = 0 := by
  obtain ⟨n,k⟩ := h
  induction n generalizing f s with
  | zero => exact k
  | succ n ih =>
    obtain ⟨a,ha,_⟩ := hs []
    obtain ⟨q,hq,eq⟩ := factor k a
    have rest : abundant (fun x => s x ∧ x ≠ a) := by
      intro xs
      obtain ⟨u,b,c⟩ := hs (a::xs)
      exact ⟨u, ⟨b, by grind⟩, by grind⟩
    have qz : ∀ x, (s x ∧ x ≠ a) → q x = 0 := by
      intro x dx
      have u := eq x
      have v := z x dx.1
      have w := z a ha
      have := d (x-a) (q x) (by grind)
      grind
    intro x
    have u := ih rest qz hq x
    have b := z a ha
    have t := eq x
    grind

abbrev Surface (R : Type) := R → R → R

def separate (p : Surface R) :=
  (∀ x, poly (p x)) ∧ (∀ y, poly (fun x => p x y))

private theorem constant (a : R) : separate (fun _ _ => a) := by
  have h : poly (fun _ : R => a) :=
    ⟨1, a, _, zero_terms 0, by intro x; grind⟩
  exact ⟨fun _ => h, fun _ => h⟩

private theorem product {f g : Surface R} (a : separate f) (b : separate g) :
    separate (fun x y => f x y * g x y) :=
  ⟨fun x => times (a.1 x) (b.1 x), fun y => times (a.2 y) (b.2 y)⟩

private theorem sum {f g : Surface R} (a : separate f) (b : separate g) :
    separate (fun x y => f x y + g x y) :=
  ⟨fun x => plus (a.1 x) (b.1 x), fun y => plus (a.2 y) (b.2 y)⟩

theorem plane (d : Domain R) {s t : R → Prop} (hs : abundant s) (ht : abundant t)
    {p : Surface R} (hp : separate p)
    (vanish : ∀ x y, s x → t y → p x y = 0) :
    ∀ x y, p x y = 0 := by
  intro a b
  have row (x : R) (h : s x) : p x b = 0 :=
    identity d ht (hp.1 x) (fun y => vanish x y h) b
  exact identity d hs (hp.2 b) row a

def value (x y z : R) : List (Surface R) → R
  | [] => 0
  | p::ps => p x y + z * value x y z ps

def root (D C : Surface R) (x y z : R) :=
  D x y * z * z = C x y * z - D x y

-- Reduce every power of z by the quadratic, clearing denominators.
theorem reduce (d : Domain R) {D C : Surface R}
    (dd : separate D) (cc : separate C) (nz : D 1 1 ≠ 0)
    {ps : List (Surface R)} (hp : ∀ p ∈ ps, separate p) :
    ∃ L A B : Surface R, separate L ∧ separate A ∧ separate B ∧ L 1 1 ≠ 0 ∧
      ∀ x y z, root D C x y z →
        L x y * value x y z ps = A x y + z * B x y := by
  induction ps with
  | nil =>
    refine ⟨D, _, _, dd, constant 0, constant 0, nz, ?_⟩
    intro x y z _
    simp only [value]
    grind
  | cons f fs ih =>
    obtain ⟨L,A,B,l,a,b,good,eq⟩ := ih (fun p u => hp p (by simp [u]))
    have fpoly := hp f (by simp)
    refine ⟨_, _, _, product dd l,
      sum (product (product dd l) fpoly) (product (constant (-1)) (product dd b)),
      sum (product dd a) (product cc b), ?_, ?_⟩
    · intro bad
      have := d _ _ bad
      grind
    · intro x y z r
      unfold root at r
      have rq := congrArg (fun v => v * B x y) r
      have fold := congrArg (fun v => D x y * z * v) (eq x y z (by exact r))
      simp only [value]
      grind

def two (D C : Surface R) (ps : List (Surface R)) (x y : R) :=
  ∃ z w : R, z ≠ w ∧ root D C x y z ∧ root D C x y w ∧
    value x y z ps = 0 ∧ value x y w ps = 0

theorem obstruction (d : Domain R) {s t : R → Prop} (hs : abundant s) (ht : abundant t)
    {D C : Surface R} (dd : separate D) (cc : separate C) (nz : D 1 1 ≠ 0)
    (origin : root D C 1 1 1)
    {ps : List (Surface R)} (hp : ∀ p ∈ ps, separate p)
    (cancel : ∀ x y, s x → t y → two D C ps x y) :
    value 1 1 1 ps = 0 := by
  obtain ⟨L,A,B,_,a,b,good,eq⟩ := reduce d dd cc nz hp
  have both (x y : R) (u : s x) (v : t y) : A x y = 0 ∧ B x y = 0 := by
    obtain ⟨z,w,diff,hz,hw,fz,fw⟩ := cancel x y u v
    have left := eq x y z hz
    have right := eq x y w hw
    rw [fz] at left
    rw [fw] at right
    have zero := d (z-w) (B x y) (by grind)
    grind
  have aa := plane d hs ht a (fun x y u v => (both x y u v).1) 1 1
  have bb := plane d hs ht b (fun x y u v => (both x y u v).2) 1 1
  have same := eq 1 1 1 origin
  exact (d _ _ (same.trans (by grind))).resolve_left good

end Universe.Sheet
