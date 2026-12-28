---
title: Material You theme tokens
source: distilled from a source-only review of 17 supplied HTML prototypes; no live browser, rendering, or accessibility audit was performed.
---

# Material You theme tokens

[UI templates index](README.md) · [Frontend index](../README.md)

The supplied Material Light and Material Dark files have the same component structure and differ mainly by theme tokens. Keep one component tree and override semantic tokens instead of maintaining two copies of the screen. These values are source-derived examples, not an official Material Design preset, endorsement, or accessibility certification. No font, icon, image, or brand asset is included.

## Semantic token example

```css
:root {
  --primary: #6750a4;
  --on-primary: #ffffff;
  --primary-container: #eaddff;
  --on-primary-container: #21005d;
  --secondary-container: #e8def8;
  --on-secondary-container: #1d192b;
  --surface: #fef7ff;
  --surface-container: #f3edf7;
  --surface-high: #ece6f0;
  --on-surface: #1d1b20;
  --on-surface-variant: #49454f;
  --outline-variant: #cac4d0;
}

[data-theme="dark"] {
  --primary: #d0bcff;
  --on-primary: #381e72;
  --primary-container: #4f378b;
  --on-primary-container: #eaddff;
  --secondary-container: #332d41;
  --on-secondary-container: #e8def8;
  --surface: #1c1b1f;
  --surface-container: #211f26;
  --surface-high: #2b2930;
  --on-surface: #e6e1e5;
  --on-surface-variant: #cac4d0;
  --outline-variant: #49454f;
}
```

Use `on-*` roles for foregrounds and `*-container` roles for surfaces. Components should consume semantic roles rather than introducing local hex colors. Check actual composited contrast, focus states, and both themes before adoption.

## Scope of this extraction

The other supplied screens were not copied as separate guides: they repeat existing card, weather, terminal, food, playlist, stats, glass, or phone-navigation patterns, or contain project/domain-specific content. Raw patient/card records, external scripts, and external dependencies were excluded. This reference keeps only the nonduplicated light/dark token structure.
