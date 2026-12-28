# U-005a.09 · Can motion change a contact clock's rate?

## Protocol before motion trials

The [echo test](echo.md) found no calibrated speed. We can still
ask whether these clocks could show a systematic rate difference
at **any** speed. Compare two clocks from a shared departure to
a shared exchange. Allow a traveler to move, with no information
about future events. No velocity in physical units is assumed.

### Prediction

Before each event suppose there are three different designated
links. Two are the contacts of clocks A and B, and the third is a
return channel. Each clock ticks only when its watched link is
selected. Halt at the first selection of the return channel. Allow
any changes of the three designations between events based only on
the past. Assume uniform sampling continues and three distinct
links can always be supplied. Predict

$$
\Pr(A=i,B=j)=\binom{i+j}{i}3^{-(i+j+1)}
$$

for the two readings at return, even with motion. Seek a more
general statement about mean readings that does not require
three distinct links. Test a negative control in which the same
link is assigned to both clocks.

### Motion fixture

Begin with a triangle and force one transfer with sharing at a
uniform oriented link. Leave A at the parent and put B on the
new child. Start both readings at zero just after this departure.
Continue with uniform pure splitting and sharing. The link from
A to B is the return channel. Its selection allows an exchange
between the two sites and ends the trial. Each site chooses one
uniform **other** link to watch and renews it on loss. Thus the
chosen contacts are distinct. The rule excluding the return
channel is an instrument choice. No site ever loses degree here.

Compare two fixtures on identical graphs. In the first both marks
stay on their sites. In the second B rides an interaction to the
new child whenever B is a selected endpoint and the new child
is adjacent to A. Stop before moving on return. On moving, B
chooses a new exterior contact. Score the current event against
the links designated **before** the move. Do not count a
relocation itself as a tick. Record actual moves.

### Finite checks

Use 65,536 graph IDs per cohort, 0–65,535 and 65,536–131,071.
Use [standard keys](../u001/dynamics.md#reproduction) (57, ID,
channel) with 4 for sites and 8, 9 for A and B contacts. Pair
the fixtures. Stop each fixture at return or 1,024 subsequent
events. Keep unfinished histories. For pure splitting there are
$5+2t$ links before event $t+1$. Use a separate finite recursion
for the unconditional probabilities of each returned cell
$i,j=0,1,2$, other returns and no return by the cutoff. Test
all eleven fractions within five binomial standard errors or five
counts, whichever is larger. Require a nonzero move in at least
10% of mobile trials to call this a useful motion control.
Require the full-sample A minus B at the bounded stop within five
standard errors of zero, including unfinished trials. Keep actual
movement groups descriptive since they are selected after the fact.

## Proof

### Equal mean readings for arbitrary routes

Immediately before event $t$, let the two observers designate one
current link each. The choices can depend on their entire past,
including relocations. Under uniform edge sampling each tick has
conditional mean $1/m_t$, where $m_t$ is the current link count.
The reading difference has zero conditional drift. It remains true
for overlapping watches and for different probabilities of motion.
A relocation can change the next watch, but cannot earn a tick for
an event that has already occurred.

For a common stopping time $T$ the decision to take event $t$
is made before its outcome is known. Sum the conditional means
of the nonnegative tick indicators over events still to be taken.
Starting the two readings at zero gives

$$
\mathbb E[A_T]=\mathbb E[B_T]
=\mathbb E\!\left[\sum_{t=1}^{T}1/m_t\right].
$$

For an unbounded stop this identity allows both means to be
infinite. A finite expected exposure suffices to compare the
means by subtraction. For a bounded common stop even the expected
squared difference has an exact expression,

$$
\mathbb E[(A_T-B_T)^2]
=2\,\mathbb E\!\left[\sum_{t=1}^{T}
\frac{\mathbf 1_{\ell_A(t)\ne\ell_B(t)}}{m_t}\right].
$$

To see this, expand the square after each event. The cross term
has zero conditional mean. The squared increment is one exactly
when a distinct watched link was selected. Equal means permit
large differences between particular readings.

### Three distinct links

There are three ways to see a relevant event. Each has conditional
probability $1/m_t$. With uniform transfer updates and at most two
new links per event, the next relevant event occurs almost surely
as long as three designations can always be maintained. While
waiting, the hazard is at least $3/(m_0+2t)$.

Even if irrelevant events change the watches, the next relevant
label is equally likely to be A, B or return. This statement holds
given every past history. Hence the successive labels are independent
uniform draws until return. An ordered string of $i+j$ ticks
followed by return has probability $3^{-(i+j+1)}$. Choosing which
$i$ labels were A proves the stated joint law. Each marginal
is geometric on zero and above with mean one and variance two.
The readings have covariance one from their shared stopping event.
If both clocks watch exactly the same link they instead agree on
every sample, eliminating the off-diagonal cells.

In the motion fixture the return link is always present before
the next draw. If the traveler hops to the child, that child has
a link to A by the motion rule. No other event besides selection
of the existing return channel can destroy it. The minimum degree
stays at least two, so both exterior contacts exist. All links are
chosen before each event, even though a move is decided afterward.

### Finite distribution

Let $P_t(i,j)$ be the **unconditional** mass still waiting with
counts $i,j$ after $t$ events. Start with $P_0(0,0)=1$. At the
next event add $P_t(i,j)/m$ to the returned cell, where $m=5+2t$.
The remaining mass satisfies

$$
P_{t+1}(i,j)=(1-3/m)P_t(i,j)
+[P_t(i-1,j)+P_t(i,j-1)]/m.
$$

Values with negative indices are zero. Counts never decrease,
so higher cells cannot affect the nine checked cells. Total
unreturned mass is $\prod_{t=0}^{1023}(1-1/(5+2t))$. This
calculation uses only the event count and three designations.
The simulations perform every graph update.

## Results

**Both fixtures passed all count and mean checks.** In confirmation
25,973 of 65,536 mobile histories involved movement, with 42,408 hops
and a maximum of 11 in one trial. Development had 26,077 histories
with movement. The comparison therefore exercised the moving rule.

| Cohort | B route | No return by 1,024 | Mean A | Mean B | A minus B ± SE | Largest scaled cell error |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Development | Fixed | 2,686 | 0.9613 | 0.9568 | +0.0045 ± 0.0054 | 0.99 |
| Development | Mobile | 2,700 | 0.9562 | 0.9563 | −0.0001 ± 0.0054 | 1.04 |
| Confirmation | Fixed | 2,734 | 0.9556 | 0.9563 | −0.0008 ± 0.0054 | 1.73 |
| Confirmation | Mobile | 2,710 | 0.9569 | 0.9560 | +0.0009 ± 0.0054 | 1.19 |

The predicted unfinished fraction was 0.0415064. At a bounded stop
the expected count of each clock is the chance of return by that
stop, 0.9584936, because all three have the same hazard. For the
negative control, copying A's contact onto a second clock at the same
site makes the (0,1) cell impossible. The distinct-link prediction
would have assigned 7,278 returns to that cell, out of 65,536.

**Conditioning on actual movement changed the answer.** In mobile
confirmation runs that included a hop, A minus B averaged
$-0.2403\pm0.0109$. In those with no hops it was
$+0.1592\pm0.0052$. The analogous development differences were
−0.2282 and +0.1507. Events involving B can both trigger its
clock and enable a move. Selecting histories after observing
movement need not give the result of assigning a motion rule
before the trial. These subgroup differences are descriptive.

The route result limits any attempt to derive a systematic
motion-dependent mean rate with one monitored contact per
observer and uniform edge sampling. Other clock mechanisms and
schedulers remain open. No measured physical speed, inertial
frame or time-dilation law has been obtained.

### Reproduction

[Simulation](race.cpp), [finite recursion and scoring](analyze_race.py).
Code `0a27a41`. Same CPU environment as [the relay](relay.md#reproduction).
Both fixtures share the same graph. A zero in `stop` means the
exchange is unfinished at the cutoff. NAS `experiments/U-005a.09/`.

~~~bash
set -euo pipefail
mountpoint -q /data
src=experiments/u005
out=/data/universe/experiments/U-005a.09
bin=$(mktemp -d)
mkdir -p "$out"
g++ -std=c++17 -O3 -fopenmp "$src/race.cpp" -o "$bin/race"
export OMP_NUM_THREADS=40
"$bin/race" 0 > "$out/development.csv"
"$bin/race" 65536 > "$out/confirmation.csv"
python3 "$src/analyze_race.py" "$out/development.csv" 0
python3 "$src/analyze_race.py" "$out/confirmation.csv" 65536
~~~
