"""Download the pinned GWOSC public release outside the checkout."""

import argparse
import hashlib
from pathlib import Path
import shutil
from urllib.request import urlopen


RELEASE = "https://gwosc.org/eventapi/json/O1_O2-Preliminary/GW170817/v2/"
NAMES = ("H1", "L1", "V1")
DIGEST = {
    "H1": "27c47e0620a4668d63d13b49e3a9291a9f73ba4ea56e745999d997f6ea0b2ff6",
    "L1": "f6bad02d25ffd645048d56e34f941b0a219a34afac2170f658151c5b7e71fea2",
    "V1": "31626b9ea4b63cf35a163b95dc8c315162585d9e48d3c5a82332ffa069c1877d",
}


def filename(name):
    assert name in NAMES
    return f"{name[0]}-{name}_LOSC_CLN_4_V1-1187007040-2048.hdf5"


def acquire(folder):
    folder.mkdir(parents=True, exist_ok=True)
    for name in NAMES:
        path = folder / filename(name)
        if not path.exists():
            partial = path.with_suffix(".part")
            with urlopen(RELEASE+path.name, timeout=150) as response:
                with partial.open("wb") as out:
                    shutil.copyfileobj(response, out)
            if partial.stat().st_size < 20_000_000:
                raise RuntimeError("incomplete data file")
            partial.rename(path)
        with path.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        print(name, digest, path.stat().st_size, flush=True)
        if digest != DIGEST[name]:
            raise RuntimeError(f"unexpected data for {name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    acquire(parser.parse_args().folder)
