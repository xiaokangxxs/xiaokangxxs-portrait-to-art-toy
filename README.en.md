<sub>🌐 <a href="README.md">中文</a> · <b>English</b></sub>

<div align="center">

# xiaokangxxs-portrait-to-art-toy

### Portrait × Soft Vinyl Art Toy

[![Version](https://img.shields.io/badge/version-1.0.0-2563eb)](VERSION)
[![Agent](https://img.shields.io/badge/Agent-Agnostic-blueviolet)](docs/INSTALL.md)
[![Output](https://img.shields.io/badge/PNG-1536x2048-16845b)](references/quality_gate.md)

<img src="assets/examples/gallery.png" alt="City Muse, Denim Days and Star Voyager — art toy poster gallery" width="100%">

**Turn portraits into recognizable designer vinyl collectible posters with premium product photography and editorial typography.**

Supports photographic and illustrated characters, single or ordered batch inputs.

[Quick start](#quick-start) · [Gallery](#gallery) · [Features](#features) · [Installation](docs/INSTALL.md) · [Quality gates](references/quality_gate.md)

</div>

| Likeness | Material | Proportion | Typography | Batch |
| :---: | :---: | :---: | :---: | :---: |
| Individual features | Matte vinyl | 3.5–4 heads | Editorial layout | Ordered editions |

## Quick start

```bash
npx skills add xiaokangxxs/xiaokangxxs-portrait-to-art-toy
```

Upload a portrait and ask:

> Use xiaokangxxs-portrait-to-art-toy. Preserve the original composition, use four-head proportions and output one 1536 × 2048 PNG per input, in order.

An image-capable agent is required. For agents without directory Skill support, use the [single-file prompt](UNIVERSAL_SINGLE_FILE.md).

## Gallery

### Portrait Collection

[![Three original full-resolution concept posters](assets/examples/gallery.png)](assets/examples/gallery.png)

[View the full-resolution PNG](assets/examples/gallery.png)

| Edition | Theme | Details |
| --- | --- | --- |
| 01 · CITY MUSE | Urban woman | Cream jacket, wavy hair, gold earrings |
| 02 · DENIM DAYS | Casual man | Blue denim, white tee, city background |
| 03 · STAR VOYAGER | Original anime character | Star hat, teal hair, fantasy travel outfit |

### Full-body Collection

[![Three full-body art toy concept posters](assets/examples/gallery-fullbody.png)](assets/examples/gallery-fullbody.png)

[View the full-resolution PNG](assets/examples/gallery-fullbody.png)

| Edition | Theme | Full-body details |
| --- | --- | --- |
| 04 · URBAN TAILOR | Urban man | Long dark coat, knitwear, relaxed trousers, white sneakers and backpack |
| 05 · SAGE STROLL | Natural-style woman | Cream jacket, sage dress, brown handbag and ankle boots |
| 06 · COMPASS QUEST | Original anime adventurer | Silver hair, teal cloak, compass satchel, travel gear and tall boots |

The full-body collection emphasizes head-to-toe composition, layered outfits, footwear, accessories and poses while retaining the portrait collection's design language.

These original AI-generated concept poster images illustrate the target aesthetic, not manufactured merchandise or certified end-to-end compositor outputs. No private user portraits are included. See [examples](examples/README.md).

## Features

- Analyze individual facial features, expression, hair, pose and clothes.
- Generate independent text-free product imagery: matte vinyl, realistic hand support, metal loop.
- Default 3.5–4-head proportions without infantilizing adult subjects.
- Preserve source composition with local contain-fit and padding.
- Add two-line editorial titles, detail annotations, edition number and a short description.
- Compose exact 1536×2048 PNG output and inspect it before delivery.

## Workflow

Analyze → configure → generate text-free product panel → visual review → write copy → compose → final quality review.

## Local composition

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

The Python compositor does not ship a model or free generation API. See [installation](docs/INSTALL.md), [parameters](references/parameters.md), and [quality gates](references/quality_gate.md).

## Project files

[SKILL.md](SKILL.md) · [References](references/) · [Scripts](scripts/) · [Examples](examples/) · [Tests](tests/) · [Changelog](CHANGELOG.md) · [Privacy and security](SECURITY.md)

Made by [xiaokangxxs](https://github.com/xiaokangxxs).
