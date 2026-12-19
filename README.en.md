# kling-action-impact · a director skill for Kling

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Validate repository](https://github.com/turtlefb1222/kling-action-impact/actions/workflows/validate.yml/badge.svg)](https://github.com/turtlefb1222/kling-action-impact/actions/workflows/validate.yml)
[![Version](https://img.shields.io/badge/version-1.0.0-f1bf83)](CHANGELOG.md)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[简体中文](README.md) · English

**v1.0.0 · 2026-12-19 · community project, not affiliated with Kling**

A reusable **director skill** for creators and AI agents working with **Kling / 可灵** (primarily Kling 4.5 Preview).
It turns "what should the audience notice?" into concrete shot, action, timing, color and review language. It is a
method library with on-demand references — not an auto-generator, and not a guarantee of output quality.

## What is in the repository

| Path | What it is |
|---|---|
| `SKILL.md` | Entry point: scope, routing, viewing goals, capacity, limits. **Read this first.** |
| `references/usage-guide.md` | How to pick modules, when not to use them, full index. |
| `references/grammars/01…23-*.md` | 23 on-demand grammars (action, drama, camera, timing, color, impact frames, …). |
| `references/prompt-patterns.md` | How to assemble prompts; patterns and anti-patterns. |
| `references/review-and-repair.md` | Reviewing a clip, diagnosis, minimal repairs, evidence levels. |
| `references/kling-runtime.md` | Materials, versions, capability checks, licensing and approval boundaries. |
| `templates/scene-design.md`, `templates/approval_card.md` | Worksheets for complex scenes and pre-generation approval. |
| `FOR_AGENTS.md` | Reading/usage requirements for other agents. |
| `QUICKSTART.md` | Five-minute quick start and install. |
| `CHANGELOG.md`, `NOTICE.md` | Version history; provenance, attribution and scope notes. |
| `MANIFEST.json`, `SHA256SUMS.txt` | Package manifest and SHA-256 checksums. |

Repository scaffolding (not part of the skill payload): `LICENSE`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`,
`SECURITY.md`, `SUPPORT.md`, `CITATION.cff`, `.github/`, `scripts/`.

## Install

1. Clone or download this repository and keep the folder name `kling-action-impact/` with `SKILL.md` at its root.
2. Copy the folder into your agent's skills directory (commonly `~/.agents/skills/`; check your host's docs),
   or add its path to the host's skill search path.
3. Start a new session so the host discovers the skill.
4. Before first use, ask the agent to read `SKILL.md` and `references/usage-guide.md`, and verify your own Kling
   entry point, account and platform limits.

This repository contains **no API keys, cookies, accounts or login instructions**. Use your own legitimate Kling
access and follow the platform's terms.

## Use it (for humans)

1. Tell your agent: *"Read kling-action-impact's SKILL.md and usage-guide first, then pick 1–2 relevant grammars for my task."*
2. Tell it four things: the **style/format** (e.g. Japanese 2D animation), **what the audience should notice change**,
   **non-negotiables**, and the **available duration / reference material**.
3. Let the agent propose one or two minimal plans; then ask for the prompt using the matching grammar.
4. Review the generation with `references/review-and-repair.md`: watch at normal speed first, then slow-mo / muted /
   desaturated / frame-step. Fix the earliest break instead of adding length or effects.
5. For paid generation, uploads, long clips or reruns, confirm specs and budget under your host's rules first.

## Three most-used entries

- Want speed and impact on screen: **22 Animation Timing** (with 02 / 09 / 18).
- Want to direct attention, contrast and emotion: **23 Color Direction** (with 17).
- Writing drama / dialogue / relationships: **04 Dialogue & Performance** and **21 Drama**.

## Limitations (read first)

- This is an **experience library**, not a guarantee. Results vary with Kling version, model, resolution, style,
  duration and sampling randomness.
- Evidence comes mostly from short-to-medium (about 5–15 s) 480p text-to-video runs. Longer, multi-thread, multi-person,
  cross-scale action, exact frame rate / A/V sync, verbatim dialogue, lip sync and strict reproducibility have less evidence.
- Complex action causality, object hand-offs and long continuity still break easily. Review continuous motion:
  0.5 s contact sheets miss footwork, relative motion and brief redrawn frames.
- It does not claim to cover personal art styles or abstract exploration; ask the agent explicitly for those.
- This is a community effort, not an official Kling document and not an effect, copyright or compliance warranty.

## Community & open-source standards

- **Contributing**: [CONTRIBUTING.md](CONTRIBUTING.md) — evidence levels, style rules, how to run the validator.
- **Code of Conduct**: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) (Contributor Covenant 2.1).
- **Security**: [SECURITY.md](SECURITY.md) — report privately via GitHub Security Advisories.
- **Support**: [SUPPORT.md](SUPPORT.md).
- **Citation**: [CITATION.cff](CITATION.cff).
- **License**: [Apache License 2.0](LICENSE). `NOTICE.md` contains provenance, non-affiliation and usage notes.

> Kling / 可灵 are trademarks of their respective owners and are used only to describe the platform this skill targets.
> This project is unofficial and is not endorsed by Kling.

---
Release / feedback: share this README and NOTICE unchanged; do not present this repository as official.
