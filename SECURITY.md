# 安全策略 · Security Policy

## 支持的版本

| Version | Supported |
|---|---|
| 1.0.x | ✅ |
| < 1.0 | ❌ |

## 报告安全问题

**请不要在公开 issue 里贴敏感细节。** 请使用 GitHub 的私密漏洞报告：

<https://github.com/turtlefb1222/kling-action-impact/security/advisories/new>

报告里请尽量写清：

- 受影响的文件 / 提交（commit）；
- 问题类型与可能影响；
- 最小复现步骤（不要带真实密钥、Cookie、个人数据或客户素材）；
- 你建议的修复方式（可选）。

我们会在方便时尽快确认收到并评估；修复后会视情况在 advisory 或 `CHANGELOG.md` 里致谢。
请给维护者合理的修复时间，再公开披露。

## 范围

本仓库是 **Markdown 方法库 + 少量本地只读校验脚本**（`scripts/validate_repo.py`、`scripts/update_manifest.py`），
没有服务端、数据库、账号系统，脚本不发起网络请求。我们关心的问题包括：

- 误提交的密钥 / Cookie / 个人数据 / 客户素材 / 内部项目信息；
- 通过 PR、issue 模板或文档链接进行的提示词注入、钓鱼或社会工程；
- `scripts/` 与 `.github/` 工作流中的供应链或命令注入风险；
- 校验脚本被绕过（例如清单/哈希与实际内容不一致）。

**不在范围**：Kling / 可灵平台本身与其条款；第三方模型、网站或工具；用户用本 skill 生成的内容；
用户自行上传的素材版权/肖像/合规问题。

## 安全使用建议

- 不要把 API Key、Cookie、账号、客户素材、内部提示词或测试原片贴进 issue / PR / 对话；
- 只从本仓库或你信任的来源获取 skill；核对 `SHA256SUMS.txt`（`python scripts/validate_repo.py`）；
- 用本 skill 生成的视频，发布前请自行确认肖像、版权、AI 生成标注与平台条款；
- 任何“把 key 放在 prompt 里/发给我”的要求都不要照做——本 skill 本身不包含也不索取任何凭据。

## 已知设计边界

- 本仓库不执行用户提示词；它只提供方法、模板与校验脚本。
- 校验脚本仅用于本仓库的完整性检查，不是通用安全扫描器。
