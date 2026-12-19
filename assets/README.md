# assets

仓库着陆页 / Release 页的视觉素材（非 skill 内容，不随 skill 分发包分发）。

| 文件 | 用途 | 尺寸 |
|---|---|---|
| `banner.png` | 中文 README 顶部 hero | 1600 × 640 |
| `banner.en.png` | 英文 README 顶部 hero（带语言提示） | 1600 × 640 |
| `flow.png` | 中文 README「30 秒看懂」四步流程图 | 1600 × 520 |
| `flow.en.png` | 英文 README「30-second tour」（带语言提示） | 1600 × 520 |
| `social-preview.png` | GitHub **Social preview** / 链接分享卡（当前已上传的版本，中文） | 1280 × 640 |
| `social-preview.en.png` | 英文版社交预览（可替换 `social-preview.png` 后在 Settings → Social preview 上传） | 1280 × 640 |
| `demo-cover.jpg` | B 站实测视频封面（README / Release 里点击跳视频） | 1200 × 900 |

## 语言提示 / Language note

**skill 的正文、23 个语法、模板与它产出的提示词全部是中文（Chinese）。**
英文版三张图（`*.en.png`）与 `README.en.md` 都明确标注了这一点：英文 README 只是概览，实际使用需要能读写中文的 agent / 模型。

> The skill content (SKILL.md, the 23 grammars, prompt patterns, templates) and the prompts it produces are written in **Chinese**. The English images and `README.en.md` carry a visible language note; the English README is an overview only.

## 画面来源

三张图里的演示帧来自本项目 **109 条实测**（B 站：<https://www.bilibili.com/video/BV1LWUEzJEKN/>）：

- `W8-01 红日出刃`（Red Sun Draw · 日系二维 / 22 动画时间）
- `W6-07 越线·单峰`（Cross the Line · 手绘冲击帧峰值 / 黑白换画）
- `W8-07 金弦唤星`（Golden Strings · 日系二维 / 23 色彩导演）

仅用于展示这个 skill 做过的题；**不随 skill 包分发**，也不代表可灵官方素材。
`demo-cover.jpg` 是 B 站实测视频的封面（中文），仅作视频入口。
视觉与成片共用一套色板（深蓝 `#0a1220` → `#142436` / 金 `#f1bf83` / 暖白 `#f3f6fa`），字体为系统字体的栅格化结果，不随仓库分发字体文件。

## 改图

图由本地设计脚本生成（不在仓库内：依赖本机字体与实测原帧）：
`_design/make_assets.py`（中文三图 + demo-cover）、`_design/make_assets_en.py`（英文三图）。要换图/换文案，改脚本后重新导出同名文件即可；README 只引用文件名。
