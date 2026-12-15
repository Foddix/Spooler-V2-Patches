#!/usr/bin/env python3
"""Check, stage or undo the reviewed patch in a disposable upstream checkout."""
import argparse
import hashlib
from pathlib import Path
import subprocess
import sys

BASE = "6d68565a2a367c856c5a065a0552f91b8c1abe17"
ORIGINAL = "4f732b7877426e07ef3d318eb824ca02e1d677ab"
PATCHED = "6cd640bb2eb6ad2eb30ac9002cffe4fe4a1a1b2b"
PATCH_SHA = "e8bce0cbe361d67e7d84efe9b0e56ca5b74130771e3b17edd3af16e1747c0cfa"
PATCH = Path(__file__).resolve().parent / "patches/spooler.patch"


def git(root, *args, data=None):
    cmd = ["git", "-C", str(root), *args]
    return subprocess.run(cmd, check=True, input=data, capture_output=True).stdout.strip()


def review(root, mode):
    if mode not in ("check", "apply", "reverse"):
        raise ValueError("Invalid action")
    if PATCH.is_symlink() or not PATCH.is_file():
        raise ValueError("Expected the regular release patch")
    delta = PATCH.read_bytes()
    if hashlib.sha256(delta).hexdigest() != PATCH_SHA:
        raise ValueError("Unexpected patch digest")
    if root.is_symlink() or not (root / ".git").is_dir() or (root / ".git").is_symlink():
        raise ValueError("Use the root of a disposable clone")
    if git(root, "rev-parse", "HEAD") != BASE.encode():
        raise ValueError("Wrong upstream revision")
    if git(root, "ls-files", "--others", "--exclude-standard") or git(root, "diff", "--name-only"):
        raise ValueError("Untracked or unstaged changes present")
    reverse = mode == "reverse"
    before, after = (PATCHED, ORIGINAL) if reverse else (ORIGINAL, PATCHED)
    if git(root, "write-tree") != before.encode():
        raise ValueError("Unexpected staged state")
    args = ["apply", "--index", "--whitespace=error"]
    if reverse:
        args.append("--reverse")
    git(root, *args, "--check", "-", data=delta)
    if mode != "check":
        git(root, *args, "-", data=delta)
        if git(root, "write-tree") != after.encode() or git(root, "diff", "--name-only"):
            raise ValueError("Unexpected result. Preserve the clone for inspection")
    return before if mode == "check" else after


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["check", "apply", "reverse"])
    parser.add_argument("checkout", type=Path)
    args = parser.parse_args()
    try:
        print(review(args.checkout, args.mode))
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(str(exc) if isinstance(exc, ValueError) else "Git or file check failed. Inspect the disposable checkout.",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
