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

## Results

**The response depends on the missing third connection.**
In confirmation 71.26% of admitted substitutions recovered
the three roles under protection by size 512. No external
subdivision in that cohort recovered them on the sampled
carrier path. Removing protection produced 4.25% and .39%
respectively. Both cohorts passed the admitted advantage.
The external contrast went significantly the other way.
All 8,192 worlds were eligible and met all deadlines.
No protected copy changed its post-intervention $J$.

Each row has 4,096 worlds at size 512. Single is recovery
on the sampled record, possible allows any compatible
history, original requires exactly the starting identities.
A coalescence disqualifies the single history. Undo counts
recovery on the first natural change by erasing the inserted
site. It is included in the other counts.

| First ID | Protected | Intervention | Single | Possible | Original | Coalesced | Undo |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 37000 | Yes | Admitted | 2,889 | 3,320 | 1,168 | 62 | 13 |
| 37000 | Yes | External | 1 | 5 | 0 | 914 | 0 |
| 37000 | No | Admitted | 181 | 214 | 99 | 53 | 2 |
| 37000 | No | External | 18 | 18 | 15 | 118 | 0 |
| 41096 | Yes | Admitted | 2,919 | 3,360 | 1,183 | 58 | 21 |
| 41096 | Yes | External | 0 | 3 | 0 | 903 | 0 |
| 41096 | No | Admitted | 174 | 204 | 100 | 61 | 1 |
| 41096 | No | External | 16 | 16 | 14 | 153 | 0 |

The paired protection advantage in percentage points
was 66.11 ± .78 and 67.02 ± .77 for admitted moves,
−.415 ± .106 and −.391 ± .097 for external damage.
Errors are one graph standard error. The prediction
of a sampled local repair in each protected external
cohort **failed**. The single hit on ID 37254 in the
first cohort had $J=-1$ and did not retain all original
identities. Both cohorts had possible repairs under
alternative choices. No sampled restoration of all the
original identities occurred under protected external
damage. No impossibility follows from this zero.

At equal observed ticks the gap remained. The protected
admitted minus external single recovery differences
were 43.16 ± .77 and 41.99 ± .77 percentage points at
one tick, then 67.97 ± .73 and 68.65 ± .72 at four.
In confirmation the mean populations at four ticks
were 505.7 and 605.1 respectively. Only the two
protected copies enter this clock comparison.

### Cost and reproduction

Each path includes the shared preparation to 127.
Those prefixes contained 1,872,222 and 1,866,164 changes
across the two cohorts. The steps below exclude the one
external intervention and the prefix. Erasures and
redraws include the prefix in each arm. Protected paths
run through both deadlines.

| First ID | Protection | Intervention | Steps after | Total erasures | Internal redraws |
| --- | --- | --- | ---: | ---: | ---: |
| 37000 | Yes | Admitted | 13,696,582 | 6,520,549 | 214,108,513 |
| 37000 | Yes | External | 14,266,823 | 6,655,189 | 217,895,385 |
| 37000 | No | Admitted | 1,729,666 | 756,464 | 17,983,534 |
| 37000 | No | External | 1,730,046 | 756,654 | 17,985,148 |
| 41096 | Yes | Admitted | 14,031,643 | 6,671,744 | 219,468,587 |
| 41096 | Yes | External | 14,395,823 | 6,706,075 | 220,130,722 |
| 41096 | No | Admitted | 1,730,056 | 753,630 | 17,914,164 |
| 41096 | No | External | 1,730,274 | 753,739 | 17,916,132 |

[Integer trajectories](repair.cpp) and [analysis](analyze_repair.py)
in float64. g++-12, Python 3.12.3, code `a21d563`. Wall
times 10.99 and 10.98 s with 40 workers per group. NAS
`experiments/U-002b.06/`. From `experiments/u002` run

~~~sh
mountpoint -q /data || exit 1
w=/data/universe/experiments/U-002b.06
b=$w/bin
v=$w/validation
mkdir -p "$b" "$v"
for name in repair inspect; do
  opt=""
  if [ "$name" = inspect ]; then opt=-DCHECK_TRACKS; fi
  g++-12 -std=c++17 -O3 -Wall -Wextra -Werror -fopenmp $opt repair.cpp -o "$b/$name"
  OMP_NUM_THREADS=4 "$b/$name" 3098 3106 > "$v/$name.csv"
done
cmp "$v/repair.csv" "$v/inspect.csv"
for first in 37000 41096; do
  time OMP_NUM_THREADS=40 "$b/repair" "$first" "$((first+4096))" > "$w/$first.csv"
  python3 analyze_repair.py "$w/$first.csv" "$first" 4096
done
~~~
