import Std

/-!
V-046. Coefficients for the linear tide along the third axis.
s > 0 is the squared inverse speed ratio in matter units.
a,b,c,d,e are local pressure, current, density, trace and
stress coefficients. Isotropy is used before this reduction.
-/
namespace Universe.Tide

structure Response where
  a : Rat
  b : Rat
  c : Rat
  d : Rat
  e : Rat

def transverse (s : Rat) (r : Response) : Prop :=
  r.e = s*r.b ∧ r.d+s*r.a = 0 ∧
  s*r.c+r.d+r.e-2*s*r.b+s*(s+r.a) = 0

def shear (s : Rat) (r : Response) : Prop :=
  s*r.c+r.d = 0 ∧ 2*r.d+r.e = 0

def selected (s : Rat) : Response := ⟨s,2*s,s,-s*s,2*s*s⟩

theorem partialMatch (s : Rat) (pos : 0 < s) (r : Response) :
    transverse s r ↔
    r.b = s+r.c ∧ r.d = -s*r.a ∧ r.e = s*(s+r.c) := by
  unfold transverse
  constructor
  · intro h
    have a : s*(r.b-(s+r.c)) = 0 := by grind
    have z := Rat.mul_eq_zero.mp a
    have p : r.b = s+r.c := by grind
    grind
  · grind

theorem unique (s : Rat) (pos : 0 < s) (r : Response) :
    transverse s r ∧ shear s r ↔ r = selected s := by
  rw [partialMatch s pos]
  unfold shear selected
  cases r with
  | mk a b c d e =>
    simp only [Response.mk.injEq]
    constructor
    · intro h
      have x : s*(a-c) = 0 := by grind
      have y : s*(c-s) = 0 := by grind
      have u := Rat.mul_eq_zero.mp x
      have v := Rat.mul_eq_zero.mp y
      grind
    · grind

theorem reciprocal (r : Response) (flow : r.a = 1)
    (exchange : r.a = r.c) (tide : transverse 1 r) :
    r = selected 1 := by
  have z := (partialMatch 1 (by decide) r).mp tide
  cases r
  unfold selected
  grind

theorem common (s : Rat) (pos : 0 < s) (r : Response)
    (flow : r.a = 1) (tide : transverse s r) (trace : shear s r) :
    s = 1 := by
  have u := (unique s pos r).mp ⟨tide, trace⟩
  rw [u] at flow
  exact flow

end Universe.Tide
