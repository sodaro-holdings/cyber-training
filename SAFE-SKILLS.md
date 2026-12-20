# The 25 safe skills

From [mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) (community project, Apache-2.0, not affiliated with Anthropic). Install only these with [`install-safe-skills.sh`](install-safe-skills.sh).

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
