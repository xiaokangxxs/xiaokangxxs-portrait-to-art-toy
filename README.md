<sub>🌐 <b>中文</b> · <a href="README.en.md">English</a></sub>

<div align="center">

# xiaokangxxs-portrait-to-art-toy

### 原照 × 搪胶收藏玩偶生成技能

*Portrait × Soft Vinyl Art Toy*

[![Version](https://img.shields.io/badge/version-1.0.0-2563eb)](VERSION)
[![Agent](https://img.shields.io/badge/Agent-Agnostic-blueviolet)](docs/INSTALL.md)
[![Output](https://img.shields.io/badge/PNG-1536x2048-16845b)](references/quality_gate.md)
[![Tests](https://github.com/xiaokangxxs/xiaokangxxs-portrait-to-art-toy/actions/workflows/test.yml/badge.svg)](https://github.com/xiaokangxxs/xiaokangxxs-portrait-to-art-toy/actions)

<p><img src="assets/examples/gallery.png" alt="CITY MUSE · DENIM DAYS · STAR VOYAGER — three art toy poster examples" width="100%"></p>

**将真实人像转化为具有个人辨识度、真实商品摄影质感及高级平面设计的「原照 × 搪胶收藏玩偶」海报。**

支持真人照片与动漫形象，单张或多张输入；自动分析人物特征，独立设计玩偶造型，生成适合展示、分享及个人 IP 收藏的系列作品。

[快速上手](#快速上手) · [效果预览](#效果预览) · [核心能力](#核心能力) · [安装说明](docs/INSTALL.md) · [质量验收](references/quality_gate.md)

</div>

---

| 高还原度 | 真实质感 | 合理比例 | 专业排版 | 批量生成 |
| :---: | :---: | :---: | :---: | :---: |
| 保留五官、发型与神态 | 哑光搪胶与商品摄影 | 3.5–4 头身 | 双行英文与收藏编号 | 按输入顺序独立输出 |

## 快速上手

### 1. 安装 Skill

```bash
npx skills add xiaokangxxs/xiaokangxxs-portrait-to-art-toy
```

### 2. 上传照片并发出指令

```text
使用 xiaokangxxs-portrait-to-art-toy 技能，
将上传的人像转化为原照 × 搪胶收藏玩偶海报。
默认4头身，保留原照完整构图及人物辨识度，
按上传顺序独立输出1536×2048高清PNG。
```

需要支持图像生成的 Agent。不能安装目录 Skill 的环境可直接使用 [通用单文件提示词](UNIVERSAL_SINGLE_FILE.md)。

## 效果预览

### 半身人像系列 · Portrait Collection

[![三款原创高清效果图](assets/examples/gallery.png)](assets/examples/gallery.png)

[查看高清 PNG 原图](assets/examples/gallery.png)

| Edition | 主题 | 设计细节 |
| --- | --- | --- |
| 01 · CITY MUSE | 都市女性 | 米色外套、波浪短发、金色耳饰、暖调咖啡馆 |
| 02 · DENIM DAYS | 休闲男性 | 蓝色牛仔夹克、白色内搭、自然街景 |
| 03 · STAR VOYAGER | 原创动漫角色 | 星星帽、青色发束、奇幻旅行装备 |

### 全身人像系列 · Full-body Collection

[![全身人像三款高清效果图](assets/examples/gallery-fullbody.png)](assets/examples/gallery-fullbody.png)

[查看全身系列高清 PNG 原图](assets/examples/gallery-fullbody.png)

| Edition | 主题 | 全身造型细节 |
| --- | --- | --- |
| 04 · URBAN TAILOR | 都市男性 | 深色长款大衣、针织内搭、宽松长裤、白色运动鞋及背包 |
| 05 · SAGE STROLL | 自然风女性 | 米色外套、鼠尾草绿长裙、棕色手提包及短靴 |
| 06 · COMPASS QUEST | 原创动漫角色 | 银色发束、青蓝披风、罗盘挎包、旅行装备及长靴 |

全身系列重点展示从头到脚的完整构图、服装层次、鞋履、配饰与姿态还原，延续原有半身系列的设计语言。

以上为原创 AI 生成的概念海报高清原图，非真实商品照片，不包含用户私人照片。它们展示目标风格，不代表已通过独立合成流程的全部质量验收。更多说明见 [示例目录](examples/README.md)。

## 为什么做这个 Skill

普通 AI 玩偶图常见头身比例失衡、统一模板脸、原照被重绘、英文拼写错误等问题。本 Skill 将人物特征分析、无字商品图生成、独立排版、原照合成和质量验收分开执行。

> 不只是生成一个可爱的卡通人物，而是设计一个能认出原人物、看起来可信的收藏玩偶。

## 核心能力

| 模块 | 交付 |
| --- | --- |
| 人物还原 | 保留脸型、眉眼、表情、发型、服装及辨识细节 |
| 收藏玩偶 | 默认3.5–4头身、哑光软搪胶、雕刻发束、金属吊环 |
| 商品摄影 | 真人手托持、自然接触阴影、原照环境配色 |
| 原照保护 | 等比居中、自动补色，不进行整体生成式重绘 |
| 海报设计 | 双行粗体标题、手写批注、收藏编号及英文描述 |
| 精确合成 | 3:4竖版，1536×2048 PNG，上下各占50% |
| 批量处理 | 多人物分开生成，依次编号 |
| 质量验收 | 自动几何检查与视觉审查分离 |

## 工作流程

原照分析 → 造型与参数决策 → 3:2无字玩偶图 → 视觉审查 → 英文文案 → 独立排版与原照合成 → 最终验收。

## 自定义参数

| 参数 | 默认值 |
| --- | --- |
| 头身比例 | 3.5–4头身 |
| 材质 | 哑光软搪胶 |
| 背景 | 原照环境虚化 |
| 主标题 | 根据人物自动生成 |
| 收藏编号 | 从01开始 |
| 输出 | 1536×2048 PNG |

更多见 [参数规范](references/parameters.md)。

## 本地合成与测试

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

Python 工具仅负责确定性拼接和排字，不包含模型权重或图像生成 API。完整命令见 [安装文档](docs/INSTALL.md)。

## 项目结构

- [SKILL.md](SKILL.md) — Agent 核心入口
- [references/](references/) — 主提示词、参数及验收规范
- [scripts/](scripts/) — 图片合成及发布辅助脚本
- [examples/](examples/) — 公开示例及说明
- [tests/](tests/) — 自动化测试
- [UNIVERSAL_SINGLE_FILE.md](UNIVERSAL_SINGLE_FILE.md) — 通用单文件版本

[更新记录](CHANGELOG.md) · [隐私与安全](SECURITY.md)

<div align="center">

Made by **[xiaokangxxs](https://github.com/xiaokangxxs)**

</div>
