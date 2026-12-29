import Std

/-!
V-036. Consequences of the parity identities for translating profiles.
Use only weights and squared distances, with units of one cell.
-/
namespace Universe.Width

structure Sample where
  w : Rat
  r2 : Rat

def mass (xs : List Sample) := (xs.map Sample.w).sum
def moment (xs : List Sample) := (xs.map (fun a => a.w*a.r2)).sum

-- On a parity sector every site is at squared distance at least d.
theorem sector (xs : List Sample) (d : Rat)
    (hyp : ∀ a ∈ xs, 0 ≤ a.w ∧ d ≤ a.r2) :
    d * mass xs ≤ moment xs := by
  induction xs with
  | nil =>
    simp [mass, moment]
  | cons a xs ih =>
    have h := hyp a (by simp)
    have tail := ih (by grind)
    have head := Rat.mul_le_mul_of_nonneg_left h.2 h.1
    simp only [mass, moment, List.map_cons, List.sum_cons] at tail ⊢
    grind

-- At the integer phase the odd sector lies at least one cell away.
theorem parity (even odd : List Sample)
    (unit : mass even + mass odd = 1)
    (edge : mass even - mass odd = 0)
    (second : moment even - moment odd = 0)
    (sites : ∀ a ∈ odd, 0 ≤ a.w ∧ 1 ≤ a.r2) :
    1 ≤ moment even + moment odd := by
  have := sector odd 1 sites
  grind

-- Neither argument assumes a particular profile. Full weight
-- and equal alternating accounts are enough even on an infinite set.
theorem aggregates (me mo se so : Rat)
    (unit : me + mo = 1) (edge : me - mo = 0)
    (second : se - so = 0) (lower : mo ≤ so) : 1 ≤ se + so := by
  grind

end Universe.Width
