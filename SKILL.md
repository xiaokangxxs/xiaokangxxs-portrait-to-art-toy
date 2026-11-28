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