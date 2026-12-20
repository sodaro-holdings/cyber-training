# Sodaro Holdings Cyber Training

Free, safe ways to learn cybersecurity by testing **systems you own**, and only those.
Part of [Sodaro Holdings Cyber Training](https://awsoda.info/training/), with step-by-step labs at [awsoda.info/sandbox](https://awsoda.info/sandbox/).

## What is here

| Path | What it is |
|---|---|
| [`SAFE-SKILLS.md`](SAFE-SKILLS.md) | 25 hand-picked AI agent skills for defending your own sites and servers |
| [`install-safe-skills.sh`](install-safe-skills.sh) | Installs only those 25 skills, nothing else |
| [`labs/local-practice/`](labs/local-practice/) | A deliberately vulnerable practice app that only your own computer can reach |
| [`scripts/passive_check.py`](scripts/passive_check.py) | A read-only header and email-DNS check that refuses any domain not in your scope file |
| [`.github/workflows/intake-gate.yml`](.github/workflows/intake-gate.yml) | The Repo Intake Gate: a reusable workflow that blocks secrets, malware and supply-chain attacks |
| [`labs/intake-gate/`](labs/intake-gate/) | Six harmless test cases that show each gate check blocking something |

## Repo Intake Gate: keep malware out of your repos

Every pull request and every push to `main` in this repo runs a gate of specialist checks. Nothing merges unless all of them pass **and** the owner approves. The idea comes from AI red-team platforms like Decepticon, where specialist agents each handle one job inside rules of engagement. Here the specialists defend instead of attack.

| Specialist | Tool | Blocks |
|---|---|---|
| Repo policy | [`scripts/gate/repo_policy.py`](scripts/gate/repo_policy.py) | Executables and archives, pipe-to-shell installers, Trojan Source (hidden unicode), packed base64 that runs, npm install scripts, `pull_request_target`, actions not pinned to a commit SHA |
| Secrets | [Gitleaks](https://github.com/gitleaks/gitleaks) | Keys, tokens and passwords in any commit |
| Malicious packages | [GuardDog](https://github.com/DataDog/guarddog) | Malicious npm and PyPI packages, and any GitHub Action not on the [reviewed list](scripts/gate/approved-actions.txt) |
| Known vulnerabilities | [OSV-Scanner](https://github.com/google/osv-scanner) | Dependencies with published vulnerabilities |
| Code | [Semgrep](https://github.com/semgrep/semgrep) | Risky code patterns |
| Workflows | [zizmor](https://github.com/zizmorcore/zizmor) | Unpinned actions, script injection, over-broad tokens |
| Malware | [ClamAV](https://www.clamav.net/) | Known malware signatures |
| Runtime | [Harden-Runner](https://github.com/step-security/harden-runner) | Watches the build machine's network, files and processes (public repos) |

Every action is pinned to a full commit SHA, every job starts with no permissions, and Dependabot proposes updates after a 7-day cooldown. A Dependabot bump changes the SHA, so GuardDog scans the new version and the pull request waits for a person to read the report and add the new pin to [`scripts/gate/approved-actions.txt`](scripts/gate/approved-actions.txt). A weekly [OpenSSF Scorecard](https://github.com/ossf/scorecard) run grades the repo.

**Use it in your own repo** (pin to a commit SHA from this repo):

```yaml
jobs:
  gate:
    uses: sodaro-holdings/cyber-training/.github/workflows/intake-gate.yml@<commit-sha>
    with:
      gate-ref: <same commit-sha>
    permissions:
      contents: read
      pull-requests: read
```

Then protect `main`: require a pull request, require the **Intake verdict** check and block force pushes.

**Watch it work:** [`labs/intake-gate/`](labs/intake-gate/) plants six harmless test cases on a throwaway branch (a random fake token, the EICAR antivirus test file, a pipe-to-shell installer, Trojan Source, a fake malicious npm package and an unsafe workflow) so you can see each specialist block one.

## Lab-only red-team practice: Decepticon

[BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) (Apache-2.0) is an autonomous AI red-team agent. It plans and runs recon, exploitation, privilege escalation, lateral movement and command-and-control against a target you approve. It is a powerful way to see your own defenses from the attacker's side, **and it is an attack tool**, so it gets stricter rules than anything else here:

1. **Only your own lab.** Run it in a disposable VM and point it only at the local Juice Shop in [`labs/local-practice/`](labs/local-practice/) or a local copy of your own site. Never at live shared hosting, a cloud account you share, or anything you do not own.
2. **Read the installer first.** Its quick-start pipes a script from the internet straight into your shell, the exact pattern this repo's gate blocks. Download the release you want (we reviewed v2.2.2), read the install script, then run it.
3. **Expect real attack tooling.** It starts components such as Sliver C2 and BloodHound on demand. Keep the VM off your home network or on an isolated segment, and snapshot it first.
4. **Write the rules of engagement down.** Give it a narrow scope and approve each step. Stop the run if it reaches anything outside that scope.
5. **Keep it out of CI.** An attack agent does not belong in an automated pipeline. The intake gate above defends; Decepticon is for supervised practice only.
6. **Mind the bill.** It calls an AI model API, so set a spending limit with your provider.

## Install the safe skills (one line)

```bash
npx skills add mukul975/Anthropic-Cybersecurity-Skills --skill performing-security-headers-audit performing-ssl-tls-security-assessment implementing-dmarc-dkim-spf-email-security auditing-tls-certificate-transparency-logs analyzing-typosquatting-domains-with-dnstwist performing-web-application-scanning-with-nikto integrating-dast-with-owasp-zap-in-pipeline implementing-vulnerability-management-with-greenbone performing-authenticated-scan-with-openvas testing-cors-misconfiguration testing-for-xss-vulnerabilities hardening-linux-endpoint-with-cis-benchmark implementing-endpoint-detection-with-wazuh analyzing-web-server-logs-for-intrusion detecting-port-scanning-with-fail2ban deploying-honeytokens-and-canarytokens implementing-immutable-backup-with-restic validating-backup-integrity-for-recovery performing-cve-prioritization-with-kev-catalog implementing-secret-scanning-with-gitleaks securing-github-actions-workflows implementing-semgrep-for-custom-sast-rules detecting-malicious-npm-packages auditing-mcp-servers-for-tool-poisoning performing-threat-modeling-with-owasp-threat-dragon
```

The skills come from [mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills), an independent community project (Apache-2.0, **not affiliated with Anthropic**). That library has 818 skills. About 120 of them are offensive: exploitation, attack command-and-control, credential theft and phishing. **Do not install all of them.** If you do, your AI agent can pick an attack playbook when you only asked a general question. This list installs only the 25 below.

## Guardrails: read before you run anything

1. **Only test what you own, or what you have written permission to test.** Put every domain and IP address you are allowed to test in `scope.txt`. If it is not in the file, it is out of scope.
2. **Passive checks are fine on your live sites.** They read headers, certificates and DNS, the same things any visitor sees.
3. **Active scanners stay in your lab.** Run Nikto, ZAP, OpenVAS and XSS or CORS tests against `127.0.0.1`, your local site copies or your own lab network. Never run them against live sites on shared hosting: the scan hits the host's server, not just yours, and it can break your hosting terms. Get the host's okay first.
4. **Read each skill before your agent runs it.** Open its `SKILL.md` and `scripts/` folder. Skills are instructions and code from the internet.
5. **Pin what you trust.** Note the commit you reviewed. Re-review before you update, because a skill can change after you install it.
6. **Keep secrets out of the agent.** Never paste passwords, API keys or customer data into an AI chat. Use test accounts.
7. **The agent proposes, you approve.** Have it suggest fixes. You apply changes to real servers yourself, through your normal change process.
8. **Stop if something looks wrong.** If a tool starts touching a system you did not list, stop it and check your scope.
9. **Know the law.** Unauthorized testing is a crime in most countries, including under the US Computer Fraud and Abuse Act, even when you mean well.

## The 25 safe skills

### Passive: safe on sites you own (live)

| Skill | What you learn |
|---|---|
| [`performing-security-headers-audit`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/performing-security-headers-audit) | HTTP security headers: CSP, HSTS, clickjacking, cookie flags |
| [`performing-ssl-tls-security-assessment`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/performing-ssl-tls-security-assessment) | TLS versions, ciphers and certificate problems (sslyze) |
| [`implementing-dmarc-dkim-spf-email-security`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/implementing-dmarc-dkim-spf-email-security) | SPF, DKIM and DMARC so nobody can spoof your domain |
| [`auditing-tls-certificate-transparency-logs`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/auditing-tls-certificate-transparency-logs) | Spot certificates issued for your domains that you did not request |
| [`analyzing-typosquatting-domains-with-dnstwist`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/analyzing-typosquatting-domains-with-dnstwist) | Find look-alike domains aimed at your brand |

### Active scanners: local copies and your own lab only

| Skill | What you learn |
|---|---|
| [`performing-web-application-scanning-with-nikto`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/performing-web-application-scanning-with-nikto) | Web server misconfiguration scan (Nikto) |
| [`integrating-dast-with-owasp-zap-in-pipeline`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/integrating-dast-with-owasp-zap-in-pipeline) | Automated web app testing with OWASP ZAP |
| [`implementing-vulnerability-management-with-greenbone`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/implementing-vulnerability-management-with-greenbone) | Run Greenbone / OpenVAS vulnerability management |
| [`performing-authenticated-scan-with-openvas`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/performing-authenticated-scan-with-openvas) | Credentialed OpenVAS scans of your own servers |
| [`testing-cors-misconfiguration`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/testing-cors-misconfiguration) | CORS mistakes (practise on the local Juice Shop) |
| [`testing-for-xss-vulnerabilities`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/testing-for-xss-vulnerabilities) | Cross-site scripting (practise on the local Juice Shop) |

### Defend your servers

| Skill | What you learn |
|---|---|
| [`hardening-linux-endpoint-with-cis-benchmark`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/hardening-linux-endpoint-with-cis-benchmark) | Harden a Linux server against the CIS Benchmark |
| [`implementing-endpoint-detection-with-wazuh`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/implementing-endpoint-detection-with-wazuh) | Host monitoring and alerts with Wazuh |
| [`analyzing-web-server-logs-for-intrusion`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/analyzing-web-server-logs-for-intrusion) | Read attack attempts in Apache and Nginx logs |
| [`detecting-port-scanning-with-fail2ban`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/detecting-port-scanning-with-fail2ban) | Block scanners and SSH brute force with Fail2ban |
| [`deploying-honeytokens-and-canarytokens`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/deploying-honeytokens-and-canarytokens) | Decoy credentials that alert you when touched |
| [`implementing-immutable-backup-with-restic`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/implementing-immutable-backup-with-restic) | Ransomware-resistant backups with restic |
| [`validating-backup-integrity-for-recovery`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/validating-backup-integrity-for-recovery) | Prove your backups actually restore |
| [`performing-cve-prioritization-with-kev-catalog`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/performing-cve-prioritization-with-kev-catalog) | Patch what attackers are exploiting first (CISA KEV) |

### Your code, repos and AI tools

| Skill | What you learn |
|---|---|
| [`implementing-secret-scanning-with-gitleaks`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/implementing-secret-scanning-with-gitleaks) | Catch keys and passwords committed to git |
| [`securing-github-actions-workflows`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/securing-github-actions-workflows) | Harden GitHub Actions pipelines |
| [`implementing-semgrep-for-custom-sast-rules`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/implementing-semgrep-for-custom-sast-rules) | Code scanning with Semgrep |
| [`detecting-malicious-npm-packages`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/detecting-malicious-npm-packages) | Check npm packages before you install them |
| [`auditing-mcp-servers-for-tool-poisoning`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/auditing-mcp-servers-for-tool-poisoning) | Vet MCP servers before your AI tools connect to them |
| [`performing-threat-modeling-with-owasp-threat-dragon`](https://github.com/mukul975/Anthropic-Cybersecurity-Skills/tree/main/skills/performing-threat-modeling-with-owasp-threat-dragon) | Threat-model a system before you build it |

### Skipped on purpose

Anything starting with `exploiting-`, `attacking-`, `abusing-` or `coercing-`, plus `building-c2-*`, phishing and social-engineering campaigns, `escaping-containers-to-host`, `performing-ssl-stripping-attack`, `performing-web-application-firewall-bypass` and Wi-Fi password cracking. These are for authorized red-team engagements, not for learning on your own sites.

## Practice safely

```bash
cd labs/local-practice
docker compose up -d        # OWASP Juice Shop on http://127.0.0.1:3100 only
docker compose down -v      # remove it when you are done
```

```bash
cp scope.example.txt scope.txt   # list only domains you own
python3 scripts/passive_check.py example.com
```

## License

The files in this repository are MIT licensed (see [`LICENSE`](LICENSE)). The skills themselves are not copied here. They stay in [mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) under that project's Apache-2.0 license.
