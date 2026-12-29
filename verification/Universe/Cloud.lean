import Std

/-!
V-048. Evaluate symmetric bilinear forms on ten timelike
directions. The directions are left unnormalized, so both
sides of a comparison carry the same squared normalization.
-/
namespace Universe.Cloud

structure Form where
  tt : Rat
  tx : Rat
  ty : Rat
  tz : Rat
  xx : Rat
  yy : Rat
  zz : Rat
  xy : Rat
  xz : Rat
  yz : Rat

def value (q : Form) (t x y z : Rat) : Rat :=
  q.tt*t*t+q.xx*x*x+q.yy*y*y+q.zz*z*z+
  2*(q.tx*t*x+q.ty*t*y+q.tz*t*z+q.xy*x*y+q.xz*x*z+q.yz*y*z)

def agree (p q : Form) : Prop :=
  value p 1 0 0 0 = value q 1 0 0 0 ∧
  value p 5 3 0 0 = value q 5 3 0 0 ∧
  value p 5 (-3) 0 0 = value q 5 (-3) 0 0 ∧
  value p 5 0 3 0 = value q 5 0 3 0 ∧
  value p 5 0 (-3) 0 = value q 5 0 (-3) 0 ∧
  value p 5 0 0 3 = value q 5 0 0 3 ∧
  value p 5 0 0 (-3) = value q 5 0 0 (-3) ∧
  value p 11 6 6 0 = value q 11 6 6 0 ∧
  value p 11 6 0 6 = value q 11 6 0 6 ∧
  value p 11 0 6 6 = value q 11 0 6 6

theorem ten (p q : Form) : agree p q ↔ p = q := by
  constructor
  · intro h
    cases p
    cases q
    unfold agree value at h
    grind
  · rintro rfl
    simp [agree]

def level (k : Rat) : Form := ⟨k,0,0,0,-k,-k,-k,0,0,0⟩

def emission (a : Form) : Form :=
  let r := -a.tt+a.xx+a.yy+a.zz
  ⟨2*a.tt+r, 2*a.tx, 2*a.ty, 2*a.tz, 2*a.xx-r,
    2*a.yy-r, 2*a.zz-r, 2*a.xy, 2*a.xz, 2*a.yz⟩

theorem uniform (p : Form) (k : Rat) (h : agree (emission p) (level k)) :
    2*p.tt = -k := by
  have u := (ten _ _).mp h
  simp [emission, level] at u
  grind

theorem incompatible (p : Form) (k : Rat) (density : 0 ≤ p.tt) (loss : 0 < k) :
    ¬ agree (emission p) (level k) := by
  intro h
  have u := uniform p k h
  grind

end Universe.Cloud
