import Universe.Sampling

/-!
In units of a single oriented tick channel, b is total birth weight,
c total death weight and a nominated clock has weight two.
-/
namespace Universe.Clock

def u : Nat → Rat
  | 0 | 1 => 0
  | 2 | 3 => 1
  | n+4 => (2*u (n+3)+2/((n+4 : Nat) : Rat))/3

-- An algebraic step of the recurrence. Work with products to avoid
-- relying on an approximation to the harmonic numbers.
private theorem step (n : Rat) (pos : 0 < n) (v : Rat) (lo : 2 ≤ n*v) :
    let w := (2*v+2/n)/3
    w ≤ v ∧ 2 ≤ n*w ∧ n*(3*w-2*v) = 2 := by
  have cancel : 2/n*n = 2 := Rat.div_mul_cancel (Rat.ne_of_gt pos)
  have div : 2/n ≤ v := by
    apply Rat.le_of_mul_le_mul_right _ pos
    grind
  dsimp
  grind

private theorem lower (j : Nat) : 2 ≤ ((j+3 : Nat) : Rat) * u (j+3) := by
  induction j with
  | zero => decide +kernel
  | succ j ih =>
    have p := Rat.natCast_pos.mpr (show 0 < j+3 by omega)
    have nonneg : 0 ≤ u (j+3) := by
      apply Rat.le_of_mul_le_mul_left _ p
      grind
    have prev : 2 ≤ ((j+4 : Nat) : Rat) * u (j+3) := by
      simp only [Rat.natCast_add, Rat.natCast_ofNat] at ih ⊢
      grind
    exact (step _ (Rat.natCast_pos.mpr (by omega)) _ prev).2.1

-- At ordinary states at least n more birth channels than death
-- channels remain, and the death weight is at most twice that surplus.
theorem tick_bound (j : Nat) (b c : Rat)
    (surplus : ((j+4 : Nat) : Rat) ≤ b-c) (ratio : 3*c ≤ 2*b) :
    2 ≤ b*u (j+4) - c*u (j+3) := by
  have p := Rat.natCast_pos.mpr (show 0 < j+3 by omega)
  have prev := lower j
  have nonneg : 0 ≤ u (j+3) := by
    apply Rat.le_of_mul_le_mul_left _ p
    grind
  have lo : 2 ≤ ((j+4 : Nat) : Rat) * u (j+3) := by
    simp only [Rat.natCast_add, Rat.natCast_ofNat] at prev ⊢
    grind
  have pos := Rat.natCast_pos.mpr (show 0 < j+4 by omega)
  have facts := step _ pos _ lo
  change u (j+4) ≤ u (j+3) ∧ 2 ≤ ((j+4 : Nat) : Rat) * u (j+4) ∧
    ((j+4 : Nat) : Rat) * (3*u (j+4)-2*u (j+3)) = 2 at facts
  have rate : 0 ≤ 3*u (j+4)-2*u (j+3) := by
    apply Rat.le_of_mul_le_mul_left _ pos
    grind
  have a := Rat.mul_le_mul_of_nonneg_right surplus rate
  have d := Rat.mul_le_mul_of_nonneg_right ratio
    (show 0 ≤ u (j+3)-u (j+4) by grind)
  grind

theorem boundary (b c : Rat) (surplus : 2 ≤ b-c) :
    2*u 2 - 2*u 1 = 2 ∧ 2 ≤ b*u 3-c*u 2 := by
  simp only [u]
  grind

end Universe.Clock

namespace Universe.Clock

def potential : Nat → Rat
  | 0 => 0
  | n+1 => potential n + u n

-- An arbitrary finite stopped experiment. Mixing at fixed size allows
-- the next probabilities to depend on the whole past. At one site
-- a silent step may go to the pair or stay (via a mixture).
def limits (n : Nat) (b c : Rat) : Prop :=
  match n with
  | 2 => b = 2 ∧ c = 2
  | 3 => 2 ≤ b-c
  | _ => (n : Rat) ≤ b-c ∧ 3*c ≤ 2*b

inductive History : Nat → Type where
  | finish (n : Nat) : History n
  | start (next : History 2) : History 1
  | mix {n : Nat} (p : Rat) (lo : 0 ≤ p) (hi : p ≤ 1) (l r : History n) : History n
  | move {j : Nat} (q b c : Rat) (hq : 0 ≤ q) (hb : 0 ≤ b) (hc : 0 ≤ c)
      (total : q*(b+c) ≤ 1) (bounds : limits (j+2) b c)
      (birth : History (j+3)) (loss : History (j+1)) (stay : History (j+2)) : History (j+2)

-- Expected terminal potential minus expected accumulated ticks.
-- Expected reward is 2q at a live step. No independence between
-- the tick and the birth or contraction within that step is needed.
def History.net {n : Nat} (s : History n) : Rat :=
  match s with
  | .finish k => potential k
  | .start next => next.net
  | .mix p _ _ l r => p*l.net+(1-p)*r.net
  | .move q b c _ _ _ _ _ birth loss stay =>
    q*b*birth.net + q*c*loss.net + (1-q*(b+c))*stay.net - 2*q

private theorem increment (j : Nat) (b c : Rat) (bounds : limits (j+2) b c) :
    2 ≤ b*u (j+2) - c*u (j+1) := by
  match j with
  | 0 =>
    change b = 2 ∧ c = 2 at bounds
    obtain ⟨rfl,rfl⟩ := bounds
    decide +kernel
  | 1 =>
    change 2 ≤ b-c at bounds
    exact (boundary b c bounds).2
  | l+2 =>
    change ((l+4 : Nat) : Rat) ≤ b-c ∧ 3*c ≤ 2*b at bounds
    exact tick_bound l b c bounds.1 bounds.2

theorem stopped {n : Nat} (s : History n) : potential n ≤ s.net := by
  induction s with
  | finish _ => exact Rat.le_refl
  | start _ ih =>
    rw [History.net, show potential 1 = potential 2 by decide +kernel]
    exact ih
  | mix p lo hi _ _ ih1 ih2 =>
    rw [History.net]
    have a := Rat.mul_le_mul_of_nonneg_left ih1 lo
    have b := Rat.mul_le_mul_of_nonneg_left ih2 (show 0 ≤ 1-p by grind)
    grind
  | @move j q b c hq hb hc total bounds _ _ _ ib ic ir =>
    rw [History.net]
    have gain := Rat.mul_le_mul_of_nonneg_left (increment j b c bounds) hq
    have ab := Rat.mul_le_mul_of_nonneg_left ib (Rat.mul_nonneg hq hb)
    have ac := Rat.mul_le_mul_of_nonneg_left ic (Rat.mul_nonneg hq hc)
    have ar := Rat.mul_le_mul_of_nonneg_left ir (show 0 ≤ 1-q*(b+c) by grind)
    have up : potential (j+3) = potential (j+2) + u (j+2) := rfl
    have down : potential (j+2) = potential (j+1) + u (j+1) := rfl
    rw [up, down] at ab
    rw [down] at ar ⊢
    grind

-- An actual pair step has four equally weighted directed moves.
private def pairStep : History 2 :=
  .move (1/4) 2 2 (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by simp [limits]) (.finish 3) (.finish 1) (.finish 2)

example : pairStep.net = potential 2 := by decide +kernel

end Universe.Clock
