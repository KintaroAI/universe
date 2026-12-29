# U-004a.11 · How far must a disturbance go for clean uniform translation?

[Compact-source obstruction](radiation.md) · [Flight time](moving.md) · [Static walk](../u003/stopped.md)

## Forecast before calculation

Compare three changes of the emitter on the same undamped
grid. Preserve a positive unit loss per launch and the
earlier measurement of energy. A bounded field energy
under prescribed uniform motion is the target here.
A power supplied to the field is allowed by other models.

1. **Local probabilistic motion.** Allow unbounded travel
   times and lengths via a transient, translation-invariant
   finite-state mark with finite displacement and time per
   elementary transition. Test a geometric stop clock and
   a direction-persistent example. Predict that rational
   generating functions still obey the resonance obstruction
   if the denominator is nonzero at the origin. Specify
   which long-time or startup conditions this uses.
2. **Clean fractional translation.** Consider a profile
   transported along the motion axis whose sampled Fourier
   series changes by the exact translation phase, with no
   other temporal frequencies. Use positive normalized site
   weights, finite second moment and a centered start at
   an integer site. Predict a sharp minimum root mean square
   width of one cell along that axis. Use the parity of the
   zeroth and second moments at the edge of the Brillouin
   zone. Seek a nonnegative profile attaining the bound.
   Test integer and half phases and reserve phases
   1/8, 3/10, 5/8 and 11/12. Check against independent
   Fourier coefficients and bound the tails. V-036 will
   check the finite moment implication. This requirement
   is stronger than canceling only resonant frequencies.
3. **Causal scheduling.** Try to realize that profile with
   finite mean delay, using links of length one taking at
   least two updates. Use the speeds from the two spectral
   checks and a third rational speed below the smallest
   axial phase speed. Demand nonnegative rates, unit mass,
   a causal route from each launch to its assigned endpoint
   and no knowledge of future source motion. Record the
   effect of turning on at a finite time and what happens
   if a finite travel cap is imposed. Separate an existence
   argument from emergence on the graph.
4. For an explicit success, compare the wave energy of
   the mean with the fluctuations of individual random
   losses. Predict linear growth of the latter under
   independent terminal choices of individual unit marks.
   Look for a positive lower bound without a seed sweep.
   Preserve failed cases. No measurement of physical
   gravitational radiation is being attempted.

## What a long trip changes

### A finite set of memory states is not enough in a homogeneous walk

For a finite-state mark let each transition have a finite
choice of integer delays and displacements. The transition
matrix $K$ in Fourier variables weights each continuation
by $e^{i\omega T-ik\cdot X}$. Terminal events give a
column $b$ with the same convention. Assume translation
invariance, fixed probabilities, no interactions with other
marks and transience from all included states. For initial
row $r$, the endpoint multiplier is

$$
H=r(I-K)^{-1}b .
$$

At zero frequency this is one when absorption is certain.
The continuation matrix there is transient. Its powers bound
the absolute values of all the twisted transition powers.
Hence the inverse exists on the real frequency torus. This
gives rational functions of the phase variables with
denominator nonzero at unit phases. This includes a geometric
stop clock, for which the multiplier is simply
$q/[1-(1-q)e^{i\omega T}\phi(k)]$ with $\phi$ the single-hop
transform and $q>0$ the stop probability.

For a compact repeating launch pattern, the mean terminal
history in operation since the infinite past repeats with
the same translation. Its cycle amplitude on the resonant
sheet is the launch amplitude times $H$ for a common filter.
A delayed arrival crossing a cycle boundary introduces no
extra factor on resonance, since
$e^{iN\omega-ik_xp}=1$. Different filters for a finite
number of launch types give a finite sum. Clearing
denominators in the [polynomial obstruction](radiation.md)
still gives nonzero total at the origin. Some resonance
therefore survives. Continuity of the resulting cycle
amplitude near a regular point gives the same strip bound.

Starting launches at a finite time omits earlier marks.
The sum over future times of their missing expected count
is finite for finite mean delay and bounded launches per
step. The associated change in the Fourier energy **norm**
is bounded by $h$ times that count, from the one-impulse
response in U-004a.10. Such a change cannot absorb unbounded
growth. A finite-state rule on an **inhomogeneous** or
evolving graph need not have this rational form.

## An exact, wider solution for the mean

Use $u$ cells per update, so here $u=v/2$. Seek a line
of nonnegative weights whose discrete Fourier amplitude is
$H(k)e^{-ika}$ at every fractional center $a$, $-\pi\le k\le\pi$.
The velocity enters only in the change of $a$. No additional
time harmonics. Consider the established
[Bohman window](https://www.mathworks.com/help/signal/ref/bohmanwin.html)
in this normalization,

$$
H(k)=\frac{(\pi-|k|)\cos k+\sin|k|}{\pi}.
$$

Its inverse coefficients after translation are

$$
f(j-a)=\frac{4\cos^2(\pi(j-a)/2)}
             {\pi^2[1-(j-a)^2]^2},\qquad f(\pm1)=\frac14 .
$$

This follows by integrating $H(k)\cos(kx)/\pi$ on
$[0,\pi]$. Equivalently, $H$ is the normalized autocorrelation
of $\cos k$ restricted to $[-\pi/2,\pi/2]$, whose transform
squared gives the positive weights. The $O(|j|^{-4})$ tails
give a finite second moment. Differentiating the transform
at zero gives total one, mean $a$ and variance one at
every phase. The formula specifies a terminal distribution,
without explaining how a core would compute it.

### Why a full cell of spread is necessary

Suppose the Fourier series is $H(k)$ at an integer center
and $H(k)e^{-ika}$ at just one noninteger center, with
finite second moments. Both series and two derivatives
are periodic and continuous. Matching values at the two
ends first forces $H(\pi)=0$ because the added phases
differ. Matching the first derivatives then gives
$H'(\pi)=0$ and repeating gives $H''(\pi)=0$.
The first and last of these equalities give equal total
weight **and** equal raw second moment on odd and even
sites at integer phase. Every odd site has $j^2\ge1$,
so its sector contributes at least $1/2$. The overall
second moment is at least **one**. This applies to the
longitudinal marginal in higher dimensions as well.
[V-036](../../verification/Universe/Width.lean) checks the
finite rational inequality under those parity identities.
The displayed profile attains the bound. This is a bound
for exact fractional translation, a stronger requirement
than suppressing only resonances.

### Bound the energy

For either lattice and fixed $k_x$, the smallest spatial
eigenvalue occurs at $k_y=k_z=0$. Check the four transverse
cosine corners by multilinearity. Hence for $0\le|k_x|\le\pi$

$$
\omega\ge 2\arcsin\left(\tfrac12\sin(|k_x|/2)\right)
\ge |k_x|/3,
$$

the last inequality following from concavity and the chord
to $\pi$. Also $\omega\le 2\pi/3$. When $|u|<1/3$ the
temporal phase mismatch satisfies

$$
(1-3|u|)\omega \le |\omega-u k_x|\le\pi .
$$

Consequently the partial Fourier response norm at each mode
is bounded by $h\pi/[(1-3|u|)\omega]$ for one unit of loss
per step. Its square is integrable in three dimensions.
The energy of the mean field is **uniformly bounded**.
In wave-speed units this covers $|v|<2/3$. There is no
claim of impossibility above that speed. This comparison
addresses energy growth on a grid, not exact rotational
symmetry or agreement with every continuum trajectory.

## A causal route under constant translation

Take $u=p/N$, $D=\lfloor N/2\rfloor-|p|\ge1$. At a launch
whose prescribed continuous center is $b+a$ with $b$ an
integer and $0\le a<1$, launch from $b$. Pick $j$ with weight
$f(j-a)$. Set $m=\max(1,\lceil |j|/D\rceil)$ and assign the
terminal site $b+j+mp$ after $mN$ updates. This uses only
phase and velocity at launch. The route needs at most
$|j|+m|p|\le m\lfloor N/2\rfloor$ steps of length one.
Allow waiting and at least two updates per hop.

In steady operation each requested offset at a given phase
has a matching launch exactly $m$ cycles earlier at the
same fractional phase. This reproduces the desired **mean**
loss at every time. The expected cycles per mark satisfy
$\mathbb E m\le1+\sqrt{1+a^2}/D$ using the second moment.
Thus a finite start has only a finite cumulative missing
load, as above. The rule avoids a prediction of future
acceleration by assuming the existing velocity will persist.
It needs an unbounded choice of route length and enough
memory to follow it. A hard cap would return to U-004a.10.

### The cost of integer events

Mean translation can be quiet while individual histories
are noisy. Assume independent choices, one unit mark
per step. With a finite start, each launch contributes
a random vector in the Fourier energy norm, zero before
its terminal time and otherwise of norm $h$.
Independence adds the variances. For one launch use
$\operatorname{Var}(V)=\sum_{i<j}p_i p_j
\|V_i-V_j\|^2$. Consider only integer-phase launches and
the three choices $-1,0,1$. They all end after one cycle,
at distinct sites. Their impulse responses have squared
pair distance $2h^2$ by Fourier orthogonality, retained
at every later observation. With $p_0=4/\pi^2$ and
$p_{\pm1}=1/4$, each completed such launch adds at least

$$
2h^2(2p_0p_1+p_1^2)>0.0331
$$

to the expected wave energy above the energy of the mean.
The upper bound per independent mark is $h^2$. This
proves linear growth of that excess for this schedule.
Replacing one mark by many independent smaller weights
reduces the variance at a fixed mean. Correlated integer
losses or a different transport rule require another test.

## Checks

[Coefficient, delay, filter and variance tests](check_guided.py)

~~~sh
.venv/bin/python experiments/u004/check_guided.py simple
.venv/bin/python experiments/u004/check_guided.py reserve
~~~

Direct quadrature and the formula agreed within
$6.2\times10^{-16}$ on 54 coefficients. The largest omitted
weight beyond 384 at the six phases was
$2.39\times10^{-9}$. The mass, first and second moments and
transforms matched within tail bounds. For moment $k=0,1,2$
use $2(L-1)^{k-3}/(3-k)$ beyond $|j|=L\ge2$ by comparison
with an integral of $(|j|-1)^{k-4}$. Both a geometric and
a direction-persistent mark matched their rational filters.
All 12,825 finite travel checks passed. At $u=-1/8,1/10,2/7$
the partial mean delays were 8.04, 10.02 and 8.22 updates,
respectively, with upper bounds 11.78, 13.54 and 16.90.
At $u=1/8$, folding the tail onto the anchor left the
example resonant amplitude at 0.00446 for cap 4 and
$8.77\times10^{-7}$ for cap 64. The five-site variance
control gave 0.04393.

**Decision.** A useful benchmark exists for a mean emitter,
at the price of unbounded reach, tracking memory and a
specific shape. Independent unit losses spoil its energy
advantage. Before adopting a special schedule, test
[irregular compact histories](tube.md).
