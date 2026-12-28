import Universe.Bound

namespace Universe

-- Expected site gain with proposal probability p and conditional chance
-- r of accepting a proposed merge. Invalid attempts contribute zero.
def gain (p r : Rat) : Rat :=
  p * 1 + (1-p) * (r * (-1) + (1-r) * 0)

-- L-001, per successful event with no rejected proposal.
theorem successful_gain (p : Rat) : gain p 1 = 2*p - 1 := by
  unfold gain
  grind

namespace Graph
variable {V : Type} (g : Graph V)

-- Use the split reconstruction relation itself to count inverse moves.
-- On the sole two-site link the singleton rule permits both directions.
noncomputable def inverses : Nat := by
  classical
  exact if g.sites.length = 2 then g.directions else
    (g.sites.map fun w => (g.nbr w).countP (fun v => decide (g.Recovers v w))).sum

noncomputable def fraction : Rat := (g.inverses : Rat) / g.directions

variable [DecidableEq V]

theorem inverses_eq (n : 3 ≤ g.sites.length) : g.inverses = g.accepted := by
  classical
  have ne : g.sites.length ≠ 2 := by omega
  simp only [inverses, ne, ↓reduceIte, accepted]
  congr 1
  apply List.map_congr_left
  intro w _
  exact List.countP_congr (fun v hv => by simpa using g.recovery_iff hv)

-- Clear the denominator only after checking that there is a link.
omit [DecidableEq V] in
theorem fraction_bound (conn : g.Connected) (n : 3 ≤ g.sites.length) :
    3 * g.fraction ≤ 2 := by
  classical
  have bound := g.ordinary_bound conn
  rw [← g.inverses_eq n] at bound
  have h : 3 * (g.inverses : Rat) ≤ 2 * (g.directions : Rat) := by
    simpa using Rat.natCast_le_natCast.mpr bound
  have pos := Rat.natCast_pos.mpr (g.directions_pos conn n)
  apply Rat.le_of_mul_le_mul_right _ pos
  rw [Rat.mul_assoc, fraction, Rat.div_mul_cancel (Rat.ne_of_gt pos)]
  exact h

-- Only the upper probability bound is needed for the algebraic implication.
omit [DecidableEq V] in
theorem drift_bound (conn : g.Connected) (n : 3 ≤ g.sites.length)
    (p : Rat) (hp : p ≤ 1) : 5*p-2 ≤ 3 * gain p g.fraction := by
  have h := g.fraction_bound conn n
  have : 0 ≤ (1-p)*(2-3*g.fraction) := Rat.mul_nonneg (by grind) (by grind)
  unfold gain
  grind

omit [DecidableEq V] in
theorem fair_gain (conn : g.Connected) (n : 3 ≤ g.sites.length) :
    1/6 ≤ gain (1/2) g.fraction := by
  have := g.drift_bound conn n (1/2) (by grind)
  grind

end Graph
end Universe
