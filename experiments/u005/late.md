# U-005a.10 · How much did the echo deadline hide?

## Protocol before extending the deadline

Test the strongest remaining alternative explanation for the
[failed echo ruler](echo.md#results), namely excluding slow
replies. Keep all rules, targets, clock choices and seeds by ID
as specified there. On **fresh** IDs 16,384–17,407 then
17,408–18,431, run the same history to $H=3$ and $H=5$.
Use 1,024 graphs per rate and cohort. Preserve all radii but
focus on the four-hop contrast. Raise the diagnostic cap to
$2^{23}$ attempts at the longer horizon. Report every cap as
incomplete. Require identical outcomes and readings on all
already resolved targets, and compare the original executable
and extended code at the shorter deadline.

1. At four hops, predict the distinct return fraction will
   increase by over three paired standard errors at both rates.
   At 95% predict it will still be below 50% by three standard
   errors at the later horizon.
2. Separate late returns from those already present by three.
   Predict larger half-mean ticks for the combined sample by
   five units of exposure. Report counts, estimates and errors.
   Apply the same 90% completion, sample size and 20% ruler test
   to all distances. No claim about unlimited waiting follows.

## Results

**Waiting longer recovered many replies. The ruler still failed
at every distance.** All 4,096 evolving graphs completed both
deadlines without an event cap. Maximum attempted updates at
the longer deadline were 1,338,206 and 1,305,412. Short runs
matched the original program byte-for-byte. Every previously
resolved target kept the same receipt, outcome and reading.

| Split | Cohort | Four-hop replies by 3 → by 5 | Paired gain ± SE | Half mean ticks by 3 → by 5 | Late only |
| --- | --- | ---: | ---: | ---: | ---: |
| 80% | Development | 388 → 899 | 0.499 ± 0.016 | 1.290 → 1.628 | 1.885 |
| 80% | Confirmation | 395 → 937 | 0.529 ± 0.016 | 1.206 → 1.602 | 1.891 |
| 95% | Development | 19 → 117 | 0.096 ± 0.009 | 1.132 → 1.731 | 1.847 |
| 95% | Confirmation | 23 → 103 | 0.078 ± 0.008 | 1.261 → 1.850 | 2.019 |

Both deadline predictions passed. The four-hop denominator was
1,024 in every row. In confirmation at 80%, 91.5% of exchanges
gave distinct replies by five. Six pairs merged and 81 remained
open. Even at that coverage the ruler gave $1.602\pm0.032$ hops
for four. At 95%, 921 remained open and none coalesced.

| Split | Initial hops | Confirmation distinct replies / eligible at 5 | Half mean ticks ± SE |
| --- | ---: | ---: | ---: |
| 80% | 1 | 856 / 1,024 | 0.718 ± 0.021 |
| 80% | 2 | 957 / 1,024 | 1.080 ± 0.027 |
| 80% | 4 | 937 / 1,024 | 1.602 ± 0.032 |
| 80% | 6 | 724 / 976 | 1.895 ± 0.038 |
| 95% | 1 | 973 / 1,024 | 0.769 ± 0.021 |
| 95% | 2 | 789 / 1,024 | 1.335 ± 0.037 |
| 95% | 4 | 103 / 1,024 | 1.850 ± 0.104 |
| 95% | 6 | 4 / 1,021 | 2.375 ± 0.515 |

At six hops and 95%, neither cohort had any reply by three and
only four each by five. These short records cannot estimate
unlimited delivery probability. Counting only fast responses
biased the earlier measurements. The graph also changes while
messages travel, so initial distance may be a poor benchmark
for the return journey.

### Reproduction

[Extended program](echo.cpp), [analysis](analyze_late.py), code
`61fa240`. The optional arguments set trial count and deadline.
Same CPU environment as [U-005a.08](echo.md#reproduction), 48
workers for long runs. The original executable from `8841392`
provided the short replay control. NAS `experiments/U-005a.10/`.

~~~bash
set -euo pipefail
mountpoint -q /data
src=experiments/u005
out=/data/universe/experiments/U-005a.10
bin=$(mktemp -d)
mkdir -p "$out"
g++ -std=c++17 -O3 -fopenmp "$src/echo.cpp" -o "$bin/late"
git show 8841392:experiments/u005/echo.cpp > "$bin/legacy.cpp"
g++ -std=c++17 -O3 -fopenmp -I"$src" "$bin/legacy.cpp" -o "$bin/legacy"
export OMP_NUM_THREADS=48
"$bin/legacy" 16384 > "$out/legacy.csv"
for name in development confirmation; do
    first=16384
    if [[ $name == confirmation ]]; then first=17408; fi
    for h in 3 5; do
        "$bin/late" "$first" 1024 "$h" > "$out/$name-$h.csv"
    done
    awk -F, -v i="$first" 'NR==1 || ($1>=i && $1<i+1024)' "$out/legacy.csv" |
        cmp - "$out/$name-3.csv"
    python3 "$src/analyze_late.py" "$out" "$name" "$first"
done
~~~
