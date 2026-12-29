/-!
V-011. Group successive distinct changes from an odd population.
An index k stands for 2k+1 live sites. The probability tree retains
arbitrary history dependence conditional on the stated local bounds.
-/
namespace Universe.TwoSteps

def minUp (k : Nat) : Rat :=
  match k with
  | 0 => 1/3
  | 1 => 4/7
  | _ => 25/49

def maxDown (k : Nat) : Rat :=
  match k with
  | 0 => 0
  | 1 => 2/15
  | _ => 4/49

-- p is the first split probability, b and a the conditional
-- split probabilities after a birth and after a death.
theorem block_probs (k : Nat) (p b a : Rat)
    (hp : (if k = 0 then 1 else if k = 1 then 4/5 else 5/7) ≤ p)
    (hq : p ≤ 1)
    (hb : (if k = 0 then 1/3 else 5/7) ≤ b)
    (ha : (if k ≤ 1 then 1/3 else 5/7) ≤ a) :
    minUp k ≤ p*b ∧ (1-p)*(1-a) ≤ maxDown k := by
  have pp : 0 ≤ p := by split at hp <;> grind
  have left := Rat.mul_le_mul_of_nonneg_left hb pp
  have right := Rat.mul_le_mul_of_nonneg_left ha (show 0 ≤ 1-p by grind)
  match k with
  | 0 => simp [minUp, maxDown] at *; grind
  | 1 => simp [minUp, maxDown] at *; grind
  | j+2 => simp [minUp, maxDown] at *; grind

-- A convex mixture can retain multiple outcomes at the same count.
inductive Run : Nat → Nat → Type where
  | done (k : Nat) : Run k 0
  | step {k t : Nat} (u d : Rat) (lo : minUp k ≤ u) (hi : d ≤ maxDown k)
      (pos : 0 ≤ d) (total : u+d ≤ 1)
      (more : Run (k+1) t) (same : Run k t) (less : Run (k-1) t) : Run k (t+1)
  | mix {k t : Nat} (p : Rat) (lo : 0 ≤ p) (hi : p ≤ 1)
      (left right : Run k t) : Run k t

def sites (k : Nat) : Nat := 2*k+1

def Run.mean {k t : Nat} (s : Run k t) (f : Nat → Rat) : Rat :=
  match s with
  | .done j => f (sites j)
  | .step u d _ _ _ _ more same less =>
    u*more.mean f + (1-u-d)*same.mean f + d*less.mean f
  | .mix p _ _ left right => p*left.mean f + (1-p)*right.mean f

private theorem positive {j : Nat} {u : Rat} (lo : minUp j ≤ u) : 0 ≤ u := by
  match j with
  | 0 => simp [minUp] at lo; grind
  | 1 => simp [minUp] at lo; grind
  | _+2 => simp [minUp] at lo; grind

variable {k t : Nat}

theorem mean_bound (s : Run k t) :
    (sites k : Rat) + 2*(t : Rat)/3 ≤ s.mean (fun n => n) := by
  induction s with
  | done j => simp [Run.mean]; grind
  | @step j l u d lo hi pos total _ _ _ ih1 ih2 ih3 =>
    have hu := positive lo
    have a := Rat.mul_le_mul_of_nonneg_left ih1 hu
    have b := Rat.mul_le_mul_of_nonneg_left ih2 (show 0 ≤ 1-u-d by grind)
    have c := Rat.mul_le_mul_of_nonneg_left ih3 pos
    rw [Run.mean]
    match j with
    | 0 => simp [minUp, maxDown, sites] at *; grind
    | 1 => simp [minUp, maxDown, sites] at *; grind
    | r+2 => simp [minUp, maxDown, sites] at *; grind
  | mix p lo hi _ _ ih1 ih2 =>
    have a := Rat.mul_le_mul_of_nonneg_left ih1 lo
    have b := Rat.mul_le_mul_of_nonneg_left ih2 (show 0 ≤ 1-p by grind)
    rw [Run.mean]
    grind

private theorem powers {x : Rat} (lo : 0 ≤ x) (hi : x ≤ 1)
    {i j : Nat} (h : i ≤ j) : x^j ≤ x^i := by
  induction h with
  | refl => exact Rat.le_refl
  | @step j _ ih =>
    rw [Rat.pow_succ]
    have := Rat.mul_le_mul_of_nonneg_left hi (Rat.pow_nonneg (n := j) lo)
    grind

private def x : Rat := 4/5
private def q : Rat := 22/25

-- Bound the probability at the terminal count. The event of
-- never reaching the threshold is contained in this event.
theorem tail (s : Run k t) (h : Nat) :
    (4/5:Rat)^h * s.mean (fun n => if n < h then 1 else 0) ≤
    (4/5:Rat)^(sites k) * (22/25:Rat)^t := by
  have px : 0 ≤ x := by unfold x; grind
  have pq : 0 ≤ q := by unfold q; grind
  change x^h * _ ≤ x^(sites k) * q^t
  induction s with
  | done j =>
    simp only [Run.mean, Rat.pow_zero, Rat.mul_one]
    by_cases less : sites j < h
    · rw [ite_eq_left less, Rat.mul_one]
      exact powers px (by unfold x; grind) (Nat.le_of_lt less)
    · rw [ite_eq_right less, Rat.mul_zero]
      exact Rat.pow_nonneg px
  | @step j l u d lo hi pos total _ _ _ ih1 ih2 ih3 =>
    have hu := positive lo
    have a := Rat.mul_le_mul_of_nonneg_left ih1 hu
    have b := Rat.mul_le_mul_of_nonneg_left ih2 (show 0 ≤ 1-u-d by grind)
    have c := Rat.mul_le_mul_of_nonneg_left ih3 pos
    have v := Rat.mul_nonneg (Rat.pow_nonneg (n := sites j) px) (Rat.pow_nonneg (n := l) pq)
    have ul := Rat.mul_le_mul_of_nonneg_right lo v
    have dh := Rat.mul_le_mul_of_nonneg_right hi v
    rw [Run.mean]
    match j with
    | 0 => simp [minUp, maxDown, sites, Rat.pow_succ, x, q] at *; grind
    | 1 => simp [minUp, maxDown, sites, Rat.pow_succ, x, q] at *; grind
    | r+2 =>
      have shift (z : Nat) : sites (z+1) = sites z + 2 := by unfold sites; omega
      simp only [minUp, maxDown, show r+2-1 = r+1 by omega, shift, Rat.pow_succ] at *
      unfold x q at *
      grind
  | mix p lo hi _ _ ih1 ih2 =>
    have a := Rat.mul_le_mul_of_nonneg_left ih1 lo
    have b := Rat.mul_le_mul_of_nonneg_left ih2 (show 0 ≤ 1-p by grind)
    rw [Run.mean]
    grind

theorem budget {h : Nat} (s : Run 0 (4*h)) :
    s.mean (fun n => if n < h then 1 else 0) ≤ (3/4:Rat)^h := by
  have rate (j : Nat) : q^(4*j) ≤ x^j * (3/4:Rat)^j := by
    induction j with
    | zero => simp
    | succ j ih =>
      have a := Rat.mul_le_mul_of_nonneg_right ih
        (show 0 ≤ q*q*q*q by unfold q; grind)
      have b := Rat.mul_nonneg (Rat.pow_nonneg (n := j) (show 0 ≤ x by unfold x; grind))
        (Rat.pow_nonneg (n := j) (show (0:Rat) ≤ 3/4 by grind))
      rw [Nat.mul_succ]
      simp only [Rat.pow_succ]
      unfold x q at *
      grind
  apply Rat.le_of_mul_le_mul_left _ (Rat.pow_pos (n := h) (show 0 < x by unfold x; grind))
  apply Rat.le_trans (tail s h)
  have a := rate h
  have b := Rat.pow_nonneg (n := 4*h) (show 0 ≤ q by unfold q; grind)
  simp [sites]
  unfold x q at *
  grind

-- Nonvacuity at every starting count and horizon.
example (j t : Nat) : Nonempty (Run j t) := by
  induction t generalizing j with
  | zero => exact ⟨.done j⟩
  | succ _ ih =>
    have valid : minUp j ≤ 1 ∧ 0 ≤ maxDown j := by
      match j with
      | 0 => simp [minUp, maxDown]; grind
      | 1 => simp [minUp, maxDown]; grind
      | _+2 => simp [minUp, maxDown]; grind
    exact ⟨.step 1 0 valid.1 valid.2 (by decide +kernel) (by decide +kernel)
      (Classical.choice (ih _)) (Classical.choice (ih _)) (Classical.choice (ih _))⟩

example : (Run.step (k:=0) (1/3) 0 (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (.done 1) (.done 0) (.done 0)).mean (fun n => n) = 5/3 := by decide +kernel

end Universe.TwoSteps
