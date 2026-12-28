import Universe.Examples

/-! L-023. Count both possible directions at a fixed incident site. -/
namespace Universe.Graph
variable {V : Type} [DecidableEq V] (g : Graph V)

theorem common_symm (x y : V) : g.common x y = g.common y x := by
  simp only [common, List.countP_eq_length_filter]
  apply List.Perm.length_eq
  apply (List.perm_ext_iff_of_nodup ((g.simple x).sublist List.filter_sublist)
    ((g.simple y).sublist List.filter_sublist)).mpr
  intro z
  simp [and_comm]

-- Count allowed directions on all links touching w. A pair permits both.
def incident (w : V) : Nat :=
  if g.sites.length = 2 then 2 * (g.nbr w).length
  else g.row w + (g.nbr w).countP (fun v => g.eligible v w)

-- Double acceptance is possible only at a degree-three endpoint.
theorem incident_other (n : 3 ≤ g.sites.length) (w : V) (h : (g.nbr w).length ≠ 3) :
    g.incident w ≤ (g.nbr w).length := by
  have notBoth (v : V) : g.eligible w v = true → g.eligible v w = false := by
    simp [eligible, h]
    grind
  simp only [incident, ite_eq_right (show g.sites.length ≠ 2 by omega), row]
  generalize g.nbr w = xs
  induction xs with
  | nil => simp
  | cons v vs ih =>
    simp only [List.countP_cons, List.length_cons]
    have := notBoth v
    split <;> split <;> grind

-- At degree three, accepting a neighbor implies the reverse orientation.
theorem incident_three (n : 3 ≤ g.sites.length) (w : V) (h : (g.nbr w).length = 3) :
    g.incident w ≤ 4 := by
  have rev (v : V) : g.eligible v w = true → g.eligible w v = true := by
    simp [eligible, h, g.common_symm v w]
  have sub (xs : List V) : xs.countP (fun v => g.eligible v w) ≤ xs.countP (g.eligible w) := by
    induction xs with
    | nil => simp
    | cons v vs ih =>
      simp only [List.countP_cons]
      have := rev v
      split <;> split <;> grind
  have le : (g.nbr w).countP (fun v => g.eligible v w) ≤ g.row w := sub _
  have rowLe := g.three_row w h
  simp only [incident, ite_eq_right (show g.sites.length ≠ 2 by omega)]
  omega

theorem incident_bound (n : 3 ≤ g.sites.length) (w : V) :
    3 * g.incident w ≤ 4 * (g.nbr w).length := by
  by_cases h : (g.nbr w).length = 3
  · have := g.incident_three n w h
    omega
  · have := g.incident_other n w h
    omega

-- q = 1/(4m) per oriented action for m nonempty links.
-- Charge half of a contraction to each of its two old endpoints.
def source (w : V) (q : Rat) : Rat :=
  ((g.nbr w).length - (g.incident w : Rat)/2) * q

-- Sum of one-step expiration rates over the incident links.
def losses (w : V) (q : Rat) : Rat :=
  (2*((g.nbr w).length : Rat) + g.incident w) * q

theorem balance (w : V) (q : Rat) :
    g.losses w q + 2 * g.source w q = 4 * ((g.nbr w).length : Rat) * q := by
  unfold losses source
  grind

theorem local_bounds (n : 3 ≤ g.sites.length) (w : V) (q : Rat) (pos : 0 ≤ q) :
    ((g.nbr w).length : Rat) * q ≤ 3 * g.source w q ∧
    2 * ((g.nbr w).length : Rat) * q ≤ g.losses w q ∧
    3 * g.losses w q ≤ 10 * ((g.nbr w).length : Rat) * q := by
  have h : 3 * (g.incident w : Rat) ≤ 4 * ((g.nbr w).length : Rat) := by
    simpa using Rat.natCast_le_natCast.mpr (g.incident_bound n w)
  have hi := Rat.mul_le_mul_of_nonneg_right h pos
  have lo := Rat.mul_nonneg (Rat.natCast_nonneg (a := g.incident w)) pos
  unfold losses source
  grind

end Universe.Graph

namespace Universe
theorem local_sharp : prism.incident 0 = 4 ∧ (prism.nbr 0).length = 3 ∧
    pair.incident false = 2 ∧ (pair.nbr false).length = 1 := by decide
end Universe
