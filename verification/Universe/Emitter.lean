import Std

/-!
V-027. Count changes in a region enclosing a fixed core.
The theorem applies even to signed balances, hence to every
feasible word. It does not establish that a word is executable.
-/
namespace Universe.Emitter

structure Counts where
  ordinary : Int
  excited : Int
  core : Int

def Counts.total (n : Counts) := n.ordinary + n.excited + n.core

inductive Event where
  | emit       -- split off an extra excited quantum
  | tag        -- excite an existing one
  | returnTag  -- remove a mark without a merger
  | release    -- emit an existing core member
  | capture    -- ordinary joins core
  | replace    -- grow a new member by splitting
  | stop       -- merge, leaving one ordinary quantum
  | persist    -- merge, leaving one excited quantum
  | ordinary (into : Int)
  | excited (into : Int)

open Event

def step (n : Counts) : Event → Counts
  | emit => {n with excited := n.excited + 1}
  | tag => {n with ordinary := n.ordinary - 1, excited := n.excited + 1}
  | returnTag => {n with ordinary := n.ordinary + 1, excited := n.excited - 1}
  | release => {n with core := n.core - 1, excited := n.excited + 1}
  | capture => {n with ordinary := n.ordinary - 1, core := n.core + 1}
  | replace => {n with core := n.core + 1}
  | stop => {n with excited := n.excited - 1}
  | persist => {n with ordinary := n.ordinary - 1}
  | ordinary k => {n with ordinary := n.ordinary + k}
  | excited k => {n with excited := n.excited + k}

def inflow : Event → Int
  | ordinary k | excited k => k
  | _ => 0

def birth : Event → Int
  | emit | replace => 1
  | _ => 0

def loss : Event → Int
  | stop | persist => 1
  | _ => 0

def visits (f : Event → Int) (xs : List Event) := (xs.map f).sum

theorem balance (n : Counts) (xs : List Event) :
    (xs.foldl step n).total + visits loss xs =
      n.total + visits birth xs + visits inflow xs := by
  induction xs generalizing n with
  | nil => simp [visits]
  | cons x xs ih =>
    have one : (step n x).total + loss x = n.total + birth x + inflow x := by
      cases x <;> simp [step, Counts.total, birth, loss, inflow] <;> omega
    specialize ih (step n x)
    simp only [List.foldl_cons, visits, List.map_cons, List.sum_cons] at *
    omega

theorem closed (n : Counts) (xs : List Event)
    (k : (xs.foldl step n).core = n.core)
    (e : (xs.foldl step n).excited = n.excited) (q : visits inflow xs = 0) :
    (xs.foldl step n).ordinary < n.ordinary ↔ visits birth xs < visits loss xs := by
  have h := balance n xs
  unfold Counts.total at h
  omega

theorem steady (n : Counts) (xs : List Event)
    (h : (xs.foldl step n).total = n.total) :
    visits inflow xs = visits loss xs - visits birth xs := by
  have := balance n xs
  omega

private theorem births_nonneg (xs : List Event) : 0 ≤ visits birth xs := by
  induction xs with
  | nil => simp [visits]
  | cons x xs ih =>
    have hx : 0 ≤ birth x := by cases x <;> simp [birth]
    simp only [visits, List.map_cons, List.sum_cons] at *
    omega

theorem one_merge (n : Counts) (xs : List Event)
    (k : (xs.foldl step n).core = n.core)
    (e : (xs.foldl step n).excited = n.excited)
    (q : visits inflow xs = 0)
    (unit : visits loss xs = 1) (sink : (xs.foldl step n).ordinary < n.ordinary) :
    visits birth xs = 0 := by
  have := (closed n xs k e q).mp sink
  have := births_nonneg xs
  omega

end Universe.Emitter
