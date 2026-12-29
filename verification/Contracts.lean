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

example [DecidableEq V] (n : 3 ≤ g.sites.length) (edges : List (V × V)) :
    (edges.map g.matched).sum ≤ (edges.length : Rat) ∧
    2 * (edges.map g.returns).sum ≤ (edges.map g.offers).sum :=
  g.channels n edges

example (m b c : Nat) (a : Rat) (pos : 0 < m) (born : 0 < b)
    (weighted : a ≤ (m : Rat)) (count : 2*c ≤ b) :
    1/4 ≤ 1/2 - a/(4*(m : Rat)) ∧ 1/3 ≤ ((b : Rat)-c)/(b+c) :=
  sampling_gains m b c a pos born weighted count

example (a b c d : Rat) (ha : 0 < a)
    (ab : a*(1/4) = b*(1/4)) (bc : b*(1/4) = c*(5/32))
    (cd : c*(1/32) = d*(1/36)) (da : d*(1/12) = a*(1/8)) : False :=
  cycle_obstruction a b c d ha ab bc cd da

example [DecidableEq V] (conn : g.Connected) (n : 4 ≤ g.sites.length) (w : V) :
    g.row w + 1 ≤ (g.nbr w).length := g.spare conn n w

example (j : Nat) (b c : Rat) (surplus : ((j+4 : Nat) : Rat) ≤ b-c)
    (ratio : 3*c ≤ 2*b) : 2 ≤ b*Clock.u (j+4) - c*Clock.u (j+3) :=
  Clock.tick_bound j b c surplus ratio

example (b c : Rat) (surplus : 2 ≤ b-c) :
    2*Clock.u 2 - 2*Clock.u 1 = 2 ∧ 2 ≤ b*Clock.u 3 - c*Clock.u 2 :=
  Clock.boundary b c surplus

example {n : Nat} (s : Clock.History n) : Clock.potential n ≤ s.net :=
  Clock.stopped s

example [DecidableEq V] :
    10*g.accepted + 14*g.directions ≤ g.births + 56*g.sites.length := g.birth_bound

example [DecidableEq V] (n : 3 ≤ g.sites.length) (dense : 4*g.sites.length ≤ g.directions) :
    10/11 ≤ (g.births : Rat)/(g.births+g.accepted) := g.split_floor n dense

example {k : Nat} (t : Turnover.Trial k) :
    ((k : Rat)+1)*((k : Rat)+2)*t.chance ≤ 2 := Turnover.bound t

example (t : Turnover.Trial 3) : t.chance ≤ 1/10 := Turnover.three t

example {j : Nat} (t : Turnover.Return j) :
    t.chance ≤ (1/2 : Rat)^j := Turnover.visit t

example {n j m : Nat} {p : Bool} (size : 3 ≤ n) (h : Ceiling.Reach n j m p) :
    2*m+4*n < 4*(j+3)+n*(n-1) ∧
    (j = n → p = true → 2*m+4*n+2 < 4*(j+3)+n*(n-1)) :=
  Ceiling.gap size h

example {n j m : Nat} {p : Bool} (size : 3 ≤ n)
    (last : j+3 = n) (complete : 2*m = n*(n-1)) : ¬ Ceiling.Reach n j m p :=
  Ceiling.obstruction size last complete

example (h : Nat → Nat → Rat) (symm : ∀ i j, h i j = h j i)
    (flat : ∀ c d, 2 ≤ c → 1 ≤ d → h (c+1) d-h c d = h (c+1) 2-h c 2)
    (i j : Nat) (hi : 2 ≤ i) (hj : 1 ≤ j) :
    h i j = Charge.site h i + Charge.site h j :=
  Charge.separate h symm flat i j hi hj

example (f : Nat → Rat) (tri bridge : Rat)
    (tree : ∀ c, 1 ≤ c → f 3+f (c+1)-f c+tri-bridge = 0)
    (cycle : f 3+f 3-f 2+tri = 0)
    (broken : f 3+f 2-f 1-bridge = 0) :
    tri = 0 ∧ bridge = 0 ∧ ∀ k, 1 ≤ k → f k = (4-(k : Rat))*f 3 :=
  Charge.unique f tri bridge tree cycle broken

example (f : Nat → Rat) (form : ∀ k, 1 ≤ k → f k = (4-(k : Rat))*f 3)
    (leaf : f 2 = 0) (k : Nat) (hk : 1 ≤ k) : f k = 0 :=
  Charge.fallback f form leaf k hk
