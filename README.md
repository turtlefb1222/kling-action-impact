<p align="center">
  <img src="assets/banner.png" alt="kling-action-impact — 给可灵 4.5 的「动作导演」skill：把想让观众看到什么，写成镜头 / 动作 / 时间 / 色彩 / 验收语言" width="100%">
</p>

# kling-action-impact

**给可灵 4.5 Preview 的「动作导演」skill。**
把「我想让观众看到什么」，写成可执行的镜头、动作、时间、色彩与验收语言。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Validate repository](https://github.com/turtlefb1222/kling-action-impact/actions/workflows/validate.yml/badge.svg)](https://github.com/turtlefb1222/kling-action-impact/actions/workflows/validate.yml)
[![Version](https://img.shields.io/badge/version-1.0.0-f1bf83)](CHANGELOG.md)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[简体中文](README.md) · [English](README.en.md)

[30 秒看懂](#30-秒看懂) · [23 个语法](#23-个专项语法) · [里面有什么](#里面有什么) · [安装](#安装) · [翻车急救](#翻车了怎么办先别重跑) · [实测与边界](#实测来源与可信度) · [设计原则](#设计原则它为什么这样写) · [社区与许可](#开源与社区)

> 社区整理的**开源**导演方法库；**不是可灵官方**，不包含任何 API Key、Cookie、账号或个人数据。

## 它是什么 / 不是什么

| ✅ 它是 | ❌ 它不是 |
|---|---|
| 一套可以**按任务拆开读**的导演方法：23 个专项语法 + 使用指南 + 验片修复 + 模板 | 不是自动出片器 / 一键生成器，不会替你按下生成键 |
| 帮 agent 开写前**问对 4 件事**：画风、观众要看出什么变化、不可删改项、时长与素材 | 不是模型能力保证书；不保证每条都成，不承诺效果或合规 |
| 把动作、时间、色彩、镜头、文戏、冲击帧写成**可读的提示词语言** | 不是“作品名 / 创作者标签”的模仿清单，不用风格标签替代表现机制 |
| 提供**验片 → 错因 → 最小修复**的闭环，先修最早断点 | 不是物理模拟器、逐帧动画软件、调色系统或质量认证 |
| 面向 **Kling / 可灵**（重点 Kling 4.5 Preview） | 其他平台不直接套用；版本 / 入口能力请先自己核实 |

## 30 秒看懂

<p align="center">
  <img src="assets/flow.png" alt="30 秒看懂：说清 4 件事 → 选 1–2 个语法 → 先方案再出稿 → 样片 / 验片 / 最小修复" width="100%">
</p>

### 把这段话直接丢给你的 agent

```text
画风：日系二维 / 赛璐璐。
观众最后要看出：她先静住，刀光一闪；刀先到，马尾和宽袖后到。
时长 5 秒，不要台词，不要字幕。
先读 kling-action-impact 的 SKILL.md 与 references/usage-guide.md，
按我的任务只选 1–2 个专项；先给我 1 个最小方案，确认后再写提示词。
```

然后它会：读入口与索引 → 只挑 1–2 个专项 → 先给方案等你确认 → 再出分镜 / 首帧 prompt / 视频 prompt → 跑 480p 样片后按 `review-and-repair` 验片，只修最早断点。

> 先确认**画风**（必达项），再谈动作、时间与色彩；一条主动作优先，不把技巧堆成废话。

## 23 个专项语法

**不用整包背。** 先想「删掉哪个机制最损害我的目标」，再点开那 1–2 个；完整索引在 [references/usage-guide.md](references/usage-guide.md)。

| 你要解决什么 | 读它（按需 1–2 个） |
|---|---|
| **动作与交锋** | [03 近身交锋 · 连续攻防](references/grammars/03-close-quarters.md) · [19 持械交锋 · 距离与器物轮廓](references/grammars/19-weapon-exchanges.md) · [20 幻想能力战 · 规则与代价](references/grammars/20-ability-combat.md) · [05 群战 · 多人调度与局势交接](references/grammars/05-group-battle.md) · [06 追逐 · 逃脱与拦截](references/grammars/06-chase.md) |
| **运动与时间** | [01 主观压力 · 危险逼近与时间悬置](references/grammars/01-subjective-pressure.md) · [02 连续空间 · 高速运动与变速曲线](references/grammars/02-continuous-space.md) · [09 超常速度 · 瞬时接近与位置突变](references/grammars/09-super-speed.md) · [10 舞蹈体育 · 身体节奏与队形](references/grammars/10-dance-sport.md) · [22 动画时间 · 快而可读、爆发与节奏](references/grammars/22-animation-timing.md) |
| **奇观与能量** | [07 巨物与灾难 · 尺度压迫](references/grammars/07-scale-disaster.md) · [08 变形与能量 · 蓄力、释放、重组](references/grammars/08-transformation-energy.md) · [17 电影化调度 · 视觉层次与特效](references/grammars/17-cinematic-fx.md) · [12 情绪超现实 · 主观抽象与意象](references/grammars/12-emotion-surreal.md) |
| **文戏与表演** | [04 对白与表演 · 潜台词、倾听、无声对峙](references/grammars/04-standoff.md) · [11 喜剧与延迟 · 反差、重复、预期偏差](references/grammars/11-comedy-delay.md) · [13 悬疑与揭示 · 恐惧、信息顺序](references/grammars/13-suspense-reveal.md) · [21 文戏总纲 · 关系、调度与视听叙事](references/grammars/21-dramatic-scenes.md) |
| **物件与空间** | [14 物件操作 · 机械传动与材质](references/grammars/14-material-operation.md) · [15 镜头与空间 · 变焦、透视、转场](references/grammars/15-camera-space.md) · [16 身体与环境 · 借力、破坏、状态继承](references/grammars/16-body-environment.md) |
| **冲击帧与色彩** | [18 手绘冲击帧 · 黑白、彩色与极短换画](references/grammars/18-hand-drawn-impact-frames.md) · [23 色彩导演 · 让视线找到行动、让变化留下意义](references/grammars/23-color-direction.md) |

**不知道从哪读起时，三个最常用入口：**

- 想让画面**快、有爆发** → 先读 **22 动画时间**（配 02 / 09 / 18）
- 想控制**视线、对比与情绪** → 先读 **23 色彩导演**（配 17）
- 写**文戏 / 对白 / 关系** → 先读 **04 对白与表演** 与 **21 文戏总纲**

## 里面有什么

| 路径 | 作用 |
|---|---|
| `SKILL.md` | **入口，先读这个**：边界、路由、观看目标、篇幅与局限 |
| `references/usage-guide.md` | 怎样选模块、适用 / 不适用、完整索引 |
| `references/grammars/01…23-*.md` | 23 个专项语法（见上表） |
| `references/prompt-patterns.md` | 成稿组织、常见写法与反例 |
| `references/review-and-repair.md` | 验片、错因、最小修复、证据分层 |
| `references/kling-runtime.md` | 素材、版本、能力核实、授权与送审边界 |
| `references/sources.md` | 经验来源与外部参考 |
| `templates/scene-design.md` | 复杂场面工作表（关系、依赖、拆分） |
| `templates/approval_card.md` | 提交前送审卡（规格、预算、确认项） |
| `FOR_AGENTS.md` | **给其他 agent 的读取 / 使用要求** |
| `QUICKSTART.md` | 5 分钟上手与安装 |
| `CHANGELOG.md` · `NOTICE.md` | 版本记录；来源、非官方与使用注意 |
| `MANIFEST.json` · `SHA256SUMS.txt` | 分发包文件清单与 SHA-256 校验 |

仓库配套（非 skill 内容）：`LICENSE` · `CONTRIBUTING.md` · `CODE_OF_CONDUCT.md` · `SECURITY.md` · `SUPPORT.md` · `CITATION.cff` · `.github/` · `scripts/` · `assets/`。

## 安装

1. 下载 / 克隆本仓库；保持 `kling-action-impact/SKILL.md` 在文件夹根。
2. 把整个 `kling-action-impact/` 放进你所用 agent 的 skills 目录（常见：`~/.agents/skills/`；以你的 host 为准），或把该文件夹加入技能搜索路径。
3. 新开会话，让 agent 发现技能（无需要重启的 host 可忽略）。
4. 首次使用前，让 agent 先读 `SKILL.md` 与 `references/usage-guide.md`，并核实**你自己的** Kling 工具 / 账户能力。

```bash
git clone https://github.com/turtlefb1222/kling-action-impact.git
cp -r kling-action-impact ~/.agents/skills/kling-action-impact   # 路径以你的 host 为准
```

**本仓库不包含、也不需要任何 API Key、Cookie、账号或登录方式。** 用你自己的合法 Kling 入口，遵守平台条款。
Release v1.0.0 另有可直接下载的 skill zip（38 文件，SHA-256 见 release 页）。注：该 zip 是 **v1.0.0 首版打包**（`README.md` 为旧版上手说明）；仓库 README 在发布后升级为着陆页并补了 MIT / 英文 / 社区治理文件，**Skill 本体（SKILL.md、23 语法、refs、模板）一字未改**，zip 校验以附件 SHA-256 或 zip 内 `SHA256SUMS.txt` 为准。

## 怎么用（人类版）

1. 对 agent 说：**“先读 kling-action-impact 的 SKILL.md 与 usage-guide，再按我的任务只选 1–2 个专项。”**
2. 告诉它 4 件事：**画风 / 类型**、**观众最后要看出什么变化**、**不可删改项**、**可用时长 / 参考素材**。**画风是必达项**——想要日系二维就直说，不要让它默认成真实电影质感。
3. 让 agent 先给一两个最小方案并确认，再读对应语法出提示词；复杂场面按因果节点拆，别一口气塞满。
4. 生成后按 `review-and-repair` 验片：原速看一遍 → 慢放 / 静音 / 去色 / 逐帧；修最早断点，不默认加长或加特效。
5. 涉及付费生成、上传素材、长段或重跑：先确认规格与预算。

## 翻车了怎么办（先别重跑）

先按 [`references/review-and-repair.md`](references/review-and-repair.md) 走。**不要一上来就加动作、加特效或加长**：

1. **先体验，再拆解**：原速完整看一遍，再慢放 / 静音 / 去色 / 逐帧；0.5 秒抽帧会骗你。
2. **各自独立核查**：主体 / 对手 / 地标 / 镜头，各看各的，别被其中一个带着走。
3. **找最早断点**：先看速度、力量与动作逻辑 → 再看色彩与视线竞争 → 再看冲击帧 / 文戏 / 声音。
4. **只修最早那一个**：改一句，不叠加；复杂机制先降成 480p 小样或拆段验证。

> 详细方法：`references/review-and-repair.md`（正常速度与慢放分工、独立运动核查、最小修复、证据分层）。

## 实测来源与可信度

- 由 **8 批、109 条、1047 秒**的 480p 文生视频实验与多轮修订整理而来（2026-12）；只保留通用导演经验，**不包含测试原片、提示词、评分记录、个人数据或任何凭据**。
- 真实案例与逐条复盘见 B 站视频：<https://www.bilibili.com/video/BV1LWUEzJEKN/>
- 经验带有**证据层级**（实测 / 推断 / 待验证）；一次成功不等于定律，也别把它当唯一真理。
- 不保证个人艺术风格、抽象探索或任何特定结果；这类需求请直接向 agent 指定画法，保留写作自由。

<p align="center">
  <a href="https://www.bilibili.com/video/BV1LWUEzJEKN/">
    <img src="assets/demo-cover.jpg" alt="B 站视频：可灵 4.5 怎么用？自费实测 109 条！" width="60%">
  </a><br>
  <sub>▶ 点封面看实测：<a href="https://www.bilibili.com/video/BV1LWUEzJEKN/">可灵 4.5 怎么用？自费实测 109 条！</a>（B 站，中文）· 8 批 / 109 条 / 1047 秒 480p</sub>
</p>

## 局限（请先读）

- 这是**经验库**，不是保证；结果随 Kling 版本、模型、分辨率、画风、时长与随机性变化。
- 经验主要来自短到中等时长（约 5–15 秒）的 480p 文本生视频；更长、多线、多人、多尺度借力、精确帧率 / 音画同步、逐字台词、口型、严格复现等证据有限。
- 复杂动作因果、物体交接、长段连续性仍容易出错；验片必须看连续动态，0.5 秒抽帧会漏掉步态、相对运动与短促换画。
- 本 skill 不保证个人艺术风格 / 抽象探索；请直接指定画风 / 画法，或等后续专项升级。
- 社区整理、**非官方**，不构成任何效果、版权或合规承诺；素材、肖像 / 角色与平台条款请自行确认。
- **不要把本包当作唯一真理**；保留写作自由、用户目标与实测证据优先。

## 设计原则（它为什么这样写）

- **先定观看价值，再定镜头**：观众最后要记住什么变化？不默认加对峙、解释和复位。
- **画风是必达项**：用户要求日系二维 / 赛璐璐，就写进正文与验收；不默认改成真实电影质感。
- **按需读 1–2 个语法**：把 23 个语法堆进一个 prompt 只会互相打架；删掉它最损害目标的那一个，才是主语法。
- **不设配额**：没有固定镜头数、动作数、曝光、色数或效果配额；一条主动作优先。
- **证据分层**：实测 / 推断 / 待验证分开写；一次成功不是定律。
- **保留写作自由**：不用作品名或创作者标签代替表现机制；别把技巧堆成废话。

## 开源与社区

欢迎 issue 与 PR —— 最有价值的是**可复现的证据、反例和最小修复**，不是“万能技巧”。

- 贡献指南：[CONTRIBUTING.md](CONTRIBUTING.md)（证据层级、PR 清单、怎么跑校验）
- 版本与发布：[CHANGELOG.md](CHANGELOG.md) · [Release v1.0.0](https://github.com/turtlefb1222/kling-action-impact/releases/tag/v1.0.0) · [发布说明存档](docs/releases/v1.0.0.md)
- 行为准则：[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)（Contributor Covenant 2.1）
- 安全 / 隐私：[SECURITY.md](SECURITY.md)（不要公开贴敏感细节；走私密报告）
- 帮助与支持：[SUPPORT.md](SUPPORT.md)
- 引用：[CITATION.cff](CITATION.cff)
- 许可：**[MIT](LICENSE)**。`NOTICE.md` 是来源、非官方与使用注意说明。
- 校验：`python scripts/validate_repo.py`（清单 / SHA-256 / 链接 / 卫生项）；改过包内文件后跑 `python scripts/update_manifest.py`。CI 在每次 push / PR 自动跑。

---
<p align="center"><sub>非官方项目，与 Kling / 可灵无关联，也未获其背书。Kling / 可灵 为相应权利人的名称，仅用于说明适用平台。<br>画面来自 109 条实测（见 B 站视频）；技能包本身不含任何测试原片、账号或凭据。</sub></p>
