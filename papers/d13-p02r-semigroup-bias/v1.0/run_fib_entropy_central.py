"""Check the published Fibonacci entropy data or repeat the two central computations.

Keep all seven files together. Run with Python 3.10 or later, without -O.
  python3 run_fib_entropy_central.py --check-only
    Check the distributed source and archived results without running the verifier.

To rebuild, use rustc 1.98.0 (88d9e12ae, LLVM 22.1.8), the musl target and
rust-lld. The reference cross-build used the x86_64-pc-windows-msvc host.
Run this command in the source directory, with the bare filename as shown.
  rustc --edition=2024 -C opt-level=3 -C linker=rust-lld --target x86_64-unknown-linux-musl fib_entropy_interval.rs -o fib_entropy_interval_linux

The source differs from the original only in its opening documentation line.
Both versions produced identical executable bytes with this build command.
The executable used for the archived results embedded an absolute source path.
Its hash therefore differs from the relative-path build. The original JSON
retains the original source and executable hashes. The two recorded leaf
tables are unchanged. A different compiler host or linker can affect bytes.

On Linux x86-64, use --check-build to include the executable hash check
without running it. Omit the option to recompute both central regions.
Fresh tables and their summary go to a new directory. For the separate
endpoint calculation, use fib_entropy_endpoint.py with python-flint in a
scratch copy because that program writes its result beside the script.
"""
import argparse
import tempfile
import concurrent.futures
import csv
import hashlib
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
EXE = HERE / "fib_entropy_interval_linux"
ARCHIVE_SOURCE = "fe689940d26a6f4a15316f4bca534471b369d26858371733a361c77d0644dbfb"
ARCHIVE_BINARY = "bb79711db09a6bb02f7ac117033138f32855f2ca85c854ea4f285a4b5c5680ba"
SOURCE = "4416f691fbbd6a27e6a3aa2ebe22e0cfd639d29f940814f5e36f72d274d001e4"
HASH = "65f59ce4ccc6764b32c5feb6cb44e08d58e3e77f201efeb50c43bd59fc5ae174"
REFERENCE = {
    "FIB_ENTROPY_CENTRAL_READBACK.json": "62d15c3726fef09a32de13cb43c8809703e3b584c835ac8463ec007d13bc7903",
    "FIB_ENTROPY_ENDPOINT_READBACK.json": "62a0811f499c9e66b56e8f29703b234a123f74c3bf89bd213f0132a8cdc69041",
    "fib_entropy_curvature.csv": "2fca93af6f281145aa49889de08d121111806cbee718f50c82497533f5f38fc6",
    "fib_entropy_endpoint.py": "9f8ead23cf36873e1f8b7d380ee8f681e817bf2f1aed1abd375ec3bf8d5a2bc5",
    "fib_entropy_slope.csv": "e861fd01a3610f2dc015d1351716a11c371e8bc6540992c2309d485536a44a51",
}


def verify(path, expected):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError("SHA-256 mismatch for " + path.name)


def check_inputs():
    verify(HERE / "fib_entropy_interval.rs", SOURCE)
    for name, digest in REFERENCE.items():
        verify(HERE / name, digest)
    archive = json.loads((HERE / "FIB_ENTROPY_CENTRAL_READBACK.json").read_bytes())
    if (archive["source"], archive["binary"]) != (ARCHIVE_SOURCE, ARCHIVE_BINARY):
        raise ValueError("Archived source or executable hash differs")
    if {entry["mode"] for entry in archive["regions"]} != set(REGIONS):
        raise ValueError("Unexpected archive regions")
    for entry in archive["regions"]:
        if entry["sha256"] != REFERENCE["fib_entropy_" + entry["mode"] + ".csv"]:
            raise ValueError("Archived table hash differs")


REGIONS = {"slope": (1/128, 13/32, 1), "curvature": (13/32, 1/2, 2)}


def check(mode):
    completed = subprocess.run([str(EXE), mode], cwd=OUTPUT, check=True, text=True, capture_output=True)
    print(completed.stdout.strip(), flush=True)
    assert f"FIB ENTROPY CERTIFIED mode={mode}" in completed.stdout
    a, b, order = REGIONS[mode]
    path = OUTPUT / f"fib_entropy_{mode}.csv"
    with path.open(newline="", encoding="utf-8") as fp:
        leaves = list(csv.DictReader(fp))
    left = a
    margin = float("inf")
    for row in leaves:
        low, high = float(row["lo"]), float(row["hi"])
        assert low == left < high <= b
        assert int(row["order"]) == order
        assert int(row["truncation"]) in (4, 8, 12, 16)
        observed = float(row["strict_margin"])
        assert observed > 0
        margin = min(margin, observed)
        left = high
    assert left == b and leaves
    return {"mode": mode, "range": [a,b], "derivative_order": order,
            "leaves": len(leaves), "minimum_margin": margin,
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


if __name__ == "__main__":
    options = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = options.add_mutually_exclusive_group()
    mode.add_argument("--check-only", action="store_true", help="Check source and records only")
    mode.add_argument("--check-build", action="store_true", help="Also check the rebuilt executable")
    args = options.parse_args()
    check_inputs()
    if args.check_only:
        print("Source and archived files match. No computation run.")
        raise SystemExit(0)
    verify(EXE, HASH)
    if args.check_build:
        print("Source, archived files and relative-path build match. No computation run.")
        raise SystemExit(0)
    if not __debug__:
        raise RuntimeError("Enable Python assertions before running the verifier")
    EXE.chmod(0o755)
    OUTPUT = Path(tempfile.mkdtemp(prefix="fib-entropy-", dir=HERE))
    print("Output directory", OUTPUT, flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        records = list(pool.map(check, REGIONS))
    for record in records:
        if record["sha256"] != REFERENCE["fib_entropy_" + record["mode"] + ".csv"]:
            raise ValueError("Computed table differs from its archived bytes")
    (OUTPUT / "FIB_ENTROPY_CENTRAL_READBACK.json").write_text(
        json.dumps({"source": SOURCE, "binary": HASH, "regions": records}, indent=2) + "\n",
        encoding="utf-8",
    )
    print("FIB ENTROPY CENTRAL CERTIFIED")
