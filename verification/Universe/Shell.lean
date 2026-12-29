import Std

/-!
V-037. Matching the two quadratic coefficients under a constant
change of time and length units. a,b are the positive scale factors.
s,t are the spatial and temporal action coefficients, in units
where their values at zero background equal one.
-/
namespace Universe.Shell

private theorem cancel (a x y : Rat) (p : 0 < a) (e : a*x = a*y) : x = y := by
  have f := Rat.le_of_mul_le_mul_left (show a*x ≤ a*y by grind) p
  have g := Rat.le_of_mul_le_mul_left (show a*y ≤ a*x by grind) p
  grind

theorem scales (a b s t : Rat) (pa : 0 < a) (pb : 0 < b)
    (space : s*b*b = a*b*b*b) (time : t*a*a = a*b*b*b) :
    s = a*b ∧ t*a = b*b*b := by
  constructor
  · apply cancel (b*b) _ _ (Rat.mul_pos pb pb)
    grind
  · apply cancel a _ _ pa
    grind

theorem unchangedSpace (a b t : Rat) (pa : 0 < a) (pb : 0 < b)
    (space : b*b = a*b*b*b) (time : t*a*a = a*b*b*b) :
    a*b = 1 ∧ t = b*b*b*b := by
  obtain ⟨u,v⟩ := scales a b 1 t pa pb (by grind) time
  have q := congrArg (fun x => x*b) v
  have w := congrArg (fun x => t*x) u
  grind

theorem sameSpeed (a b s : Rat) (pa : 0 < a) (pb : 0 < b)
    (space : s*b*b = a*b*b*b) (time : s*a*a = a*b*b*b) :
    a = b := by
  obtain ⟨u,v⟩ := scales a b s s pa pb space time
  rw [u] at v
  have sq := cancel b (a*a) (b*b) pb (by grind)
  apply cancel (a+b) _ _ (by grind)
  grind

theorem fixed (a b : Rat) (pa : 0 < a) (pb : 0 < b)
    (space : b*b = a*b*b*b) (time : a*a = a*b*b*b) :
    a = 1 ∧ b = 1 := by
  have u := sameSpeed a b 1 pa pb (by grind) (by grind)
  have v := (unchangedSpace a b 1 pa pb space (by grind)).1
  have q := cancel (a+1) a 1 (by grind) (by grind)
  grind

end Universe.Shell
