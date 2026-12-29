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

## Direction calculation

Let $X=(x,y,z)$ be the terminal displacement of a mark.
Cubic symmetry kills odd moments, makes the second moment
isotropic and reduces the fourth-order question to
$\mathbb E x^4=3\mathbb E x^2 y^2$. This follows by expanding
$\mathbb E(\hat n\cdot X)^4$ for arbitrary unit $\hat n$.
Equivalently the mean of

$$
H_4(X)=5(x^4+y^4+z^4)-3(x^2+y^2+z^2)^2
$$

must vanish. For a single radius this tests angular isotropy
through order four. With several radii it tests **spatial**
moments, with longer steps contributing more.

The positive squared lengths below nine have at most one orbit
each. Their representatives are $(100),(110),(111),(200),
(210),(211),(220)$, where the digits are coordinates.
None has $H_4=0$. At squared length nine the representatives
$(300)$ and $(221)$ give $162$ and $-78$ respectively. Hence the
first single-radius rule is

| Destination | Number of directions | Fraction of emissions | Copies per direction |
| --- | ---: | ---: | ---: |
| $(300)$ and its rotations | 6 | $13/40$ | 52 |
| $(221)$ and its rotations | 24 | $27/40$ | 27 |

This is 960 marks in the smallest exact integer batch at
that radius since the two multiplicities are coprime. A
continuous mean rate needs only the fractions. A packet can
arrive after five unit axial steps, allowing two waits on the
axis. The weights and routes are design inputs. The radius
nine **squared** in this enumeration corresponds to distance
three.

For completeness, the enumerator tries every single orbit and
opposite-sign pair through squared length 36. If a convex
combination gives zero, a single orbit or such a pair must
also work. There were ten supports at squared lengths
9, 17, 18, 25, 26, 27, 29, 33, 34 and 36. Each failed at
least one degree-six comparison. No unrestricted impossibility
at higher order follows.

### Simpler options with different lengths

For transport with unit axial spacing, give each of the six
axial links weight $a$ and each of twelve face diagonals
weight $b$. The leading Laplacian requires $2a+8b=2$.
The fourth moment condition gives $2a+8b=12b$. Thus
$a=1/3$ and $b=1/6$. The same normalized distribution costs
only 24 marks in an exact integer batch. Six axial links plus
eight body diagonals give weights $2/3$ and $1/12$, costing
56 marks. Both fail a sixth-order test. For the face rule
the mixed sixth moment $x^2 y^2 z^2$ is zero. The body
alternative ties that moment to $x^4 y^2$ although the
isotropic ratio would be $1:3$.

For a smooth potential on a grid of spacing $h$, divide the
link weights by $h^2$ in the Laplacian. Sign symmetry and
the two moment constraints give the local expansion

$$
L_h P=\Delta P+\frac{h^2}{12}\Delta^2 P+O(h^4).
$$

The corresponding vector measurement is
$\sum_e w_e e [P(x+h e)-P(x)]/(2h)$ with the tabulated
dimensionless weights $w_e$. Its first correction is
$h^2\nabla\Delta P/6$. Both leading corrections vanish on
smooth harmonic functions. These are local Taylor results.
A localized source and boundary can still affect the observed
error. Equal weights on the six axial links alone give the
correct second moment and an anisotropic fourth one.

## Independent angular check

For an exterior point at $r\hat n$, average the analytic
radial current from unit sources at $X$. Divide by the
current of a single central source. For equal-radius sources
the result is

$$
\mathbb E\frac{r^2(r-\hat n\cdot X)}{|r\hat n-X|^3}
=\sum_{\ell\ge0}(\ell+1)(3/r)^\ell\,
  \mathbb E P_\ell(\hat n\cdot X/3),
$$

where $P_\ell$ are Legendre polynomials. Expand
$(1-2zt+t^2)^{-1/2}$ in $t=3/r$ and differentiate the
potential in $r$ to get the series. The constant is one.
The first possible corrections are fourth and sixth order
for axes and mixture respectively.

| Radius | Six axes | Thirty directions | Reduction |
| ---: | ---: | ---: | ---: |
| 12 | 0.011680 | 0.00024072 | 48.5× |
| 24 | 0.00071569 | 0.0000036644 | 195× |
| 48 | 0.000044558 | $5.68\times10^{-8}$ | 784× |
| 96 | 0.0000027824 | $8.86\times10^{-10}$ | 3,141× |

These are the largest absolute fractional radial errors
**among the tested directions**. The last two radii also
included $(2,3,6)$. The axial exponents on that doubling
were 4.0013 and 6.0175. Both forecasts passed. Preserve the
radius-three clouds for controlled comparisons. Try using
the same local move for emitted marks and current in the
[next test](stopped.md). That choice could eliminate the
need to schedule 960 directions.

[Exact moment and angular checks](check_cloud.py), no seeds
or data files. Use Python 3.12 from the repository root.

~~~sh
python3 experiments/u003/check_cloud.py small
python3 experiments/u003/check_cloud.py reserve
~~~
