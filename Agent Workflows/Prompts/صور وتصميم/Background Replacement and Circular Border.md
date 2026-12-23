---
title: Background Replacement and Circular Border
updated: 2026-10-11 15:45:54Z
created: 2026-10-11 15:45:54Z
---

# Background Replacement and Circular Border

Input: {{ORIGINAL_IMAGE}} · {{COLOR: Blue, Green, or another color}} · {{BORDER_WIDTH_IF_SPECIFIED}} · {{OUTPUT_SIZE_IF_SPECIFIED}}.

The subject's face, skin tone, hairline, facial structure, and foreground must remain unchanged. Generative fields describe only the background and lighting: no gender, age, facial hair, eye color, or other person descriptors. If the image is missing, request it; never invent a replacement subject.

## Background editing

Prefer a precise background-only selection/inpainting mask. Exclude the subject, head, and fine hair contour; inspect mask edges before generation. Keep the original foreground layer untouched. Use the chosen tool's actual editing capabilities; do not assume every editor exposes the same controls.

**Inpainting / generative fill** (e.g., Photoshop, Canva, Picsart when supported): apply this exact scene prompt inside the background selection:

> Vibrant [COLOR] textured studio backdrop, professional studio lighting, high resolution, sharp focus, high contrast.

**Image-to-image / edit mode** (e.g., Stable Diffusion or another editor with suitable controls): load the original image as the base. When a denoising-strength control is available, begin at **0.25–0.35**; increase only if texture is too faint and the protected foreground remains intact. This is a starting setting, not a guarantee of identity preservation. Do not invent a denoising control in Midjourney, DALL-E, or another tool that does not expose it. Prefer a background mask over regenerating the whole portrait.

Exact alternate scene prompt:

> A vibrant [COLOR] textured wall background, professional studio lighting, high resolution, sharp focus, high contrast.

Replace [COLOR] with the supplied color; do not leave it unresolved.

## Finish and acceptance

Compare the subject against the original, including skin, face, hairline, and hair edges. Reject foreground changes or restore the original foreground; do not describe a changed face as preserved. Use a native editor's shape tool/layer effects for a perfect circular crop and a thick, solid black outer border. Keep the face inside the crop; use the specified size/border width if supplied. Preserve transparency outside the circle where the requested output supports it. State any remaining visual limitation without claiming pixel identity that was not checked.
