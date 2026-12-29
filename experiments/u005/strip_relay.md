# U-005a.21 · Can adjacent sites fail to communicate forever?

## Protocol before proof and histories

A [permanent pair of consecutive hubs](../u001/strip_core.md)
can be linked by an edge that is never itself subdivided.
Test communication with the earlier [selected-edge
relay](relay.hpp). Copy a bit on the transferred edge
to both ends and the child. On erasure copy from the
erased site and the sampled survivor to that survivor.
An ambiguous survivor is chosen fairly. Do not copy
across the third link. Compare one change to that
instrument, broadcasting among **all** sites participating
in the same graph change. Include the shared third site
and, at an erasure, all neighbors of the erased site.
Neither instrument changes a graph vote.

1. In a strip with several internal runs check whether
   a bit confined to one side can ever reach the opposite
   side without going around an end. Derive the length
   dynamics of the gap along the perimeter between two
   hubs on the **same** side with one intervening hub.
   If only the first is informed, predict $z-1$ votes
   increasing a remaining distance of $z$ and between
   $z$ and $z+1/2$ votes decreasing it. Track the
   movement of the last carrier on erasure. Check every
   single transition on short words, including both
   survivor choices. Hold out longer runs for a separate
   check. No jump across a stable interior front is allowed
   by the first instrument.
2. Test a stronger prediction. From two consecutive
   hubs inside a sufficiently long strip, the probability
   of **never** reaching the other under the selected-edge
   relay can be positive even with both sites permanently
   present. Try to prove this tends to one as the minimum
   number of runs on both sides grows. Use an auxiliary
   time with each vote of rate one only to analyze ordering.
   State what happens in actual tick counts. For the
   broadcast instrument predict that the probability of
   no receipt by tick $j$ while the protected interval
   remains interior is at most $3^{-j}$ when the nominated
   clock vote is separate. Compare both on identical graphs.
3. A deterministic obstruction on an infinite strip alone
   is insufficient. Use finite starting graphs. Distinguish
   a limit in preparation size from an estimate at a
   practical buffer length. Set trial parameters after
   checking the local cases. No claim of a physical speed
   or of a finite limiting speed from this example.
