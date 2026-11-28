---
name: xiaokangxxs-portrait-to-art-toy
description: Transform uploaded portraits into premium original-photo versus soft-vinyl collectible keychain posters. Use for 原照×搪胶玩偶, portrait art toys, personalized collectible posters, photo-to-figurine, or consistent personal IP editions. Preserve original photo composition, control likeness and head-body ratio, generate text-free product photography, compose exact-size PNG and validate quality.
---

# Portrait to Art Toy
Version: **1.0.0** · Prompt baseline: V2.0

## Mission
Create a collectible product campaign, not a generic cartoon or AI-repainted selfie. Preserve the original photograph, individual features and a believable miniature product.

## Workflow
1. Capability gate: locate original uploads, image-generation/editing capability, and local image compositor. If generation is unavailable, deliver only a prompt/brief, clearly label the limitation. Never pretend an image was produced.
2. Route: single portrait, ordered batch (one poster per image), or explicit reference layout. Never blend people; for group photos ask which subject to use if not clear. Keep uploaded images local/private unless user explicitly authorizes external sharing; image generation itself requires an available image service, so do not promise offline generation.
3. Read `references/master_prompt.md`, `references/parameters.md`, `references/quality_gate.md`. Analyze visible facial structure, gaze, age appearance, hair, outfit, posture, lighting and environment. Preserve apparent age, not a template face. Avoid inferring unseen details; simple neutral clothing for unseen lower body.
4. Generate an independent **text-free 3:2 product photograph** using the source image as reference. Target 3.5–4 heads (25–29% of figurine height excluding loop); natural shoulders and limbs. Toy on right, hand from bottom right, left clear for typography. Review likeness, hand anatomy, ring, toy proportion, light and material. Retry targeted defects, not random variations.
5. Write two short uppercase English title words, an accurate 1–3-word handwritten note, edition number and 8–16-word description. Never claim habits or identity not supplied. Use the same design system across the batch; sequence editions 01, 02… unless user sets a number.
6. Compose original photo without generative changes, unless screenshot navigation artifacts actually require localized repair. With Pillow available, run `scripts/compose.py` using original photo and the accepted text-free panel. Use original orientation, contain-fit, symmetric padding, 1536×1024 each. Use a properly licensed local condensed bold and handwritten font if available; otherwise fallback is disclosed. For alternate typography, use an independent layout tool and verify it. Do not fake handwritten marks with illegible generated text.
7. Inspect the final result at full size; use `references/quality_gate.md`. Run the mechanical tests; visual checks require real review, not only a successful script exit. Repair failures or disclose remaining limitations. Deliver the best single PNG per input, in order, with exact dimensions. Do not expose intermediate images unless requested.

## Read next
- `references/master_prompt.md` — detailed generation and layout requirements
- `references/parameters.md` — defaults and override semantics
- `references/quality_gate.md` — mechanical and visual checks
- `docs/INSTALL.md` — installation and compositor usage
- `SECURITY.md` — personal photo and publishing policy

If directory Skills are unsupported, use `UNIVERSAL_SINGLE_FILE.md`.

---
# Master prompt V2.0 — production edition

## Objective
Create one original portrait × collectible soft-vinyl keychain poster per uploaded person, in upload order. Premium designer collectible campaign, Swiss-inspired editorial grid, disciplined color and negative space. Use reference layouts for visual structure, never for another person's features. If multiple people are visible and the intended subject is ambiguous, ask.

## Source and likeness
Study visible face shape, jaw, brow, eye shape/spacing, gaze, nose, lips, expression, hairline, hair silhouette and direction, skin tone, apparent age, posture, outfit, patterns, logos and accessories. Do not identify strangers or infer private attributes. Retain each individual's recognisable features; do not beautify, infantilize, enlarge eyes or substitute a generic smiling face. Preserve visible pose and outfit; if legs/shoes are not visible, use understated neutral additions without invented identity or props.

## Product photo generation (no words)
Generate a 3:2 horizontal product photo only, no type, logo, lines or marks. A 7–10 cm matte soft-vinyl collectible keychain, 3.5–4 heads tall (head 25–29% of total height excluding ring). Retain adult features where applicable, natural neck/shoulders, torso, legs and hands. Sculpted hair locks, not a smooth plastic helmet or realistic individual hairs. Subtle matte diffuse finish, precise molded folds and texture, controlled highlights; distinct metal and vinyl. Small silver loop mechanically attached at crown, no clipping or floating.

Toy on the right, fully visible with breathing room; a real hand naturally supports it from bottom right with anatomically plausible fingers and contact shadows. Maintain actual palm-size impression. Hand must not cover face or key outfit details. Soft coherent lighting, 85 mm product-photo look, moderate shallow depth of field with whole toy sharp. Extract colors from source environment; quiet left 42–46% suitable for type, defocused right. No strong flare, glossy cheap plastic, excessive saturation or distracting details. Avoid exaggerated head, baby face, oversized eyes, duplicated fingers, disconnected loop, cropped feet, floating toy, text or watermark. Review before proceeding; regenerate if needed.

## Original panel (deterministic composition only)
Use the original uploaded file, correct EXIF orientation, contain-fit to 1536×1024, centered without crop, distortion, beautification or generative redraw. Fill empty areas with subdued source-derived light color: portrait typically sides, wide photo typically top/bottom. Only if actual carousel controls are visible, locally repair those regions first and preserve an untouched original; no whole-image regeneration. Never claim original pixels were preserved if a generated facsimile is used.

## Editorial type (separate step)
Two lines, one uppercase English word each, ultra-bold condensed sans, left aligned, compact leading; thin rule above. Choose natural words based on visible subject, clothing or setting, not invented routines. Below, a 1–3 word handwritten note identifying a real detail; source-derived contrasting ink, hand-drawn oval and fine leader avoiding face, fingers and key product detail. Thin rule, tracked `ART TOY EDITION 01` (increment for batch), then a short natural English description of 8–16 words. No extra logos, QR, decoration or watermark unless explicitly requested. Keep type within left region, adjust size to fit, maintain margins and consistent hierarchy. Independent rendering preferred to image-model text.

## Delivery
1536×2048 PNG, 3:4, exactly equal 1536×1024 panels; retain full photograph and toy. Verify words, geometry, likeness, head ratio, ring, finger contact, material, layout, and actual output dimensions. If only a combined image can be generated, label it a draft rather than passing it as verified output. Output one final per source in upload order.
# Parameters

Explicit user overrides take precedence over aesthetic defaults, never over truthful delivery or privacy.

| Parameter | Default | Options / notes |
|---|---|---|
| head_ratio | 3.5–4 | 3 classic; 4.5–5 light realism; 6–7 realistic miniature |
| style | premium semi-realistic designer toy | animation, Japanese collectible, realistic miniature |
| material | matte soft vinyl | resin, ceramic, PVC, silicone on request; update description accordingly |
| background | source-inspired bokeh | studio, muted gradient, tabletop |
| layout | editorial minimal | reference layout if provided, same 50/50 geometry unless overridden |
| title | auto, two English words | user-specified two words or series label |
| edition | 01 | increment in upload order; user can set starting index |
| size | 1536×2048 PNG | compositor v1.0 supports exact default geometry |
| likeness | fidelity first | no fictional numeric accuracy percentage |
| font | user-provided local fonts preferred | condensed bold, handwriting, neutral sans; disclose fallback |

Example override: `4 heads; matte vinyl; studio background; title MINI KANG; start edition 03.`
# Quality gate

Hard gates: source image contain-fit without crop/redraw; final PNG 1536×2048; two 1536×1024 panels; correct source order; English strings verified; no unwanted controls, watermarks, or text collisions. Mechanical tests can verify geometry and file format, not likeness or art quality.

Visual gate (inspect full resolution):
- Head height / figure height excluding loop approximately 25–29% for default; measure against visible head top, chin and feet if standing. If pose prevents reliable measurement, review visually and label estimate.
- Face, apparent age, gaze, hair, expression and clothing individually recognizable; no generic face.
- Matte vinyl, sculpted detail, credible ring joint, miniature size, hand anatomy/contact/shadows, coherent light; full toy visible.
- Calm left type area, sufficient contrast, leader avoids face and hand, text fits margins; natural spelling, edition and description. No invented personal claims.
- Source photo unchanged except orientation, resize and any explicitly needed local repair; no carousel controls if present.

Repair strategy: regenerate the product panel for likeness/ratio/anatomy defects; recompose only for crop/type/dimensions; do not regenerate source. After two unsuccessful targeted retries, disclose unresolved defect rather than claiming a pass. Never label a synthetic example or layout mockup as real product photography.
# Privacy / 隐私

Treat source portraits and derived likenesses as private. Do not commit them, telemetry, EXIF location, API keys or generated outputs to a public repository without explicit permission. Public examples must be synthetic or specifically authorized. Local composition requires no network. Model-based generation may use the user's configured image service; do not promise fully offline generation. Do not infer identities or sensitive attributes from portraits. Do not collect uploads automatically.