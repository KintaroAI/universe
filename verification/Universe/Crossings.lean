import Std

/-!
V-040. Summing directed encounters over a full product of step lists.
Each component can be applied independently along a coordinate axis.
-/
namespace Universe.Crossings

def total (f : α → Rat) (xs : List α) : Rat := (xs.map f).sum

theorem add (xs : List α) (f g : α → Rat) :
    total (fun x => f x + g x) xs = total f xs + total g xs := by
  induction xs with
  | nil => simp [total]; grind
  | cons a xs ih =>
    simp only [total, List.map_cons, List.sum_cons] at *
    grind

theorem scale (xs : List α) (f : α → Rat) (c : Rat) :
    total (fun x => c * f x) xs = c * total f xs := by
  induction xs with
  | nil => simp [total]
  | cons a xs ih =>
    simp only [total, List.map_cons, List.sum_cons] at *
    grind

theorem cross (xs : List α) (ys : List β)
    (u f : α → Rat) (v g : β → Rat) :
    total (fun x => total (fun y => u x * v y - f x * g y) ys) xs =
      total u xs * total v ys - total f xs * total g ys := by
  have step (x : α) :
      total (fun y => u x * v y - f x * g y) ys =
        total v ys * u x + (-(total g ys)) * f x := by
    have sub : (fun y => u x * v y - f x * g y) =
        (fun y => u x * v y + (-f x) * g y) := by
      funext y
      grind
    rw [sub, add ys (fun y => u x * v y) (fun y => (-f x) * g y)]
    rw [scale, scale]
    grind
  have h := funext step
  rw [h, add xs (fun x => total v ys * u x) (fun x => (-(total g ys)) * f x)]
  rw [scale, scale]
  grind

theorem closed (l a b v : Rat)
    (first : a = -(l*v)) (second : b = l*v) :
    l*l - a*b = l*l * (1+v*v) := by
  grind

theorem rates (parallel opposite : Rat) (rest : parallel + opposite = 2)
    (moving : 2*parallel + 6*opposite + 8 = 20) :
    parallel = 0 ∧ opposite = 2 := by
  grind

end Universe.Crossings
