# U-002b.04 · Why did the prepared polygon grow so slowly?

## Protocol after the U-002b.03 cost failure

All eight prepared polygons failed even the intermediate
crossing of 16,384 by 524,288 changes. The fan calculation
suggests many degree-three sites. Look for an exact reduction
before another graph sweep. Keep the held-out histories
for U-002b.03 separate.

1. Starting at a bare triangle with [face protection](face_rule.md),
   predict that from size four onward exactly two ears
   (degree-two corners) survive until the next visit to
   three. The triangle adjacency graph is a path. Encode
   the $n-4$ internal faces along it by a word of left or
   right steps. Predict one duplication vote per letter
   and four end insertions. Predict erasures at the two
   ends and one for each equal adjacent pair. If $r$ is
   the number of constant runs, expect $B-C=r+2$ for
   nonempty words. Test overlaps of equal outputs by
   counting graph changes with their multiplicities.
2. Predict exact linear mean growth in the length of any
   internal run per unit conditional clock exposure while
   insulated from both ends. Test a stronger implication
   for the whole strip. At most two run additions per
   exposure should bound mean size by a quadratic in
   exposure, allowing an explicit correction for the
   threshold step. Check a finite rational version in Lean.
   Do not infer a deterministic relation or a dimension
   from these bounds.
3. Construct every binary word of length through six.
   Compare **every graph output**, including degree-three
   erasures, with the word transitions up to reflection
   and reversal. Reserve lengths 7–10 and larger all-equal,
   alternating and asymmetric words until code and arguments
   are frozen. No random draws. A single mismatch defeats
   the reduction. Address the diamond and triangle boundaries
   separately.
