#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Refresh MANIFEST.json + SHA256SUMS.txt after changing distributable skill files.

The "payload" is: SKILL.md, README.md, QUICKSTART.md, FOR_AGENTS.md, CHANGELOG.md,
NOTICE.md, everything under references/ and templates/ (plus anything already listed
in MANIFEST.json).  Repository scaffolding (.github/, scripts/, LICENSE, ...) is not
part of the payload.

Usage:  python scripts/update_manifest.py [--check]
  --check : do not write; exit 1 if files are out of date (useful for CI / pre-commit)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "MANIFEST.json"
SUMS = ROOT / "SHA256SUMS.txt"
ROOT_PAYLOAD = ["SKILL.md", "README.md", "QUICKSTART.md", "FOR_AGENTS.md", "CHANGELOG.md", "NOTICE.md"]
PAYLOAD_DIRS = ["references", "templates"]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def payload_paths(manifest: dict) -> list[str]:
    paths = set()
    for name in ROOT_PAYLOAD:
        if (ROOT / name).is_file():
            paths.add(name)
    for d in PAYLOAD_DIRS:
        for p in (ROOT / d).rglob("*"):
            if p.is_file():
                paths.add(p.relative_to(ROOT).as_posix())
    for f in manifest.get("files", []):
        p = f.get("path", "")
        if p and (ROOT / p).is_file():
            paths.add(p)
    # Case-insensitive sort matches the original v1.0.0 manifest / sums ordering.
    return sorted(paths, key=str.lower)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="only verify that MANIFEST/SHA256SUMS are up to date")
    args = ap.parse_args()
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    paths = payload_paths(manifest)
    files = []
    for p in paths:
        fp = ROOT / p
        files.append({"path": p, "bytes": fp.stat().st_size, "sha256": sha256(fp)})
    manifest["files"] = files
    # Preserve the file's existing newline convention: the v1.0.0 package was built
    # with CRLF, and MANIFEST.json's own digest is part of SHA256SUMS.txt.
    old_m_b = MANIFEST.read_bytes()
    old_s_b = SUMS.read_bytes()
    m_nl = "\r\n" if b"\r\n" in old_m_b else "\n"
    s_nl = "\r\n" if b"\r\n" in old_s_b else "\n"
    manifest_text = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").replace("\n", m_nl)
    sums_lines = [f"{f['sha256']}  {f['path']}" for f in files]
    manifest_bytes = manifest_text.encode("utf-8")
    mdig = hashlib.sha256(manifest_bytes).hexdigest()
    sums_lines.append(f"{mdig}  MANIFEST.json")
    sums_lines.sort(key=lambda l: l.split("  ", 1)[1].lower())
    sums_bytes = (s_nl.join(sums_lines) + s_nl).encode("utf-8")
    changed = []
    if manifest_bytes != old_m_b:
        changed.append("MANIFEST.json")
    if sums_bytes != old_s_b:
        changed.append("SHA256SUMS.txt")
    if args.check:
        if changed:
            print("OUT OF DATE:", ", ".join(changed), "(run python scripts/update_manifest.py)")
            return 1
        print("MANIFEST.json and SHA256SUMS.txt are up to date.")
        return 0
    if "MANIFEST.json" in changed:
        MANIFEST.write_bytes(manifest_bytes)
    if "SHA256SUMS.txt" in changed:
        SUMS.write_bytes(sums_bytes)
    if changed:
        print("updated:", ", ".join(changed), f"({len(files)} payload files)")
    else:
        print(f"already up to date ({len(files)} payload files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
