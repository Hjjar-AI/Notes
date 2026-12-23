---
title: UI Templates - Cirrus UI Kit
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 15:22:07Z
---

# UI Templates - Cirrus UI Kit

12 complete examples. Use the index to jump to a design, then expand its source. Each example retains its code and comments.

## Example index

| Example | Example | Example |
|---|---|---|
| [Chart point tooltip](#example-1) | [Cloud search input](#example-2) | [Ink pill button with arrow](#example-3) |
| [Pill pagination control](#example-4) | [Pill segmented tabs](#example-5) | [Plan radio choice](#example-6) |
| [Reply ready notification](#example-7) | [Revenue KPI stat card](#example-8) | [Sky toggle switch](#example-9) |
| [Squircle ink checkbox](#example-10) | [Tri-color sky pulse loader](#example-11) | [Vertical icon rail sidebar](#example-12) |

## Complete examples

<a id="example-1"></a>

<details>
<summary>Chart point tooltip</summary>

```html
<style scoped>
  @import url("s://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap");

  .cir-tip {
    position: relative;
    width: 200px;
    padding: 12px 14px;
    background: var(--color-cloud, #ffffff);
    border: 1px solid var(--color-edge, #e3e8ee);
    border-radius: 14px;
    box-shadow:
      0 1px 1px rgba(14, 17, 22, 0.04),
      0 18px 36px -22px rgba(14, 17, 22, 0.22),
      0 2px 6px rgba(14, 17, 22, 0.06);
    font-family:
      "Inter",
      system-ui,
      -apple-system,
      sans-serif;
    font-size: 13px;
    color: var(--color-ink, #0e1116);
  }

  .cir-tip__title {
    margin: 0 0 8px;
    font-size: 11.5px;
    font-weight: 500;
    color: var(--color-mist, #5b6472);
    letter-spacing: 0.01em;
  }

  .cir-tip__row {
    display: flex;
    justify-content: space-between;
    gap: 12px;
    font-variant-numeric: tabular-nums;
  }

  .cir-tip__row + .cir-tip__row {
    margin-top: 4px;
  }

  .cir-tip__lab {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    font-weight: 500;
    color: var(--color-ink, #0e1116);
  }

  .cir-tip__lab::before {
    content: "";
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: currentColor;
  }

  .cir-tip__row--signal .cir-tip__lab {
    color: var(--color-signal, #2e7def);
  }
  .cir-tip__row--citrus .cir-tip__lab {
    color: var(--color-citrus, #ff7a3d);
  }
  .cir-tip__row--meadow .cir-tip__lab {
    color: var(--color-meadow, #2bc48a);
  }

  .cir-tip__row--signal .cir-tip__val,
  .cir-tip__row--citrus .cir-tip__val,
  .cir-tip__row--meadow .cir-tip__val {
    color: var(--color-ink, #0e1116);
    font-weight: 500;
  }

  .cir-tip__arrow {
    position: absolute;
    left: 50%;
    bottom: -6px;
    width: 12px;
    height: 12px;
    background: var(--color-cloud, #ffffff);
    border-right: 1px solid var(--color-edge, #e3e8ee);
    border-bottom: 1px solid var(--color-edge, #e3e8ee);
    transform: translateX(-50%) rotate(45deg);
  }
</style>

<template>
  <div class="cir-tip" role="tooltip">
    <p class="cir-tip__title">June 2026</p>
    <div class="cir-tip__row cir-tip__row--signal">
      <span class="cir-tip__lab">Messenger</span>
      <span class="cir-tip__val">6,960</span>
    </div>
    <div class="cir-tip__row cir-tip__row--citrus">
      <span class="cir-tip__lab">Sales</span>
      <span class="cir-tip__val">$8,400k</span>
    </div>
    <div class="cir-tip__row cir-tip__row--meadow">
      <span class="cir-tip__lab">Renewals</span>
      <span class="cir-tip__val">412</span>
    </div>
    <span class="cir-tip__arrow" aria-hidden="true"></span>
  </div>
</template>
```

</details>

<a id="example-2"></a>

<details>
<summary>Cloud search input</summary>

```html
<style scoped>
  @import url("s://fonts.googleapis.com/css2?family=Inter:wght@400;500&display=swap");

  .cir-search {
    display: inline-flex;
    align-items: center;
    gap: 10px;
    width: 320px;
    height: 48px;
    padding: 0 8px 0 18px;
    background: var(--color-cloud, #ffffff);
    border: 1px solid var(--color-edge, #e3e8ee);
    border-radius: 999px;
    box-shadow:
      0 1px 1px rgba(14, 17, 22, 0.03),
      0 18px 36px -22px rgba(14, 17, 22, 0.18);
    font-family:
      "Inter",
      system-ui,
      -apple-system,
      sans-serif;
    transition:
      border-color 220ms cubic-bezier(0.22, 1, 0.36, 1),
      box-shadow 220ms cubic-bezier(0.22, 1, 0.36, 1);
  }

  .cir-search__icon {
    width: 16px;
    height: 16px;
    color: var(--color-mist, #5b6472);
    flex-shrink: 0;
  }

  .cir-search__field {
    flex: 1;
    min-width: 0;
    border: 0;
    outline: 0;
    background: transparent;
    font: inherit;
    font-size: 14px;
    color: var(--color-ink, #0e1116);
  }

  .cir-search__field::placeholder {
    color: #8a93a3;
  }

  .cir-search__kbd {
    display: inline-flex;
    align-items: center;
    height: 28px;
    padding: 0 10px;
    background: #f3f6fa;
    border: 1px solid #eef2f6;
    border-radius: 999px;
    font-family: "Inter", system-ui, sans-serif;
    font-size: 11px;
    font-weight: 500;
    color: var(--color-mist, #5b6472);
    letter-spacing: 0.02em;
  }

  .cir-search:focus-within {
    border-color: var(--color-signal, #2e7def);
    box-shadow:
      0 0 0 3px rgba(46, 125, 239, 0.22),
      0 18px 36px -22px rgba(14, 17, 22, 0.2);
  }
</style>

<template>
  <label class="cir-search">
    <svg
      class="cir-search__icon"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      stroke-width="2"
      stroke-linecap="round"
      stroke-linejoin="round"
      aria-hidden="true"
    >
      <circle cx="11" cy="11" r="8"></circle>
      <path d="m21 21-4.34-4.34"></path>
    </svg>
    <input
      class="cir-search__field"
      type="search"
      placeholder="Search threads, contacts, replies"
      aria-label="Search"
    />
    <kbd class="cir-search__kbd">⌘ K</kbd>
  </label>
</template>
```

</details>

<a id="example-3"></a>

<details>
<summary>Ink pill button with arrow</summary>

```html
<style scoped>
  .cir-btn {
    --ink: var(--color-ink, #0e1116);
    --cloud: var(--color-cloud, #ffffff);
    display: inline-flex;
    align-items: center;
    gap: 10px;
    height: 48px;
    padding: 0 24px;
    border: 0;
    border-radius: 999px;
    background: var(--ink);
    color: var(--cloud);
    font-family:
      "Inter",
      system-ui,
      -apple-system,
      sans-serif;
    font-size: 15px;
    font-weight: 500;
    letter-spacing: -0.005em;
    line-height: 1;
    cursor: pointer;
    box-shadow:
      0 1px 1px rgba(14, 17, 22, 0.06),
      0 14px 28px -18px rgba(14, 17, 22, 0.4);
    transition:
      transform 140ms cubic-bezier(0.22, 1, 0.36, 1),
      background-color 220ms cubic-bezier(0.22, 1, 0.36, 1),
      box-shadow 220ms cubic-bezier(0.22, 1, 0.36, 1);
  }

  .cir-btn__arrow {
    width: 16px;
    height: 16px;
    transition: transform 220ms cubic-bezier(0.22, 1, 0.36, 1);
  }

  .cir-btn:hover {
    background: #1a1f28;
    box-shadow:
      0 1px 1px rgba(14, 17, 22, 0.08),
      0 20px 36px -16px rgba(14, 17, 22, 0.48);
  }

  .cir-btn:hover .cir-btn__arrow {
    transform: translate(2px, -2px);
  }

  .cir-btn:focus-visible {
    outline: none;
    box-shadow:
      0 0 0 3px rgba(46, 125, 239, 0.32),
      0 14px 28px -18px rgba(14, 17, 22, 0.4);
  }

  .cir-btn:active {
    transform: translateY(1px);
  }
</style>

<template>
  <button class="cir-btn" type="button">
    Start free trial
    <svg
      class="cir-btn__arrow"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      stroke-width="2"
      stroke-linecap="round"
      stroke-linejoin="round"
      aria-hidden="true"
    >
      <path d="M7 17 17 7"></path>
      <path d="M7 7h10v10"></path>
    </svg>
  </button>
</template>
```

</details>

<a id="example-4"></a>

<details>
<summary>Pill pagination control</summary>

```html
<style scoped>
  @import url("s://fonts.googleapis.com/css2?family=Inter:wght@500&display=swap");

  .cir-page {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    padding: 6px;
    background: var(--color-cloud, #ffffff);
    border: 1px solid var(--color-edge, #e3e8ee);
    border-radius: 999px;
    box-shadow:
      0 1px 1px rgba(14, 17, 22, 0.04),
      0 18px 36px -24px rgba(14, 17, 22, 0.18);
    font-family:
      "Inter",
      system-ui,
      -apple-system,
      sans-serif;
  }

  .cir-page__nav,
  .cir-page__num {
    display: inline-grid;
    place-items: center;
    min-width: 36px;
    height: 36px;
    padding: 0 10px;
    border: 0;
    border-radius: 999px;
    background: transparent;
    color: var(--color-mist, #5b6472);
    font: inherit;
    font-size: 13.5px;
    font-weight: 500;
    font-variant-numeric: tabular-nums;
    cursor: pointer;
    transition:
      background-color 200ms cubic-bezier(0.22, 1, 0.36, 1),
      color 200ms cubic-bezier(0.22, 1, 0.36, 1);
  }

  .cir-page__nav svg {
    width: 16px;
    height: 16px;
  }

  .cir-page__num:hover,
  .cir-page__nav:hover {
    background: rgba(14, 17, 22, 0.04);
    color: var(--color-ink, #0e1116);
  }

  .cir-page__num--active {
    background: var(--color-ink, #0e1116);
    color: var(--color-cloud, #ffffff);
    box-shadow:
      0 1px 1px rgba(14, 17, 22, 0.06),
      0 8px 18px -10px rgba(14, 17, 22, 0.5);
  }

  .cir-page__num--active:hover {
    background: #1a1f28;
    color: var(--color-cloud, #ffffff);
  }

  .cir-page__num:focus-visible,
  .cir-page__nav:focus-visible {
    outline: none;
    box-shadow: 0 0 0 3px rgba(46, 125, 239, 0.32);
  }

  .cir-page__gap {
    padding: 0 6px;
    color: var(--color-mist, #5b6472);
    font-size: 13px;
    user-select: none;
  }
</style>

<template>
  <nav class="cir-page" aria-label="Pagination">
    <button class="cir-page__nav" type="button" aria-label="Previous page">
      <svg
        viewBox="0 0 24 24"
        fill="none"
        stroke="currentColor"
        stroke-width="2"
        stroke-linecap="round"
        stroke-linejoin="round"
        aria-hidden="true"
      >
        <path d="m15 18-6-6 6-6"></path>
      </svg>
    </button>
    <button class="cir-page__num" type="button">1</button>
    <button class="cir-page__num" type="button">2</button>
    <button
      class="cir-page__num cir-page__num--active"
      type="button"
      aria-current="page"
    >
      3
    </button>
    <button class="cir-page__num" type="button">4</button>
    <button class="cir-page__num" type="button">5</button>
    <span class="cir-page__gap" aria-hidden="true">…</span>
    <button class="cir-page__num" type="button">24</button>
    <button class="cir-page__nav" type="button" aria-label="Next page">
      <svg
        viewBox="0 0 24 24"
        fill="none"
        stroke="currentColor"
        stroke-width="2"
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

<a id="example-5"></a>

<details>
<summary>Pill segmented tabs</summary>

```html
<style scoped>
  @import url("s://fonts.googleapis.com/css2?family=Inter:wght@500&display=swap");

  .cir-tabs {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    padding: 6px;
    background: var(--color-cloud, #ffffff);
    border: 1px solid var(--color-edge, #e3e8ee);
    border-radius: 999px;
    box-shadow:
      0 1px 1px rgba(14, 17, 22, 0.04),
      0 20px 40px -24px rgba(14, 17, 22, 0.18);
    font-family:
      "Inter",
      system-ui,
      -apple-system,
      sans-serif;
  }

  .cir-tabs__r {
    position: absolute;
    opacity: 0;
    pointer-events: none;
  }

  .cir-tabs__t {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    height: 36px;
    padding: 0 18px;
    border-radius: 999px;
    font-size: 14px;
    font-weight: 500;
    color: var(--color-mist, #5b6472);
    cursor: pointer;
    white-space: nowrap;
    transition:
      background-color 220ms cubic-bezier(0.22, 1, 0.36, 1),
      color 220ms cubic-bezier(0.22, 1, 0.36, 1),
      box-shadow 220ms cubic-bezier(0.22, 1, 0.36, 1);
  }

  .cir-tabs__t:hover {
    color: var(--color-ink, #0e1116);
  }

  .cir-tabs__r:checked + .cir-tabs__t {
    background: var(--color-ink, #0e1116);
    color: var(--color-cloud, #ffffff);
    box-shadow:
      0 1px 1px rgba(14, 17, 22, 0.06),
      0 8px 18px -10px rgba(14, 17, 22, 0.5);
  }

  .cir-tabs__r:focus-visible + .cir-tabs__t {
    box-shadow: 0 0 0 3px rgba(46, 125, 239, 0.32);
  }
</style>

<template>
  <div class="cir-tabs" role="tablist" aria-label="Range">
    <input class="cir-tabs__r" type="radio" name="cir-range" id="cir-r-day" />
    <label class="cir-tabs__t" for="cir-r-day" role="tab">Day</label>

    <input
      class="cir-tabs__r"
      type="radio"
      name="cir-range"
      id="cir-r-week"
      checked=""
    />
    <label class="cir-tabs__t" for="cir-r-week" role="tab">Week</label>

    <input class="cir-tabs__r" type="radio" name="cir-range" id="cir-r-month" />
    <label class="cir-tabs__t" for="cir-r-month" role="tab">Month</label>

    <input class="cir-tabs__r" type="radio" name="cir-range" id="cir-r-year" />
    <label class="cir-tabs__t" for="cir-r-year" role="tab">Year</label>
  </div>
</template>
```

</details>

<a id="example-6"></a>

<details>
<summary>Plan radio choice</summary>

```html
<style scoped>
  .sr-only {
    position: absolute;
    width: 1px;
    height: 1px;
    padding: 0;
    margin: -1px;
    overflow: hidden;
    clip: rect(0, 0, 0, 0);
    white-space: nowrap;
    border: 0;
  }

  .cir-radio {
    display: flex;
    flex-direction: column;
    gap: 10px;
    width: 360px;
    padding: 0;
    margin: 0;
    border: 0;
    font-family:
      "Inter",
      system-ui,
      -apple-system,
      sans-serif;
  }

  .cir-radio__opt {
    display: grid;
    grid-template-columns: 20px 1fr auto;
    align-items: center;
    gap: 14px;
    padding: 16px 20px;
    background: var(--color-cloud, #ffffff);
    border: 1px solid var(--color-edge, #e3e8ee);
    border-radius: 20px;
    cursor: pointer;
    transition:
      border-color 220ms cubic-bezier(0.22, 1, 0.36, 1),
      box-shadow 220ms cubic-bezier(0.22, 1, 0.36, 1),
      transform 220ms cubic-bezier(0.22, 1, 0.36, 1);
  }

  .cir-radio__opt input {
    position: absolute;
    opacity: 0;
    pointer-events: none;
  }

  .cir-radio__dot {
    position: relative;
    width: 20px;
    height: 20px;
    border-radius: 50%;
    border: 1.5px solid var(--color-edge, #e3e8ee);
    background: var(--color-cloud, #ffffff);
    transition:
      border-color 220ms cubic-bezier(0.22, 1, 0.36, 1),
      background-color 220ms cubic-bezier(0.22, 1, 0.36, 1);
  }

  .cir-radio__dot::after {
    content: "";
    position: absolute;
    inset: 4px;
    border-radius: 50%;
    background: var(--color-cloud, #ffffff);
    transform: scale(0);
    transition: transform 220ms cubic-bezier(0.22, 1, 0.36, 1);
  }

  .cir-radio__opt:hover {
    border-color: #cfd6e0;
  }

  .cir-radio__opt input:checked ~ .cir-radio__dot {
    background: var(--color-ink, #0e1116);
    border-color: var(--color-ink, #0e1116);
  }

  .cir-radio__opt input:checked ~ .cir-radio__dot::after {
    transform: scale(1);
  }

  .cir-radio__opt:has(input:checked) {
    border-color: var(--color-signal, #2e7def);
    box-shadow:
      0 0 0 3px rgba(46, 125, 239, 0.18),
      0 1px 1px rgba(14, 17, 22, 0.04);
  }

  .cir-radio__opt input:focus-visible ~ .cir-radio__dot {
    box-shadow: 0 0 0 3px rgba(46, 125, 239, 0.32);
  }

  .cir-radio__body {
    display: flex;
    flex-direction: column;
    gap: 2px;
    min-width: 0;
  }

  .cir-radio__t {
    font-family: "Inter Tight", "Inter", system-ui, sans-serif;
    font-size: 15px;
    font-weight: 600;
    letter-spacing: -0.01em;
    color: var(--color-ink, #0e1116);
    display: inline-flex;
    align-items: center;
    gap: 8px;
  }

  .cir-radio__chip {
    background: var(--color-ink, #0e1116);
    color: var(--color-cloud, #ffffff);
    font-family: "Inter", system-ui, sans-serif;
    font-size: 10.5px;
    font-weight: 500;
    letter-spacing: 0.02em;
    padding: 2px 8px;
    border-radius: 999px;
  }

  .cir-radio__d {
    font-size: 12.5px;
    line-height: 1.45;
    color: var(--color-mist, #5b6472);
  }

  .cir-radio__price {
    font-family: "Inter Tight", "Inter", system-ui, sans-serif;
    font-weight: 700;
    font-size: 18px;
    letter-spacing: -0.02em;
    color: var(--color-ink, #0e1116);
    font-variant-numeric: tabular-nums;
    white-space: nowrap;
  }

  .cir-radio__price small {
    font-size: 11px;
    font-weight: 500;
    color: var(--color-mist, #5b6472);
    margin-left: 2px;
  }
</style>

<template>
  <fieldset class="cir-radio">
    <legend class="sr-only">Choose a plan</legend>

    <label class="cir-radio__opt">
      <input type="radio" name="cir-plan" />
      <span class="cir-radio__dot" aria-hidden="true"></span>
      <span class="cir-radio__body">
        <span class="cir-radio__t">Solo</span>
        <span class="cir-radio__d">1 seat, 250 AI replies a month</span>
      </span>
      <span class="cir-radio__price">$18<small>/mo</small></span>
    </label>

    <label class="cir-radio__opt cir-radio__opt--rec">
      <input type="radio" name="cir-plan" checked="" />
      <span class="cir-radio__dot" aria-hidden="true"></span>
      <span class="cir-radio__body">
        <span class="cir-radio__t"
          >Studio <span class="cir-radio__chip">Recommended</span></span
        >
        <span class="cir-radio__d">8 seats, unlimited AI replies, pipelines</span>
      </span>
      <span class="cir-radio__price">$59<small>/seat</small></span>
    </label>

    <label class="cir-radio__opt">
      <input type="radio" name="cir-plan" />
      <span class="cir-radio__dot" aria-hidden="true"></span>
      <span class="cir-radio__body">
        <span class="cir-radio__t">Atelier</span>
        <span class="cir-radio__d">Unlimited seats, SSO, fine-tuning</span>
      </span>
      <span class="cir-radio__price">Custom</span>
    </label>
  </fieldset>
</template>
```

</details>

<a id="example-7"></a>

<details>
<summary>Reply ready notification</summary>

```html
<style scoped>
  @import url("s://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap");
  @import url("://fonts.googleapis.com/css2?family=Inter+Tight:wght@600&display=swap");

  .cir-note {
    display: grid;
    grid-template-columns: 40px minmax(0, 1fr) auto;
    align-items: center;
    gap: 16px;
    width: min(440px, calc(100vw - 32px));
    padding: 16px 16px 16px 18px;
    background: var(--color-cloud, #ffffff);
    border: 1px solid var(--color-edge, #e3e8ee);
    border-radius: 22px;
    box-shadow:
      0 1px 1px rgba(14, 17, 22, 0.05),
      0 24px 48px -24px rgba(14, 17, 22, 0.25);
    font-family:
      "Inter",
      system-ui,
      -apple-system,
      sans-serif;
  }

  .cir-note__ico {
    display: inline-grid;
    place-items: center;
    width: 40px;
    height: 40px;
    border-radius: 14px;
    background: #f3f6fa;
    color: var(--color-signal, #2e7def);
  }

  .cir-note__ico svg {
    width: 18px;
    height: 18px;
  }

  .cir-note__body {
    min-width: 0;
  }

  .cir-note__t {
    margin: 0 0 2px;
    font-family: "Inter Tight", "Inter", system-ui, sans-serif;
    font-size: 14px;
    font-weight: 600;
    letter-spacing: -0.01em;
    color: var(--color-ink, #0e1116);
  }

  .cir-note__d {
    margin: 0;
    font-size: 12.5px;
    line-height: 1.45;
    color: var(--color-mist, #5b6472);
  }

  .cir-note__act {
    display: inline-flex;
    align-items: center;
    gap: 6px;
  }

  .cir-note__btn {
    height: 32px;
    padding: 0 14px;
    border: 0;
    border-radius: 999px;
    background: var(--color-ink, #0e1116);
    color: var(--color-cloud, #ffffff);
    font-family: inherit;
    font-size: 13px;
    font-weight: 500;
    cursor: pointer;
    transition: background-color 220ms cubic-bezier(0.22, 1, 0.36, 1);
  }

  .cir-note__btn:hover {
    background: #1a1f28;
  }

  .cir-note__close {
    display: inline-grid;
    place-items: center;
    width: 32px;
    height: 32px;
    border: 0;
    border-radius: 999px;
    background: transparent;
    color: var(--color-mist, #5b6472);
    cursor: pointer;
    transition: background-color 220ms cubic-bezier(0.22, 1, 0.36, 1);
  }

  .cir-note__close:hover {
    background: rgba(14, 17, 22, 0.05);
    color: var(--color-ink, #0e1116);
  }

  .cir-note__close svg {
    width: 14px;
    height: 14px;
  }
</style>

<template>
  <div class="cir-note" role="status" aria-live="polite">
    <span class="cir-note__ico" aria-hidden="true">
      <svg
        viewBox="0 0 24 24"
        fill="none"
        stroke="currentColor"
        stroke-width="2"
        stroke-linecap="round"
        stroke-linejoin="round"
      >
        <path d="M12 3v3"></path>
        <path d="M12 18v3"></path>
        <path d="M5 12H2"></path>
        <path d="M22 12h-3"></path>
        <path d="m18.36 5.64-2.12 2.12"></path>
        <path d="m7.76 16.24-2.12 2.12"></path>
        <path d="m18.36 18.36-2.12-2.12"></path>
        <path d="m7.76 7.76-2.12-2.12"></path>
        <circle cx="12" cy="12" r="3"></circle>
      </svg>
    </span>
    <div class="cir-note__body">
      <p class="cir-note__t">Reply drafted for Maya Roussel</p>
      <p class="cir-note__d">
        Three lines, tone-matched to your last 90 days of sent messages.
      </p>
    </div>
    <div class="cir-note__act">
      <button class="cir-note__btn cir-note__btn--primary" type="button">
        Send
      </button>
      <button class="cir-note__close" type="button" aria-label="Dismiss">
        <svg
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          stroke-width="2"
          stroke-linecap="round"
          stroke-linejoin="round"
          aria-hidden="true"
        >
          <path d="M18 6 6 18"></path>
          <path d="m6 6 12 12"></path>
        </svg>
      </button>
    </div>
  </div>
</template>
```

</details>

<a id="example-8"></a>

<details>
<summary>Revenue KPI stat card</summary>

```html
<style scoped>
  .cir-stat {
    width: 320px;
    padding: 22px 24px 18px;
    background: var(--color-cloud, #ffffff);
    border: 1px solid var(--color-edge, #e3e8ee);
    border-radius: 28px;
    box-shadow:
      0 1px 1px rgba(14, 17, 22, 0.04),
      0 20px 40px -24px rgba(14, 17, 22, 0.18);
    font-family:
      "Inter",
      system-ui,
      -apple-system,
      sans-serif;
    color: var(--color-ink, #0e1116);
  }

  .cir-stat__head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 12px;
  }

  .cir-stat__label {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-size: 12px;
    font-weight: 500;
    letter-spacing: 0.01em;
    color: var(--color-mist, #5b6472);
  }

  .cir-stat__label svg {
    width: 14px;
    height: 14px;
  }

  .cir-stat__range {
    height: 24px;
    padding: 0 10px;
    display: inline-grid;
    place-items: center;
    background: #f3f6fa;
    border: 1px solid #eef2f6;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 500;
    color: var(--color-mist, #5b6472);
  }

  .cir-stat__value {
    font-family: "Inter Tight", "Inter", system-ui, sans-serif;
    font-weight: 700;
    font-size: 36px;
    line-height: 1;
    letter-spacing: -0.025em;
    font-variant-numeric: tabular-nums;
  }

  .cir-stat__currency {
    font-size: 22px;
    font-weight: 600;
    color: var(--color-mist, #5b6472);
    margin-right: 2px;
  }

  .cir-stat__delta {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    margin-top: 8px;
    font-size: 13px;
    font-weight: 500;
    color: #2bc48a;
  }

  .cir-stat__delta svg {
    width: 12px;
    height: 12px;
  }

  .cir-stat__bar {
    display: flex;
    height: 8px;
    margin-top: 18px;
    border-radius: 999px;
    overflow: hidden;
    background: #f3f6fa;
  }

  .cir-stat__bar > span:nth-child(4) {
    background: repeating-linear-gradient(
      135deg,
      #e3e8ee 0 6px,
      transparent 6px 12px
    );
  }

  .cir-stat__legend {
    display: flex;
    gap: 14px;
    margin-top: 12px;
    font-size: 11.5px;
    color: var(--color-mist, #5b6472);
    font-weight: 500;
  }

  .cir-stat__legend span {
    display: inline-flex;
    align-items: center;
    gap: 6px;
  }

  .cir-stat__legend i {
    width: 8px;
    height: 8px;
    border-radius: 50%;
  }
</style>

<template>
  <article class="cir-stat">
    <header class="cir-stat__head">
      <span class="cir-stat__label">
        <svg
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          stroke-width="2"
          stroke-linecap="round"
          stroke-linejoin="round"
          aria-hidden="true"
        >
          <rect width="20" height="12" x="2" y="6" rx="2"></rect>
          <circle cx="12" cy="12" r="2"></circle>
          <path d="M6 12h.01"></path>
          <path d="M18 12h.01"></path>
        </svg>
        Revenue from chats
      </span>
      <span class="cir-stat__range">7 days</span>
    </header>

    <div class="cir-stat__value">
      <span class="cir-stat__currency">$</span>97,418
    </div>

    <div class="cir-stat__delta">
      <svg
        viewBox="0 0 24 24"
        fill="none"
        stroke="currentColor"
        stroke-width="2"
        stroke-linecap="round"
        stroke-linejoin="round"
        aria-hidden="true"
      >
        <path d="m7 17 5-5 5 5"></path>
        <path d="M7 7h10v10"></path>
      </svg>
      18.2% vs. last week
    </div>

    <div class="cir-stat__bar" aria-hidden="true">
      <span style="flex:46;"></span>
      <span style="flex:28;"></span>
      <span style="flex:14;"></span>
      <span style="flex:12;"></span>
    </div>

    <footer class="cir-stat__legend">
      <span><i style="background:#2e7def;"></i>Messenger</span>
      <span><i style="background:#ff7a3d;"></i>Sales</span>
      <span><i style="background:#2bc48a;"></i>Renewals</span>
    </footer>
  </article>
</template>
```

</details>

<a id="example-9"></a>

<details>
<summary>Sky toggle switch</summary>

```html
<style scoped>
  .cir-toggles {
    display: inline-flex;
    flex-direction: column;
    gap: 18px;
    font-family:
      "Inter",
      system-ui,
      -apple-system,
      sans-serif;
    max-width: 340px;
  }

  .cir-toggle {
    display: grid;
    grid-template-columns: 44px 1fr;
    align-items: start;
    gap: 14px;
    cursor: pointer;
  }

  .cir-toggle input {
    position: absolute;
    opacity: 0;
    pointer-events: none;
  }

  .cir-toggle__track {
    position: relative;
    width: 44px;
    height: 26px;
    border-radius: 999px;
    background: #f3f6fa;
    border: 1px solid var(--color-edge, #e3e8ee);
    transition:
      background-color 220ms cubic-bezier(0.22, 1, 0.36, 1),
      border-color 220ms cubic-bezier(0.22, 1, 0.36, 1);
    margin-top: 2px;
  }

  .cir-toggle__knob {
    position: absolute;
    top: 50%;
    left: 3px;
    width: 18px;
    height: 18px;
    background: var(--color-cloud, #ffffff);
    border-radius: 999px;
    transform: translateY(-50%);
    box-shadow:
      0 1px 1px rgba(14, 17, 22, 0.06),
      0 4px 8px -4px rgba(14, 17, 22, 0.18);
    transition: left 220ms cubic-bezier(0.22, 1, 0.36, 1);
  }

  .cir-toggle input:checked + .cir-toggle__track {
    background: var(--color-ink, #0e1116);
    border-color: var(--color-ink, #0e1116);
  }

  .cir-toggle input:checked + .cir-toggle__track .cir-toggle__knob {
    left: calc(100% - 21px);
  }

  .cir-toggle input:focus-visible + .cir-toggle__track {
    box-shadow: 0 0 0 3px rgba(46, 125, 239, 0.32);
  }

  .cir-toggle__text {
    display: flex;
    flex-direction: column;
    gap: 3px;
  }

  .cir-toggle__t {
    font-size: 14px;
    font-weight: 600;
    color: var(--color-ink, #0e1116);
    letter-spacing: -0.01em;
  }

  .cir-toggle__d {
    font-size: 12.5px;
    line-height: 1.45;
    color: var(--color-mist, #5b6472);
  }
</style>

<template>
  <div class="cir-toggles">
    <label class="cir-toggle">
      <input type="checkbox" checked="" />
      <span class="cir-toggle__track">
        <span class="cir-toggle__knob"></span>
      </span>
      <span class="cir-toggle__text">
        <span class="cir-toggle__t">Auto-draft replies</span>
        <span class="cir-toggle__d"
          >Suggested in two seconds when the queue passes five threads.</span
        >
      </span>
    </label>
    <label class="cir-toggle">
      <input type="checkbox" />
      <span class="cir-toggle__track">
        <span class="cir-toggle__knob"></span>
      </span>
      <span class="cir-toggle__text">
        <span class="cir-toggle__t">Quiet hours</span>
        <span class="cir-toggle__d"
          >Pause notifications between 8pm and 7am, local time.</span
        >
      </span>
    </label>
  </div>
</template>
```

</details>

<a id="example-10"></a>

<details>
<summary>Squircle ink checkbox</summary>

```html
<style scoped>
  @import url("s://fonts.googleapis.com/css2?family=Inter:wght@400;500&display=swap");

  .cir-checks {
    display: inline-flex;
    flex-direction: column;
    gap: 14px;
    font-family:
      "Inter",
      system-ui,
      -apple-system,
      sans-serif;
  }

  .cir-check {
    display: inline-flex;
    align-items: center;
    gap: 12px;
    cursor: pointer;
    font-size: 15px;
    color: var(--color-ink, #0e1116);
  }

  .cir-check input[type="checkbox"] {
    position: absolute;
    opacity: 0;
    pointer-events: none;
  }

  .cir-check__box {
    position: relative;
    display: inline-grid;
    place-items: center;
    width: 20px;
    height: 20px;
    border: 1.5px solid var(--color-edge, #e3e8ee);
    border-radius: 8px;
    background: var(--color-cloud, #ffffff);
    transition:
      background-color 220ms cubic-bezier(0.22, 1, 0.36, 1),
      border-color 220ms cubic-bezier(0.22, 1, 0.36, 1);
  }

  .cir-check__box::after {
    content: "";
    width: 11px;
    height: 11px;
    background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23ffffff' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'><polyline points='20 6 9 17 4 12'/></svg>");
    background-size: contain;
    background-repeat: no-repeat;
    opacity: 0;
    transform: scale(0.6);
    transition:
      opacity 180ms cubic-bezier(0.22, 1, 0.36, 1),
      transform 220ms cubic-bezier(0.22, 1, 0.36, 1);
  }

  .cir-check input:checked + .cir-check__box {
    background: var(--color-ink, #0e1116);
    border-color: var(--color-ink, #0e1116);
  }

  .cir-check input:checked + .cir-check__box::after {
    opacity: 1;
    transform: scale(1);
  }

  .cir-check input:focus-visible + .cir-check__box {
    box-shadow: 0 0 0 3px rgba(46, 125, 239, 0.32);
  }

  .cir-check__label {
    line-height: 1.2;
  }
</style>

<template>
  <div class="cir-checks">
    <label class="cir-check">
      <input type="checkbox" checked="" />
      <span class="cir-check__box" aria-hidden="true"></span>
      <span class="cir-check__label">Daily summary email</span>
    </label>
    <label class="cir-check">
      <input type="checkbox" checked="" />
      <span class="cir-check__box" aria-hidden="true"></span>
      <span class="cir-check__label">Weekly performance digest</span>
    </label>
    <label class="cir-check">
      <input type="checkbox" />
      <span class="cir-check__box" aria-hidden="true"></span>
      <span class="cir-check__label">Product release notes</span>
    </label>
  </div>
</template>
```

</details>

<a id="example-11"></a>

<details>
<summary>Tri-color sky pulse loader</summary>

```html
<style scoped>
  @import url("s://fonts.googleapis.com/css2?family=Inter:wght@500&display=swap");

  .cir-load {
    display: inline-flex;
    align-items: center;
    gap: 12px;
    padding: 10px 18px 10px 14px;
    background: var(--color-cloud, #ffffff);
    border: 1px solid var(--color-edge, #e3e8ee);
    border-radius: 999px;
    box-shadow:
      0 1px 1px rgba(14, 17, 22, 0.04),
      0 18px 36px -24px rgba(14, 17, 22, 0.18);
    font-family:
      "Inter",
      system-ui,
      -apple-system,
      sans-serif;
    font-size: 13.5px;
    font-weight: 500;
    color: var(--color-ink, #0e1116);
  }

  .cir-load__dots {
    display: inline-flex;
    align-items: center;
    gap: 6px;
  }

  .cir-load__dots i {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: var(--color-signal, #2e7def);
    animation: cir-load-pulse 1.2s cubic-bezier(0.22, 1, 0.36, 1) infinite;
  }

  .cir-load__dots i:nth-child(2) {
    background: var(--color-citrus, #ff7a3d);
    animation-delay: 0.16s;
  }

  .cir-load__dots i:nth-child(3) {
    background: var(--color-meadow, #2bc48a);
    animation-delay: 0.32s;
  }

  .cir-load__text {
    letter-spacing: -0.005em;
  }

  @keyframes cir-load-pulse {
    0%,
    80%,
    100% {
      transform: scale(0.6);
      opacity: 0.4;
    }
    40% {
      transform: scale(1);
      opacity: 1;
    }
  }
</style>

<template>
  <div class="cir-load" role="status" aria-live="polite">
    <span class="cir-load__dots" aria-hidden="true">
      <i></i>
      <i></i>
      <i></i>
    </span>
    <span class="cir-load__text">Drafting your reply</span>
  </div>
</template>
```

</details>

<a id="example-12"></a>

<details>
<summary>Vertical icon rail sidebar</summary>

```html
<style scoped>
  .cir-rail {
    display: inline-flex;
    flex-direction: column;
    align-items: center;
    gap: 6px;
    padding: 10px;
    background: var(--color-cloud, #ffffff);
    border: 1px solid var(--color-edge, #e3e8ee);
    border-radius: 999px;
    box-shadow:
      0 1px 1px rgba(14, 17, 22, 0.04),
      0 20px 40px -24px rgba(14, 17, 22, 0.22);
  }

  .cir-rail__b {
    position: relative;
    display: inline-grid;
    place-items: center;
    width: 44px;
    height: 44px;
    border: 0;
    border-radius: 999px;
    background: transparent;
    color: var(--color-mist, #5b6472);
    cursor: pointer;
    transition:
      background-color 220ms cubic-bezier(0.22, 1, 0.36, 1),
      color 220ms cubic-bezier(0.22, 1, 0.36, 1);
  }

  .cir-rail__b svg {
    width: 20px;
    height: 20px;
  }

  .cir-rail__b:hover {
    background: #f3f6fa;
    color: var(--color-ink, #0e1116);
  }

  .cir-rail__b--active {
    background: var(--color-ink, #0e1116);
    color: var(--color-cloud, #ffffff);
  }

  .cir-rail__b--active:hover {
    background: #1a1f28;
    color: var(--color-cloud, #ffffff);
  }

  .cir-rail__b--brand {
    background: var(--color-ink, #0e1116);
    color: var(--color-cloud, #ffffff);
  }

  .cir-rail__b--brand:hover {
    background: #1a1f28;
    color: var(--color-cloud, #ffffff);
  }

  .cir-rail__b:focus-visible {
    outline: none;
    box-shadow: 0 0 0 3px rgba(46, 125, 239, 0.32);
  }

  .cir-rail__badge {
    position: absolute;
    top: 4px;
    right: 2px;
    min-width: 18px;
    height: 18px;
    padding: 0 5px;
    display: inline-grid;
    place-items: center;
    background: var(--color-citrus, #ff7a3d);
    color: var(--color-cloud, #ffffff);
    border: 2px solid var(--color-cloud, #ffffff);
    border-radius: 999px;
    font-family: "Inter", system-ui, sans-serif;
    font-size: 10px;
    font-weight: 600;
    font-variant-numeric: tabular-nums;
    line-height: 1;
  }

  .cir-rail__sep {
    width: 24px;
    height: 1px;
    background: var(--color-edge, #e3e8ee);
    margin: 4px 0;
  }
</style>

<template>
  <nav class="cir-rail" aria-label="Workspace">
    <button
      class="cir-rail__b cir-rail__b--brand"
      type="button"
      aria-label="Home"
    >
      <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
        <path d="M12 3 3 10v10a1 1 0 0 0 1 1h5v-6h6v6h5a1 1 0 0 0 1-1V10z"></path>
      </svg>
    </button>

    <span class="cir-rail__sep" aria-hidden="true"></span>

    <button
      class="cir-rail__b cir-rail__b--active"
      type="button"
      aria-current="page"
      aria-label="Inbox"
    >
      <svg
        viewBox="0 0 24 24"
        fill="none"
        stroke="currentColor"
        stroke-width="2"
        stroke-linecap="round"
        stroke-linejoin="round"
        aria-hidden="true"
      >
        <polyline points="22 12 16 12 14 15 10 15 8 12 2 12"></polyline>
        <path
          d="M5.45 5.11 2 12v6a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-6l-3.45-6.89A2 2 0 0 0 16.76 4H7.24a2 2 0 0 0-1.79 1.11z"
        ></path>
      </svg>
      <span class="cir-rail__badge">28</span>
    </button>

    <button class="cir-rail__b" type="button" aria-label="Threads">
      <svg
        viewBox="0 0 24 24"
        fill="none"
        stroke="currentColor"
        stroke-width="2"
        stroke-linecap="round"
        stroke-linejoin="round"
        aria-hidden="true"
      >
        <path
          d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"
        ></path>
      </svg>
    </button>

    <button class="cir-rail__b" type="button" aria-label="Contacts">
      <svg
        viewBox="0 0 24 24"
        fill="none"
        stroke="currentColor"
        stroke-width="2"
        stroke-linecap="round"
        stroke-linejoin="round"
        aria-hidden="true"
      >
        <path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"></path>
        <circle cx="12" cy="7" r="4"></circle>
      </svg>
    </button>

    <button class="cir-rail__b" type="button" aria-label="Pipelines">
      <svg
        viewBox="0 0 24 24"
        fill="none"
        stroke="currentColor"
        stroke-width="2"
        stroke-linecap="round"
        stroke-linejoin="round"
        aria-hidden="true"
      >
        <line x1="6" y1="3" x2="6" y2="15"></line>
        <circle cx="18" cy="6" r="3"></circle>
        <circle cx="6" cy="18" r="3"></circle>
        <path d="M18 9a9 9 0 0 1-9 9"></path>
      </svg>
    </button>

    <button class="cir-rail__b" type="button" aria-label="Reports">
      <svg
        viewBox="0 0 24 24"
        fill="none"
        stroke="currentColor"
        stroke-width="2"
        stroke-linecap="round"
        stroke-linejoin="round"
        aria-hidden="true"
      >
        <path d="M21.21 15.89A10 10 0 1 1 8 2.83"></path>
        <path d="M22 12A10 10 0 0 0 12 2v10z"></path>
      </svg>
    </button>

    <span class="cir-rail__sep" aria-hidden="true"></span>

    <button class="cir-rail__b" type="button" aria-label="Settings">
      <svg
        viewBox="0 0 24 24"
        fill="none"
        stroke="currentColor"
        stroke-width="2"
        stroke-linecap="round"
        stroke-linejoin="round"
        aria-hidden="true"
      >
        <circle cx="12" cy="12" r="3"></circle>
        <path
          d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09a1.65 1.65 0 0 0-1-1.51 1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09a1.65 1.65 0 0 0 1.51-1 1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33h.01a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51h.01a1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82v.01a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"
        ></path>
      </svg>
    </button>
  </nav>
</template>
```

</details>
