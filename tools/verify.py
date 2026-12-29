"""Check the law register, Lean declarations and independent model controls."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "verification"
INDEX = FOLDER / "EVIDENCE.md"
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def dependencies(laws, key, seen=()):
    require(key in laws, f"Unknown law dependency {key}")
    require(key not in seen, f"Circular dependencies {(*seen, key)}")
    entry = laws[key]
    return set(entry["assumes"]).union(
        *(dependencies(laws, parent, (*seen, key)) for parent in entry["uses"])
    )


def validate(data, text):
    laws, assumptions = data["laws"], data["assumptions"]
    # The register has table entries, full sections and short observations.
    ids = re.findall(r"^(?:\| |## |\*\*)(L-\d{3})\b", text, re.M)
    require(ids and sorted(ids) == sorted(laws), "Law IDs do not match LAWS.md")
    proofs = []
    for key, entry in laws.items():
        status = entry["status"]
        require(status in {"Conjectured", "Numerical", "Derived", "Formal"},
                f"{key} invalid mathematical status")
        require(entry["scope"].strip(), f"{key} missing scope")
        require((ROOT / entry["source"]).is_file(), f"{key} missing evidence file")
        extra = dependencies(laws, key) - assumptions.keys()
        require(not extra, f"{key} unknown assumptions {extra}")
        names = entry.get("proofs", [])
        require(bool(names) == (status == "Formal"), f"{key} proof/status mismatch")
        for name in names:
            require(re.fullmatch(r"Universe(?:\.[A-Za-z_][A-Za-z_0-9]*)+", name),
                    f"{key} invalid declaration {name}")
            proofs.append(name)
    require(proofs and len(set(proofs)) == len(proofs), "Missing or duplicate proof names")
    return proofs


def render(data):
    lines = [
        "# Verification by law", "",
        "Generated from [laws.json](laws.json). [How to verify](README.md) · "
        "[Law statements](../LAWS.md)", "",
        "Formal means Lean checked the indicated statement. Derived means a written "
        "argument. Numerical covers simulated or fitted results. A conjecture is open. "
        "Physical validation requires independent observations. No entry has reached it.", "",
        "Inputs list direct assumptions and earlier results used. They are review "
        "dependencies. Some apply only to the indicated case or comparison.", "",
        "| Law | Status | Scope | Inputs |", "| --- | --- | --- | --- |",
    ]
    for key, item in data["laws"].items():
        inputs = ", ".join(item["uses"] + item["assumes"])
        lines.append(f'| [{key}](../{item["source"]}) | {item["status"]} | '
                     f'{item["scope"]} | {inputs} |')
    lines += ["", "## Assumptions", ""]
    lines += [f"- **{key}** — {value}" for key, value in data["assumptions"].items()]
    lines += ["", "## Lean declarations", ""]
    for key, entry in data["laws"].items():
        if entry.get("proofs"):
            names = ", ".join(f"`{name}`" for name in entry["proofs"])
            lines.append(f"- **{key}** — {names}")
    return "\n".join(lines) + "\n"


def audit(output, proofs):
    for name in proofs:
        matches = re.findall(rf"^'{re.escape(name)}' (?:does not depend on any axioms"
                             r"|depends on axioms: \[([^\]]*)\])$", output, re.M)
        require(len(matches) == 1, f"No unambiguous axiom report for {name}")
        used = {item.strip() for item in matches[0].split(",") if item.strip()}
        extra = used - ALLOWED_AXIOMS
        require(not extra, f"{name} unapproved axioms {sorted(extra)}")


def lean_checks(proofs):
    env = os.environ.copy()
    cache = Path.home() / ".cache/universe/elan"
    if not shutil.which("lake") and (cache / "bin/lake").exists():
        env.setdefault("ELAN_HOME", str(cache))
        env["PATH"] = str(cache / "bin") + os.pathsep + env["PATH"]
    if not shutil.which("lake", path=env["PATH"]):
        raise ValueError("Missing Lake. Follow verification/README.md to install Lean.")
    subprocess.run(["lake", "build"], cwd=ROOT, env=env, check=True)
    checks = (FOLDER / "Contracts.lean").read_text() + "\n"
    checks += "\n".join(f"#print axioms {name}" for name in proofs) + "\n"
    result = subprocess.run(["lake", "env", "lean", "-DwarningAsError=true", "--stdin"],
                            cwd=ROOT, env=env, input=checks, text=True, stdout=subprocess.PIPE)
    if result.returncode:
        print(result.stdout, file=sys.stderr)
        result.check_returncode()
    audit(result.stdout, proofs)
    print(f"Lean contracts and transitive axiom audits passed for {len(proofs)} declarations.",
          flush=True)


def replay():
    folder = ROOT / "experiments/u001"
    inverse = subprocess.check_output([sys.executable, str(folder / "check_inverse.py")], text=True)
    require(inverse.splitlines()[-1].split() == ["total", "27475", "436988", "87200",
                                                 "66559", "6279"], "Inverse replay changed")
    bias = subprocess.check_output([sys.executable, str(folder / "check_bias.py")], text=True)
    rows = [line.split()[:4] for line in bias.splitlines()[1:]]
    expected = [["2", "1", "1", "1"], ["3", "4", "1/2", "3"], ["4", "38", "2/5", "6"],
                ["5", "728", "4/7", "30"], ["6", "26704", "2/3", "60"]]
    require(rows == expected, "Merger bound replay changed")
    print("Direct split enumeration matched all 436,988 orientations and size maxima.")
    # Each script checks its own identities. Check a coverage marker too,
    # so that silently dropping a size or a case fails the replay.
    controls = [
        ("u004/diamond.py reserve", "exact grid checks 4"),
        ("u002/observer_marks.py reserve", "crossing projections 780"),
        ("u003/check_focusing.py reserve", "observer reconstructions 35"),
        ("u004/check_wave_work.py", "quadrupole and binding checks passed"),
        ("u004/check_stress_response.py reserve", "conservation and tilted wave tests 81"),
        ("u004/check_current_response.py reserve", "conserved compact perturbation has instantaneous tide"),
        ("u007/check_polarization.py reserve", "finite-arm checks 120"),
        ("u004/check_binary.py", "binary normalization 1/6 and both eccentric averages verified"),
        ("u004/check_moving_metric.py reserve", "independent slope and speed checks 15"),
        ("u004/check_inertia.py primary", "translational tests 3"),
        ("u004/check_binding.py reserve", "stationary binding checks 24"),
        ("u006/check_exterior.py", "circular rotations 153*x**3/2"),
        ("u004/check_scale.py", "site-scale controls passed"),
        ("u004/check_quiet_fold.py", "footprints 6435 surviving 2"),
        ("u004/check_impulse.py", "integer impulse checks 11308 sites 514"),
        ("u002/crossing_graph.py prepare", "square 212 212 216 6513"),
        ("u002/crossing_graph.py reserve", "word graphs and terminal controls passed"),
        ("u002/crossings.py reserve", "regular boost and length checks passed"),
        ("u002/check_loop_modes.py", "phase rotation, tilt and trace checked"),
        ("u002/enclose_loop.py reserve", "certified bounded growth"),
        ("u002/check_loop.py reserve", "optical integrals 5"),
        ("u004/check_local_budget.py reserve", "local polynomial searches 6 coefficients 60"),
        ("u005/check_echo_motion.py reserve", "closed paths 420"),
        ("u005/check_shell_units.py reserve", "slope controls 8 scale changes 4"),
        ("u004/check_tube.py reserve", "strip comparisons 1296"),
        ("u004/check_guided.py reserve", "Fourier coefficients 54"),
        ("u004/check_radiation.py reserve", "strip 19 two branches 216"),
        ("u004/check_moving.py reserve", "lag and carried 18"),
        ("u003/check_filter.py reserve", "departure sites 54 inner 246 outer 0"),
        ("u003/check_arrival.py reserve", "clouds 12 directions 144"),
        ("u004/check_exchange.py reserve", "exact balances 16 broken controls 48"),
        ("u004/check_composition.py", "single pairs feasible 2 combined infeasible 2"),
        ("u004/check_direction.py reserve", "rank 19 rows 5496 free 1"),
        ("u003/check_stopped.py all", "square ring epsilon 1/1860 exterior bonds 60"),
        ("u003/check_cloud.py reserve", "squared radius 9 poses 30 cycle 960 sixth False"),
        ("u004/check_response.py all", "paired 12 tides 9"),
        ("u003/check_current.py reserve", "networks 8 cuts 4086 energy 234"),
        ("u004/check_pair_review.py all", "general transverse block and traceful exception checked"),
        ("u004/check_advection.py reserve", "profiles 1976 tight 32"),
        ("u003/check_emission.py reserve", "single 384 overlap 64 cut checks 80640"),
        ("u001/check_branch_bias.py", "'graphs': 27474"),
        ("u001/check_reachability.py", "ceiling, reachable, total 7 470 996"),
        ("u001/stress_reachability.py", "ring 127 254 131"),
        ("u002/check_inverse_turnover.py", "surviving 4 to 3 verified"),
        ("u002/check_descendants.py 5", "5 728 1120 23060 3360 6240 80 -6 60 60 21"),
        ("u002/check_parts.py 5", "5 728 21360 680 2404 182 182 182 0 0 0"),
        ("u002/check_fan.py 5", "5 728 4140 180 0 0 0 10080 4740 2940"),
        ("u002/check_family_size.py small", "'families': 292, 'changes': 5640, 'mixed': 360"),
        ("u002/check_reselect.py small", "'assignments': 192, 'prices': 768, 'lost': 300"),
        ("u002/check_ball.py small", "'roots': 1820, 'off': 120, 'isometric': 474, 'sets': 814"),
        ("u002/check_stretch.py small", "'pairs': 240, 'extra': 240, 'reversal': 0"),
        ("u002/check_weights.py small", "'change': 5760, 'negative': 480, 'bound': 384"),
        ("u002/check_tip.py small", "(8, 4): 249"),
        ("u002/check_continuation.py small", "'strong': 120, 'competitors': 240, 'interrupted': 240"),
        ("u002/check_minimum.py", "92 14 510 0 60 -2/17"),
        ("u002/check_circumference.py 5", "5 728 222 4140 660 300 480 120 0 0 12 0 12"),
        ("u002/check_extinction.py 5", "5 728 7200 3380 900 222 4140 1800 1860 240 360"),
        ("u002/check_face.py 5", "5 728 480 15 12340 6160 1140 11 0"),
        ("u002/check_strip.py 6", "6 64 640 288 16 32 16 4"),
        ("u001/check_strip_geometry.py 10", "10 1024 0 438 0"),
        ("u001/check_strip_core.py 6", "6 64 928 196 156"),
        ("u002/check_scar.py 5", "5 728 480 7300 2540 1630 400 0"),
        ("u005/check_face_clock.py 5", "5 480 4940 5300 500"),
        ("u005/check_strip_relay.py 7", "7 128 2048 144 804 24936"),
        ("u005/check_return_length.py 5", "5 728 920 4600 4600 1600 1000 60 180 6"),
        ("u005/check_return_bound.py 5", "5 728 192 3300 1009800 16500 9120 5040 60 3300 180"),
        ("u005/check_observer_map.py 5", "5 728 920 4600 960 840 120 60 60 0"),
        ("u005/check_charge.py", "degree, unknowns, ordinary rank, with fallback 12 79 78 79"),
        ("u005/check_orientation.py", "7 33000 1350 0 119040 106800"),
        ("u005/check_arrow_paths.py", "6 mutual False links"),
        ("u001/check_distinct.py 5", "5 728 14200 1920 10840 1500 180 323 225 13/17"),
        ("u005/check_distinct_contact.py", "total 772 8588 14604 11157 2208 1565 435 1728 210 8312"),
        ("u005/check_local_odds.py", "degree-filtered roles 27476 41184 11520"),
        ("u005/check_unbounded.py 5", "5 5 728 distinct 12340 18 39136/1379"),
    ]
    for command, expected_line in controls:
        script, *args = command.split()
        result = subprocess.check_output([sys.executable, str(ROOT / "experiments" / script), *args],
                                         cwd=ROOT, text=True)
        require(expected_line in result, f"Changed coverage in {script}")
        print(f"Passed {script}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-index", action="store_true", help="regenerate EVIDENCE.md")
    parser.add_argument("--without", help="list dependent results for review and exit")
    parser.add_argument("--replay", action="store_true", help="also replay the small graph tests")
    args = parser.parse_args()
    data = json.loads((FOLDER / "laws.json").read_text())
    laws = data["laws"]
    proofs = validate(data, (ROOT / "LAWS.md").read_text())
    if args.without:
        require(args.without in data["assumptions"], "Unknown assumption")
        print("Review if removed or changed:", data["assumptions"][args.without])
        for key, entry in laws.items():
            if args.without in dependencies(laws, key):
                print(key, entry["scope"])
        return
    if args.write_index:
        INDEX.write_text(render(data))
    require(INDEX.read_text() == render(data), "Stale EVIDENCE.md. Run with --write-index.")
    print(f"{len(laws)} law records and dependency graph checked.", flush=True)
    lean_checks(proofs)
    subprocess.run([sys.executable, str(FOLDER / "checks.py")], cwd=ROOT, check=True)
    if args.replay:
        replay()


if __name__ == "__main__":
    try:
        main()
    except (KeyError, OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f"Verification failed. {error}")
