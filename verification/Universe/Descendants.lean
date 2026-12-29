/-!
V-012. Local integer census to weighted drift, followed by two different
ways to spend that drift. The graph-to-census implications, linearity
over the family, interpretation of hitting events and infinite limits
are outside this finite rational development.
-/
namespace Universe.Descendants

-- Upper estimates from the external contacts of one triangle.
-- With two single contacts, coincident attachments permit special
-- daughters and distinct attachments permit helpful outside erasures.
theorem census (single multiple loss daughter intact erased : Nat)
    (touch : 1 ≤ single + multiple)
    (kill : single = 1 → multiple = 0 → 2 ≤ loss)
    (children : daughter ≤ 2)
    (birth : intact ≤ if single = 1 ∧ multiple = 0 then 2 else 0)
    (death : single + multiple ≠ 2 → erased = 0)
    (pair : single = 2 → multiple = 0 → daughter + erased ≤ 4)
    (other : erased ≤ 7)
    (special : single = 0 → multiple = 1 → daughter + intact + erased = 0) :
    let old := if single = 0 ∧ multiple = 1 then 11 else 10
    60 + daughter + intact + erased + 6 ≤
      old * (3 + 2*single + 3*multiple + loss) := by
  dsimp
  split <;> split at birth <;> omega

-- One nominated outcome. afterSum is over all distinct changes.
-- tickSum is the sum of mass on ticking changes.
theorem clock (before afterSum tickSum count votes : Rat)
    (drift : afterSum + 6*count ≤ votes*before)
    (tick : tickSum ≤ 21*count) :
    (afterSum-tickSum)+(9/7)*tickSum ≤ votes*before := by
  grind

-- Applied per track before multiplying by the previous depth weight.
theorem depth (before afterSum bornSum votes : Rat)
    (drift : afterSum + 6 ≤ votes*before)
    (born : bornSum ≤ 3*21) :
    (afterSum-bornSum)+(23/21)*bornSum ≤ votes*before := by
  grind

-- A finite binary representation of a stopped experiment.
-- An intermediate binary choice can carry the conditional average
-- of its children's budgets. No physical binary transition is assumed.
inductive Test (price : Rat) : Rat → Type where
  | hit {w : Rat} (ok : price ≤ w) : Test price w
  | stop {w : Rat} (ok : 0 ≤ w) : Test price w
  | mix {w a b : Rat} (p : Rat) (lo : 0 ≤ p) (hi : p ≤ 1)
      (next : p*a + (1-p)*b ≤ w)
      (yes : Test price a) (no : Test price b) : Test price w

def Test.chance {price w : Rat} (t : Test price w) : Rat :=
  match t with
  | .hit _ => 1
  | .stop _ => 0
  | .mix p _ _ _ y n => p*y.chance + (1-p)*n.chance

theorem spend {price w : Rat} (t : Test price w) : price*t.chance ≤ w := by
  induction t with
  | hit ok => rw [Test.chance]; grind
  | stop ok => rw [Test.chance]; grind
  | mix p lo hi next _ _ iy ino =>
    have l := Rat.mul_le_mul_of_nonneg_left iy lo
    have r := Rat.mul_le_mul_of_nonneg_left ino (show 0 ≤ 1-p by grind)
    rw [Test.chance]
    grind

theorem lifetime {w a b : Rat} (j : Nat) (hw : w ≤ 11)
    (pos : 0 ≤ b) (recip : a*b = 1) (t : Test (10*a^j) w) :
    t.chance ≤ (11/10)*b^j := by
  have inv : a^j*b^j = 1 ∧ 0 ≤ b^j := by
    clear t
    induction j with
    | zero => simp only [Rat.pow_zero]; decide +kernel
    | succ j ih =>
      rw [Rat.pow_succ, Rat.pow_succ]
      have hp := Rat.mul_nonneg ih.2 pos
      have hi := ih.1
      rw [show a^j*a*(b^j*b) = a^j*b^j*(a*b) by grind, hi, recip]
      grind
  have h := Rat.mul_le_mul_of_nonneg_right (spend t) inv.2
  have ub := Rat.mul_le_mul_of_nonneg_right hw inv.2
  have eq : 10*a^j*t.chance*b^j = 10*t.chance*(a^j*b^j) := by grind
  rw [eq, inv.1] at h
  grind

theorem ticks {w : Rat} (j : Nat) (hw : w ≤ 11) (t : Test (10*(9/7)^j) w) :
    t.chance ≤ (11/10)*(7/9)^j :=
  lifetime j hw (by decide +kernel) (by decide +kernel) t

theorem generations {w : Rat} (g : Nat) (hw : w ≤ 11) (t : Test (10*(23/21)^g) w) :
    t.chance ≤ (11/10)*(21/23)^g :=
  lifetime g hw (by decide +kernel) (by decide +kernel) t

-- The potential (2/5)^(N-3) at an interior node, divided by
-- its value one level below. A hit costs 1, so spend applies.
theorem boundary (b c : Rat) (total : b+c = 1) (bias : 5*c ≤ 2*b) :
    b*(2/5)^2+c ≤ 2/5 := by
  grind

end Universe.Descendants
