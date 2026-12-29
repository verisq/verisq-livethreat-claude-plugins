#!/usr/bin/env python3
"""cp951 secret scan. Fails (exit 1) when a tracked file holds something that looks like a live credential.

    python3 tools/secret-scan.py <repo folder>

Checks: private keys, cloud storage account keys, Docker Hub / GitHub / Hugging Face / OpenAI-style / AWS / Slack tokens,
and database connection strings with a password for a host that is not local. Placeholders (<...>, ${...}, your-..., postgres,
pgtest, changeme) are fine. A line can be let through on purpose with the comment  secret-scan: allow  on the same line.
Env files (*.env) must never be committed; *.env.example is fine.
"""
import os, re, subprocess, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
PATTERNS = [
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("storage account key", re.compile(r"AccountKey=[A-Za-z0-9+/]{40,}={0,2}")),
    ("Azure Communication Services key", re.compile(r"accesskey=[A-Za-z0-9+/]{40,}={0,2}", re.I)),
    ("Docker Hub token", re.compile(r"dckr_pat_[A-Za-z0-9_-]{20,}")),
    ("GitHub token", re.compile(r"\b(ghp|gho|ghs|ghu)_[A-Za-z0-9]{36}\b|github_pat_[A-Za-z0-9_]{60,}")),
    ("Hugging Face token", re.compile(r"\bhf_[A-Za-z0-9]{34,}\b")),
    ("OpenAI/Anthropic-style key", re.compile(r"\bsk-(ant-)?[A-Za-z0-9_-]{32,}")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Slack token", re.compile(r"\bxox[abpr]-[A-Za-z0-9-]{20,}")),
]
CONN = re.compile(r"Host=([^;\"']+);[^\"'\n]*?Password=([^;\"'\n]+)", re.I)
LOCAL = re.compile(r"^(localhost|127\.0\.0\.1|postgres|db|pg|::1|\$|\{|<)", re.I)
PLACEHOLDER = re.compile(r"^(<.*>|\$\{?.*|\{.*\}|your.*|changeme.*|postgres|pgtest|password|secret|test.*|x+|\*+|\.\.\.)$", re.I)
SKIP_EXT = (".png", ".jpg", ".jpeg", ".gif", ".ico", ".pdf", ".woff", ".woff2", ".ttf", ".zip", ".gz", ".dll", ".exe", ".so", ".jsonl", ".parquet")

def tracked_files():
    try:
        out = subprocess.run(["git", "-C", root, "ls-files", "-z"], capture_output=True, check=True).stdout.decode()
        files = [f for f in out.split("\0") if f]
        if files:
            return files
    except Exception:
        pass
    found = []
    for d, dirs, fs in os.walk(root):
        dirs[:] = [x for x in dirs if x not in ("bin", "obj", ".git", "node_modules", "TestResults", "publish")]
        found += [os.path.relpath(os.path.join(d, f), root) for f in fs]
    return found

problems = []
for rel in tracked_files():
    path = os.path.join(root, rel)
    name = os.path.basename(rel)
    if name == "deploy.env" or (name.endswith(".env") and not name.endswith(".env.example")):
        problems.append((rel, 0, "env file committed (live values belong in GitHub secrets)"))
        continue
    if rel.endswith(SKIP_EXT) or not os.path.isfile(path) or os.path.getsize(path) > 5_000_000:
        continue
    try:
        text = open(path, encoding="utf-8", errors="ignore").read()
    except Exception:
        continue
    for n, line in enumerate(text.splitlines(), 1):
        if "secret-scan: allow" in line:
            continue
        for label, rx in PATTERNS:
            if rx.search(line):
                problems.append((rel, n, label))
        for m in CONN.finditer(line):
            host, pw = m.group(1).strip(), m.group(2).strip()
            if not LOCAL.match(host) and not PLACEHOLDER.match(pw) and len(pw) > 3 and len(host) > 2:
                problems.append((rel, n, f"connection string with a password for {host}"))

for rel, n, label in problems:
    print(f"::error file={rel},line={n}::secret scan: {label}")   # the value itself is never printed
print(f"secret scan: {len(problems)} finding(s) in {root}")
sys.exit(1 if problems else 0)
