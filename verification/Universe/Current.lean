import Std

/-!
V-029. Shortage, edge current and accumulated shortage on a fixed
network. No global boundary or positivity hypothesis is needed
for the algebraic reduction.
-/
namespace Universe.Current

structure MapData (V : Type) where
  nbr : V → List V
  weight : V → V → Rat
  dt : Rat
  keep : Rat
  gain : Rat

structure State (V : Type) where
  d : V → Rat
  f : V → V → Rat
  p : V → Rat

variable {V : Type} (g : MapData V)

def div (f : V → V → Rat) (i : V) := ((g.nbr i).map (f i)).sum

def grad (p : V → Rat) (i j : V) := g.weight i j * (p j - p i)

def missing (x : State V) (s : V → Rat) (i : V) :=
  x.d i + g.dt * (div g x.f i + s i)

def update (x : State V) (s : V → Rat) : State V :=
  { d := missing g x s
    f := fun i j => g.keep * x.f i j + g.gain * grad g (missing g x s) i j
    p := fun i => g.keep * x.p i + g.gain * missing g x s i }

-- Any initial mismatch (e.g. a circulating current) must be retained.
def excess (x : State V) (i j : V) := x.f i j - grad g x.p i j

theorem difference (x : State V) (s : V → Rat) (i j : V) :
    excess g (update g x s) i j = g.keep * excess g x i j := by
  simp only [excess, update, grad]
  grind

theorem history (x : State V) (sources : List (V → Rat)) (i j : V) :
    excess g (sources.foldl (update g) x) i j =
      g.keep ^ sources.length * excess g x i j := by
  induction sources generalizing x with
  | nil => simp
  | cons s ss ih =>
    simp only [List.foldl_cons, ih, difference, List.length_cons, Rat.pow_succ]
    grind

def matched (x : State V) := x.f = grad g x.p

theorem consistent (x : State V) (sources : List (V → Rat)) (init : matched g x) :
    matched g (sources.foldl (update g) x) := by
  funext i j
  have h := history g x sources i j
  unfold matched at init
  simp only [excess, init, Rat.sub_self, Rat.mul_zero] at h
  grind

def wave (before now s : V → Rat) (i : V) :=
  (1 + g.keep) * now i - g.keep * before i +
    g.gain*g.dt * (div g (grad g now) i + s i)

-- The second-order recurrence is derived from the two first-order
-- variables, with no initial scalar profile inferred from a force.
theorem reduction (x : State V) (init : matched g x) (s t : V → Rat) :
    (update g (update g x s) t).p = wave g x.p (update g x s).p t := by
  let y := update g x s
  have mid : matched g y := consistent g x [s] init
  have lag (i : V) : y.p i = g.keep * x.p i + g.gain * y.d i := rfl
  funext i
  change g.keep*y.p i + g.gain*(y.d i + g.dt * (div g y.f i + t i)) =
    wave g x.p y.p t i
  rw [show y.f = grad g y.p from mid]
  specialize lag i
  unfold wave
  grind

-- Energy proof at a single bond. Pair with the work identity from
-- the two incident sites. The formula is multiplied by 2*weight.
theorem edge_work (a tau speed2 gamma old new jump : Rat)
    (eqn : new - old = tau * (speed2*a*jump - gamma*(new+old)/2)) :
    (new*new - old*old) + tau*gamma*(new+old)^2/2 =
      tau*speed2*a*(new+old)*jump := by
  have h := congrArg (fun y => y*(new+old)) eqn
  grind

end Universe.Current
