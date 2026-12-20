#!/usr/bin/env python3
"""Find every npm package, Python requirements file and GitHub Actions workflow in a repo and
scan it with GuardDog (DataDog). Fails if GuardDog flags anything. Needs uv on the PATH.
The GuardDog version comes from the GUARDDOG_VERSION environment variable.
"""
import os, subprocess, sys

root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
version = os.environ.get("GUARDDOG_VERSION", "3.2.0")
SKIP = {".git", "node_modules", ".gate-tools"}
targets = []
for dirpath, dirs, files in os.walk(root):
    dirs[:] = [d for d in dirs if d not in SKIP]
    rel = os.path.relpath(dirpath, root)
    if "package.json" in files:
        targets.append(("npm", "scan", dirpath))
    for name in files:
        if name.startswith("requirements") and name.endswith(".txt"):
            targets.append(("pypi", "verify", os.path.join(dirpath, name)))
    if rel.replace(os.sep, "/") == ".github/workflows":
        for name in sorted(files):
            if name.endswith((".yml", ".yaml")):
                targets.append(("github_action", "verify", os.path.join(dirpath, name)))

if not targets:
    print("No npm packages, requirements files or workflows found. Nothing for GuardDog to scan.")
    sys.exit(0)

failed = []
for eco, cmd, path in targets:
    rel = os.path.relpath(path, root)
    print(f"::group::GuardDog {eco} {cmd} {rel}", flush=True)
    rc = subprocess.call(["uvx", f"guarddog=={version}", eco, cmd, path, "--exit-non-zero-on-finding"])
    print("::endgroup::", flush=True)
    if rc != 0:
        print(f"::error file={rel}::GuardDog flagged {rel} ({eco} {cmd}, exit {rc})")
        failed.append(rel)
print(f"GuardDog scanned {len(targets)} target(s); {len(failed)} flagged.")
sys.exit(1 if failed else 0)
