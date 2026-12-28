# Timed research sessions

The command **iterate for the next 2 hours** invokes the
[standing instruction](../AGENTS.md#timed-iterations) in this repository.
One iteration means one timed session. It can include several experiments.
It runs once and leaves a specific next step for a future session.

## Start

1. Note the UTC start and deadline from the request. Include setup,
   verification and the final push in the two hours. Preserve the deadline
   across any context reset.
2. Run `python3 tools/iteration_usage.py start` once in the lead thread.
   Keep the timestamp for the final report. If readings are unavailable,
   continue with elapsed time, agent counts and experiment IDs.
3. Check Git status and read the [current step](../AGENTS.md#current-step),
   [latest log](../RESEARCH_LOG.md), [laws](../LAWS.md) and relevant
   [protocol](../RESEARCH_PLAN.md). Resume the recorded question. Preserve
   unrelated edits.

## Work within the quota budget

The lead directs the work, derives predictions, runs experiments and
integrates evidence. For the first iteration use **at most one subagent
total**, even if several experiments finish. Give that agent one focused
assignment such as independently checking the strongest result against
a counterexample. Supply the assumptions and test, let it form its own
judgment, and request a concise report. No further delegation. If no
useful assignment or agent slot is available, perform the check locally.
Keep the same budget until the owner changes it after reviewing usage.

Use ordinary programs for parameter sweeps. Batch trials and summarize
results locally. Use both GPUs for suitable parallel work after checking
a small CPU reference. See the [compute notes](../AGENTS.md#running-experiments).
Avoid repeatedly reading long logs or polling busy workers.

As a rough allocation, spend 70% of research effort on the active question,
20% on criticism and simplification, and 10% on promising alternatives.
Adjust the balance to the evidence and time left.

## Advance and checkpoint

Follow the [research cycle](../RESEARCH_PLAN.md#how-an-attempt-advances-the-project)
one question at a time. Record predictions before running, preserve failures
and inconclusive results, and distinguish unexpected observations from
confirmed laws. Save large results, binaries and image collections on
the [NAS](../AGENTS.md#data-storage). Record the output path, generator
and reproduction command with each result. Update the log and current
step at each decision. Commit and push verified source, summaries and
selected figures embedded in Markdown so an interrupted session can
resume. Continue while the evidence and remaining time permit.

Reserve interruptions for significant discoveries or decisions requiring
the owner's scientific judgment. Handle routine failures autonomously.
If a question is blocked, work on an independent check or a simpler case.

## Finish

Allow time to finish or checkpoint jobs, collect the review, rerun relevant
checks, and leave one actionable next test. Verify the pushed commit against
`origin/master`. In the same lead thread run `python3 tools/iteration_usage.py finish`
once, close to the end of the session. Include these details in the
closing chat response.

- Actual elapsed time, attempt IDs, results, failures and remaining uncertainty.
- Commit, next test, subagents used, and whether either GPU was useful.
- Observed quota change per available window, sample interval and lead
  token delta if available. Include any reason the comparison is incomplete.

The [usage helper](../tools/iteration_usage.py) reads the current local
Codex thread's usage events. It saves counter snapshots under the local
Git directory in `universe-usage/`. Keep personal usage data out of commits.
A sample is the most recent reported reading, so the interval may miss
setup or the closing response. Compare the sample times with the run times.

A change from 20% used to 23% used is **3 percentage points** of that
account window. Other sessions can affect the same window. Rounding can
hide a small change. Keep windows separate and report missing, stale or
reset readings as unavailable. The lead thread's token count cannot
establish an exact account charge or a per-agent cost.
