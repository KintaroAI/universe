import Std

/-!
V-034. Two histories related by one causal wait versus a move.
Physical time zero has array offset one, to include the previous level.
H is the homogeneous forward operator 2I + h Δ. d is the initial
profile and p the one-move profile. On a symmetric graph the column
H d at a vertex d equals (2-z)d + z p. No stencil or Fourier
transform of the whole graph is needed.
-/
namespace Universe.Waiting

variable {V : Type}
abbrev Profile (V : Type) := V → Rat

def evolve (H : Profile V → Profile V) (h : Rat) (s u : Nat → Profile V) :=
  ∀ n i, u (n+2) i = H (u (n+1)) i - u n i + h * s n i

def quiet (u : Nat → Profile V) := ∀ i, u 0 i = 0 ∧ u 1 i = 0

-- An arbitrary common forcing can already be present in both histories.
theorem localize (H : Profile V → Profile V) (h z b : Rat) (d p : Profile V)
    (linear : ∀ (u : Profile V) (c : Rat) (i : V),
      H (fun j => u j + c * d j) i = H u i + c * H d i)
    (column : ∀ i, H d i = (2-z)*d i + z*p i) (scale : h = z*b)
    (D W : Nat → Rat) (delay : D 0 = 0 ∧ D 1 = 0)
    (timing : ∀ n, z*W n = D (n+2) + (z-2)*D (n+1) + D n)
    (s t u v : Nat → Profile V)
    (src : ∀ n i, s n i - t n i = W n * d i - D (n+1) * p i)
    (hold : evolve H h s u) (move : evolve H h t v)
    (u0 : quiet u) (v0 : quiet v) :
    ∀ n i, u n i = v n i + b*D n*d i := by
  let matchAt := fun (n : Nat) => ∀ i, u n i = v n i + b*D n*d i
  have pair : ∀ n, matchAt n ∧ matchAt (n+1) := by
    intro n
    induction n with
    | zero =>
      unfold matchAt
      constructor
      · intro i; have := u0 i; have := v0 i; grind
      · intro i; have := u0 i; have := v0 i; grind
    | succ n ih =>
      refine ⟨ih.2, ?_⟩
      change ∀ i, u (n+2) i = v (n+2) i + b*D (n+2)*d i
      have level : u (n+1) = fun j => v (n+1) j + b*D (n+1)*d j := funext ih.2
      intro i
      rw [hold n i, move n i, level, linear, column, ih.1 i, scale]
      have a := congrArg (fun x => b*x*d i) (timing n)
      have e := congrArg (fun x => z*b*x) (src n i)
      grind
  exact fun n => (pair n).1

-- A positive hop on at most two consecutive levels has unit total
-- mass. Nonnegativity of the two interior wait coefficients forces z ≥ 1.
theorem adjacent (z a b : Rat) (unit : a+b = 1)
    (left : (z-2)*a+b ≥ 0) (right : (z-2)*b+a ≥ 0) :
    1 ≤ z := by
  have total := congrArg (fun u => (z-1)*u) unit
  grind

end Universe.Waiting
