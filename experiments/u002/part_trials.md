# U-002a.09 · A graph-only census of local witnesses

## Protocol before growth

The [part tests](parts.md) can detect every unfilled
circuit from pure growth. A seven-site counterexample
is accessible with erasures. Determine which behavior
is typical on the unrestricted distinct graph starting
from one. Use adjacency only. No chosen link, signs,
observer records, old-loop detector, feedback or change
to the graph rule.

At 256, 1,024, 4,096 and 16,384 sites, compute

- The rank $b$ of unfilled circuits, rank from all
  part tests, rank from all uncovered links, maximum
  excess over the two local tests and fraction of
  graphs with a miss. Compute the three ranks from
  the snapshot itself. A bare link cannot detect a
  bridge. Use rank, not just the number of links.
- Fraction of sites witnessing some circuit of length
  four through two **different** parts of their own
  neighborhood. Repeat with a cap of eight. Compare
  with requiring at least one of the two incident
  links to have no triangle, and with merely having
  at least two parts. Report fractions over all sites.
- Check all calculations through 256 by comparing with
  the previous binary observer in a tree gauge, all
  incident part signs, lifted shortest paths and direct
  square search. Validate on IDs 3594–3601, reserve
  3602–3617 for replay. Benchmark through full size on
  3618–3621. Verify graph and observation equality
  between builds with and without the extra checks.
  No births skipped. Use eight times final population
  as the cap. Require every crossing.

Use two groups of 512 histories, 138000–138511 and
138512–139023. Require all eligible, nonzero rank
at final size, and three graph standard errors for
every numerical margin in both groups. Compare the
following predictions independently at 16,384.

1. Expect over 99% of rank visible by parts within
   each graph on average. Test the stronger forecast
   of **no** silent dimension in any snapshot at any
   of the four sizes. A single failure defeats it.
   Expect positive gain over the uncovered links alone.
2. Expect over 25% of all sites with a visible square
   and over 50% with a visible return within eight.
   Predict positive advantage of parts over uncovered
   incident links for square recognition.
3. Test whether visible square frequency is stable to
   within two percentage points on average from 4,096
   to 16,384. Use absolute paired difference of means
   plus three paired errors. Stable supply is compatible
   with rapid destruction and replacement. Follow
   individual circuits separately before interpreting
   persistence.

A site recognizes a circuit given the two neighbors
it uses. Existence of such a circuit is computed by
the analysis. Neither propagation in time nor internal
memory has been supplied by this measurement.

## Methods and controls

Build a [partition](parts.hpp) of the directed ends
of all links. Each triangle joins the two ends at each
of its corners. Joining also across every link gives
the separated component count. For uncovered links,
let $u$ be their count and $c$ the component count
after removing all of them, including isolated sites.
Even edge sets missed by this smaller test live on that
remaining graph. Subtract its cycle dimension from
the full one to get $u-c+1$. All triangle boundaries
are in the kernel. Sparse elimination over triangle
rows gives $b$ independently.

For short returns, run the multi-source search with
the parts as labels. For the comparison, give each
uncovered link a unique label and all other incident
links the same label. This recognizes a path between
neighbors when at least one of the two links at this
site is uncovered. Do not count a witness available
only at a different site.

The [measurement program](part_trials.cpp) matched
the old approach on 3594–3601, including an independent
tree gauge for the whole rank and direct elimination
of all star signs and all uncovered-link signs modulo
vertex flips. Both runs also check the ring failure
through twelve. The validation and plain outputs
matched, taking .13 and .10 s with eight host threads
on the final build. The stability forecast was
inconclusive on those eight checks. No change to
the registered thresholds.
