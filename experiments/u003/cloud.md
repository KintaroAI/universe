# U-003b.03 · Isotropic emission and current on a supplied lattice

[Transport](current.md) · [Probe test](../u004/response.md) · [Why a merger matters](emission.md)

## Protocol before checks

Use a cubic lattice of unit spacing as a fixture. One emitted
mark is passed between existing sites and causes one merger
at a finite endpoint. Use the site location of the removed
ordinary unit in the count. Affected cells can hold many sites.
A fixed background lattice, collision range, assigned emission
directions, transmission and smoothing to mean loss are all
supplied here. The cell is a small reference volume. It is
not itself a single site.

Compare six axial directions with a cubic-symmetric distribution
on integer sites at one Euclidean radius. Test all permutations
and sign changes of each destination. Require a distribution
with no second or fourth directional bias, measured by matching
all monomials through degree four with an isotropic continuous
shell. For this choice also seek the least reach in lattice
units and the least integer number of complete emissions if
all endpoints in each orbit of the cubic group are used with
the same multiplicity. Test whether sixth order also follows.
The source comparison at the same physical radius keeps total
rate and travel time fixed.

- Predict that radius 3 permits the first positive mixture,
  using the axes and permutations of $(2,2,1)$. Expect axial
  fraction $13/40$. Check every smaller integer squared
  distance. Reject minimality on a smaller positive solution.
  Reserve the radii through 6 and degree six for a second
  comparison. Seek a simpler competing construction that
  permits noninteger radius or more than one radius. No
  tuning against measured attraction.
- For the current compare nearest axial links with the same
  links plus face diagonals. Choose positive weights to match
  the radial second and fourth moments up to a common fourth
  coefficient, with unit leading Laplacian. Predict a unique
  ratio of two to one in favor of axial links **per link**.
  Test failure at sixth order. Reserve unequal edge lengths
  in projection and a body-diagonal alternative.
- Independently integrate the potential of discrete collision
  endpoints and their vector contribution using the continuum
  solution. Compare the axial and mixed cases on spheres of
  radius 12 and 24 along axes, face and body diagonals.
  Predict better than tenfold reduction of the maximum relative
  radial error at both radii, with the leading far error
  improving from fourth to sixth power in inverse distance.
  Reserve a nonaxial direction $(2,3,6)$ and radii 48 and 96.
  Decide power from the last two axial errors within 0.2.
  These are angular controls, before measuring lattice error.

Use exact counts and moments, then floating point for continuum
field errors. Compare alternate positive solutions by support
size, path length and time as well as order. Record source
anisotropy separately from propagation and probe errors. Pass
the frozen choices to the local solver even if one control
fails, retaining that failure in scope. No random draws.
