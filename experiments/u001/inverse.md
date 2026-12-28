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

## Local result

**Most contractions in the exhaustive set cannot be reversed.**
The three cases above are necessary and sufficient. A split
joining a new child to $v$ transfers exactly one distinct link
to $x$, so $x$ must be the unique exclusive neighbor. Sharing
makes exactly one other neighbor $y$ common to $v$ and $w$.
If there is no $y$, the parent had only $x$ originally and
has only $w$ afterward. Conversely, contract $w$ into $v$.
In each listed case this restores precisely the required parent
neighborhood. Transfer the unique $x$ and share the unique $y$
if present to recover every original edge. The singleton case
uses its own boundary action.

| Sites | Graphs | Oriented proposals | Unique recoveries | Links reversible in some orientation | Graphs without any inverse |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 1 | 2 | 2 | 1 | 0 |
| 3 | 4 | 18 | 6 | 6 | 1 |
| 4 | 38 | 288 | 72 | 72 | 8 |
| 5 | 728 | 8,280 | 1,920 | 1,440 | 203 |
| 6 | 26,704 | 428,400 | 85,200 | 65,040 | 6,067 |
| Total | 27,475 | 436,988 | 87,200 | 66,559 | 6,279 |

All [enumerated recoveries](check_inverse.py) agreed. The smallest
obstruction is a triangle. Merging any link yields a pair whose
only split makes a three-site path. The counts weight labeled
graphs and their links. They do not estimate how often the
growing model encounters a blocked configuration.

Reproduce with `python3 experiments/u001/check_inverse.py`, Python
3.12.3 standard library on CPU. Output at
`experiments/U-001g.01/check.txt` on the NAS.
