import Universe.Descendants

/-!
V-020. A perimeter drifts out of every fixed window unless it
is lost. A price for returning can depend on length alone.
The correspondence between a move and its charges, the
infinite limit, and identification of the sharp examples
are written arguments.
-/
namespace Universe.Perimeter

theorem exposure (k f s t : Rat)
    (state : (4 ≤ k ∧ t = -2*k ∧ f = 0 ∧ s = 0) ∨
      (s+1 ≤ f ∧ t ≤ 2)) :
    4/5 ≤ f-s-t/10 := by
  rcases state with ⟨_, _, _, _⟩ | ⟨_, _⟩ <;> grind

-- a is the excess of the shortening price over the extension price.
theorem return_price (k f s h a : Rat)
    (shorten : 0 ≤ s ∧ s ≤ k) (fatal : 0 ≤ h)
    (small : 0 ≤ a ∧ a ≤ 1/2) (large : (k-2)*a ≤ 6)
    (charges : s ≤ 2*(f-s) ∨ 7 ≤ f-s+3*h ∨
      (6 ≤ f-s ∧ s ≤ k-2)) :
    s*(1+a) ≤ f+3*h := by
  obtain ⟨pos, cap⟩ := shorten
  obtain ⟨lo, hi⟩ := small
  have half := Rat.mul_le_mul_of_nonneg_left hi pos
  rcases charges with short | ends | ⟨both, few⟩
  · grind
  · have := Rat.mul_le_mul_of_nonneg_right cap lo
    grind
  · have := Rat.mul_le_mul_of_nonneg_right few lo
    grind

def wide (k d : Rat) := (k+4)*d/5

def near (d pivot : Rat) := 3*d+3*pivot/5

theorem increments (k d next pivot : Rat) (recurrence : (k+5)*next = (k-1)*d) :
    wide k d - wide (k+1) next = d ∧
    near d pivot - near (2*d/3) pivot = d ∧
    wide 14 d = near d d := by
  unfold wide near
  grind

-- A fee in a finite stopped tree bounds the success probability.
theorem risk (low now : Rat) (t : Descendants.Test low now) :
    low*t.chance ≤ now := Descendants.spend t

-- A pair of prices must satisfy this inequality when a rim
-- has up and down votes and no extra death.
theorem necessary (up down before shorter longer : Rat)
    (drift : up*longer+down*shorter ≤ (up+down)*before) :
    down*(shorter-before) ≤ up*(before-longer) := by
  grind

-- The increment ratio on the tail cannot fall below the ratio
-- on the previous segment. Cross-multiply the resulting bound.
theorem compare (head tail extra rest c : Rat)
    (pos : 0 ≤ head ∧ 0 ≤ tail)
    (past : extra ≤ c*head) (future : c*tail ≤ rest) :
    tail*(extra+rest) ≤ rest*(head+tail) := by
  have l := Rat.mul_le_mul_of_nonneg_left past pos.2
  have r := Rat.mul_le_mul_of_nonneg_left future pos.1
  grind

end Universe.Perimeter
