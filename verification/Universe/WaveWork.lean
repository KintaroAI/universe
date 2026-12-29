import Std

/-!
V-047. Twice the exchange contraction on the wave cone and the
squared norm in the physical two-dimensional transverse plane.
Use real parts and imaginary parts independently.
-/
namespace Universe.WaveWork

def exchange (m jx jy jz xx yy zz xy xz yz : Rat) : Rat :=
  2*(m*m - 2*(jx*jx+jy*jy+jz*jz) +
     xx*xx+yy*yy+zz*zz+2*(xy*xy+xz*xz+yz*yz)) -
  (-m+xx+yy+zz)*(-m+xx+yy+zz)

theorem onCone (m jx jy jz xx yy zz xy xz yz : Rat)
    (e : m = jz) (u : jx = xz) (v : jy = yz) (w : jz = zz) :
    exchange m jx jy jz xx yy zz xy xz yz = (xx-yy)*(xx-yy)+4*xy*xy := by
  unfold exchange
  grind

theorem positive (m jx jy jz xx yy zz xy xz yz : Rat)
    (e : m = jz) (u : jx = xz) (v : jy = yz) (w : jz = zz) :
    0 ≤ exchange m jx jy jz xx yy zz xy xz yz := by
  rw [onCone _ _ _ _ _ _ _ _ _ _ e u v w]
  have a : 0 ≤ (xx-yy)*(xx-yy) := by
    by_cases h : xx-yy < 0
    · have p := Rat.mul_pos (show 0 < yy-xx by grind) (show 0 < yy-xx by grind)
      grind
    · exact Rat.mul_nonneg (by grind) (by grind)
  have b : 0 ≤ xy*xy := by
    by_cases h : xy < 0
    · have p := Rat.mul_pos (show 0 < -xy by grind) (show 0 < -xy by grind)
      grind
    · exact Rat.mul_nonneg (by grind) (by grind)
  grind

theorem notConserved : exchange 0 1 0 0 0 0 0 0 0 0 = -4 := by
  unfold exchange
  grind

end Universe.WaveWork
