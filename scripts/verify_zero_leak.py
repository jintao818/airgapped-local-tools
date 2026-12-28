#!/usr/bin/env python3
"""
Air-Gapped Zero-Leak & Reconciliation Companion CLI (MIT License - Jintao Studio)
Zero external dependencies (Python 3.8+ standard library only). Runs 100% offline.

Subcommands:
  har   <file.har>   Scan HAR 1.2 JSON for surviving Authorization, Cookie, JWT, or API-key values.
  mt940 <file.sta>   Reconcile SWIFT MT940 :60F: + :61: movements against :62F: closing balance in integer cents.
  env   <file.env>   Detect high-entropy tokens, private key headers, and plaintext DB URIs in config files.
"""
import argparse
import json
import math
import pathlib
import re
import sys
from collections import Counter

SENSITIVE_HEADER_NAMES = {
    "authorization",
    "proxy-authorization",
    "cookie",
    "set-cookie",
    "x-api-key",
    "api-key",
    "x-auth-token",
    "x-csrf-token",
    "x-session-token",
}

JWT_RE = re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b")
PEM_RE = re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")
DB_URI_RE = re.compile(r"\b(?:postgres|postgresql|mysql|mongodb(?:\+srv)?|redis)://[^:\s]+:[^@\s]+@", re.I)


def shannon_entropy(s: str) -> float:
    if not s:
        return 0.0
    counts = Counter(s)
    n = len(s)
    return -sum((c / n) * math.log2(c / n) for c in counts.values())


def audit_har(path: pathlib.Path) -> int:
    data = json.loads(path.read_text(encoding="utf-8", errors="replace"))
    entries = data.get("log", {}).get("entries", [])
    findings = []
    for idx, entry in enumerate(entries, start=1):
        for side in ("request", "response"):
            obj = entry.get(side, {}) or {}
            for hdr in obj.get("headers", []) or []:
                name = str(hdr.get("name", "")).strip().lower()
                val = str(hdr.get("value", "")).strip()
                if not val or val.startswith("[REDACTED") or set(val) <= {"*", "X", "x"}:
                    continue
                if name in SENSITIVE_HEADER_NAMES:
                    findings.append(f"entry #{idx} {side}.header[{hdr.get('name')}]: unredacted value (len={len(val)})")
                elif JWT_RE.search(val):
                    findings.append(f"entry #{idx} {side}.header[{hdr.get('name')}]: surviving JWT detected")
            for ck in obj.get("cookies", []) or []:
                val = str(ck.get("value", "")).strip()
                if val and not val.startswith("[REDACTED") and not (set(val) <= {"*", "X", "x"}):
                    findings.append(f"entry #{idx} {side}.cookie[{ck.get('name')}]: unredacted cookie (len={len(val)})")
    print(f"[HAR AUDIT] File: {path.name} | Entries: {len(entries)} | Surviving leaks: {len(findings)}")
    for item in findings[:30]:
        print(f"  - {item}")
    if len(findings) > 30:
        print(f"  ... and {len(findings) - 30} more")
    return 1 if findings else 0


def parse_mt940_amount_cents(raw: str) -> int:
    cleaned = raw.strip().replace(".", "").replace(",", ".")
    parts = cleaned.split(".")
    whole = int(parts[0]) if parts[0] else 0
    frac = int((parts[1] + "00")[:2]) if len(parts) > 1 and parts[1] else 0
    return whole * 100 + frac


def audit_mt940(path: pathlib.Path) -> int:
    text = path.read_text(encoding="utf-8", errors="replace")
    m_open = re.search(r":60[FM]:([CD])(\d{6})([A-Z]{3})([\d,]+)", text)
    m_close = re.search(r":62[FM]:([CD])(\d{6})([A-Z]{3})([\d,]+)", text)
    if not m_open or not m_close:
        print("[MT940 AUDIT] Missing :60F: opening or :62F: closing balance tag.")
        return 2
    open_cents = parse_mt940_amount_cents(m_open.group(4)) * (1 if m_open.group(1) == "C" else -1)
    close_cents = parse_mt940_amount_cents(m_close.group(4)) * (1 if m_close.group(1) == "C" else -1)
    ccy = m_open.group(3)

    tx_matches = re.findall(r":61:\d{6}(?:\d{4})?(R?[CD])([A-Z]?)([\d,]+)", text)
    delta_cents = 0
    for dc, _funds, amt in tx_matches:
        cents = parse_mt940_amount_cents(amt)
        if dc in ("C", "RD"):
            delta_cents += cents
        else:
            delta_cents -= cents

    computed = open_cents + delta_cents
    diff = close_cents - computed
    status = "RECONCILED_EXACT" if diff == 0 else "MISMATCH"
    print(f"[MT940 AUDIT] File: {path.name} | Currency: {ccy} | Movements: {len(tx_matches)}")
    print(f"  Opening (:60F:) : {open_cents / 100:.2f}")
    print(f"  Net Movements   : {delta_cents / 100:+.2f}")
    print(f"  Expected Closing: {computed / 100:.2f}")
    print(f"  Statement (:62F): {close_cents / 100:.2f}")
    print(f"  Status          : {status} (diff={diff / 100:+.2f})")
    return 0 if diff == 0 else 1


def audit_env(path: pathlib.Path) -> int:
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    findings = []
    for lineno, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if PEM_RE.search(stripped):
            findings.append(f"line {lineno}: embedded private key header")
        if DB_URI_RE.search(stripped):
            findings.append(f"line {lineno}: plaintext database credentials in URI")
        if "=" in stripped:
            key, val = stripped.split("=", 1)
            val_clean = val.strip().strip('"').strip("'")
            if len(val_clean) >= 20 and not val_clean.startswith("{{") and not val_clean.startswith("${"):
                ent = shannon_entropy(val_clean)
                if ent >= 4.0 and re.search(r"KEY|SECRET|TOKEN|PASS|AUTH|SIGNING", key, re.I):
                    findings.append(f"line {lineno} ({key.strip()}): high-entropy secret (H={ent:.2f}, len={len(val_clean)})")
    print(f"[ENV AUDIT] File: {path.name} | Lines: {len(lines)} | Findings: {len(findings)}")
    for item in findings[:30]:
        print(f"  - {item}")
    return 1 if findings else 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Air-Gapped Zero-Leak & Reconciliation Companion CLI (MIT)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("har", "mt940", "env"):
        p = sub.add_parser(name)
        p.add_argument("file", type=pathlib.Path)
    args = ap.parse_args()
    if not args.file.exists():
        print(f"File not found: {args.file}", file=sys.stderr)
        return 2
    if args.cmd == "har":
        return audit_har(args.file)
    if args.cmd == "mt940":
        return audit_mt940(args.file)
    return audit_env(args.file)


if __name__ == "__main__":
    raise SystemExit(main())
