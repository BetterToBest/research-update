#!/usr/bin/env python3
"""Integrity check for the results manifest (step S120). Checks only: reads one JSON file
and optionally asks doi.org whether each record's DOI resolves. Never downloads or
recomputes results. Usage: check_manifest.py <results-manifest.json> [--online]"""
import json, re, sys, urllib.request
path = sys.argv[1]; online = "--online" in sys.argv
m = json.load(open(path)); bad = []
recs = m.get("records", {})
for k, r in recs.items():
    if not re.match(r"^10\.\d{4,9}/\S+$", r.get("doi", "")): bad.append(f"record {k}: bad doi {r.get('doi')!r}")
hexre = re.compile(r"^[0-9a-f]{64}$")
for name, f in m.get("folders", {}).items():
    if not hexre.match(f.get("archive_sha256", "")): bad.append(f"folder {name}: archive_sha256 missing or malformed")
    rec = f.get("record")
    if rec is not None and str(rec) not in recs: bad.append(f"folder {name}: record {rec} not in records")
if m.get("cited_not_deposited"): bad.append(f"cited but not deposited: {list(m['cited_not_deposited'])[:5]}")
for name, c in m.get("code", {}).items():
    if not hexre.match(c.get("archive_sha256", "")): bad.append(f"code {name}: archive_sha256 missing or malformed")
if online:
    for k, r in recs.items():
        try:
            req = urllib.request.Request("https://doi.org/" + r["doi"], method="HEAD"); urllib.request.urlopen(req, timeout=30)
        except Exception as e:
            bad.append(f"record {k}: {r['doi']} did not resolve ({e})")
print(f"{len(recs)} records, {len(m.get('folders', {}))} folders, {len(m.get('code', {}))} code archives checked")
print("\n".join(bad) or "manifest ok"); sys.exit(1 if bad else 0)
