#!/usr/bin/env python3
"""Scan a repo's dependencies with GuardDog (DataDog) and fail if anything is flagged.

- npm packages (each package.json folder) and Python requirements files: always scanned.
- GitHub Actions used by workflows: scanned unless the exact owner/repo@sha is on a reviewed
  list (scripts/gate/approved-actions.txt in the gate repo, plus an optional
  .gate-approved-actions.txt in the scanned repo). New actions and Dependabot bumps therefore
  get scanned and need a person to review them.
Needs uv on the PATH. GuardDog version comes from GUARDDOG_VERSION.
Usage: python3 run_guarddog.py [repo path]
"""
import os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKIP = {".git", "node_modules", ".gate-tools"}
USES = re.compile(r"^\s*-?\s*uses:\s*['\"]?([^'\"\s#]+)", re.M)


def load_approved(paths):
    approved = set()
    for p in paths:
        if os.path.exists(p):
            for line in open(p, encoding="utf-8"):
                line = line.split("#", 1)[0].strip()
                if line:
                    approved.add(line.lower())
    return approved


def action_refs(root):
    refs = {}
    wf = os.path.join(root, ".github", "workflows")
    if os.path.isdir(wf):
        for name in sorted(os.listdir(wf)):
            if name.endswith((".yml", ".yaml")):
                rel = ".github/workflows/" + name
                for u in USES.findall(open(os.path.join(wf, name), encoding="utf-8").read()):
                    if u.startswith(("./", "docker://")) or "@" not in u:
                        continue
                    path, ref = u.rsplit("@", 1)
                    parts = path.split("/")
                    if len(parts) < 2 or parts[0] == "sodaro-holdings" and parts[1] == "cyber-training":
                        continue
                    refs.setdefault(("/".join(parts[:2]), ref), rel)
    return refs


def main():
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
    version = os.environ.get("GUARDDOG_VERSION", "3.2.0")
    approved = load_approved([os.path.join(HERE, "approved-actions.txt"), os.path.join(root, ".gate-approved-actions.txt")])
    targets = []
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP]
        if "package.json" in files:
            targets.append((["npm", "scan", dirpath], os.path.relpath(dirpath, root)))
        for name in files:
            if name.startswith("requirements") and name.endswith(".txt"):
                p = os.path.join(dirpath, name)
                targets.append((["pypi", "verify", p], os.path.relpath(p, root)))
    skipped = []
    for (repo, ref), rel in sorted(action_refs(root).items()):
        if f"{repo}@{ref}".lower() in approved:
            skipped.append(f"{repo}@{ref[:12]}")
        else:
            targets.append((["github_action", "scan", repo, "--version", ref], rel))
    if skipped:
        print("Reviewed and approved, not rescanned: " + ", ".join(skipped))
    if not targets:
        print("Nothing new for GuardDog to scan.")
        return 0
    failed = []
    for args, rel in targets:
        label = " ".join(a for a in args if not a.startswith("/"))
        print(f"::group::GuardDog {label}", flush=True)
        rc = subprocess.call(["uvx", f"guarddog=={version}", *args, "--exit-non-zero-on-finding"])
        print("::endgroup::", flush=True)
        if rc != 0:
            what = f"{args[2]}@{args[4][:12]}" if args[0] == "github_action" else rel
            print(f"::error file={rel}::GuardDog flagged {what}. Read the report above; if it is safe, add the exact pin to the approved list.")
            failed.append(what)
    print(f"GuardDog scanned {len(targets)} target(s); {len(failed)} flagged.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
