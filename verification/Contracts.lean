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

example [DecidableEq V] :
    6*g.distinctDeaths + 7*g.directions ≤ g.distinctBirths + 28*g.sites.length :=
  g.distinct_bound

example [DecidableEq V] (n : 3 ≤ g.sites.length) (h : 4*g.sites.length ≤ g.directions) :
    6/7 ≤ (g.distinctBirths : Rat)/(g.distinctBirths+g.distinctDeaths) :=
  g.distinct_floor n h

example [DecidableEq V] : 5*g.distinctDeaths ≤ 2*g.distinctBirths :=
  g.distinct_ratio

example (k : Nat) (p b a : Rat)
    (hp : (if k = 0 then 1 else if k = 1 then 4/5 else 5/7) ≤ p)
    (hq : p ≤ 1)
    (hb : (if k = 0 then 1/3 else 5/7) ≤ b)
    (ha : (if k ≤ 1 then 1/3 else 5/7) ≤ a) :
    TwoSteps.minUp k ≤ p*b ∧ (1-p)*(1-a) ≤ TwoSteps.maxDown k :=
  TwoSteps.block_probs k p b a hp hq hb ha

example {k t : Nat} (s : TwoSteps.Run k t) :
    (TwoSteps.sites k : Rat) + 2*(t : Rat)/3 ≤ s.mean (fun n => n) :=
  TwoSteps.mean_bound s

example {k t : Nat} (s : TwoSteps.Run k t) (h : Nat) :
    (4/5:Rat)^h * s.mean (fun n => if n < h then 1 else 0) ≤
    (4/5:Rat)^(TwoSteps.sites k) * (22/25:Rat)^t :=
  TwoSteps.tail s h

example {h : Nat} (s : TwoSteps.Run 0 (4*h)) :
    s.mean (fun n => if n < h then 1 else 0) ≤ (3/4:Rat)^h := TwoSteps.budget s

example [DecidableEq V] (conn : g.Connected) (death : 0 < g.distinctDeaths) :
    453*g.distinctDeaths + 536*g.directions ≤ 74*g.distinctBirths + 2144*g.sites.length :=
  g.distinct_connected_bound conn death

example [DecidableEq V] (conn : g.Connected) (n : 3 ≤ g.sites.length)
    (dense : 4*g.sites.length ≤ g.directions) :
    453/527 ≤ (g.distinctBirths : Rat)/(g.distinctBirths+g.distinctDeaths) :=
  g.distinct_connected_floor conn n dense

example : ∃ h : Graph (Fin 10), h.Connected ∧ h.sites.length = 10 ∧ h.directions = 40 ∧
    h.distinctBirths = 91 ∧ h.distinctDeaths = 10 ∧
    (h.distinctBirths : Rat)/(h.distinctBirths+h.distinctDeaths) < 10/11 :=
  Graph.distinct_counterexample

example : ∃ h : Graph (Fin 138), h.Connected ∧ h.sites.length = 138 ∧ h.directions = 552 ∧
    h.distinctBirths = 1359 ∧ h.distinctDeaths = 222 ∧
    (h.distinctBirths : Rat)/(h.distinctBirths+h.distinctDeaths) = 453/527 :=
  Graph.distinct_connected_sharp

open Universe.Descendants in
example (single multiple loss daughter intact erased : Nat)
    (touch : 1 ≤ single + multiple)
    (kill : single = 1 → multiple = 0 → 2 ≤ loss)
    (children : daughter ≤ 2)
    (birth : intact ≤ if single = 1 ∧ multiple = 0 then 2 else 0)
    (death : single + multiple ≠ 2 → erased = 0)
    (pair : single = 2 → multiple = 0 → daughter + erased ≤ 4)
    (other : erased ≤ 7)
    (special : single = 0 → multiple = 1 → daughter + intact + erased = 0) :
    let old := if single = 0 ∧ multiple = 1 then 11 else 10
    60 + daughter + intact + erased + 6 ≤
      old * (3 + 2*single + 3*multiple + loss) :=
  Descendants.census single multiple loss daughter intact erased touch kill children birth death pair other special

open Universe.Descendants in
example (before afterSum tickSum count votes : Rat)
    (drift : afterSum + 6*count ≤ votes*before)
    (tick : tickSum ≤ 21*count) :
    (afterSum-tickSum)+(9/7)*tickSum ≤ votes*before :=
  Descendants.clock before afterSum tickSum count votes drift tick

open Universe.Descendants in
example (before afterSum bornSum votes : Rat)
    (drift : afterSum + 6 ≤ votes*before)
    (born : bornSum ≤ 3*21) :
    (afterSum-bornSum)+(23/21)*bornSum ≤ votes*before :=
  Descendants.depth before afterSum bornSum votes drift born

open Universe.Descendants in
example {price w : Rat} (t : Test price w) : price*t.chance ≤ w :=
  Descendants.spend t

open Universe.Descendants in
example {w : Rat} (j : Nat) (hw : w ≤ 11) (t : Test (10*(9/7)^j) w) :
    t.chance ≤ (11/10)*(7/9)^j :=
  Descendants.ticks j hw t

open Universe.Descendants in
example {w : Rat} (g : Nat) (hw : w ≤ 11) (t : Test (10*(23/21)^g) w) :
    t.chance ≤ (11/10)*(21/23)^g :=
  Descendants.generations g hw t

open Universe.Descendants in
example (b c : Rat) (total : b+c = 1) (bias : 5*c ≤ 2*b) :
    b*(2/5)^2+c ≤ 2/5 :=
  Descendants.boundary b c total bias

open Universe.Unbounded in
example (L i : Nat) :
    weight L (i+1) - weight L i = harmonic L - harmonic i ∧
    weight L i - i*(harmonic L - harmonic i) = i :=
  Unbounded.discount L i

open Universe.Unbounded in
example (a i Q R : Rat) (lo : 0 ≤ a) (hi : a ≤ i)
    (tall : a*i ≤ Q) (all : R ≤ Q+(i-a)*i) : a*R ≤ i*Q :=
  Unbounded.charge a i Q R lo hi tall all

open Universe.Unbounded in
example (z b s d a ds born died : Rat)
    (nz : 0 < z) (dh : 1 ≤ d) (births : b ≤ z) (degrees : s ≤ 4*b)
    (gain : ds ≤ 10*z+8*a)
    (up : born ≤ 9*d*b-a) (down : died ≤ 2*d*s) :
    ds + 8*(born+died) ≤ 146*d*z :=
  Unbounded.drift z b s d a ds born died nz dh births degrees gain up down

open Universe.Unbounded in
example {p u v : Rat} (sample : Observation p u v) (pos : 0 < u) :
    p*p*(1/u) ≤ v :=
  Unbounded.cauchy sample pos

open Universe.Unbounded in
example {p d cost j : Rat} (t : Pairs p d cost) (cap : cost ≤ j) :
    p^2*d ≤ j :=
  Unbounded.waiting t cap

open Universe.Faces in
example (c : Nat) (common : Bool) (legal : common = true → 0 < c) :
    1 + common.toNat = c+1 ↔ c = 0 ∨ (c = 1 ∧ common = true) :=
  Faces.keep c common legal

open Universe.Faces in
example (n b c : Nat) (size : 3 ≤ n) (two : c+2 ≤ b)
    (extra : c+2 ≤ n+(b-c)) : 2*c ≤ n*(b-c) :=
  Faces.surplus n b c size two extra

open Universe.Faces in
example (n : Nat) (p : Rat)
    (rule : if n = 2 then p = 1/3 else 1/2 ≤ p) (size : 2 ≤ n) :
    Faces.V n+1 ≤ p*Faces.V (n+1)+(1-p)*Faces.V (n-1) :=
  Faces.step n p rule size

open Universe.Faces in
example {h n : Nat} (s : Trial h n) : s.mean + Faces.V n ≤ Faces.V h :=
  Faces.elapsed s

open Universe.Faces in
example (b c n : Rat) (bias : 2*c ≤ n*(b-c)) :
    b*n*(n+1)+c*(n+1)*(n+2) ≤ (b+c)*n*(n+2) :=
  Faces.returning b c n bias

open Universe.Strip in
example (j d n q s ny qy sy nn qn sn : Rat)
    (nonneg : 0 ≤ j) (hd : 0 ≤ d)
    (gain : d*(1+qy) ≤ d*ny+(1-d)*nn-n)
    (cost : d*ny+(1-d)*nn-n ≤ d*(sy+2))
    (raiseQ : 2*d/5 ≤ d*qy+(1-d)*qn-q)
    (raiseS : d*sy+(1-d)*sn-s ≤ 2*d) :
    low n q (j+1) ≤ d*low ny qy j+(1-d)*low nn qn (j+1) ∧
    d*high ny sy j+(1-d)*high nn sn (j+1) ≤ high n s (j+1) :=
  Strip.next j d n q s ny qy sy nn qn sn nonneg hd gain cost raiseQ raiseS

open Universe.Strip in
example {j : Nat} {n q s : Rat} (t : Study j n q s) :
    low n q j ≤ t.mean (fun a b _ k => low a b k) ∧
    t.mean (fun a _ c k => high a c k) ≤ high n s j :=
  Strip.finite t

open Universe.Strip in
example (n s t d newN newS : Rat)
    (remain : d ≤ t) (growth : newN-n ≤ (s+2)*d)
    (runs : newS-s ≤ 2*d) :
    newN+(newS+2)*(t-d)+(t-d)^2+d^2 ≤ n+(s+2)*t+t^2 :=
  Strip.exposure n s t d newN newS remain growth runs

open Universe.Core in
example (next : Rat) (cap : next ≤ 1/rho) :
    rho+next+2*u ≤ 4 ∧ rho+2 ≤ 3*u ∧ rho ≤ u :=
  Core.end_step next cap

open Universe.Core in
example (r v : Rat) (pos : 0 < r)
    (one : r+1/r+2*v ≤ 4) (many : r+2 ≤ 3*v) : rho ≤ r :=
  Core.optimal r v pos one many

open Universe.Core in
example (l r : Nat) (a b : Rat) (left : a ≤ 1) (right : b ≤ 1)
    (t : Descendants.Test 1 (a*rho^l+b*rho^r)) :
    t.chance ≤ (3/5:Rat)^l+(3/5:Rat)^r :=
  Core.risk l r a b left right t

open Universe.Core in
example (k : Rat) : k*(k+1)+(k-1)*(k-1) = (2*k-1)*k+1 :=
  Core.run_length k

open Universe.Relay in
example (c : Rat) (rate : c ≤ 1/32) :
    r^5 + 1/r^5 + 2*r + c ≤ 4 ∧
    r^4 + 2/r + c ≤ 3 ∧ (2:Rat)*r^10 ≥ 1 :=
  Relay.ends c rate

open Universe.Relay in
example (y z w : Rat) (Y : 1 ≤ y) (Z : 1 ≤ z) (W : w = y+z) :
    y^2*(w^2/2+(2*z-1/2)*w+1) ≤ w^2*(w^2-1) :=
  Relay.discount y z w Y Z W

open Universe.Relay in
example (a k : Rat) (K : 0 ≤ k) :
    (6*a*k-k*(a+k))*(a+k) ≤ 9*a^2*k :=
  Relay.initial a k K

open Universe.Relay in
example (a b x y : Rat) (A : 0 ≤ a) (B : 0 ≤ b)
    (X : x ≤ r^200) (Y : y ≤ (5/6)^100) :
    a*x+2*b*y ≤ (a+b)/2 :=
  Relay.decay a b x y A B X Y

open Universe.Relay in
example (p : Rat) (risk : p ≤ 4*(r^199+7681*(5/6)^100)) :
    p < 1/1000 :=
  Relay.example_bound p risk

section ReturnChecks
open Universe.Return
variable {X : Type} {g : Graph X} {a : X → X → Bool}
variable {h v : X} {b c : Bool} {n : Nat} {d : X → Nat} {p : X → Bool}

example (f : X → Bool) (r : Route g a h b v c n) :
    Route g (gauge a f) h (b ^^ f h) v (c ^^ f v) n :=
  Return.transform f r

example (sym : Return.Symmetric g a) (t : Return.Tree g a h d p) (k : Nat) :
    (∃ m, m ≤ k ∧ Route g a h false h true m) ↔
    (∃ x y, y ∈ g.nbr x ∧ (p x ^^ a x y) ≠ p y ∧ d x + 1 + d y ≤ k) :=
  Return.certificate sym t k

end ReturnChecks

section PartChecks
open Universe.Parts
variable {X : Type}

example [DecidableEq X] (g : Graph X) (h : X) (f : X → Bool) :
    EvenFaces g (star h f) ↔ Compatible g h f :=
  Parts.valid g h f

example [DecidableEq X] (g : Graph X) (h : X) (f : X → Bool) :
    Cut g (star h f) ↔ Extension g h f :=
  Parts.trivial g h f

example (g : Graph X) (h : X) (f : X → Bool) :
    Extension g h f ↔ ∀ x y, x ∈ g.nbr h → y ∈ g.nbr h →
      Parts.Path g (fun u => u ≠ h) x y → f x = f y :=
  Parts.extend g h f

example [DecidableEq X] (g : Graph X) (h : X) :
    (∃ f, EvenFaces g (star h f) ∧ ¬ Cut g (star h f)) ↔
    (∃ x y, x ∈ g.nbr h ∧ y ∈ g.nbr h ∧ Parts.Path g (fun u => u ≠ h) x y ∧
      ¬ Parts.Path g (fun u => u ∈ g.nbr h) x y) :=
  Parts.witness g h

end PartChecks

open Universe.Perimeter in
example (k f s t : Rat)
    (state : (4 ≤ k ∧ t = -2*k ∧ f = 0 ∧ s = 0) ∨
      (s+1 ≤ f ∧ t ≤ 2)) :
    4/5 ≤ f-s-t/10 :=
  Perimeter.exposure k f s t state

open Universe.Perimeter in
example (k f s h a : Rat)
    (shorten : 0 ≤ s ∧ s ≤ k) (fatal : 0 ≤ h)
    (small : 0 ≤ a ∧ a ≤ 1/2) (large : (k-2)*a ≤ 6)
    (charges : s ≤ 2*(f-s) ∨ 7 ≤ f-s+3*h ∨
      (6 ≤ f-s ∧ s ≤ k-2)) :
    s*(1+a) ≤ f+3*h :=
  Perimeter.return_price k f s h a shorten fatal small large charges

open Universe.Perimeter in
example (k d next pivot : Rat) (recurrence : (k+5)*next = (k-1)*d) :
    wide k d - wide (k+1) next = d ∧
    near d pivot - near (2*d/3) pivot = d ∧
    wide 14 d = near d d :=
  Perimeter.increments k d next pivot recurrence

open Universe.Perimeter in
example (up down before shorter longer : Rat)
    (drift : up*longer+down*shorter ≤ (up+down)*before) :
    down*(shorter-before) ≤ up*(before-longer) :=
  Perimeter.necessary up down before shorter longer drift

open Universe.Perimeter in
example (head tail extra rest c : Rat)
    (pos : 0 ≤ head ∧ 0 ≤ tail)
    (past : extra ≤ c*head) (future : c*tail ≤ rest) :
    tail*(extra+rest) ≤ rest*(head+tail) :=
  Perimeter.compare head tail extra rest c pos past future

example (low now : Rat) (t : Descendants.Test low now) :
    low*t.chance ≤ now := Perimeter.risk low now t

open Universe.Alarm in
example (a b c m hot cold other : Rat)
    (gain : 0 ≤ a) (balance : a ≤ b) (count : 0 ≤ c ∧ c ≤ 16*m^2)
    (one : hot ≤ 1/3) (two : cold ≤ -1/3) (rest : other ≤ 2) :
    (a*hot+b*cold+c*other)/4 ≤ 8*m^2 :=
  Alarm.rates a b c m hot cold other gain balance count one two rest

open Universe.Alarm in
example (a b c m p : Rat) (size : 1024 ≤ m) (sites : 1 ≤ p)
    (events : a+b+c = m*p) (bound : b ≤ p*m/64+3*p+c) :
    3*p*m/4 ≤ a-2*b+4*c :=
  Alarm.closure a b c m p size sites events bound

open Universe.Alarm in
example (r p m : Rat) (alarm : 3*p*m/4 ≤ r) :
    8*m*p/1024-r/16 ≤ -5*p*m/128 :=
  Alarm.cost r p m alarm

open Universe.Alarm in
example (k e z rebate : Rat) (size : 0 ≤ k)
    (count : 0 ≤ e) (base : 1 ≤ z) :
    (-25*e+400*k+4*(2*e+k))*(4*z)+2*(8*e+4*k)-rebate ≤
      (-13*e+406*k)*(4*z)-rebate :=
  Alarm.discount k e z rebate size count base

open Universe.Alarm in
example (k e z : Rat) (size : 0 ≤ k)
    (base : 100 ≤ z) (many : k*z ≤ e) :
    -13*e+406*k ≤ -(k*z) :=
  Alarm.large k e z size base many

open Universe.Alarm in
example (k e r z : Rat) (size : 0 ≤ k) (count : 0 ≤ e)
    (base : 100 ≤ z) (few : e ≤ k*z) (big : k*z^3 ≤ r) :
    (-13*e+406*k)*(4*z)-(r-e) ≤ -(k*z)*(4*z) :=
  Alarm.remote k e r z size count base few big

open Universe.Lifetime in
example (a b c : Rat) (one : a ≤ 1/1000000000)
    (two : b ≤ 1/1000000) (three : c ≤ 1/1000) :
    64*(6*a+3*b+c) ≤ 1/14 :=
  Lifetime.fraction a b c one two three

open Universe.Lifetime in
example (k bad groups : Rat) (large : 84 ≤ k)
    (defects : bad ≤ k/14) (blocks : k/3-1-bad ≤ groups) : k/4 ≤ groups :=
  Lifetime.packing k bad groups large defects blocks

open Universe.Lifetime in
example (m a x : Rat) (size : 10^12 ≤ m)
    (alarms : m*a ≤ 16) (clocks : 10 ≤ x) :
    a + 100/m + 1/x ≤ 1/2 :=
  Lifetime.window m a x size alarms clocks

open Universe.Lifetime in
example (k : Rat) (h : 15 ≤ k) :
    k+3 ≤ (4/5)*(2*k-1) ∧ (4/5:Rat)^5 < 1/2 :=
  Lifetime.ratio k h

open Universe.Lifetime in
example (low escape : Rat) (lo : low ≤ 1/2)
    (partial_hit : escape ≤ (1-low)/2) :
    low + escape ≤ 3/4 :=
  Lifetime.repeat_bound low escape lo partial_hit

open Universe.Lifetime in
example (k cost next pay : Rat) (big : 20004 ≤ k)
    (one : cost ≤ (5/4)*(2*k)+10002)
    (later : next ≤ 12*k) (expected : pay ≤ cost + (3/4)*next) :
    pay ≤ 12*k :=
  Lifetime.renewal k cost next pay big one later expected

open Universe.Footprint in
example (s a b c inside outside f : Nat)
    (incidences : b+2*c ≤ s) (unpaired : 2*s+a ≤ 2*f)
    (vertices : inside+b ≤ s+a) (boundary : outside ≤ 2*(b+c)) :
    inside+outside ≤ 2*f ∧ s ≤ f :=
  Footprint.charges s a b c inside outside f incidences unpaired vertices boundary

open Universe.Footprint in
example (f h p : Rat) (coverage : 1 ≤ f)
    (charge : h ≤ 2*f) (floor : 1 ≤ p) :
    2 ≤ f*(3*p-p)+h*(1-p) :=
  Footprint.gain f h p coverage charge floor

open Universe.Footprint in
example (k p : Rat) (size : 4 ≤ k) (score : 1 ≤ p) :
    8 ≤ 2*k*(2*p-p) :=
  Footprint.bare k p size score

open Universe.Footprint in
example (cap before afterSum next z credit : Rat)
    (growth : z*before + 2 ≤ afterSum) (votes : 0 < z)
    (average : next*z = afterSum) (unit : credit*z = 1) :
    2*credit + (cap-next) ≤ cap-before :=
  Footprint.price cap before afterSum next z credit growth votes average unit

open Universe.Footprint in
example (w : Rat) (t : Trial w) : 2*t.expected ≤ w :=
  Footprint.ticks w t

open Universe.Reselect in
example (m n q x : Rat) (left : 0 < n) (reduced : n ≤ m)
    (inverse : q*n = m) (drop : x*m = m-n) (nonnegative : 0 ≤ x) :
    1+x ≤ q :=
  Reselect.ratio m n q x left reduced inverse drop nonnegative

open Universe.Reselect in
example (q x : Rat) (c : Nat) (nonnegative : 0 ≤ x)
    (factor : 1+x ≤ q) : 1+(c:Rat)*x ≤ q^c :=
  Reselect.power q x c nonnegative factor

open Universe.Reselect in
example (x c p r : Rat) (full : x ≤ 1) (pos : 0 ≤ c)
    (budget : (c+1)*p ≤ r) (one : 0 ≤ p) :
    c*x*p ≤ r-p :=
  Reselect.jump x c p r full pos budget one

open Universe.Reselect in
example (drop cost h c : Rat) (births : 2 ≤ drop)
    (deaths : cost ≤ 2*h) (exponent : h+1 ≤ c) (sites : 0 ≤ h) :
    2 ≤ c*drop-cost :=
  Reselect.gain drop cost h c births deaths exponent sites

open Universe.Reselect in
example (p z endSum : Rat) (floor : 1/2 ≤ p)
    (relative : (z+2)*p ≤ endSum) : z*p+1 ≤ endSum :=
  Reselect.average p z endSum floor relative

section BallContracts
open Universe.Ball Universe.Return
variable {V : Type} {g : Graph V} {a : V → V → Bool}
variable {d : V → Nat} {p : V → Bool} {h : V}

example (sym : Symmetric g a) (t : Tree g a h d p) (r : Nat) :
    (∃ x m, Inside g a d r x false x true m) ↔
    (∃ m, m ≤ 2*r+1 ∧ Route g a h false h true m) :=
  Ball.read sym t r

example (sym : Symmetric g a) (root : V) (n : Nat) :
    Route g a root false root true n ↔
    (∃ u v j k, v ∈ g.nbr u ∧ a u v = true ∧
      Route g a u false root false j ∧ Route g a v false root false k ∧
      n = j+1+k) :=
  Ball.ends sym root n

end BallContracts

open Universe.Weights in
example (k f : Rat) (degree : 3 ≤ k) (charge : 2*(k-2) ≤ k*f) :
    2/3 ≤ f :=
  Weights.opportunity k f degree charge

open Universe.Weights in
example (a b c : Rat) (enough : 2/3 ≤ a) (cap : 0 ≤ b)
    (exponent : c = 3*b+1) : a ≤ c*a-2*b :=
  Weights.price a b c enough cap exponent

open Universe.Weights in
example (a b n w : Rat) (enough : 2/3 ≤ a) (cap : 0 ≤ b)
    (number : 1 ≤ n) (charge : w ≤ n*a+2*b*(n+1)) :
    w ≤ (n+(n+1)*3*b)*a :=
  Weights.changed a b n w enough cap number charge

open Universe.Weights in
example (a p w q gain : Rat) (rate : 0 ≤ a) (floor : 1/2 ≤ p)
    (pos : 1 ≤ q) (cover : w ≤ q*a) (drift : a*p ≤ gain) :
    w ≤ 2*q*gain :=
  Weights.budget a p w q gain rate floor pos cover drift

open Universe.Weights in
example (a b c d : Nat) (closed : 3*a+4*c = 3*b+4*d)
    (size : a+b+c+d ≤ 5) : a=b ∧ c=d :=
  Weights.interior a b c d closed size

section Emission
open Universe.Emitter

example (n : Counts) (xs : List Event) :
    (xs.foldl step n).total + visits loss xs =
      n.total + visits birth xs + visits inflow xs :=
  Emitter.balance n xs

example (n : Counts) (xs : List Event)
    (k : (xs.foldl step n).core = n.core)
    (e : (xs.foldl step n).excited = n.excited) (q : visits inflow xs = 0) :
    (xs.foldl step n).ordinary < n.ordinary ↔ visits birth xs < visits loss xs :=
  Emitter.closed n xs k e q

example (n : Counts) (xs : List Event)
    (h : (xs.foldl step n).total = n.total) :
    visits inflow xs = visits loss xs - visits birth xs :=
  Emitter.steady n xs h

example (n : Counts) (xs : List Event)
    (k : (xs.foldl step n).core = n.core)
    (e : (xs.foldl step n).excited = n.excited)
    (q : visits inflow xs = 0)
    (unit : visits loss xs = 1) (sink : (xs.foldl step n).ordinary < n.ordinary) :
    visits birth xs = 0 :=
  Emitter.one_merge n xs k e q unit sink

end Emission

section Radial
open Universe.Radial

example (h u v w : Rat) (scale : 1 ≤ h) (nonneg : 0 ≤ v)
    (first : h*v ≤ u) (second : v ≤ h*h*w) :
    h*h*h*h*(v*v-w*w) ≤ (h*h+1)*(u*u-v*v) :=
  drops h u v w scale nonneg first second

example (h m x y z k : Rat) (scale : 3 ≤ 2*h)
    (outer : m ≤ 2*z) (work : 2*z+2*m ≤ 3*y)
    (inner : 2*h*y ≤ 3*x) (slope : x ≤ k) :
    2*h*m ≤ 3*k :=
  spread h m x y z k scale outer work inner slope

example (h b k e : Rat) (strength : 0 ≤ b)
    (lo : 2*h*(1-e) ≤ 3*k) (hi : b*k ≤ 1+e) :
    2*h*b-3 ≤ (2*h*b+3)*e :=
  calibration h b k e strength lo hi

example (q change b e : Rat) (pos : 0 < b)
    (weak : 1-e ≤ q*(2*q-change)) (strong : b*q*(2*(b*q)-b*change) ≤ b*(1+e)) :
    b-1 ≤ (b+1)*e :=
  mass_error q change b e pos weak strong

end Radial

section CurrentProofs
open Universe.Current
variable {X : Type} (g : MapData X) (x : Current.State X)

example (s : X → Rat) (i j : X) :
    excess g (update g x s) i j = g.keep * excess g x i j :=
  difference g x s i j

example (sources : List (X → Rat)) (i j : X) :
    excess g (sources.foldl (update g) x) i j =
      g.keep ^ sources.length * excess g x i j :=
  history g x sources i j

example (sources : List (X → Rat)) (init : matched g x) :
    matched g (sources.foldl (update g) x) :=
  consistent g x sources init

example (init : matched g x) (s t : X → Rat) :
    (update g (update g x s) t).p = wave g x.p (update g x s).p t :=
  reduction g x init s t

example (a tau speed2 gamma old new jump : Rat)
    (eqn : new - old = tau * (speed2*a*jump - gamma*(new+old)/2)) :
    (new*new - old*old) + tau*gamma*(new+old)^2/2 =
      tau*speed2*a*(new+old)*jump :=
  edge_work a tau speed2 gamma old new jump eqn

end CurrentProofs

section StoppedProofs
open Universe.Stopped
variable {X : Type} (g : Current.MapData X) (wall : X → Prop)
variable (h : Grounded g wall)

include h in
example (p : X → Rat) (vanish : ∀ i, wall i → p i = 0)
    (harmonic : ∀ i, ¬wall i → Current.div g (Current.grad g p) i = 0)
    (i : X) : p i ≤ 0 :=
  nonpositive g wall h p vanish harmonic i

include h in
example (s p q : X → Rat) (a : field g wall s p) (b : field g wall s q) :
    p = q :=
  Stopped.unique g wall h s p q a b

example (s b p u : X → Rat) (start : field g wall s p)
    (visits : balance g wall s b u) :
    field g wall b (fun i => p i - u i) :=
  terminal_field g wall s b p u start visits

include h in
example (s b p q u : X → Rat)
    (start : field g wall s p) (dest : field g wall b q)
    (visits : balance g wall s b u) (i : X) :
    p i - q i = u i :=
  Stopped.difference g wall h s b p q u start dest visits i

end StoppedProofs

section DirectionProofs
open Universe.Direction
variable {E X : Type} (go : E → X → X) (xs : List E) (w : E → Rat)
variable (h : commute go) (u v : X → Rat) (d e : E → Rat)

include h in
example (ys : List E) (v : E → Rat) (f : X → Rat) (x : X) :
    act go xs w (act go ys v f) x = act go ys v (act go xs w f) x :=
  switch go xs w h ys v f x

include h in
example (hu : coord go u d) (src : X → Rat) (atZero : ∀ x, u x * src x = 0)
    (n : Nat) (x : X) :
    ((n:Rat)+1) * moment go xs w d (iterate go xs w src n) x =
      -(u x * iterate go xs w src (n+1) x) :=
  radial go xs w h u d hu src atZero n x

include h in
example (hu : coord go u d) (hv : coord go v e)
    (src : X → Rat) (a : ∀ x, u x * src x = 0) (b : ∀ x, v x * src x = 0)
    (terms : List (Nat × Rat)) (x : X) :
    v x * moment go xs w d (poly go xs w src terms) x =
    u x * moment go xs w e (poly go xs w src terms) x :=
  direction go xs w h u v d e hu hv src a b terms x

end DirectionProofs

section ForceProofs
open Universe.Reciprocity

example (x u v : Rat) (pos : 0 < x) :
    (x*v = x*u) ↔ (u = v) :=
  universal x u v pos

example {I : Type} (act pass : I → Rat) (i : I) (pos : 0 < act i) :
    (∀ j, pass j * act i = pass i * act j) ↔
    (∀ j l, pass j * act l = pass l * act j) :=
  reference act pass i pos

example (x y u v p a h : Rat)
    (nz : 0 < (x+y)*(u+v))
    (pass : p*(x+y) = 2*(x-y)) (act : a*(u+v) = 2*(u-v))
    (pair : h*(x*v+y*u) = 2*(x*v-y*u)) :
    h*(4-p*a) = 4*(p-a) :=
  contrast x y u v p a h nz pass act pair

example (M N q k : Rat) (pos : 0 < k)
    (left : q = k*M) (right : q = k*N) : M = N :=
  equal_counts M N q k pos left right

end ForceProofs

section DelayProofs
open Universe.Arrival

example (es : List Event) :
    (es.map seen).sum = (es.map size).sum :=
  total es

example (es : List Event) (h : ∀ e ∈ es, 0 < e.w)
    (silent : (es.map seen).sum = 0) :
    ∀ e ∈ es, e.t = 0 ∧ e.x = 0 ∧ e.y = 0 ∧ e.z = 0 :=
  point es h silent

end DelayProofs

section WaitingProofs
open Universe.Waiting

example {V : Type} (H : Profile V → Profile V) (h z b : Rat) (d p : Profile V)
    (linear : ∀ (u : Profile V) (c : Rat) (i : V),
      H (fun j => u j + c * d j) i = H u i + c * H d i)
    (column : ∀ i, H d i = (2-z)*d i + z*p i) (scale : h = z*b)
    (D W : Nat → Rat) (delay : D 0 = 0 ∧ D 1 = 0)
    (timing : ∀ n, z*W n = D (n+2) + (z-2)*D (n+1) + D n)
    (s t u v : Nat → Profile V)
    (src : ∀ n i, s n i - t n i = W n * d i - D (n+1) * p i)
    (hold : evolve H h s u) (move : evolve H h t v)
    (u0 : quiet u) (v0 : quiet v) :
    ∀ n i, u n i = v n i + b*D n*d i :=
  localize H h z b d p linear column scale D W delay timing s t u v src hold move u0 v0

example (z a b : Rat) (unit : a+b = 1)
    (left : (z-2)*a+b ≥ 0) (right : (z-2)*b+a ≥ 0) :
    1 ≤ z :=
  adjacent z a b unit left right

end WaitingProofs

section ResonanceProofs
open Universe.Sheet Lean.Grind
variable {R : Type} [CommRing R] (d : Domain R)
variable {s t : R → Prop} (hs : abundant s) (ht : abundant t)
variable {D C : Surface R} (dd : separate D) (cc : separate C) (nz : D 1 1 ≠ 0)
variable {ps : List (Surface R)} (hp : ∀ p ∈ ps, separate p)

example {f g : R → R} (a : poly f) (b : poly g) :
    poly (fun x => f x + g x) :=
  plus a b

example {f g : R → R} (a : poly f) (b : poly g) :
    poly (fun x => f x * g x) :=
  Sheet.times a b

include d hs in
example {f : R → R} (h : poly f) (z : ∀ x, s x → f x = 0) :
    ∀ x, f x = 0 :=
  Sheet.identity d hs h z

include d hs ht in
example {p : Surface R} (h : separate p)
    (z : ∀ x y, s x → t y → p x y = 0) :
    ∀ x y, p x y = 0 :=
  Sheet.plane d hs ht h z

include d dd cc nz hp in
example :
    ∃ L A B : Surface R, separate L ∧ separate A ∧ separate B ∧ L 1 1 ≠ 0 ∧
      ∀ x y z, root D C x y z →
        L x y * value x y z ps = A x y + z * B x y :=
  Sheet.reduce d dd cc nz hp

include d hs ht dd cc nz hp in
example (origin : root D C 1 1 1)
    (cancel : ∀ x y, s x → t y → two D C ps x y) :
    value 1 1 1 ps = 0 :=
  obstruction d hs ht dd cc nz origin hp cancel

end ResonanceProofs

section WidthProofs
open Universe.Width

example (xs : List Sample) (d : Rat)
    (hyp : ∀ a ∈ xs, 0 ≤ a.w ∧ d ≤ a.r2) :
    d * mass xs ≤ moment xs :=
  sector xs d hyp

example (even odd : List Sample)
    (unit : mass even + mass odd = 1)
    (edge : mass even - mass odd = 0)
    (second : moment even - moment odd = 0)
    (sites : ∀ a ∈ odd, 0 ≤ a.w ∧ 1 ≤ a.r2) :
    1 ≤ moment even + moment odd :=
  parity even odd unit edge second sites

example (me mo se so : Rat)
    (unit : me + mo = 1) (edge : me - mo = 0)
    (second : se - so = 0) (lower : mo ≤ so) : 1 ≤ se + so :=
  aggregates me mo se so unit edge second lower

end WidthProofs

section ScaleProofs
open Universe.Shell

example (a b s t : Rat) (pa : 0 < a) (pb : 0 < b)
    (space : s*b*b = a*b*b*b) (time : t*a*a = a*b*b*b) :
    s = a*b ∧ t*a = b*b*b :=
  scales a b s t pa pb space time

example (a b t : Rat) (pa : 0 < a) (pb : 0 < b)
    (space : b*b = a*b*b*b) (time : t*a*a = a*b*b*b) :
    a*b = 1 ∧ t = b*b*b*b :=
  unchangedSpace a b t pa pb space time

example (a b s : Rat) (pa : 0 < a) (pb : 0 < b)
    (space : s*b*b = a*b*b*b) (time : s*a*a = a*b*b*b) :
    a = b :=
  sameSpeed a b s pa pb space time

example (a b : Rat) (pa : 0 < a) (pb : 0 < b)
    (space : b*b = a*b*b*b) (time : a*a = a*b*b*b) :
    a = 1 ∧ b = 1 :=
  fixed a b pa pb space time

end ScaleProofs

section LocalInventoryProofs
open Universe.Ledger

example (f df s t : Rat)
    (space : 2*df = s*f) (time : 2*(t-s)*f + 2*df = t*f) :
    (t-s)*f = 0 :=
  matchSlope f df s t space time

example (f df s t : Rat) (nz : f ≠ 0)
    (space : 2*df = s*f) (time : 2*(t-s)*f + 2*df = t*f) :
    t = s :=
  equalSlope f df s t nz space time

example (f df g : Rat) (nz : f ≠ 0)
    (space : 2*df = (g-1)*f)
    (time : 2*(3*g+1-(g-1))*f + 2*df = (3*g+1)*f) :
    g = -1 :=
  conformal f df g nz space time

example (b : Rat) :
    (∀ v w : Rat, 0 ≤ v → 0 ≤ w → 0 ≤ cost b v w) ↔
    -2 ≤ b ∧ b ≤ 0 :=
  allowed b

example (b v : Rat) : cost b v v = 2*v :=
  equalPowers b v

end LocalInventoryProofs

section LoopProofs
open Universe.Loop

example (a b r z e : Rat)
    (balance : b = a*z*z) (energy : r*e = a*r*r + b) :
    r*(e - 2*a*z) = a*(r-z)*(r-z) :=
  minimum a b r z e balance energy

example (a b r z e : Rat) (tension : 0 < a) (radius : 0 < r)
    (balance : b = a*z*z) (energy : r*e = a*r*r + b) :
    2*a*z ≤ e :=
  minimumBound a b r z e tension radius balance energy

example (t w p e j v : Rat) (energy : e*e = p*p + (t+w)*(t+w))
    (source : e*j = 2*(p*p + w*(t+w)))
    (motion : e*v = p*p - (t-w)*(t+w))
    (pos : 0 < e) : j = e+v :=
  virial t w p e j v energy source motion pos

example (xs : List (Rat × Rat × Rat)) (e : Rat)
    (hyp : ∀ p ∈ xs, p.1 = e + p.2.2 - p.2.1) :
    (xs.map (fun p => p.1)).sum =
      (xs.map (fun _ => e)).sum + (xs.map (fun p => p.2.2)).sum -
        (xs.map (fun p => p.2.1)).sum :=
  integrated xs e hyp

example (t w : Rat) (balance : t = w) : 2*w = t+w :=
  balanced t w balance

end LoopProofs

section CrossingProofs
open Universe.Crossings

example (xs : List α) (f g : α → Rat) :
    total (fun x => f x + g x) xs = total f xs + total g xs :=
  Crossings.add xs f g

example (xs : List α) (f : α → Rat) (c : Rat) :
    total (fun x => c * f x) xs = c * total f xs :=
  scale xs f c

example (xs : List α) (ys : List β)
    (u f : α → Rat) (v g : β → Rat) :
    total (fun x => total (fun y => u x * v y - f x * g y) ys) xs =
      total u xs * total v ys - total f xs * total g ys :=
  cross xs ys u f v g

example (l a b v : Rat) (first : a = -(l*v)) (second : b = l*v) :
    l*l - a*b = l*l * (1+v*v) :=
  closed l a b v first second

example (parallel opposite : Rat) (rest : parallel + opposite = 2)
    (moving : 2*parallel + 6*opposite + 8 = 20) :
    parallel = 0 ∧ opposite = 2 :=
  rates parallel opposite rest moving

end CrossingProofs

section AxialRemainders
open Universe.Divisor

example (xs : List Int) (z : Int) :
    let f := rest xs
    let g := rest (z::xs)
    mass (z::xs) - g.1 - g.2 = mass xs - f.1 - f.2 + 8*f.2 ∧
    moment (z::xs) - g.2 = mass xs - f.1 - f.2 + moment xs - f.2 + 8*f.2 :=
  reduction xs z

example (xs : List Int) :
    ∃ h k : Int, mass xs = (rest xs).1 + (rest xs).2 + 8*h ∧
      moment xs = (rest xs).2 + 8*k :=
  congruences xs

example (xs : List Int) (zero : rest xs = (0, 0)) :
    8 ∣ mass xs ∧ 8 ∣ moment xs :=
  multiple xs zero

example (xs : List Int) (zero : rest xs = (0, 0)) (pos : 0 < mass xs) :
    8 ≤ mass xs :=
  Divisor.minimum xs zero pos

example : rest [1,6,1] = (0, 0) ∧ mass [1,6,1] = 8 ∧ moment [1,6,1] = 8 :=
  exampleEight

end AxialRemainders

section SiteChecks
open Universe.Site

example (n tau m p k s : Rat)
    (period : p = n*tau) (clock : 0 < p)
    (count : m*n*n*tau*tau*tau*k = s*p) :
    m*p*(k*tau) = s :=
  strength n tau m p k s period clock count

example (m mass f station stock : Rat) (pos : 0 < mass)
    (used : m*station = f*mass)
    (holds : mass ≤ stock*station) (marks : 0 < m) :
    m ≤ stock*f :=
  storage m mass f station stock pos used holds marks

example (m f s p tau b : Rat)
    (count : m*p*f = s) (holds : m*tau*tau ≤ b*p*p*f)
    (marks : 0 < m) :
    m*m*tau*tau ≤ b*p*s :=
  capacity m f s p tau b count holds marks

example (n m bonds : Nat) (sites : 0 < n)
    (cycle : n ≤ bonds) (flux : m*n + 2*bonds ≤ 6*n) :
    m ≤ 4 :=
  inlet n m bonds sites cycle flux

end SiteChecks

section BindingChecks
open Universe.Binding

example (m f p y g : Rat)
    (field : y = m + g*p - (g-1)*f) :
    y - (m+f) = g*(p-f) :=
  residual m f p y g field

example (m f p y g : Rat)
    (field : y = m + g*p - (g-1)*f)
    (balance : p = f) :
    y = m+f :=
  mass m f p y g field balance

example (m f p y g w : Rat)
    (force : 2*f + (g-1)*w*f = (m+g*p)*w)
    (far : y*w = 2*f) (nz : w ≠ 0) :
    y = m + g*p - (g-1)*f :=
  Binding.shell m f p y g w force far nz

example (m f p y g w : Rat)
    (force : 2*f + (g-1)*w*f = (m+g*p)*w)
    (far : y*w = 2*f) (nz : w ≠ 0)
    (balance : p = f) :
    y = m+f ∧ (2-w)*p = m*w :=
  source m f p y g w force far nz balance

end BindingChecks

section InertiaChecks
open Universe.Inertia

example (d n : α → Rat) (xs : List α)
    (hd : ∀ i ∈ xs, 0 ≤ d i) (hn : ∀ i ∈ xs, 1 ≤ n i) :
    amount d xs ≤ amount (fun i => n i*d i) xs :=
  Inertia.mono d n xs hd hn

example (d n : α → Rat) (xs : List α)
    (hd : ∀ i ∈ xs, 0 ≤ d i) (hn : ∀ i ∈ xs, 1 ≤ n i)
    (hit : ∃ i ∈ xs, 0 < d i ∧ 1 < n i) :
    amount d xs < amount (fun i => n i*d i) xs :=
  Inertia.strict d n xs hd hn hit

example (d n : α → Rat) (xs : List α)
    (hd : ∀ i ∈ xs, 0 ≤ d i) (hn : ∀ i ∈ xs, 1 ≤ n i)
    (same : amount d xs = amount (fun i => n i*d i) xs) :
    ∀ i ∈ xs, 0 < d i → n i = 1 :=
  forceFlat d n xs hd hn same

end InertiaChecks

section ShiftChecks
open Universe.Shift

example (a b s p q : Rat) :
    coefficientMatch a b s p q ↔ p = 2*a-8 ∧ q = s+a-b-1 :=
  coefficients a b s p q

example (a b s p q : Rat) (h : coefficientMatch a b s p q) :
    24+2*(s-1)-2*(2*a+b) = -3*p+2*q :=
  binding a b s p q h

example (a b s : Rat) :
    coefficientMatch a b s 0 0 ↔ a = 4 ∧ b = s+3 :=
  repaired a b s

example (a s : Rat) :
    coefficientMatch a a s 0 0 ↔ a = 4 ∧ s = 1 :=
  staticChoice a s

example (a stored current : Rat)
    (solution : a*current + stored = 0)
    (positive : 0 ≤ stored) (unit : 0 < current) :
    a ≤ 0 :=
  stableCost a stored current solution positive unit

end ShiftChecks

section TideChecks
open Universe.Tide

example (s : Rat) (pos : 0 < s) (r : Response) :
    transverse s r ↔
    r.b = s+r.c ∧ r.d = -s*r.a ∧ r.e = s*(s+r.c) :=
  partialMatch s pos r

example (s : Rat) (pos : 0 < s) (r : Response) :
    transverse s r ∧ shear s r ↔ r = selected s :=
  Tide.unique s pos r

example (r : Response) (flow : r.a = 1)
    (exchange : r.a = r.c) (tide : transverse 1 r) :
    r = selected 1 :=
  Tide.reciprocal r flow exchange tide

example (s : Rat) (pos : 0 < s) (r : Response)
    (flow : r.a = 1) (tide : transverse s r) (trace : shear s r) :
    s = 1 :=
  Tide.common s pos r flow tide trace

end TideChecks

section WorkChecks
open Universe.WaveWork

example (m jx jy jz xx yy zz xy xz yz : Rat)
    (e : m = jz) (u : jx = xz) (v : jy = yz) (w : jz = zz) :
    exchange m jx jy jz xx yy zz xy xz yz = (xx-yy)*(xx-yy)+4*xy*xy :=
  onCone m jx jy jz xx yy zz xy xz yz e u v w

example (m jx jy jz xx yy zz xy xz yz : Rat)
    (e : m = jz) (u : jx = xz) (v : jy = yz) (w : jz = zz) :
    0 ≤ exchange m jx jy jz xx yy zz xy xz yz :=
  WaveWork.positive m jx jy jz xx yy zz xy xz yz e u v w

example : exchange 0 1 0 0 0 0 0 0 0 0 = -4 :=
  notConserved

end WorkChecks

section CloudChecks
open Universe.Cloud

example (p q : Form) : agree p q ↔ p = q :=
  ten p q

example (p : Form) (k : Rat) (h : agree (emission p) (level k)) :
    2*p.tt = -k :=
  uniform p k h

example (p : Form) (k : Rat) (density : 0 ≤ p.tt) (loss : 0 < k) :
    ¬ agree (emission p) (level k) :=
  incompatible p k density loss

end CloudChecks
