# U-001g.01 · Can a single change run in both directions?

## Question before enumeration

Return to [the simplicity question](../../docs/foundations.md#could-splitting-and-merging-be-one-operation).
The present rule combines a restricted kind of split with unrestricted
contraction. Which of those contractions could **actually be undone**
by the same split rule? Check this before changing the dynamics.
Work on graph adjacency only. Forget birth order, carrier bits and
marker histories. Keep vertex labels during each comparison. No
embedding or new dimensions enter the test.

For a proposed contraction of a child $w$ into a surviving parent
$v$, let $c$ be their number of common neighbors and $e$ the
number of neighbors of $w$ besides $v$ and those common neighbors.
Predict exact recovery on splitting $v$ with a new child labeled
$w$ just in these cases.

1. A single link on two sites, using the singleton boundary action.
2. $e=1$, $c=0$ and $\deg v=1$, using the one-neighbor fallback.
3. $e=1$ and $c=1$, using ordinary transfer with sharing.

Check every oriented link on every connected labeled graph with
two through six sites. Contract first, then explicitly enumerate
the admissible splits of the survivor and compare full edge sets.
Count oriented successes, links with at least one possible direction,
and graphs with no legal inverse. Require exact agreement and a
unique recovering choice per eligible orientation, treating the
boundary as one choice. Predict some obstructions already by
four sites. A mismatch requires a counterexample and a revision
before simulation. No random draws or fitted constants enter.
