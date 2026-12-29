import Std

/-!
V-033. Arrival offsets in units with propagation speed one.
w is the positive weight of one endpoint, t its time minus an
arbitrary common delay. The three components of displacement are
measured with respect to the same proposed origin.
-/
namespace Universe.Arrival

structure Event where
  w : Rat
  t : Rat
  x : Rat
  y : Rat
  z : Rat

def axis (t x : Rat) := (t-x)*(t-x)+(t+x)*(t+x)

def seen (e : Event) :=
  e.w * (axis e.t e.x + axis e.t e.y + axis e.t e.z)

def size (e : Event) :=
  e.w * (6*e.t*e.t + 2*(e.x*e.x+e.y*e.y+e.z*e.z))

theorem total (es : List Event) :
    (es.map seen).sum = (es.map size).sum := by
  induction es with
  | nil => rfl
  | cons e es ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    unfold seen size axis
    grind

private theorem square (u : Rat) : 0 ≤ u*u ∧ (u*u = 0 → u = 0) := by
  by_cases h : u < 0
  · have pos := Rat.mul_pos (show 0 < -u by grind) (show 0 < -u by grind)
    grind
  · have h' : 0 ≤ u := by grind
    have nonneg := Rat.mul_nonneg h' h'
    by_cases he : 0 < u
    · have pos := Rat.mul_pos he he
      grind
    · grind

private theorem size_positive (e : Event) (h : 0 < e.w) :
    0 ≤ size e ∧ (size e = 0 → e.t = 0 ∧ e.x = 0 ∧ e.y = 0 ∧ e.z = 0) := by
  have t := square e.t
  have x := square e.x
  have y := square e.y
  have z := square e.z
  let a := 6*e.t*e.t + 2*(e.x*e.x+e.y*e.y+e.z*e.z)
  have b : 0 ≤ a := by unfold a; grind
  constructor
  · exact Rat.mul_nonneg (show 0 ≤ e.w by grind) b
  · intro vanish
    have upper : a ≤ 0 := by
      apply Rat.le_of_mul_le_mul_left _ h
      change e.w*a = 0 at vanish
      grind
    unfold a at upper
    grind

private theorem finite (es : List Event) (h : ∀ e ∈ es, 0 < e.w) :
    0 ≤ (es.map size).sum ∧ ((es.map size).sum = 0 →
      ∀ e ∈ es, e.t = 0 ∧ e.x = 0 ∧ e.y = 0 ∧ e.z = 0) := by
  induction es with
  | nil => simp
  | cons e es ih =>
    have head := size_positive e (h e (by simp))
    have tail := ih (by grind)
    simp only [List.map_cons, List.sum_cons]
    grind

theorem point (es : List Event) (h : ∀ e ∈ es, 0 < e.w)
    (silent : (es.map seen).sum = 0) :
    ∀ e ∈ es, e.t = 0 ∧ e.x = 0 ∧ e.y = 0 ∧ e.z = 0 := by
  rw [total] at silent
  exact (finite es h).2 silent

end Universe.Arrival
