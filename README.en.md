<p align="center">
  <img src="assets/banner.en.png" alt="kling-action-impact — a director skill for Kling 4.5: turn what you want the audience to see into shot, action, timing, color and review language" width="100%">
</p>

# kling-action-impact

**A director skill for Kling 4.5 Preview.**
Turn "what should the audience notice?" into executable shot, action, timing, color and review language.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Validate repository](https://github.com/turtlefb1222/kling-action-impact/actions/workflows/validate.yml/badge.svg)](https://github.com/turtlefb1222/kling-action-impact/actions/workflows/validate.yml)
[![Version](https://img.shields.io/badge/version-1.0.0-f1bf83)](CHANGELOG.md)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[English](README.en.md) · [简体中文](README.md)

[30-second tour](#30-second-tour) · [The 23 grammars](#the-23-grammars) · [What's inside](#whats-inside) · [Install](#install) · [Troubleshooting](#troubleshooting-first-dont-rerun) · [Evidence & limits](#evidence-and-limits) · [Principles](#design-principles) · [Community & license](#community-and-license)

> A community **open-source** direction library — **not affiliated with Kling**. No API keys, cookies, accounts or personal data are included.

> ⚠️ **Language note:** the skill content — `SKILL.md`, the 23 grammars, prompt patterns, review guide and templates — **and the prompts it produces are written in Chinese (中文)**. This English README is an overview; you will need a Chinese-capable agent / model to use the skill properly.

## What it is / what it is not

| ✅ It is | ❌ It is not |
|---|---|
| A **modular direction method**: 23 on-demand grammars + usage guide + review-and-repair + templates | Not an auto-generator; it will not press "Generate" for you |
| A way to make an agent ask the **four right things first**: style, what should visibly change, non-negotiables, duration & material | Not a model-capability guarantee; it does not promise every clip works, or any effect/compliance |
| A prompt language for action, timing, color, camera, drama and hand-drawn impact frames | Not a mimic list of titles or creator tags; style labels do not replace mechanisms |
| A **review → diagnosis → minimal repair** loop that fixes the earliest break | Not a physics simulator, frame-by-frame tool, color suite or quality certification |
| Built for **Kling / 可灵** (primarily Kling 4.5 Preview) | Not a drop-in fit for other platforms; verify your version and entry point first |

## 30-second tour

<p align="center">
  <img src="assets/flow.en.png" alt="From one sentence to a shootable shot: state 4 things → pick 1–2 grammars → plan before drafting → sample / review / minimal repair" width="100%">
</p>

### Paste this into your agent

```text
Style: Japanese 2D animation / cel-shaded.
What the audience should see: she holds still, then one slash — the blade arrives first, her ponytail and sleeves follow.
5 seconds, no dialogue, no subtitles.
Read kling-action-impact's SKILL.md and references/usage-guide.md first; pick only 1–2 grammars for this task.
Give me one minimal plan before writing the prompt.
```

The agent then: reads the entry point and index → picks 1–2 grammars → proposes one minimal plan for your approval → writes the storyboard / first-frame prompt / video prompt → after a 480p run, reviews with `review-and-repair` and fixes the earliest break only.

> Lock the **style** first (a must-pass requirement), then action, timing and color. One primary action first; no pile of tricks.

## The 23 grammars

**Do not read the whole pack.** Ask which mechanism, if removed, would hurt your goal most — then open only those 1–2. Full index: [references/usage-guide.md](references/usage-guide.md).

| What you need to solve | Read this (1–2 on demand) |
|---|---|
| **Action & exchanges** | [03 Close-quarters · continuous attack](references/grammars/03-close-quarters.md) · [19 Weapon exchanges · distance & silhouette](references/grammars/19-weapon-exchanges.md) · [20 Ability combat · rules & cost](references/grammars/20-ability-combat.md) · [05 Group battle · crowd flow](references/grammars/05-group-battle.md) · [06 Chase · escape & interception](references/grammars/06-chase.md) |
| **Motion & timing** | [01 Subjective pressure · time suspension](references/grammars/01-subjective-pressure.md) · [02 Continuous space · speed curves](references/grammars/02-continuous-space.md) · [09 Super speed · sudden repositioning](references/grammars/09-super-speed.md) · [10 Dance & sport · body rhythm](references/grammars/10-dance-sport.md) · [22 Animation timing · fast but readable](references/grammars/22-animation-timing.md) |
| **Spectacle & energy** | [07 Scale & disaster · giant pressure](references/grammars/07-scale-disaster.md) · [08 Transformation · charge, release, rebuild](references/grammars/08-transformation-energy.md) · [17 Cinematic staging · layers & FX](references/grammars/17-cinematic-fx.md) · [12 Emotion & surreal · subjective abstraction](references/grammars/12-emotion-surreal.md) |
| **Drama & performance** | [04 Dialogue & performance · subtext, listening](references/grammars/04-standoff.md) · [11 Comedy & delay · contrast, repetition](references/grammars/11-comedy-delay.md) · [13 Suspense & reveal · order of information](references/grammars/13-suspense-reveal.md) · [21 Dramatic scenes · relationships & staging](references/grammars/21-dramatic-scenes.md) |
| **Objects & space** | [14 Material & operation · mechanics, texture](references/grammars/14-material-operation.md) · [15 Camera & space · zoom, perspective, transitions](references/grammars/15-camera-space.md) · [16 Body & environment · leverage, damage](references/grammars/16-body-environment.md) |
| **Impact frames & color** | [18 Hand-drawn impact frames · B&W, color, brief swaps](references/grammars/18-hand-drawn-impact-frames.md) · [23 Color direction · guide the eye, mark the change](references/grammars/23-color-direction.md) |

**Three most-used entries** when unsure where to start:

- Want it **fast and explosive** → **22 Animation Timing** (with 02 / 09 / 18)
- Want to direct **attention, contrast, emotion** → **23 Color Direction** (with 17)
- Writing **drama / dialogue / relationships** → **04 Dialogue & Performance** + **21 Dramatic Scenes**

## What's inside

| Path | Purpose |
|---|---|
| `SKILL.md` | **Entry point — read first**: scope, routing, viewing goals, capacity, limits |
| `references/usage-guide.md` | How to pick modules, when not to use them, full index |
| `references/grammars/01…23-*.md` | The 23 grammars (table above) |
| `references/prompt-patterns.md` | Prompt assembly, patterns and anti-patterns |
| `references/review-and-repair.md` | Reviewing, diagnosis, minimal repair, evidence levels |
| `references/kling-runtime.md` | Material, versions, capability checks, licensing & approval boundaries |
| `references/sources.md` | Where the experience comes from (with external references) |
| `templates/scene-design.md` | Worksheet for complex scenes (relations, dependencies, splitting) |
| `templates/approval_card.md` | Pre-run approval card (spec, budget, confirmations) |
| `FOR_AGENTS.md` | Reading/usage rules for other agents |
| `QUICKSTART.md` | Five-minute quick start and install |
| `CHANGELOG.md` · `NOTICE.md` | Version history; provenance, non-affiliation, usage notes |
| `MANIFEST.json` · `SHA256SUMS.txt` | Payload manifest and SHA-256 checksums |

Repo scaffolding (not skill content): `LICENSE` · `CONTRIBUTING.md` · `CODE_OF_CONDUCT.md` · `SECURITY.md` · `SUPPORT.md` · `CITATION.cff` · `.github/` · `scripts/` · `assets/`.

## Install

1. Clone or download this repo; keep `kling-action-impact/SKILL.md` at the folder root.
2. Copy the whole `kling-action-impact/` folder into your agent's skills directory (commonly `~/.agents/skills/`; check your host), or add its path to the skill search path.
3. Start a new session so the host discovers the skill.
4. Before first use, ask the agent to read `SKILL.md` and `references/usage-guide.md`, and verify **your own** Kling entry point, account and limits.

```bash
git clone https://github.com/turtlefb1222/kling-action-impact.git
cp -r kling-action-impact ~/.agents/skills/kling-action-impact   # adjust to your host
```

**This repo contains no API keys, cookies, accounts or login instructions.** Use your own legitimate Kling access and follow the platform terms.
Release v1.0.0 also ships a downloadable skill zip (38 files; SHA-256 on the release page). Note: that zip is the **original v1.0.0 package** (its `README.md` is the earlier quick-start readme); the repo README was later upgraded to this landing page and MIT / English / community files were added — **the skill payload itself (SKILL.md, 23 grammars, refs, templates) is unchanged**. Verify the zip by its asset SHA-256 or the `SHA256SUMS.txt` inside the zip.

## Use it (for humans)

1. Tell your agent: *"Read kling-action-impact's SKILL.md and usage-guide first, then pick only 1–2 grammars for my task."*
2. Tell it four things: **style / format**, **what the audience should notice change**, **non-negotiables**, and **available duration / reference material**. **Style is a must-pass item** — say "Japanese 2D" explicitly instead of defaulting to live-action realism.
3. Let it propose one or two minimal plans; after you confirm, ask for the prompt using the matching grammar. Split complex scenes by causal nodes — don't cram everything at once.
4. Review the clip with `review-and-repair`: watch at normal speed first, then slow-mo / muted / desaturated / frame-step. Fix the earliest break; do not default to adding length or effects.
5. For paid generation, uploads, long clips or reruns: confirm spec and budget first.

## Troubleshooting first: don't rerun

Work through [`references/review-and-repair.md`](references/review-and-repair.md). **Do not respond by adding actions, effects or seconds**:

1. **Experience it first, then dissect**: watch at normal speed once, then slow-mo / muted / desaturated / frame-step; 0.5 s contact sheets lie.
2. **Check independently**: subject / opponent / landmark / camera — one at a time, don't let one drag the others.
3. **Find the earliest break**: speed, force and action logic → color and attention competition → impact frames / drama / sound.
4. **Fix the earliest one only**: change one thing, no stacking; drop complex mechanisms to a 480p sample or split the scene first.

## Evidence and limits

- Distilled from **8 batches, 109 clips, 1047 seconds** of 480p text-to-video experiments and multiple revision rounds (Dec 2026); only general direction experience is kept. **No test clips, prompts, score sheets, personal data or credentials are included.**
- Real cases and clip-by-clip reviews: Bilibili video <https://www.bilibili.com/video/BV1LWUEzJEKN/> (Chinese).
- Experience is tagged by **evidence level** (measured / inferred / to verify); one success is not a law, and this pack is not the only truth.
- No guarantee for personal art styles, abstract exploration or any specific result; state your style explicitly and keep your writing freedom.

<p align="center">
  <a href="https://www.bilibili.com/video/BV1LWUEzJEKN/">
    <img src="assets/demo-cover.jpg" alt="Bilibili video: How to use Kling 4.5? 109 self-funded tests!" width="60%">
  </a><br>
  <sub>▶ Click the cover to watch the tests (Bilibili, <b>in Chinese</b>): <a href="https://www.bilibili.com/video/BV1LWUEzJEKN/">How to use Kling 4.5? 109 clips tested</a> · 8 batches / 109 clips / 1047 s 480p</sub>
</p>

## Limitations (read first)

- This is an **experience library**, not a guarantee. Results vary with Kling version, model, resolution, style, duration and sampling randomness.
- Evidence comes mostly from short-to-medium (about 5–15 s) 480p text-to-video runs. Longer, multi-thread, multi-person, cross-scale action, exact frame rate / A/V sync, verbatim dialogue, lip sync and strict reproducibility have less evidence.
- Complex action causality, object hand-offs and long continuity still break easily. Review continuous motion: 0.5 s contact sheets miss footwork, relative motion and brief redraws.
- It does not claim to cover personal art styles or abstract exploration; ask the agent explicitly for those, or wait for future updates.
- Community effort, **unofficial**; no warranty of effect, copyright or compliance. Confirm materials, likeness/character rights and platform terms yourself.
- **Do not treat this pack as the only truth**; keep writing freedom, user goals and measured evidence first.

## Design principles

- **Viewing value first, then shots**: what change should the audience remember? No default standoff, explanation or reset.
- **Style is a must-pass item**: if the user asks for Japanese 2D / cel-shading, put it in the prompt and the review; don't default to live-action realism.
- **Read 1–2 grammars on demand**: stacking all 23 into one prompt only makes them fight; the mechanism whose removal hurts your goal most is the main grammar.
- **No quotas**: no fixed number of shots, actions, exposures, colors or effects; one primary action first.
- **Evidence levels**: measured / inferred / to verify are kept apart; one success is not a law.
- **Keep writing freedom**: titles and creator tags do not replace mechanisms; don't pile up tricks.

## Community and license

Issues and PRs are welcome — the most valuable contributions are **reproducible evidence, counter-examples and minimal repairs**, not "universal tricks".

- Contributing: [CONTRIBUTING.md](CONTRIBUTING.md) (evidence levels, PR checklist, how to run validation)
- Releases: [CHANGELOG.md](CHANGELOG.md) · [Release v1.0.0](https://github.com/turtlefb1222/kling-action-impact/releases/tag/v1.0.0) · [release notes archive](docs/releases/v1.0.0.md)
- Code of Conduct: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) (Contributor Covenant 2.1)
- Security / privacy: [SECURITY.md](SECURITY.md) — do not post sensitive details publicly; report privately
- Support: [SUPPORT.md](SUPPORT.md)
- Citation: [CITATION.cff](CITATION.cff)
- License: **[MIT](LICENSE)**. `NOTICE.md` holds provenance, non-affiliation and usage notes.
- Validation: `python scripts/validate_repo.py` (manifest / SHA-256 / links / hygiene); run `python scripts/update_manifest.py` after editing payload files. CI runs on every push / PR.

---
<p align="center"><sub>Unofficial project — not affiliated with or endorsed by Kling. “Kling / 可灵” are names of their respective owners, used only to describe the target platform.<br>Frames come from the 109-clip test (see the Bilibili video); the skill package itself ships no test clips, accounts or credentials.</sub></p>
