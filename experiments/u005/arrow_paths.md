# U-005a.15 · Can the arrows carry signals in both directions?

## Protocol before trials

[Storing a local orientation](orientation.md) guarantees two
outgoing links per site. Suppose an observer could send a
message only along those arrows. On a **frozen** graph allow
unlimited hops. Two sites could then exchange signals exactly
when they lie in the same strongly connected component.
This is a topology test. A time-dependent world and the
earlier message relay require separate measurements.

1. Predict that pure splitting from the five-site seed keeps
   every pair mutually reachable. Try to destroy the property
   with two directed splits and one directed inverse. The
   first child has one incoming and two outgoing links.
   Transfer its incoming link and share its other neighbor
   across the original gap. If a second inverse is legal,
   it could remove its last incoming link. Verify every
   directed transition. Check the smallest peak needed.
2. Run independent mixed and pure histories from the regular
   five-site seed. Use IDs 7600–7631 and 7632–7663, same
   graph keys, cap and sizes as [the orientation test](orientation.md).
   For pure histories use the [split-only draw](flux.md).
   Audit the directed links at each crossing. Cross-check
   component membership against explicit reachability from
   every site at 127 in every graph. A cap or mismatch prevents
   a pass.
3. At a million sites estimate the exact fraction of distinct
   ordered pairs with mutual reachability, giving each graph
   equal weight. Predict every mixed history has some lost
   pairs. Test whether even after excluding degree-two sites
   some pairs still fail in every graph. Require no failures
   of any kind under pure splitting. Measure the fraction of
   all sites of degree two, the largest component and both
   fractions of affected pairs, with one graph standard error.
   If the result is restricted to small defects, quantify it
   before discarding or adding a propagation mechanism.
