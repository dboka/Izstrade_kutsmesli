"""Import only derived workstation products from the thermal-feed branch."""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FEED = "refs/remotes/origin/thermal-feed"
EXACT = {f"data/thermal/{name}" for name in ("latest.json", "metrics.bin.gz", "checkpoint.npz")}
EXACT |= {"data/thermal/history/index.json", "data/frost/latest.json", "data/frost/stations.json"}


def allowed(path):
    return path in EXACT or bool(re.fullmatch(r"data/frost/history/\d+\.json", path)) or bool(
        re.fullmatch(r"data/thermal/history/slots/\d{8}T\d{6}Z/(latest\.json|metrics\.bin\.gz)", path))


def sync():
    run = subprocess.run(["git", "fetch", "--quiet", "origin", f"thermal-feed:{FEED}"], cwd=ROOT, capture_output=True)
    if run.returncode:
        print("No derived thermal feed yet; retained the repository's validated seed product", flush=True)
        return []
    paths = subprocess.check_output(["git", "ls-tree", "-r", "--name-only", FEED], cwd=ROOT, text=True).splitlines()
    if not paths or any(not allowed(path) for path in paths):
        raise ValueError("Thermal feed contains files outside the derived-product allowlist")
    subprocess.run(["git", "restore", f"--source={FEED}", "--worktree", "--", *paths], cwd=ROOT, check=True)
    print(f"Imported {len(paths)} derived thermal products", flush=True)
    return paths


if __name__ == "__main__":
    sync()
