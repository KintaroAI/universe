# Checking the mathematics

[Law index](EVIDENCE.md) · [Research plan](../RESEARCH_PLAN.md) · [First proof audit](pilot.md)

We can check that a model entails a claim. Whether the assumptions
describe a universe like ours is a separate question.

## Run the checks

This workstation already has the dependencies. From the repository root run

~~~sh
.venv/bin/python tools/verify.py
.venv/bin/python tools/verify.py --replay
~~~

The first command checks the register, builds Lean, checks the exact
[contracts](Contracts.lean) and runs Z3 and SymPy. The second also
replays small-graph checks for inverse eligibility, the growth
bounds, temporary expansion, triangle replacement, charge,
field orientations, rooted measurements, circuit repair and
local replacement. Both run on CPU without data from the NAS.
[Continuous integration](../.github/workflows/verify.yml)
also runs unit tests and [C++ controls](../tools/check_simulations.sh)
for graph dynamics, sampling, flux, directed paths, strip growth
and transport of binary loop measurements. These compare linear
reconstruction with direct assignment lists, return statistics with
explicit routes, and individual probes with random changes of gauge.
Run these locally with a C++17 compiler supporting OpenMP.

~~~sh
.venv/bin/python -m unittest discover -s tools
.venv/bin/python -m unittest discover -s experiments/u001
bash tools/check_simulations.sh
~~~

The last script builds temporary executables and removes them
on exit. Set `CXX` to choose another C++ compiler. Production
cohorts and GPU checks remain separate.

For a fresh Linux x86-64 checkout with Python 3.12, curl, tar, zstd
and a C toolchain, install the tools once.

~~~sh
bash tools/install_lean.sh
python3 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: -r verification/requirements.txt
.venv/bin/python tools/verify.py --replay
~~~

The installer checks the Elan archive digest and puts the pinned
toolchain in `~/.cache/universe/elan`, leaving the shell profile
unchanged. If Lake is already on PATH, the runner uses that installation.
The project selects Lean with [lean-toolchain](../lean-toolchain).
The Lean files use only the standard library. For interactive use
with the cached installation, set `ELAN_HOME="$HOME/.cache/universe/elan"`
and add its `bin` directory to PATH.

## What is checked

| Method | Scope |
| --- | --- |
| Lean | The stated implications for the definitions in [Universe](Universe.lean). Each registered declaration must compile with its expected type. Its transitive axiom report may include only `propext`, `Classical.choice` and `Quot.sound`. |
| Z3 | Consistency of each premise set and expected answers to explicit counterexample queries. An unknown answer fails the check. |
| SymPy | Exact algebraic identities, the degree-frequency normalization and a dimensional check of the constant-volume flow calculation. A wrong exponent must fail the units test. |
| Graph replay | Rebuild candidate splits independently of the local eligibility criterion. Compare the exhaustive counts and extrema to the original results. |
| Simulation | Measure the consequences on fresh cases. These trials and their hardware checks remain with each experiment. |

A formal result covers only its stated scope. For example, L-019 covers a
mean number of sites per proposal. Treating that count as an expansion
rate in physical time would require a distance law and an independent clock.
The model and its implementation must still be compared. The proof files
do not certify the C++ or CUDA programs.

## Change an assumption

Use the [assumption list](EVIDENCE.md#assumptions). For example, the new
inverse rule rejects some attempted mergers. Find every claim depending
directly or indirectly on the old acceptance convention.

~~~sh
python3 tools/verify.py --without accepted
~~~

The command returns a review list from the declared dependencies.
It cannot determine whether an alternative proof exists. For each
affected claim, try to remove the hypothesis in Lean or seek a concrete
counterexample. Preserve the original result under its prior definitions.
A CI pass cannot detect a change in the meaning of prose alone.

## Add or revise a claim

1. Add the stable ID to [LAWS.md](../LAWS.md) and one record to
   [laws.json](laws.json). Specify direct assumptions, earlier results
   used, the evidence file and scope. The runner checks coverage and
   rejects dependency cycles.
2. Use **Conjectured** for an open claim, **Numerical** for a measured
   relation, **Derived** for a written proof and **Formal** only for
   the specific statement checked by Lean. Retain independent replication
   results even after formalization. Reserve physical validation for
   predictions compared with independent measurements, with uncertainties
   and competing explanations in the research log.
3. Add a Lean declaration and a matching type in [Contracts.lean](Contracts.lean)
   for a formal result. Import its module in [Universe.lean](Universe.lean).
   Register its qualified name under `proofs`. Inspect definitions for
   hidden assumptions. Include boundary cases where a hypothesis matters.
4. Add suitable symbolic checks to [checks.py](checks.py). Run
   `.venv/bin/python tools/verify.py --write-index --replay` and
   `python3 -m unittest discover -s tools`. Review the regenerated
   [index](EVIDENCE.md) and the exact changes to the theorem statements.
   Record failures or narrower scopes in [the log](../RESEARCH_LOG.md).
