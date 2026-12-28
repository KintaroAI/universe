# U-001g.02 · Does any sequence of legal inverse moves lead home?

## Prediction before testing

A graph grown from one site using only splits can reverse its
own history if it remembers it. The [local inverse test](inverse.md)
uses no memory. Does any sequence of allowed contractions return
that graph to a singleton?

Check all connected labeled graphs through six sites. For each
one recursively compute the set of terminal **sizes** after
exhausting legal contractions. A terminal size one proves
reachability by pure splits. Predict that at least one such graph
can also terminate above size one. Give the smallest explicit
witness if it exists. Check the two sequences directly by
enumerating reverse splits without the shortcut. A negative
search leaves larger sizes open. No stochastic rates or seeds.

## Smallest obstruction

**Five sites suffice.** Start with a triangle on 0, 1, 2.
Attach leaf 3 to 0 and leaf 4 to 1. Write the edges as
$01,02,03,12,14$. Consider two legal reductions.

- Absorb 0 into 2. The remaining graph is the path
  $3,2,1,4$. Absorb 2 into 3, then 1 into 3, then the
  remaining pair into a singleton. Each step is legal.
  Reversing these choices gives a split-only construction
  from one site.
- Absorb 1 into 0. Now 0 is the center of a star with
  leaves 2, 3, 4. No child has a unique exclusive neighbor
  and the required sharing or fallback. No further legal
  contraction exists.

In both first steps the deleted triangle vertex has one common
neighbor with the survivor and one exclusive leaf. Nothing local
in the inverse criterion distinguishes the two choices. A
blocked graph can still split.

| Sites | Connected | Constructible from one | Can also get stuck above one |
| ---: | ---: | ---: | ---: |
| 1 | 1 | 1 | 0 |
| 2 | 1 | 1 | 0 |
| 3 | 4 | 3 | 0 |
| 4 | 38 | 24 | 0 |
| 5 | 728 | 360 | 120 |
| 6 | 26,704 | 9,630 | 5,220 |

[Recursive enumeration](check_reduction.py) checked every allowable
choice. The recursion ends because each contraction removes one
vertex. A terminal size of one is equivalent to a split-only
construction by the local inverse result. The program relabels
surviving sites compactly after every step and independently checks
both witness paths by replaying possible splits. Its printed
labels therefore change between steps.

Run `python3 experiments/u001/check_reduction.py` with Python
3.12.3 standard library on CPU. Output at
`experiments/U-001g.02/check.txt` on the NAS. These are counts
of distinct labeled inputs, with no weighting by their probability
under a growth process.
