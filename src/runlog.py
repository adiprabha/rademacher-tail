"""Run a command and append one record to logs/runs.jsonl.

    python3 -m src.runlog --range "n=1..11" [--seed none] -- python3 -m src.allreal 11
"""
import argparse
import datetime
import hashlib
import json
import os
import platform
import subprocess
import sys
import time


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--range", required=True, dest="ranges")
    ap.add_argument("--seed", default="none (deterministic)")
    ap.add_argument("--note", default="")
    ap.add_argument("cmd", nargs=argparse.REMAINDER)
    a = ap.parse_args()
    cmd = a.cmd[1:] if a.cmd and a.cmd[0] == "--" else a.cmd
    t0 = time.time()
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    digest = hashlib.sha256()
    for line in proc.stdout:                 # stream, so progress is visible
        digest.update(line)
        sys.stdout.write(line.decode(errors="replace"))
        sys.stdout.flush()
    returncode = proc.wait()
    wall = time.time() - t0
    try:
        commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True,
                                text=True).stdout.strip()
        dirty = bool(subprocess.run(["git", "status", "--porcelain"],
                                    capture_output=True, text=True).stdout.strip())
    except OSError:
        commit, dirty = None, None
    rec = {
        "utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "command": " ".join(cmd),
        "seed": a.seed,
        "ranges": a.ranges,
        "environment": {"python": platform.python_version(), "platform": platform.platform(),
                        "cpus": os.cpu_count(), "git_commit": commit, "git_dirty": dirty},
        "wall_seconds": round(wall, 3),
        "exit_code": returncode,
        "output_sha256": digest.hexdigest(),
        "note": a.note,
    }
    with open(os.path.join("logs", "runs.jsonl"), "a") as f:
        f.write(json.dumps(rec) + "\n")
    sys.exit(returncode)


if __name__ == "__main__":
    main()
