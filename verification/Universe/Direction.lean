import Std

/-!
V-031. A matched first moment is radial at every lattice site
for any polynomial in a translation-invariant propagation operator.
E indexes steps, X locations. Use one coordinate at a time.
-/
namespace Universe.Direction

variable {E X : Type} (go : E → X → X)

def act (xs : List E) (w : E → Rat) (f : X → Rat) (x : X) : Rat :=
  (xs.map fun e => w e * f (go e x)).sum

def commute := ∀ a b x, go a (go b x) = go b (go a x)

def coord (u : X → Rat) (d : E → Rat) := ∀ e x, u (go e x) = u x + d e

variable (xs : List E) (w : E → Rat)

def iterate (source : X → Rat) : Nat → X → Rat
  | 0 => source
  | n+1 => act go xs w (iterate source n)

def moment (d : E → Rat) (f : X → Rat) := act go xs (fun e => w e * d e) f

def poly (source : X → Rat) : List (Nat × Rat) → X → Rat
  | [] => fun _ => 0
  | (n, c)::tail => fun x => c * iterate go xs w source n x + poly source tail x

private theorem add (f g : X → Rat) (c : Rat) (x : X) :
    act go xs w (fun y => c*f y + g y) x =
    c * act go xs w f x + act go xs w g x := by
  unfold act
  induction xs with
  | nil => simp [Rat.add_zero]
  | cons e es ih =>
    simp only [List.map_cons, List.sum_cons] at *
    grind

private theorem zero (x : X) : act go xs w (fun _ => 0) x = 0 := by
  unfold act
  induction xs <;> simp_all [Rat.add_zero]

private theorem linear (f : X → Rat) (c : Rat) (x : X) :
    act go xs w (fun y => c*f y) x = c * act go xs w f x := by
  simpa [zero, Rat.add_zero] using add go xs w f (fun _ => 0) c x

private theorem translate (h : commute go) (f : X → Rat) (a : E) (x : X) :
    act go xs w (fun y => f (go a y)) x = act go xs w f (go a x) := by
  unfold act
  simp only [h a]

theorem switch (h : commute go) (ys : List E) (v : E → Rat) (f : X → Rat) (x : X) :
    act go xs w (act go ys v f) x = act go ys v (act go xs w f) x := by
  induction xs with
  | nil =>
    rw [show act go [] w f = fun _ => 0 by funext y; simp [act], zero]
    simp [act]
  | cons a as ih =>
    have reduce (f : X → Rat) :
        act go (a::as) w f = fun y => w a * f (go a y) + act go as w f y := by
      funext y
      simp [act]
    rw [reduce, reduce, add go ys v (fun y => f (go a y)), translate go ys v h]
    exact congrArg (fun y => w a * act go ys v f (go a x) + y) ih

private theorem coordinate_product (u : X → Rat) (d : E → Rat)
    (hu : coord go u d) (f : X → Rat) (x : X) :
    act go xs w (fun y => u y * f y) x =
      u x * act go xs w f x + moment go xs w d f x := by
  unfold moment act
  induction xs with
  | nil => simp [Rat.add_zero]
  | cons e es ih =>
    simp only [List.map_cons, List.sum_cons, hu e x] at *
    grind

theorem radial (h : commute go) (u : X → Rat) (d : E → Rat)
    (hu : coord go u d) (src : X → Rat) (atZero : ∀ x, u x * src x = 0)
    (n : Nat) (x : X) :
    ((n:Rat)+1) * moment go xs w d (iterate go xs w src n) x =
      -(u x * iterate go xs w src (n+1) x) := by
  induction n generalizing x with
  | zero =>
    have first := coordinate_product go xs w u d hu src x
    rw [show (fun y => u y * src y) = (fun _ => 0) from funext atZero, zero] at first
    simp only [iterate, Rat.natCast_ofNat] at *
    grind
  | succ n ih =>
    let f := iterate go xs w src n
    let b := moment go xs w d f
    have mid : (fun y => u y * act go xs w f y) =
        (fun y => -((n:Rat)+1) * b y) := by
      funext y
      specialize ih y
      change ((n:Rat)+1) * b y = -(u y * act go xs w f y) at ih
      grind
    have step := coordinate_product go xs w u d hu (act go xs w f) x
    have swap : act go xs w b x = moment go xs w d (act go xs w f) x :=
      switch go xs w h xs (fun e => w e * d e) f x
    rw [mid, linear, swap] at step
    simp only [Rat.natCast_add, Rat.natCast_ofNat]
    change ((n:Rat)+1+1)*moment go xs w d (act go xs w f) x =
       -(u x * act go xs w (act go xs w f) x)
    grind

theorem direction (h : commute go) (u v : X → Rat) (d e : E → Rat)
    (hu : coord go u d) (hv : coord go v e)
    (src : X → Rat) (a : ∀ x, u x * src x = 0) (b : ∀ x, v x * src x = 0)
    (terms : List (Nat × Rat)) (x : X) :
    v x * moment go xs w d (poly go xs w src terms) x =
    u x * moment go xs w e (poly go xs w src terms) x := by
  induction terms with
  | nil => simp [poly, moment, zero]
  | cons head tail ih =>
    obtain ⟨n, c⟩ := head
    have first := radial go xs w h u d hu src a n x
    have second := radial go xs w h v e hv src b n x
    have along : v x * moment go xs w d (iterate go xs w src n) x =
        u x * moment go xs w e (iterate go xs w src n) x := by
      have pos : 0 < (n:Rat)+1 := by have : 0 ≤ (n:Rat) := Rat.natCast_nonneg; grind
      have left := congrArg (fun y => v x * y) first
      have right := congrArg (fun y => u x * y) second
      have eq : ((n:Rat)+1) * (v x * moment go xs w d (iterate go xs w src n) x -
          u x * moment go xs w e (iterate go xs w src n) x) = 0 := by grind
      have := Rat.mul_eq_zero.mp eq
      grind
    unfold moment at along ih ⊢
    simp only [poly, add]
    grind

end Universe.Direction
