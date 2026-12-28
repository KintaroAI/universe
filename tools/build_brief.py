"""Build the original research brief from Typst source outside the checkout."""

import argparse
from datetime import datetime, timezone
from pathlib import Path

import typst


ROOT = Path(__file__).resolve().parents[1]
NAS = Path("/data")
DEFAULT = NAS / "universe/docs/research-objective.pdf"
# Keep the archived brief's original creation time for reproducible PDF metadata.
CREATED = datetime(2026, 12, 28, 18, 11, 12, tzinfo=timezone.utc)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", type=Path, default=DEFAULT)
    output = parser.parse_args().output.expanduser().resolve()
    if ROOT in output.parents or output == ROOT:
        parser.error("Choose an output path outside the repository.")
    if NAS in output.parents and not NAS.is_mount():
        parser.error("Mount /data or specify another output path.")

    pdf = typst.compile(
        str(ROOT / "docs/research-objective.typ"),
        pdf_standards=["2.0"],
        timestamp=CREATED,
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.exists():
        if output.read_bytes() != pdf:
            parser.error(f"{output} already has different contents. Choose another path.")
    else:
        with output.open("xb") as f:
            f.write(pdf)
    print(output)


if __name__ == "__main__":
    main()
