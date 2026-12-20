#!/usr/bin/env python3
"""Read-only check of a domain YOU OWN: HTTPS security headers plus SPF and DMARC records.

It makes one normal HTTPS request to the homepage and a few DNS-over-HTTPS lookups.
It refuses any domain that is not listed in scope.txt (one domain per line).
Standard library only. Usage: python3 scripts/passive_check.py example.com
"""
import json, os, sys, urllib.request

HEADERS = ["strict-transport-security", "content-security-policy", "x-frame-options",
           "x-content-type-options", "referrer-policy", "permissions-policy"]
LEAKY = ["server", "x-powered-by"]
SCOPE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scope.txt")


def in_scope(domain):
    if not os.path.exists(SCOPE):
        sys.exit("No scope.txt found. Copy scope.example.txt to scope.txt and list only domains you own.")
    allowed = {l.strip().lower() for l in open(SCOPE) if l.strip() and not l.startswith("#")}
    return domain.lower() in allowed


def txt(name):
    url = "https://dns.google/resolve?name=%s&type=TXT" % name
    with urllib.request.urlopen(url, timeout=10) as r:
        data = json.load(r)
    return [a["data"].strip('"') for a in data.get("Answer", [])]


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    domain = sys.argv[1].strip().lower()
    if not in_scope(domain):
        sys.exit("%s is not in scope.txt. Only check domains you own." % domain)
    req = urllib.request.Request("https://%s/" % domain, method="GET", headers={"User-Agent": "passive-check/1.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        h = {k.lower(): v for k, v in r.headers.items()}
    print("== Security headers for", domain)
    for name in HEADERS:
        print("  %-28s %s" % (name, h.get(name, "MISSING")))
    for name in LEAKY:
        if name in h:
            print("  %-28s %s  (consider hiding)" % (name, h[name]))
    csp = h.get("content-security-policy", "")
    if "'unsafe-inline'" in csp or "'unsafe-eval'" in csp:
        print("  note: CSP allows unsafe-inline or unsafe-eval")
    print("== Email DNS for", domain)
    spf = [t for t in txt(domain) if t.lower().startswith("v=spf1")]
    dmarc = [t for t in txt("_dmarc." + domain) if t.lower().startswith("v=dmarc1")]
    print("  SPF  :", spf[0] if spf else "MISSING")
    print("  DMARC:", dmarc[0] if dmarc else "MISSING")
    if spf and ("+all" in spf[0] or "?all" in spf[0]):
        print("  note: SPF ends in +all or ?all, which does not block spoofing")


if __name__ == "__main__":
    main()
