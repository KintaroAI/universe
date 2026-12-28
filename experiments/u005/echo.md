# U-005a.08 · Can a sender measure distance with an echo?

## Protocol before trials

Return to [a graph grown from one site](../u001/origin.md). Use
transfer with sharing at 95% and 80%. At 127 sites draw a uniform
sender, then draw one uniform target in each occupied shell of
initial radius 1, 2, 4 and 6. Report missing shells explicitly.
The sender chooses a uniform neighbor and starts a renewing
[contact clock](contact.md). The graph then continues unchanged.

Send one [diagnostic bit](relay.md) from the sender. At a target's
first receipt, start a separate reply bit **only at the target**.
Its earliest transmission is on the next event. Target and sender
marks follow the usual convention. Once a reply has reached the
sender, stop timing that exchange. Count the tick on the receipt
event. If sender and target coincide before or on return, log that
as coalescence, separate from an echo between distinct sites.
A merger with another carrier can convey a reply. Log this route
too. Keep all incomplete exchanges through $H=3$ as in U-005a.07.
Stop early only if all present targets have resolved. Treat a
$2^{19}$ event cap with open exchanges as an incomplete run.

### Tests

1. On a frozen path of 15 sites, take sender 0 and receivers at
   1, 2, 4 and 6. Transfer a bit on each uniformly sampled link,
   without changing the graph. Count activations of the sender's
   sole link, as an instrument calibration. Each directed advance
   has mean waiting time 14 samples. Thus a round trip from $d$
   takes $28d$ samples on average and the sender counts $2d$
   activations, **including** the returning event. Check both
   means within five standard errors. Use a 4,096-sample safety
   cap and count incomplete cases. This frozen activation clock
   is only an analogue of contact loss.
2. For the evolving graphs report eligible, received, merged,
   distinct echo and unresolved counts, including zero-tick echoes.
   At 95% predict that one-way reception exceeds the tree value
   0.11801 at four hops but **fewer than half** of four-hop
   senders get a distinct reply by $H=3$. Require each contrast
   to exceed three graph standard errors in both cohorts.
3. As a deliberately simple candidate ruler test half the mean
   sender ticks among distinct completed echoes against initial
   hops. Require at least 90% distinct completion, at least 128
   distinct echoes, and fractional error plus three standard
   errors below 20% at every tested radius in both cohorts.
   Predict failure. Report unobserved and coalesced trials
   separately, with no extrapolation to uncapped travel times.
   The population of completed replies can be biased toward
   short waits. An incomplete comparison cannot refute every
   possible echo clock.

Use 8,192 independent graphs per rate per cohort with IDs 0–8,191
and 8,192–16,383. Use [standard keys](../u001/dynamics.md#reproduction)
(56, percent, ID, channel) with channels 0, 4, 8 and 9 for event,
site, target and clock draws. Frozen percent 0 uses channel 4.
Targets within a graph are correlated. Compute errors across
graphs at a given distance. Check all first receipt and reply
events against a second propagation implementation on small runs.
