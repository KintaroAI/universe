import Std

/-!
V-041. Integer reduction by z² + 6z + 1, the resonant axial
polynomial when the other coordinates are set to one.
Coefficients in increasing order. The derivative sum is a
first moment. The two-root condition is proved separately.
-/
namespace Universe.Divisor

def rest : List Int → Int × Int
  | [] => (0, 0)
  | x::xs => (x - (rest xs).2, (rest xs).1 - 6*(rest xs).2)

def mass : List Int → Int
  | [] => 0
  | x::xs => x + mass xs

def moment : List Int → Int
  | [] => 0
  | _::xs => mass xs + moment xs

theorem reduction (xs : List Int) (z : Int) :
    let f := rest xs
    let g := rest (z::xs)
    mass (z::xs) - g.1 - g.2 = mass xs - f.1 - f.2 + 8*f.2 ∧
    moment (z::xs) - g.2 = mass xs - f.1 - f.2 + moment xs - f.2 + 8*f.2 := by
  simp only [mass, moment, rest]
  omega

theorem congruences (xs : List Int) :
    ∃ h k : Int, mass xs = (rest xs).1 + (rest xs).2 + 8*h ∧
      moment xs = (rest xs).2 + 8*k := by
  induction xs with
  | nil => exact ⟨0, 0, by decide⟩
  | cons x xs ih =>
    obtain ⟨h,k,first,second⟩ := ih
    have eq := reduction xs x
    exact ⟨h+(rest xs).2, h+k+(rest xs).2, by omega⟩

theorem multiple (xs : List Int) (zero : rest xs = (0, 0)) :
    8 ∣ mass xs ∧ 8 ∣ moment xs := by
  obtain ⟨h,k,first,second⟩ := congruences xs
  rw [zero] at first second
  exact ⟨⟨h, by omega⟩, ⟨k, by omega⟩⟩

theorem minimum (xs : List Int) (zero : rest xs = (0, 0)) (pos : 0 < mass xs) :
    8 ≤ mass xs := by
  obtain ⟨h,hh⟩ := (multiple xs zero).1
  omega

theorem exampleEight :
    rest [1,6,1] = (0, 0) ∧ mass [1,6,1] = 8 ∧ moment [1,6,1] = 8 := by
  decide

end Universe.Divisor
