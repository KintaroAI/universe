# U-002a.10 · Does an individual circuit have to expand?

## Protocol before enumeration and tests

There is a steady [supply of short circuits](part_trials.md)
in snapshots of graphs grown from one. Follow one such
circuit through **every** intervening change. Can it
replace its corners while keeping a bounded perimeter?
Allow the number of corners itself to change. Remove
the external sign and use only adjacency and the
correspondence of the circuit at consecutive changes.

### A fixed rule for following the circuit

Start with any simple circuit of length $k\ge4$ with
no chord and no single outside site adjacent to the
entire circuit. These are necessary conditions for
a shortest unfilled circuit. They include some filled
ones as well. Use uniform distinct changes, no ceiling
or feedback, and these updates.

- For a birth on a circuit link, insert the child.
  If the child also links to the preceding or following
  corner, drop the bypassed corner and keep the length.
  This is the elementary slide across the new triangle.
  On all other births keep the old circuit.
- When a corner is erased, try each compatible contraction
  onto an adjacent site. Suppress consecutive duplicates
  around the circuit. Retain only a simple circuit of
  length at least four with no chord or common hub. On
  any other erasure retain the existing circuit subject
  to the same tests. Stop if there is no continuation.
- Test the prediction of a unique surviving continuation
  as an unoriented circuit. No jumping to alternative
  long routes, no deleting newly formed chords, no revival
  after failure. Count a change by the resulting graph
  even if two parents yield it.

### Predictions

Let $q$ count distinct outside sites touching the
circuit. Write $Z$ for the current number of votes.
Test every claim also from prepared graphs, including
ones rarely visited from one.

1. Count all extensions $F$ and potential shortenings
   $S$, before charging failures. Expect $F\ge S+q$,
   including equality examples. Test whether a stronger
   uniform multiplicative bias fails. Try an almost
   complete wheel with one missing spoke.
2. Let $K>k$ be an integer. Stop on loss or first
   reaching $K$. Score an active circuit by its length
   minus $1/10$ when it is the entire graph. Score exit
   by $K$. Predict a conditional mean gain at least
   $4/(5Z)$. Test the resulting expected bound for
   a continuously renewed unit clock and the almost
   sure failure of confinement.
3. An unbounded peak still allows infinitely many
   returns to small size. Try a decreasing positive
   potential $f_k$ with $f_{k-1}/f_k=1+1/(2k)$ and
   $d_k=f_k-f_{k+1}$. Score a live circuit by
   $f_k+\mathbf 1_{q\le1}d_k/20$, a dead one by zero.
   Predict nonpositive drift. In particular test
   whether **every continuously surviving track tends
   to infinite length almost surely**. Look for a
   failure without the correction. This makes no
   prediction that a track survives forever.
4. Enumerate all eligible circuits in connected labeled
   graphs up to five sites, all distinct splits and
   inverses and all compatible carriers. Freeze before
   six, all seven-site shapes, rings, nearly complete
   wheels and larger exceptional fixtures. Use exact
   integer or rational comparisons. Check drift and
   correction terms separately. Formalize the key
   inequalities in Lean (V-020). Retain counterexamples.
   No random trials until those checks pass or a revised
   scope is documented.

This is a material rule for individual perimeter links.
A lower bound on their number does not by itself bound
graph diameter, fixed-radius access using shortcuts
through other sites, or the size of a different circuit
representing the same distinction.
