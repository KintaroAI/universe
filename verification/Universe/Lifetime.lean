/-!
V-022. Conservative rational constants for a uniform mean in
calibrated ticks. The existence of the trials, their coupling
and the passage to an unbounded stopping time are separate.
-/
namespace Universe.Lifetime

theorem fraction (a b c : Rat) (one : a ≤ 1/1000000000)
    (two : b ≤ 1/1000000) (three : c ≤ 1/1000) :
    64*(6*a+3*b+c) ≤ 1/14 := by
  grind

theorem packing (k bad groups : Rat) (large : 84 ≤ k)
    (defects : bad ≤ k/14) (blocks : k/3-1-bad ≤ groups) : k/4 ≤ groups := by
  grind

theorem window (m a x : Rat) (size : 10^12 ≤ m)
    (alarms : m*a ≤ 16) (clocks : 10 ≤ x) :
    a + 100/m + 1/x ≤ 1/2 := by
  have mpos : 0 < m := by grind
  have xpos : 0 < x := by grind
  have mne : m ≠ 0 := by grind
  have xne : x ≠ 0 := by grind
  have mx : m*(100/m) = 100 := by grind
  have xx : x*(1/x) = 1 := by grind
  have ma : a+100/m ≤ 1/10 := by
    apply Rat.le_of_mul_le_mul_left _ mpos
    grind
  have xa : 1/x ≤ 1/10 := by
    apply Rat.le_of_mul_le_mul_left _ xpos
    grind
  grind

theorem ratio (k : Rat) (h : 15 ≤ k) :
    k+3 ≤ (4/5)*(2*k-1) ∧ (4/5:Rat)^5 < 1/2 := by
  constructor
  · grind
  · decide +kernel

-- Conditional probability of needing the next attempt, with
-- arrival at the second phase only on the first phase's success.
theorem repeat_bound (low escape : Rat) (lo : low ≤ 1/2)
    (partial_hit : escape ≤ (1-low)/2) :
    low + escape ≤ 3/4 := by
  grind

theorem renewal (k cost next pay : Rat) (big : 20004 ≤ k)
    (one : cost ≤ (5/4)*(2*k)+10002)
    (later : next ≤ 12*k) (expected : pay ≤ cost + (3/4)*next) :
    pay ≤ 12*k := by
  grind

end Universe.Lifetime
