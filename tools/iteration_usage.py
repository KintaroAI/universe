"""Compare two local Codex usage readings. No network calls or transcript copies."""

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess
from uuid import UUID


def reading(path):
    """Select only the current thread's latest Codex usage event."""
    result = None
    with path.open("rb") as stream:
        for line in stream:
            if b'"token_count"' not in line or b'"event_msg"' not in line:
                continue
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue  # A write may be in progress.
            payload = event.get("payload") or {}
            if event.get("type") != "event_msg" or payload.get("type") != "token_count":
                continue
            limits = payload.get("rate_limits") or {}
            if limits.get("limit_id") != "codex":
                continue
            totals = (payload.get("info") or {}).get("total_token_usage") or {}
            result = {"sample": event["timestamp"], "tokens": totals.get("total_tokens")}
            for field in ("input_tokens", "cached_input_tokens", "output_tokens"):
                if totals.get(field) is not None:
                    result[field] = totals[field]
            for key in ("primary", "secondary"):
                window = limits.get(key)
                if window:
                    fields = ("used_percent", "window_minutes", "resets_at")
                    result[key] = {k: window.get(k) for k in fields}
    if not result:
        raise ValueError("no usage reading in this thread")
    return result


def compare(start, end):
    """Return separate changes for matching windows and for the lead thread."""
    if end["sample"] <= start["sample"]:
        return ["Usage unavailable. No newer sample."]
    lines = [f"Sample interval {start['sample']} to {end['sample']}"]
    for key in ("primary", "secondary"):
        a, b = start.get(key), end.get(key)
        if not a and not b:
            continue
        if (not a or not b or None in a.values() or None in b.values()
                or a["window_minutes"] != b["window_minutes"]
                or a["resets_at"] != b["resets_at"]
                or b["used_percent"] < a["used_percent"]):
            lines.append(f"{key} quota change unavailable. Missing or reset window.")
            continue
        delta = b["used_percent"] - a["used_percent"]
        lines.append(f"{key} account usage ({a['window_minutes']} min) "
                     f"+{delta:.2f} percentage points")
    if not start.get("primary") and not end.get("primary"):
        lines.append("Primary quota change unavailable.")
    if start.get("tokens") is not None and end.get("tokens") is not None:
        delta = end["tokens"] - start["tokens"]
        if delta >= 0:
            lines.append(f"Lead thread token counter change +{delta:,}")
    fields = ("input_tokens", "cached_input_tokens", "output_tokens")
    if all(isinstance(sample.get(k), int) for sample in (start, end) for k in fields):
        inputs, cached, outputs = (end[k] - start[k] for k in fields)
        if 0 <= cached <= inputs and outputs >= 0:
            lines.append(f"Lead thread breakdown {cached:,} cached input, "
                         f"{inputs-cached:,} uncached input, {outputs:,} output")
        else:
            lines.append("Token breakdown unavailable. Inconsistent counters.")
    return lines


def main(action):
    thread = str(UUID(os.environ.get("CODEX_THREAD_ID", "")))
    home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
    matches = list((home / "sessions").glob(f"*/*/*/rollout-*-{thread}.jsonl"))
    if len(matches) != 1:
        raise ValueError("current thread history unavailable")
    sample = reading(matches[0])
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    root = Path(subprocess.check_output(
        ["git", "rev-parse", "--absolute-git-dir"], text=True
    ).strip()) / "universe-usage" / thread
    root.mkdir(parents=True, exist_ok=True, mode=0o700)
    if action == "start":
        with (root / f"{stamp}.json").open("x") as output:
            json.dump({"start": sample}, output)
        print(f"Local baseline saved at {stamp}. Usage sample from {sample['sample']}.")
        return

    path = max(root.glob("*.json"), default=None)
    if path is None:
        raise ValueError("no baseline for this thread")
    record = json.loads(path.read_text())
    if "finish" in record:
        raise ValueError("latest run already closed")
    if action == "status":
        print(*compare(record["start"], sample), sep="\n")
        return
    record.update(finish=sample, finished_at=stamp)
    lines = compare(record["start"], sample)
    path.write_text(json.dumps(record))
    print(*lines, sep="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("start", "status", "finish"))
    try:
        main(parser.parse_args().action)
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError):
        print("Usage unavailable. Check thread metadata and the local baseline.")
