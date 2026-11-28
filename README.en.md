<sub>🌐 <a href="README.md">中文</a> · <b>English</b></sub>

# xiaokangxxs-portrait-to-art-toy

**Turn a portrait into a recognizable designer vinyl collectible campaign.**

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)

![Workflow schematic](assets/readme/hero.svg)

```bash
npx skills add xiaokangxxs/xiaokangxxs-portrait-to-art-toy
```

## What it does
- Analyzes each visible subject rather than applying a generic face.
- Generates text-free, hand-held matte vinyl product photography with a 3.5–4-head default proportion.
- Preserves the source photo using a local, deterministic contain-fit compositor.
- Adds editorial typography, sequential editions and exact 1536×2048 PNG output.
- Separates automated geometry checks from visual quality review.

## Quick start
Upload a portrait and ask: “Use xiaokangxxs-portrait-to-art-toy. Keep the original composition, use four-head proportions and number each poster in order.”

Requires an image-capable agent for generation; this repository does not ship a model or free image API. Local composition uses Pillow. See [installation](docs/INSTALL.md), [parameters](references/parameters.md), [quality gates](references/quality_gate.md), [privacy](SECURITY.md), and [single-file mode](UNIVERSAL_SINGLE_FILE.md).

Public example assets are schematic, not actual product photographs. Do not publish personal portraits or derivatives without permission.