# U-002b.06 · Repair of the same triangle under four conditions

## Protocol before trials

[Global repair is impossible](scar.md) after the external
subdivision under the local restriction. A seven-site
example allows a local repair. Measure how frequently
three records can recover in a growing world. Start from
one with the restricted rule. At the first 127 sites
choose a uniform edge with exactly one common neighbor.
Mark its two endpoints and the common neighbor. Clone
the entire state and random streams.

- In one copy perform the admitted split of that edge
  with the unique third site. In another insert the
  child with no third link. In both cases the two old
  endpoints lose their direct link. Count neither
  intervention as a natural change. Only the first
  has an immediate allowed inverse.
- Continue each disturbance both with and without
  protection. This tests the added restriction on the
  same pre-intervention structures. The unprotected
  copies deliberately leave the initial rule. In each
  case a single marked record follows the sampled
  compatible carrier on an erasure and stays put at
  births. Merging two roles is failure. Count a recovery
  when three distinct roles again form a triangle.
  Record separately whether the identical original
  sites recovered, whether the first change was an
  immediate undo and whether **any** consistent sequence
  of carriers could have recovered.

Take the first crossing of 512 sites, four times the
post-intervention size, as primary. Continue the ledger
even after success or coalescence. For the restricted
copies also compare equal readings of an independent
local instrument. Place its center uniformly on an
unmarked original site excluding the marked triple,
follow its carrier on deletion, and nominate one
available outcome in advance. Count a tick on that
change only. Compare repair by the first and fourth
ticks. Credit the change on the deadline. Run the
restricted copies to the later of the population and
clock deadlines. The unrestricted comparison uses
only the primary population crossing.

The instrument needs no global timer. At a center
choose a neighbor with at most one common neighbor.
If one exists use it as the third site, otherwise
nominate another neighbor of the center or its blank.
Retain a valid nomination unless a change touches
the local information used for the choice. Test
continued eligibility after damage before using
the instrument. A singleton is silent.

### Allocation and decisions

Use the existing `(60, ID, channel)` graph streams and
`(73, ID, 0)` for initial edge and center draws. Use
IDs 3098–3105 for validation including direct inspection
after every change. Use 4,096 worlds per cohort, IDs
37000–41095 and 41096–45191. Keep a cap of 131,072
natural changes from one on each path. Log misses and
withhold any comparison with incomplete data. If no
eligible edge exists at detection, report and exclude
that world. Require coverage in at least 95% of worlds.
No replacement IDs. Use paired differences between
the binary records in each world. Report graph means
and sample standard errors and require the stated
direction to exceed three such errors in both cohorts.

1. Predict higher primary single-record repair for
   admitted than external subdivisions under protection,
   including at the two internal deadlines. Require
   strict agreement with the corresponding conserved
   $J$ throughout the validation runs and at every
   population crossing in production under protection.
2. At equal population predict higher admitted repair
   under protection than without it. Do **not** expect
   a replicated advantage after external damage. Keep
   both signs and do not treat a failed advantage as
   equivalence.
3. Predict at least one instance per cohort of local
   single-record repair after external damage under
   protection, with the global defect intact. Test the
   same case for restoration of the original identities.
   A lack of observations cannot establish impossibility.
   Compare both endpoints with all-carrier possibility.

Investigate an apparent effect from different numbers
of changes using the common tick readings within the
protected arms. A local triangle at some later time
does not by itself identify what carried the record.

## Clock validity and checks before opening the cohorts

Every neighborhood is still a forest immediately after
either disturbance. The external subdivision removes
links from the neighborhood of each old common neighbor.
At each old endpoint it replaces a neighbor by an
isolated new neighbor. The new site sees two unlinked
neighbors. Protected births and deaths preserve the
forest property in both directions. A shared birth
with an uncovered link adds a leaf at the third site,
replaces an isolated neighbor by a leaf at the acting
endpoint, and exchanges isolated neighbors at the other
end. A common choice subdivides an edge among the third
site's neighbors and exchanges leaves in the other two
neighborhoods. The child's own neighborhood is a forest.
The blank and singleton cases only alter isolated
neighbors. These descriptions reverse on erasure.

Let $a_i$ count the components of each nonempty
neighborhood. Then $3T=\sum_i(k_i-a_i)\le2m-n$.
Here $J=0$ or $-1$, so $m\le 2n-3-3J\le2n$.
The [clock proof](../u005/face_clock.md) used only this
edge bound, the forest property and the local census.
It extends to both protected copies. Renew by the first
eligible neighbor in current adjacency order, using
the first other contact when a choice is needed.
Carrier movement follows the fair instruction on a tie.

The initial reference build used the wrong guard for
the earlier tracker. Rebuilt both with the existing
`CHECK_TRACKS` guard on the reference alone. On IDs
3098–3105 linkage inspection agreed with the sampled
single history, visible ticks agreed with nominations
and the integer test passed after every protected change.
Both builds gave identical files. Four workers took .095 s
and 3.82 s respectively.
