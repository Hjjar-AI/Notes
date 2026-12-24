---
title: UI Templates - Pagination
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 15:22:07Z
---

# UI Templates - Pagination

1 complete examples. Use the index to jump to a design, then expand its source. Each example retains its code and comments.

## Example index

| Example | Example | Example |
|---|---|---|
| [Vue Vista Pill Pagination](#example-1) |  |  |

## Complete examples

<a id="example-1"></a>

<details>
<summary>Vue Vista Pill Pagination</summary>

```html
<style scoped>
  .vista-pager {
    --vista-ink: #0c1320;
    --vista-hairline: #2a3142;
    --vista-parchment: #f4efe3;
    --vista-mist: #e6e2d6;
    --vista-mist-muted: #9aa0b0;
    font-family: "Inter", system-ui, sans-serif;
    display: inline-flex;
    align-items: center;
    gap: 4px;
    padding: 8px;
    background: var(--vista-ink);
    border: 1px solid var(--vista-hairline);
    border-radius: 999px;
    box-shadow: 0 18px 40px -16px rgba(8, 12, 20, 0.55);
  }

  .vista-pager__step {
    width: 36px;
    height: 36px;
    border-radius: 999px;
    background: transparent;
    color: var(--vista-mist);
    border: none;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    transition:
      background-color 220ms ease,
      color 220ms ease;
  }

  .vista-pager__step:hover {
    background: rgba(244, 239, 227, 0.06);
    color: var(--vista-parchment);
  }

  .vista-pager__step svg {
    width: 16px;
    height: 16px;
    stroke-width: 1.75;
  }

  .vista-pager__pages {
    display: flex;
    list-style: none;
    margin: 0;
    padding: 0 4px;
    gap: 2px;
  }

  .vista-pager__page {
    min-width: 36px;
    height: 36px;
    padding: 0 12px;
    border-radius: 999px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-family: "Inter Tight", "Inter", sans-serif;
    font-weight: 600;
    font-size: 14px;
    color: var(--vista-mist);
    text-decoration: none;
    transition:
      background-color 220ms ease,
      color 220ms ease;
  }

  .vista-pager__page:hover {
    background: rgba(244, 239, 227, 0.06);
    color: var(--vista-parchment);
  }

  .vista-pager__page--active,
  .vista-pager__page--active:hover {
    background: var(--vista-parchment);
    color: var(--vista-ink);
    box-shadow: inset 0 0 0 1px rgba(12, 19, 32, 0.06);
  }

  .vista-pager__gap {
    min-width: 24px;
    height: 36px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    color: var(--vista-mist-muted);
    font-size: 14px;
  }
</style>

<template>
  <nav class="vista-pager" aria-label="Pages">
    <button class="vista-pager__step" type="button" aria-label="Previous page">
      <svg
        viewBox="0 0 24 24"
        fill="none"
        stroke="currentColor"
        stroke-linecap="round"
        stroke-linejoin="round"
        aria-hidden="true"
      >
        <path d="m15 18-6-6 6-6"></path>
      </svg>
    </button>
    <ol class="vista-pager__pages">
      <li><a href="#" class="vista-pager__page">1</a></li>
      <li><a href="#" class="vista-pager__page">2</a></li>
      <li>
        <a
          href="#"
          class="vista-pager__page vista-pager__page--active"
          aria-current="page"
          >3</a
        >
      </li>
      <li><a href="#" class="vista-pager__page">4</a></li>
      <li><span class="vista-pager__gap" aria-hidden="true">…</span></li>
      <li><a href="#" class="vista-pager__page">18</a></li>
    </ol>
    <button class="vista-pager__step" type="button" aria-label="Next page">
      <svg
        viewBox="0 0 24 24"
        fill="none"
        stroke="currentColor"
        stroke-linecap="round"
        stroke-linejoin="round"
        aria-hidden="true"
      >
        <path d="m9 18 6-6-6-6"></path>
      </svg>
    </button>
  </nav>
</template>
```

</details>
