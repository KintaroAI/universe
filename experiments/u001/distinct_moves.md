# U-001g.14 · Does a hidden parent choice affect the growth bias?

## Protocol before enumeration

The [uniform legal rule](balanced_growth.md) counts complete
choices. Suppose a split removes the edge between $v$ and
$x$, inserts $w$ between them and joins $w$ to $y$. If both
$v$ and $x$ already touch $y$, either could have been the
parent. Both choices leave **exactly the same adjacency on
the same identities**. Likewise two legal contractions can
erase the same site and restore the same link. Counting
complete instructions may give one observable change
extra weight.

Try a minimal alternative with no arrow, shape preference,
fitted coin or new state. Give equal weight to each distinct
next adjacency on the live identity set, using one fixed
fresh identity for a birth. Keep track of which old identity
survives. Do not identify outputs related only by a permutation.
This tests an assumption underlying the apparent 95.17%
split fraction and the interpretation of the local clock.

### First decision

1. Enumerate every connected labeled graph at sizes one
   through five. Generate all legal splits and inverses by
   direct construction. Group by resulting live identities
   and **full** link set, then compare with local predictions.
   Hold six sites out until the prediction and code are
   fixed. No random draws are needed.
2. Predict at most two instructions per output. For $n\ge3$,
   predict that the count of distinct births is $B-3T$,
   where $B$ counts complete births and $T$ counts triangles.
   For distinct deaths subtract from $C$ the number of
   degree-three children whose neighbors induce a three-site
   path. Check separately the singleton, pair and the reverse
   of the two-leaf split on a three-site path. Report the
   smallest counterexample and narrow the formula if needed.
3. Test whether each distinct change has one reverse change
   with the deleted identity restored. After forgetting all
   labels, check [detailed balance](balance.md) using the
   new total choice count divided by automorphism count.
   Verify both the singleton boundary and all cycles through
   a ceiling of six. Count outward actions as stays there.
4. Compare the birth fraction to complete sampling and
   check whether the [density bound](branch_bias.md) survives.
   Freeze any proposed general inequality before inspecting
   the held-out size. Look for an analytic proof or explicit
   obstruction. A finite search alone cannot settle it.

If successful, specify a separate replication using the
previous geometry and clock controls on fresh paired histories
before running large trials. If the local description fails,
test whether graph changes or records carry the missing
information. A new instrument cannot be assumed to identify
a parent if two choices are indistinguishable to it.
