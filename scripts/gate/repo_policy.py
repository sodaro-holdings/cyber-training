#!/usr/bin/env python3
"""Repo policy check for the Repo Intake Gate.

Blocks things scanners often miss: committed executables and archives, pipe-to-shell installers
in scripts and workflows, Trojan Source (hidden bidirectional unicode), packed base64 that gets
executed, npm install scripts, pull_request_target workflows and very large files.
Exceptions go in .gate-allow as "glob  # reason". Standard library only.
Usage: python3 repo_policy.py [path]
"""
import fnmatch, json, os, re, sys

MAX_BYTES = 5 * 1024 * 1024
SKIP_DIRS = {".git", "node_modules", ".gate-tools"}
MEDIA = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".avif", ".bmp", ".mp3", ".ogg", ".wav",
         ".m4a", ".mp4", ".webm", ".woff", ".woff2", ".ttf", ".otf", ".pdf"}
CODE = {".sh", ".bash", ".zsh", ".ps1", ".psm1", ".bat", ".cmd", ".py", ".js", ".mjs", ".cjs", ".ts",
        ".rb", ".pl", ".php", ".go", ".yml", ".yaml", ".toml", ".json", ".command"}
CODE_NAMES = {"Dockerfile", "Makefile", "Containerfile", "Jenkinsfile"}
MAGIC = [(b"\x7fELF", "a Linux executable (ELF)"), (b"\xcf\xfa\xed\xfe", "a macOS executable (Mach-O)"),
         (b"\xce\xfa\xed\xfe", "a macOS executable (Mach-O)"), (b"\xca\xfe\xba\xbe", "a Mach-O universal binary or Java class"),
         (b"\xfe\xed\xfa\xcf", "a macOS executable (Mach-O)"), (b"PK\x03\x04", "a zip, jar or apk archive"),
         (b"7z\xbc\xaf\x27\x1c", "a 7-Zip archive"), (b"Rar!", "a RAR archive"), (b"\x1f\x8b", "a gzip archive"),
         (b"MSCF", "a Windows cabinet archive"), (b"\xd0\xcf\x11\xe0", "an old Office or MSI file")]
# What can sit between the pipe and the shell: env, sudo/doas (with flags), nohup and VAR=value assignments,
# so a download piped into "TOKEN=x sudo -E bash" or into "env A=b sh" is caught too (2026-12-28).
# (This comment must not spell out a real download-pipe-shell line: the check scans its own file.)
SHELL_PREFIX = r"(?:(?:env|sudo|doas|nohup|command|exec)(?:\s+-{1,2}[A-Za-z][\w-]*(?:[= ](?!-)[^\s|;]+)?)*\s+|[A-Za-z_][A-Za-z0-9_]*=(?:'[^']*'|\"[^\"]*\"|[^\s'\"|;]*)\s+)*"
PIPE_SHELL = re.compile(r"\b(curl|wget)\b[^\n|;]*\|\s*" + SHELL_PREFIX + r"(?:/usr/bin/|/bin/|/usr/local/bin/)?(ba|z|k|da)?sh\b|\b(iwr|irm|Invoke-WebRequest|Invoke-RestMethod)\b[^\n|;]*\|\s*(iex|Invoke-Expression)\b", re.I)
BIDI = re.compile("[\u202a-\u202e\u2066-\u2069]")
LONG_B64 = re.compile(r"[A-Za-z0-9+/]{400,}={0,2}")
EXEC_HINT = re.compile(r"\b(eval|exec|atob|b64decode|FromBase64String|base64\s+(-d|--decode)|Function\()", re.I)
USES = re.compile(r"^\s*-?\s*uses:\s*['\"]?([^'\"\s#]+)")
PINNED = re.compile(r"@[0-9a-f]{40}$")
LIFECYCLE = ("preinstall", "install", "postinstall", "prepare", "preuninstall", "postuninstall")


def load_allow(root):
    rules, path = [], os.path.join(root, ".gate-allow")
    if os.path.exists(path):
        for n, line in enumerate(open(path, encoding="utf-8"), 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            glob, _, reason = line.partition("#")
            if not reason.strip():
                sys.exit(f".gate-allow line {n}: every exception needs a '# reason'")
            rules.append(glob.strip())
    return rules


def report(findings, rel, line, level, msg):
    findings.append((level, rel, line, msg))


def check(root):
    allow, findings = load_allow(root), []
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, root).replace(os.sep, "/")
            if any(fnmatch.fnmatch(rel, g) for g in allow) or os.path.islink(full):
                continue
            size = os.path.getsize(full)
            if size > MAX_BYTES:
                report(findings, rel, 0, "error", f"file is {size // 1048576} MB; large files hide payloads (limit 5 MB)")
            with open(full, "rb") as f:
                head = f.read(8)
                f.seek(0)
                data = f.read(min(size, MAX_BYTES))
            ext = os.path.splitext(name)[1].lower()
            magic = next((label for sig, label in MAGIC if head.startswith(sig)), None)
            if magic and not (ext in MEDIA and not magic.endswith("executable") and "Mach-O" not in magic):
                if not (head.startswith(b"PK\x03\x04") and ext in {".docx", ".xlsx", ".pptx", ".woff2"}):
                    report(findings, rel, 0, "error", f"this is {magic}; compiled or packed files cannot be reviewed")
                continue
            if b"\x00" in data[:8192]:
                if head.startswith(b"MZ"):
                    report(findings, rel, 0, "error", "this is a Windows executable (PE)")
                elif ext not in MEDIA:
                    report(findings, rel, 0, "error", "unknown binary file; only images, audio, fonts and PDFs are allowed")
                continue
            try:
                text = data.decode("utf-8")
            except UnicodeDecodeError:
                text = data.decode("latin-1")
            is_code = ext in CODE or name in CODE_NAMES or text.startswith("#!")
            for n, line in enumerate(text.splitlines(), 1):
                if BIDI.search(line):
                    report(findings, rel, n, "error", "hidden bidirectional unicode (Trojan Source): the code runs differently than it reads")
                if PIPE_SHELL.search(line):
                    report(findings, rel, n, "error" if is_code else "warning",
                           "downloads a script and pipes it straight into a shell; download, read and verify it first")
            if is_code and LONG_B64.search(text) and EXEC_HINT.search(text):
                report(findings, rel, 0, "error", "a long base64 blob plus an eval/exec/decode call: classic hidden payload")
            if name == "package.json":
                try:
                    scripts = json.loads(text).get("scripts", {}) or {}
                except (ValueError, AttributeError):
                    scripts = {}
                for hook in LIFECYCLE:
                    if hook in scripts:
                        report(findings, rel, 0, "error", f"npm '{hook}' script runs automatically on install: {scripts[hook]!r}")
            if rel.startswith(".github/workflows/") and ext in {".yml", ".yaml"} and re.search(r"^\s*pull_request_target\s*:|\bpull_request_target\b", text, re.M):
                report(findings, rel, 0, "error", "pull_request_target runs fork code with repo secrets; use pull_request")
            if rel.startswith(".github/workflows/") and ext in {".yml", ".yaml"}:
                for n, line in enumerate(text.splitlines(), 1):
                    m = USES.match(line)
                    if m and not m.group(1).startswith(("./", "docker://")) and not PINNED.search(m.group(1)):
                        report(findings, rel, n, "error", f"action {m.group(1)!r} is not pinned to a full commit SHA; a tag can be moved to malicious code")
    return findings


def main():
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
    findings = check(root)
    gh = os.environ.get("GITHUB_ACTIONS") == "true"
    for level, rel, line, msg in findings:
        if gh:
            loc = f"file={rel}" + (f",line={line}" if line else "")
            print(f"::{level} {loc}::{msg}")
        else:
            print(f"{level.upper():7} {rel}{':' + str(line) if line else ''}  {msg}")
    errors = sum(1 for f in findings if f[0] == "error")
    print(f"Repo policy: {errors} blocking, {len(findings) - errors} warnings.")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
