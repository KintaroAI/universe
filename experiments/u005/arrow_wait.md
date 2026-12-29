# U-005a.16 · How long does a site stay unable to receive?

## Protocol before trials

[The frozen path test](arrow_paths.md) found a small set of
sites with no incoming arrow. A site at degree two can point
outward but cannot receive a directed message. Follow the
**same identities** through time. Ask when the first incoming
link appears. This is only a necessary condition for receiving
a message from a distant sender.

1. Predict that such a site cannot be erased before receiving
   an arrow, and that only becoming the shared neighbor
   of a split can provide it. When an adjacent parent of
   degree $k$ splits, predict probability $1/k$ of this
   event. Derive the survival bound in terms of the sum of
   these probabilities up to first entry. Check the local
   case by re-expanding the six-site counterexample.
2. Use the same mixed dynamics, seed, keys and cap as
   [the frozen test](arrow_paths.md). Select **all** sites
   at degree two on first reaching 16,384, then follow
   first entry through the next three population quadruplings.
   On the validation IDs 3050–3051 through 65,536, independently
   check every exposure and status against the pre-event
   graph. Any mismatch, early removal or cap blocks a pass.
3. Use fresh IDs 7700–7763 and 7764–7827, with no sampling of
   sites after the initial selection. Record empty graphs
   and use equal weight per nonempty history. At each crossing
   report graph means and standard errors for the fraction
   still waiting and the difference between fraction entered
   and accumulated probability per initial site. Flag a
   difference beyond four errors for audit. Stop the clock
   permanently at first entry, even if an arrow is later lost.
4. Expect 20–80% still waiting at the first crossing and
   1–25% by the last. Require three graph standard errors
   inside both bounds in both cohorts. These broad forecasts
   assume an order-one chance per quadrupling. A failure
   rules out the corresponding finite forecast. Any remaining
   waiters preclude universal receipt by the deadline. Use
   population only as a measurement horizon. No statement
   about eventual receipt follows from finite censoring.
