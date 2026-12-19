#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Repo / package integrity checks for kling-action-impact.  Stdlib only.

Checks:
  1. required open-source & skill files exist
  2. SKILL.md frontmatter (name / description) is valid
  3. MANIFEST.json: paths, byte sizes and SHA-256 digests
  4. SHA256SUMS.txt: covers manifest files + MANIFEST.json, digests match
  5. manifest covers every file under references/ and templates/ + root skill docs
  6. Markdown relative links resolve to existing files / directories
  7. basic hygiene: no obvious credentials, private keys or absolute local paths

Usage:  python scripts/validate_repo.py
Exit code 0 = OK, 1 = problems found.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT_EXT = {".md", ".mdx", ".txt", ".json", ".yml", ".yaml", ".py", ".cff", ".toml", ".cfg", ".ini", ".gitignore", ".gitattributes", ".editorconfig"}
SKIP_SCAN_DIRS = {".git", "__pycache__", ".venv", "venv", "node_modules"}
# Files that belong to the distributable skill payload and must therefore be in MANIFEST.json.
ROOT_PAYLOAD = ["SKILL.md", "README.md", "QUICKSTART.md", "FOR_AGENTS.md", "CHANGELOG.md", "NOTICE.md"]
MANIFEST_PAYLOAD_DIRS = ["references", "templates"]
REQUIRED = [
    "SKILL.md", "README.md", "README.en.md", "QUICKSTART.md", "FOR_AGENTS.md",
    "CHANGELOG.md", "NOTICE.md", "LICENSE", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md",
    "SECURITY.md", "SUPPORT.md", "CITATION.cff", "MANIFEST.json", "SHA256SUMS.txt",
    ".github/workflows/validate.yml", ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/ISSUE_TEMPLATE/bug_report.yml", ".github/ISSUE_TEMPLATE/grammar_feedback.yml",
    ".github/ISSUE_TEMPLATE/feature_request.yml", ".github/ISSUE_TEMPLATE/config.yml",
    "scripts/validate_repo.py", "scripts/update_manifest.py",
]

errors: list[str] = []
warnings: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def iter_files():
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file():
            continue
        parts = set(p.relative_to(ROOT).parts)
        if parts & SKIP_SCAN_DIRS:
            continue
        yield p


# ---------------------------------------------------------------- 1. required
def check_required() -> None:
    for r in REQUIRED:
        p = ROOT / r
        if not p.is_file():
            err(f"[required] missing file: {r}")
        elif p.stat().st_size == 0:
            err(f"[required] empty file: {r}")


# ---------------------------------------------------------------- 2. SKILL.md
def check_skill_frontmatter() -> None:
    p = ROOT / "SKILL.md"
    if not p.is_file():
        return
    text = p.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        err("[skill] SKILL.md must start with YAML frontmatter ('---')")
        return
    end = text.find("\n---", 4)
    if end < 0:
        err("[skill] SKILL.md frontmatter is not closed")
        return
    fm = text[4:end]
    meta: dict[str, str] = {}
    key = None
    for line in fm.splitlines():
        if not line.strip():
            continue
        if line[:1] not in (" ", "\t") and ":" in line:
            key, val = line.split(":", 1)
            key = key.strip()
            meta[key] = val.strip()
        elif key and line[:1] in (" ", "\t"):
            meta[key] = (meta[key] + " " + line.strip()).strip()
    if meta.get("name", "").strip("'\"") != ROOT.name:
        err(f"[skill] frontmatter name ({meta.get('name')!r}) != repo folder ({ROOT.name!r})")
    desc = meta.get("description", "").strip()
    if desc in ("", ">-", "|", "|-"):
        err("[skill] frontmatter description is empty")
    elif len(desc) > 1024:
        err(f"[skill] frontmatter description is too long ({len(desc)} > 1024 chars)")
    else:
        print(f"  SKILL.md frontmatter OK: name={meta.get('name')!r}, description={len(desc)} chars")


# ---------------------------------------------------------------- 3/5. manifest
def check_manifest() -> dict:
    mp = ROOT / "MANIFEST.json"
    if not mp.is_file():
        return {}
    try:
        m = json.loads(mp.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        err(f"[manifest] cannot parse MANIFEST.json: {e}")
        return {}
    for k in ("name", "version", "date", "description", "files"):
        if k not in m:
            err(f"[manifest] missing key: {k}")
    if m.get("name") != ROOT.name:
        err(f"[manifest] name {m.get('name')!r} != {ROOT.name!r}")
    files = m.get("files") or []
    seen = set()
    for f in files:
        p = f.get("path", "")
        if not p or p.startswith("/") or "\\" in p or ".." in Path(p).parts:
            err(f"[manifest] unsafe path: {p!r}")
            continue
        if p in seen:
            err(f"[manifest] duplicate path: {p}")
        seen.add(p)
        fp = ROOT / p
        if not fp.is_file():
            err(f"[manifest] listed file does not exist: {p}")
            continue
        size = fp.stat().st_size
        if f.get("bytes") != size:
            err(f"[manifest] size mismatch: {p} (manifest {f.get('bytes')} vs actual {size})")
        dig = sha256(fp)
        if f.get("sha256") != dig:
            err(f"[manifest] sha256 mismatch: {p}")
    # coverage of the payload
    payload = set()
    for name in ROOT_PAYLOAD:
        if (ROOT / name).is_file():
            payload.add(name)
    for d in MANIFEST_PAYLOAD_DIRS:
        for p in (ROOT / d).rglob("*"):
            if p.is_file():
                payload.add(rel(p))
    missing = sorted(payload - seen)
    if missing:
        err(f"[manifest] payload files missing from MANIFEST.json: {missing}")
    extra = sorted(seen - payload)
    if extra:
        warnings.append(f"[manifest] entries outside the standard payload: {extra}")
    print(f"  MANIFEST.json OK: {len(files)} files, {len(payload)} payload files covered")
    return m


# ---------------------------------------------------------------- 4. checksums
def check_checksums(manifest: dict) -> None:
    sp = ROOT / "SHA256SUMS.txt"
    if not sp.is_file():
        return
    lines = [ln.rstrip("\r") for ln in sp.read_text(encoding="utf-8").splitlines() if ln.strip()]
    listed: dict[str, str] = {}
    for i, ln in enumerate(lines, 1):
        m = re.match(r"^([0-9a-f]{64}) [ *](.+)$", ln)
        if not m:
            err(f"[checksums] line {i}: bad format")
            continue
        dig, p = m.groups()
        p = p.strip()
        if p in listed:
            err(f"[checksums] duplicate path: {p}")
        listed[p] = dig
        fp = ROOT / p
        if not fp.is_file():
            err(f"[checksums] listed file does not exist: {p}")
            continue
        if sha256(fp) != dig:
            err(f"[checksums] sha256 mismatch: {p}")
    want = {f["path"] for f in manifest.get("files", [])} | {"MANIFEST.json"}
    missing = sorted(want - set(listed))
    extra = sorted(set(listed) - want)
    if missing:
        err(f"[checksums] SHA256SUMS.txt missing entries: {missing}")
    if extra:
        err(f"[checksums] SHA256SUMS.txt has unexpected entries: {extra}")
    if "SHA256SUMS.txt" in listed:
        err("[checksums] SHA256SUMS.txt must not list itself")
    print(f"  SHA256SUMS.txt OK: {len(listed)} entries")


# ---------------------------------------------------------------- 6. links
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\n]+)\)")


def check_links() -> None:
    checked = 0
    for p in iter_files():
        if p.suffix.lower() not in {".md", ".mdx"}:
            continue
        text = p.read_text(encoding="utf-8")
        # ignore fenced code blocks to reduce false positives
        lines = text.splitlines()
        in_fence = False
        for lineno, line in enumerate(lines, 1):
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for raw in LINK_RE.findall(line):
                target = raw.strip()
                if target.startswith("<") and ">" in target:
                    target = target[1:target.index(">")]
                target = target.split(' "')[0].split(" '")[0].strip()
                if not target or target.startswith(("#", "http://", "https://", "mailto:", "tel:", "data:")):
                    continue
                if "{{" in target or "<" in target:
                    continue
                target = target.split("#", 1)[0]
                if not target:
                    continue
                checked += 1
                dest = (ROOT / target.lstrip("/")) if target.startswith("/") else (p.parent / target)
                dest = dest.resolve()
                try:
                    dest.relative_to(ROOT)
                except ValueError:
                    # link escaping repo is flagged (docs should stay inside the repo)
                    if not dest.exists():
                        err(f"[links] {rel(p)}:{lineno}: link escapes repo and does not exist: {target}")
                    continue
                if not dest.exists():
                    err(f"[links] {rel(p)}:{lineno}: broken relative link: {target}")
    print(f"  relative links checked: {checked}")


# ---------------------------------------------------------------- 7. hygiene
SECRET_PATTERNS = [
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"), "GitHub token"),
    (re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b"), "GitHub fine-grained token"),
    (re.compile(r"\bsk-[A-Za-z0-9]{20,}\b"), "sk- secret"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "AWS access key id"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private key block"),
]
ABS_PATH_PATTERNS = [
    (re.compile(r"(?<![A-Za-z0-9])[A-Za-z]:\\"), "Windows absolute path"),
    (re.compile(r"(?<![A-Za-z0-9])/Users/[A-Za-z0-9_.-]+/"), "macOS absolute user path"),
    (re.compile(r"(?<![A-Za-z0-9])/home/[A-Za-z0-9_.-]+/"), "Linux absolute user path"),
]


def check_hygiene() -> None:
    for p in iter_files():
        if p.name in {"LICENSE"}:
            continue
        if p.suffix.lower() not in TEXT_EXT and p.name not in {".gitignore", ".gitattributes", ".editorconfig"}:
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for rx, label in SECRET_PATTERNS:
            for m in rx.finditer(text):
                err(f"[hygiene] possible {label} in {rel(p)} (offset {m.start()})")
        for rx, label in ABS_PATH_PATTERNS:
            for m in rx.finditer(text):
                err(f"[hygiene] possible {label} in {rel(p)}: {text[max(0,m.start()-20):m.start()+30]!r}")
    print("  secret / absolute-path scan done")


def main() -> int:
    print(f"Validating {ROOT.name} ({ROOT})")
    check_required()
    check_skill_frontmatter()
    manifest = check_manifest()
    check_checksums(manifest)
    check_links()
    check_hygiene()
    print()
    for w in warnings:
        print("WARN:", w)
    if errors:
        print(f"FAILED: {len(errors)} problem(s)")
        for e in errors:
            print(" -", e)
        return 1
    print("PASS: repository is valid (manifest, checksums, links, hygiene, required files).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
