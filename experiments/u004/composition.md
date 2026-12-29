# U-004b.01 · Can every proton emit at the same rate?

[Response class](response.md) · [What counts as a sink](../u003/emission.md) · [Research objective](../../README.md#the-central-test)

## Protocol before calculation

Give body $i$ a measured inertial mass $M_i>0$, an active
loss rate $Q_i$ (volume per time) and a passive response
$\kappa_i$ (inverse time). These are independent at first.
Work in the slow, static, nonoverlap regime with the
exterior current derived for a spherical source. Exclude
additional forces and steady outward momentum transport in
the reciprocity test. Describe the change if a field carries
net momentum. Test motion, source and composition separately.

**Prediction.** Pairwise balance of forces requires
$Q_i/M_i$ proportional to $\kappa_i$ across species. Falling
alike then requires a common active rate per inertial mass.
A universal current response with composition-dependent
emission could pass a passive test alone. Test that escape
against the active-to-passive balance of materials.

### Physical comparisons defined in advance

The comparison uses published results, already known while
choosing the tests. These are exclusion checks on *complete*
long-range mechanisms. No new experimental data or fit to
raw observations. Use these fixed inputs.

- For a reciprocal force, compute the [Eötvös ratio](https://arxiv.org/abs/2209.15488)
  for the actual titanium and platinum **alloy types**. Use
  the nominal [instrument fractions](https://arxiv.org/pdf/1909.10598#page=7)
  and compare with [tabulated charges](https://arxiv.org/pdf/1712.00856#page=7).
  Compare identical emitters per proton, per nucleon and
  per unit inertial mass. Predict $|\eta|>0.1$ for the
  proton rule and $0.0005<|\eta|<0.002$ for nucleons.
  Use the [final MICROSCOPE result](https://doi.org/10.1103/PhysRevLett.129.121102)
  as a size comparison. No interpretation of those ratios
  as exact material properties to fifteen digits.
- Give protons and neutrons independent fixed nonnegative
  weights. Normalize their sum to one. Include neutral
  electrons in the proton coefficient if desired. Tune
  their ratio using only nominal Ti/Pt alloy equality.
  Reserve the [beryllium and titanium torsion test](https://arxiv.org/abs/0712.0607)
  as a second composition direction. Try to beat a worst
  absolute ratio of $10^{-3}$ for these two pairs even
  allowing independent changes of $10^{-4}$ per nominal
  proton and neutron count per unit atomic mass of each
  material. Test feasibility at exact nominal values too.
  A feasible example rejects the two-pair forecast.
- For a composition-independent passive response and a
  proton-only active rule compare Al and Fe, normalizing
  to one of them. Predict a percent-level discrepancy.
  Use the [lunar analysis](https://arxiv.org/abs/2212.09407)
  only under its dynamical and composition assumptions.
  Also compare an opposite active sign for antimatter
  under reciprocity with the
  [antihydrogen test](https://doi.org/10.1038/s41586-023-06527-1).
- As an independent exact-count control, compare two
  separated deuterons with a helium-4 nucleus. Use
  [CODATA masses](https://physics.nist.gov/cuu/Constants/Table/allascii.txt).
  Test whether *any* weighting of protons and neutrons
  alone can give exact mass proportionality even for
  these equal-count arrangements. No nuclear dynamics
  is being modeled. No claim of a free-fall comparison
  on those nuclei.

The $10^{-4}$ perturbation is a sensitivity experiment. It is
not a measured composition uncertainty. Use exact rational
arithmetic on nominal inputs and Z3 for the exclusions.
V-032 will check the relation between force balance and
the two responses. Report what this does and does not imply
for a proton in isolation.

## What has to agree

Write $A_i=Q_i/M_i$. Remove the common $M_iM_j/(4\pi r^2)$
from the forces on the line of centers. The two magnitudes for
positive rates are $\kappa_i A_j$ and $\kappa_j A_i$. Balancing
against **one** nonzero reference fixes the ratio of passive
to active coefficients for every species. This also balances
any pair. Hence if the same positive $\kappa$ describes every
test body, $Q/M$ must be constant. Its value would be
$4\pi G/\kappa$ in the proposed normalization.

For a quantitative version let $D(x,y)=2(x-y)/(x+y)$ and set
$p=D(\kappa_i,\kappa_j)$, $a=D(A_i,A_j)$,
$h=D(\kappa_i A_j,\kappa_j A_i)$. Multiplication gives

$$
h(4-pa)=4(p-a).
$$

Equal passive accelerations give $h=-a$. Zero pair residual
gives $p=a$. [V-032](../../verification/Universe/Reciprocity.lean)
checks the cross products over rationals. If there are more
carriers of momentum, the missing force has to appear as a
change in their momentum or as a boundary flux. A time-independent
bound field with zero net momentum export cannot hide it.

## What fixed constituents would predict

The nominal $z=Z/A_r$ and $n=(B-Z)/A_r$ count protons and
neutrons per atomic mass unit, including isotope averages.
The input and first three numerical columns of the check
use [Fayet, Tables I and II](https://arxiv.org/pdf/1712.00856#page=7)
and the [instrument alloys](https://arxiv.org/pdf/1909.10598#page=7).
Use mass fractions for the mixture. We recover all six printed
charges within $10^{-5}$. Use [Be](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Be)
and [Fe](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ascii=ascii&ele=Fe)
from NIST. The second pair uses bulk Be and Ti, omitting such
details as surface plating.

| Specific rate under reciprocity | Ti alloy vs Pt alloy | Be vs Ti |
| --- | ---: | ---: |
| Proton count $z$ | +0.132009 | −0.034896 |
| Nucleon count $z+n$ | +0.00079123 | −0.00242391 |
| Tuned first pair, $0.986120z+n$ before rounding | 0 | −0.00221899 |
| Total inertia, common rate | 0 | 0 |

These rows give the **model's fractional differential acceleration**
in a common source field. Compare the first column with
$(-1.5\pm2.3_{\rm stat}\pm1.5_{\rm syst})\times10^{-15}$
from [MICROSCOPE](https://arxiv.org/abs/2209.15488) and the second
with $(0.3\pm1.8)\times10^{-13}$ from
[Schlamminger et al., Eq. 2](https://arxiv.org/pdf/0712.0607#page=3).
The gaps are large enough for an exclusion of these complete
unscreened models. These rounded nominal charges would be
inadequate for a precision bound on a small added force.

**Does any choice of two weights work?** Set $b_i=az_i+(1-a)n_i$
with $0\le a\le1$, excluding zero overall coupling. Individual
tests each admit exact equality. With nominal inputs, the smallest
attainable worst $|\eta|$ across both is about 0.00176220.
This additional diagnostic uses 40 bisections of rational feasibility
and an explicit witness at the feasible end. With independent errors
in $z_i,n_i$ bounded by $\delta$, the error in $b_i$ is at most
$\delta$. For a possible ratio at most $\epsilon$ in absolute value
it is necessary that

$$
|b_i-b_j| \le \epsilon ((b_i+b_j)/2+\delta)+2\delta .
$$

Z3 found these linear constraints incompatible at $\epsilon=10^{-3}$
both for $\delta=0$ and for $\delta=10^{-4}$. This sensitivity
check does not assign probabilities to input errors.

## Other ways the simple rule breaks

- **Universal response only.** Normalize the active-to-passive
  ratio on iron. A proton source then gives aluminium **3.49%**
  more active strength per passive mass. The
  [lunar comparison](https://arxiv.org/pdf/2212.09407#page=3)
  quotes a limit of $3.9\times10^{-14}$, conditional on the
  adopted lunar interior, orientation and orbital model. This
  comparison presumes that no compensating flux or extra force
  changes the lunar dynamics.
- **Equal constituent counts.** $2m_d=6.6871675536\times10^{-27}$
  kg and $m_\alpha=6.6446573450\times10^{-27}$ kg using
  [CODATA 2022](https://physics.nist.gov/cuu/Constants/Table/allascii.txt).
  Both arrangements have exactly two protons and two neutrons.
  Giving them equal total emission produces a 0.00637725
  contrast in rate per inertia. Any fixed weights, even signed,
  fail exact proportionality to these different masses at
  nonzero universal slope. A successful description must
  account for a change with binding.
- **Opposite active sign.** A reciprocal law would reverse the
  acceleration of a positive-inertia test body as well. The
  [ALPHA-g antihydrogen observation](https://doi.org/10.1038/s41586-023-06527-1)
  gives a downward acceleration of $(0.75\pm0.13\pm0.16)g$,
  with experimental and simulation uncertainties respectively.
  The sign rules out simple equal-strength repulsion here.
  This is a passive measurement.

**Decision.** Retain the isolated proton as a prototype. Require
its environment to change the effective loss or to contribute
additional losses tied to the inertia of the *whole system*.
A change in total field energy is a candidate source of that
correction. The static checks do not provide it. Test a single
coupling that gives emission and response together.

~~~sh
.venv/bin/python experiments/u004/check_composition.py
.venv/bin/python tools/verify.py
~~~

The [arithmetic and solver check](check_composition.py) needs only
the pinned verification environment. There are no random samples.
