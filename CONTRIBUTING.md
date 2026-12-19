# 参与贡献 · Contributing

感谢你愿意改进 **kling-action-impact**。这是一个由实测经验整理的导演方法库，最缺的是**可复现的证据、反例和最小修复**，不是更多“万能技巧”。欢迎 issue、PR、翻译和验片记录。

> English summary: we welcome evidence-backed issues and small focused PRs. Run `python scripts/validate_repo.py` before submitting. By contributing you agree your contribution is licensed under Apache-2.0. Never include credentials, personal data, customer footage, or third-party copyrighted assets.

## 可以贡献什么

- **语法修正 / 反例**：某条规则在什么版本、时长、画风、分辨率下不成立，或会导致什么坏结果。请附可复述的提示词片段、参数、抽帧/时序观察。
- **新语法或补充**：只收**通用、可迁移**的方法。不要写具体 IP、角色名、项目剧情或只有一次抽卡偶然命中的“技巧”。
- **验片经验**：一个可识别的失败模式 + 最早断点 + 最小修复 + 复测结果。
- **文档 / 翻译 / 索引**：错别字、失效链接、术语统一、英文翻译。
- **工具与校验**：`scripts/` 下的校验、链接检查、清单脚本；`templates/` 的实用改进。
- **真实试跑反馈**：用某个 grammar 的提示词跑出来什么结果（成功和失败都欢迎）。用「语法试跑反馈」模板。

## 内容原则（重要）

1. **默认证据分层**：写清是「实测」「推断」「待验证」。不要把一次成功写成通用定律，也不要用“永远/必须/100%”。
2. **只写通用经验**：不包含 API Key、Cookie、账号、个人数据、用户路径、客户/项目素材、测试原片、内部日志或具体项目剧情。
3. **保留写作自由**：不新增“固定镜头数/动作数/曝光/色数/效果配额”这类一刀切规则；不要用作品名或创作者标签代替表现机制。
4. **最小改动**：一个 PR 只讲一件事；不要顺手重写整个文件或重排全文，方便 review、方便回溯。
5. **非官方、诚实**：不冒充 Kling 官方；效果描述用“经验/倾向/可能”，不要承诺出片质量或合规结果。
6. **版权**：只提交你有权提交的内容。引用他人研究或文章时给链接与署名，不要整段搬运受版权保护的文本/图片/视频。
7. **格式**：UTF-8、LF、Markdown；相对链接；中文文案用「」或双引号均可，保持一致；改完跑校验。

## 本地开发与校验

```bash
git clone https://github.com/turtlefb1222/kling-action-impact.git
cd kling-action-impact
python scripts/validate_repo.py
```

`validate_repo.py` 仅用 Python 标准库（Python 3.9+），检查：必需文件、`SKILL.md` frontmatter、`MANIFEST.json` 与 `SHA256SUMS.txt`、Markdown 相对链接、疑似密钥与绝对路径泄露。

### 修改了包内文件（`SKILL.md`、`references/`、`templates/`、`README.md` 等）

`MANIFEST.json` 和 `SHA256SUMS.txt` 是分发包的校验链。**改过 `MANIFEST.json` 列出的文件后必须同步更新**：

```bash
python scripts/update_manifest.py
python scripts/validate_repo.py
```

`update_manifest.py` 会重算 `MANIFEST.json` 里的 `bytes` / `sha256`，并把 `references/` 与 `templates/` 下新增的文件纳入清单；`SHA256SUMS.txt` 会为清单内文件 + `MANIFEST.json` 重新生成。**不要手改哈希值。**

> 只改仓库配套文件（`CONTRIBUTING.md`、`.github/`、`scripts/` 等）不需要动清单。

### 新增一条 grammar

1. 文件放在 `references/grammars/`，命名沿用 `NN-kebab-case.md`（下一个可用编号，00 不占）。
2. 在 `references/usage-guide.md` 的索引/选读表里登记；如影响路由，更新 `SKILL.md` 的对应行。
3. 在 `CHANGELOG.md` 的 `Unreleased` 写一行。
4. `python scripts/update_manifest.py` + `python scripts/validate_repo.py`。
5. PR 描述里写清：解决什么任务、证据来源、适用的时长/画风/版本、已知反例。

## PR 清单

- [ ] 只改一个主题；没顺手重排/重写无关文件
- [ ] 已跑 `python scripts/validate_repo.py`，本地通过
- [ ] 若改了 `MANIFEST.json` 列出的文件：已跑 `python scripts/update_manifest.py`
- [ ] 已在 `CHANGELOG.md` 的 `Unreleased` 记录（面向用户的变化才写）
- [ ] 无密钥、Cookie、个人数据、客户素材、绝对路径、内部项目名
- [ ] 新的经验性结论标了证据层级（实测 / 推断 / 待验证），没有“保证/永远”
- [ ] 同意以 [Apache-2.0](LICENSE) 发布我的贡献

## 提交信息与流程

- 提交信息建议：`docs(grammar): …`、`fix(grammar): …`、`feat(grammar): …`、`chore(ci): …`、`docs(en): …`。
- 维护者会在方便时 review；小 PR 通常更快。争议以“证据 + 可复现条件”为准，不靠声量。
- 涉及安全/隐私/行为准则的问题不要开公开 issue：见 [SECURITY.md](SECURITY.md) 与 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 许可

除非另有明确说明，你向本仓库提交的贡献（Contribution）按 [Apache License 2.0](LICENSE) 授权。请勿提交与 Apache-2.0 不兼容的第三方内容。
