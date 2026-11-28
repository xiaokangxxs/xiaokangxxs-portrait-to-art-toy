<sub>🌐 <b>中文</b> · <a href="README.en.md">English</a></sub>

<div align="center">

# xiaokangxxs-portrait-to-art-toy

**把真实人像变成有个人辨识度的设计师搪胶收藏玩偶海报。**

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg) ![Agent](https://img.shields.io/badge/Agent-Agnostic-blueviolet.svg) ![Output](https://img.shields.io/badge/PNG-1536×2048-green.svg)

```bash
npx skills add xiaokangxxs/xiaokangxxs-portrait-to-art-toy
```

[快速上手](#快速上手) · [安装](docs/INSTALL.md) · [质量验收](references/quality_gate.md) · [隐私](SECURITY.md)

</div>

![设计流程示意](assets/readme/hero.svg)

## 为什么做这个 Skill

普通 AI 玩偶图容易千人一面、头大身小、原照被重绘、英文乱码。这套 Skill 将人像分析、无字产品摄影、独立排版和验收拆开执行，不把成功生成当作质量合格。

## 能力

| 模块 | 交付 |
|---|---|
| 人物还原 | 独立分析眉眼、脸型、表情、发型、服装 |
| 收藏玩偶 | 3.5–4 头身默认，哑光软搪胶及真实吊环 |
| 商品摄影 | 右侧真人手托持，左侧留白，环境呼应 |
| 原照保护 | 等比居中、补色，无生成式重绘 |
| 精确排版 | 双行英文、批注、编号、描述，1536×2048 PNG |
| 批量系列 | 按上传顺序输出，每张独立编号 |
| 验收 | 自动几何检查 + 人工/视觉模型审查 |

## 快速上手

上传照片并说：

> 使用 xiaokangxxs-portrait-to-art-toy 生成海报，默认4头身，保留原照，不要幼态化，按上传顺序编号。

需要支持图片生成的 Agent。此仓库不包含模型权重或免费的图片生成 API；Python 仅负责本地拼接和排字。仅支持纯提示词的环境可使用 [单文件版](UNIVERSAL_SINGLE_FILE.md)。

## 效果与示例

[合成示例说明](examples/README.md) 展示布局和验收逻辑，不使用真实用户照片。SVG 是示意图，不是实拍成品。

## 项目结构

- `SKILL.md` — Agent 入口
- `references/` — 主提示词、参数及验收规范
- `scripts/compose.py` — 确定性图片合成
- `tests/` — 几何与输入校验测试
- `docs/` — 安装说明
- `UNIVERSAL_SINGLE_FILE.md` — 无目录 Skill 环境兼容版

版本见 [CHANGELOG](CHANGELOG.md)。上传真人照片及衍生图需授权，详见 [SECURITY](SECURITY.md)。