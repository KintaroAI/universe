import Universe

/-!
Statements reviewed independently of the proofs. A theorem weakened to
a trivial implication or given a new hypothesis must break this file.
Keep these outside the library so the verification runner can check
them against the build it just produced.
-/
open Universe

example (p : Rat) : gain p 1 = 2*p-1 := successful_gain p

variable {V : Type} (g : Graph V)

example [DecidableEq V] (v w : V) (h : v ∈ g.nbr w) :
    g.Recovers v w ↔
      ((g.nbr w).length = 2 ∧ (g.nbr v).length = 1) ∨
      ((g.nbr w).length = 3 ∧ g.common w v = 1) := by
  simpa only [Graph.eligible, decide_eq_true_eq] using g.recovery_iff h

example (conn : g.Connected) (n : 3 ≤ g.sites.length) : 0 < g.directions :=
  g.directions_pos conn n

example (conn : g.Connected) (n : 3 ≤ g.sites.length) :
    3 * g.fraction ≤ 2 := g.fraction_bound conn n

example (conn : g.Connected) (n : 3 ≤ g.sites.length) (p : Rat) (hp : p ≤ 1) :
    5*p-2 ≤ 3*(p - (1-p)*g.fraction) := by
  have bound := g.drift_bound conn n p hp
  unfold gain at bound
  grind

example (conn : g.Connected) (n : 3 ≤ g.sites.length) :
    1/6 ≤ gain (1/2) g.fraction := g.fair_gain conn n

example : prism.Connected ∧ prism.sites.length = 6 ∧
    prism.inverses = 12 ∧ prism.directions = 18 ∧ gain (1/2) prism.fraction = 1/6 :=
  sharp

example : pair.Connected ∧ pair.sites.length = 2 ∧ gain (1/2) pair.fraction = 0 :=
  pair_exception

example {t : Nat} (s : Population.Run 1 t) :
    1 + (t : Rat)/6 ≤ s.mean (fun k => k) := Population.mean_bound s

example {t : Nat} (s : Population.Run 1 t) (h : Nat) :
    ((63/64:Rat)^3)^h * s.mean (fun k => if k < h then 1 else 0) ≤ (143/144:Rat)^t :=
  Population.lower_tail s h

example {h : Nat} (s : Population.Run 1 (8*h)) :
    s.mean (fun k => if k < h then 1 else 0) ≤ (118/119:Rat)^h :=
  Population.eight_per_site s

example (s : Population.Run 1 524288) :
    s.mean (fun k => if k < 65536 then 1 else 0) ≤ (1/10:Rat)^240 :=
  Population.budget_bound s

example [DecidableEq V] (n : 3 ≤ g.sites.length) (w : V) (h : (g.nbr w).length ≠ 3) :
    g.incident w ≤ (g.nbr w).length := g.incident_other n w h

example [DecidableEq V] (n : 3 ≤ g.sites.length) (w : V) :
    3 * g.incident w ≤ 4 * (g.nbr w).length := g.incident_bound n w

example [DecidableEq V] (w : V) (q : Rat) :
    g.losses w q + 2 * g.source w q = 4 * ((g.nbr w).length : Rat) * q := g.balance w q

example [DecidableEq V] (n : 3 ≤ g.sites.length) (w : V) (q : Rat) (pos : 0 ≤ q) :
    ((g.nbr w).length : Rat) * q ≤ 3 * g.source w q ∧
    2 * ((g.nbr w).length : Rat) * q ≤ g.losses w q ∧
    3 * g.losses w q ≤ 10 * ((g.nbr w).length : Rat) * q := g.local_bounds n w q pos

example : prism.incident 0 = 4 ∧ (prism.nbr 0).length = 3 ∧
    pair.incident false = 2 ∧ (pair.nbr false).length = 1 := local_sharp
