import Std

/-!
V-032. Slow two-body force laws over rationals. Remove the common geometric
factor and product of inertial masses. The passive coefficients are x,y
and the active rates per unit inertial mass are u,v.
-/
namespace Universe.Reciprocity

theorem universal (x u v : Rat) (pos : 0 < x) :
    (x*v = x*u) ↔ (u = v) := by
  constructor
  · intro same
    have a := Rat.le_of_mul_le_mul_left (show x*u ≤ x*v by grind) pos
    have b := Rat.le_of_mul_le_mul_left (show x*v ≤ x*u by grind) pos
    grind
  · grind

-- Against a single nonzero active reference r with passive response k,
-- all species have balanced pairs iff response and specific rate align.
theorem reference {I : Type} (act pass : I → Rat) (i : I) (pos : 0 < act i) :
    (∀ j, pass j * act i = pass i * act j) ↔
    (∀ j l, pass j * act l = pass l * act j) := by
  constructor
  · intro ref j l
    have a := ref j
    have b := ref l
    have cross : act i * (pass j * act l) = act i * (pass l * act j) := by grind
    exact (universal (act i) _ _ pos).mp cross.symm
  · exact fun h j => h j i

-- The ratios p, a, h are supplied in cross-multiplied form.
theorem contrast (x y u v p a h : Rat)
    (nz : 0 < (x+y)*(u+v))
    (pass : p*(x+y) = 2*(x-y)) (act : a*(u+v) = 2*(u-v))
    (pair : h*(x*v+y*u) = 2*(x*v-y*u)) :
    h*(4-p*a) = 4*(p-a) := by
  have d : (4-p*a)*((x+y)*(u+v)) = 8*(x*v+y*u) := by
    have step : (p*(x+y))*(a*(u+v)) = (2*(x-y))*(2*(u-v)) := by rw [pass, act]
    grind
  have n : (p-a)*((x+y)*(u+v)) = 4*(x*v-y*u) := by
    have left := congrArg (· * (u+v)) pass
    have right := congrArg (· * (x+y)) act
    grind
  have cross : ((x+y)*(u+v)) * (4*(p-a)) = ((x+y)*(u+v)) * (h*(4-p*a)) := by
    have step := congrArg (fun t => h*t) d
    grind
  exact (universal _ _ _ nz).mp cross

-- Same active charge in two configurations implies equal inertia
-- if emission really is proportional to mass with positive slope.
theorem equal_counts (M N q k : Rat) (pos : 0 < k)
    (left : q = k*M) (right : q = k*N) : M = N :=
  (universal k M N pos).mp (right.symm.trans left)

end Universe.Reciprocity
