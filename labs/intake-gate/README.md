# Lab: Build a Repo Intake Gate

Watch a GitHub pipeline stop secrets, malware and supply-chain tricks before they reach `main`.
Full walk-through: https://awsoda.info/sandbox/repo-intake-gate-lab/

## What the gate checks

| Specialist | Tool | Blocks |
|---|---|---|
| Repo policy | `scripts/gate/repo_policy.py` | Executables, archives, pipe-to-shell installers, Trojan Source, packed base64 that runs, npm install scripts, `pull_request_target`, actions not pinned to a commit SHA |
| Secrets | Gitleaks | Keys, tokens and passwords in any commit |
| Malicious packages | GuardDog (DataDog) | Malicious npm/PyPI packages, and any GitHub Action not on the reviewed list |
| Known vulnerabilities | OSV-Scanner (Google) | Dependencies with published CVEs |
| Code | Semgrep | Risky code patterns |
| Workflows | zizmor | Unpinned actions, script injection, over-broad tokens |
| Malware | ClamAV | Known malware signatures |
| Runtime | Harden-Runner | Watches the build machine (public repos) |

The **Intake verdict** job passes only when every specialist passes. Branch protection makes it required, so nothing merges without it and your approval.

## Try it (on a fork or your own copy)

```bash
bash labs/intake-gate/plant-test-cases.sh   # creates a throwaway branch with 6 harmless test cases
git push -u origin <branch it prints>
```

Open a pull request and expect these to fail:

| Test case | Caught by |
|---|---|
| `config.js` random `ghp_` token | Secrets (Gitleaks) |
| `eicar.com` antivirus test string | Malware (ClamAV) |
| `install.sh` curl piped to sh | Repo policy |
| `check_access.py` hidden right-to-left override | Repo policy |
| `evil-pkg/` postinstall + `process.env` upload | Malicious packages (GuardDog), Repo policy |
| `.github/workflows/unsafe-demo.yml` | Workflows (zizmor), Repo policy |

Close the pull request **without merging** and delete the branch when you are done.
