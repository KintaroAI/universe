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
