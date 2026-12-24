---
title: UI Templates - Multiple Choice
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 15:22:07Z
---

# UI Templates - Multiple Choice

13 complete examples. Use the index to jump to a design, then expand its source. Each example retains its code and comments.

## Example index

| Example | Example | Example |
|---|---|---|
| [Free Basic Premium (gold)](#example-1) | [Free Basic Premium (neon)](#example-2) | [Free Basic Premium gold cards](#example-3) |
| [MCQ interactive](#example-4) | [Radio - horizontal](#example-5) | [Silver Gold Platinum - horizontal](#example-6) |
| [autodrop](#example-7) | [colored icons](#example-8) | [colored two choice](#example-9) |
| [electric power lines](#example-10) | [elegant simple](#example-11) | [hr card choice](#example-12) |
| [mc neon](#example-13) |  |  |

## Complete examples

<a id="example-1"></a>

<details>
<summary>Free Basic Premium (gold)</summary>

```html
<style scoped>
  .radio-container {
    --main-color: #f7e479;
    --main-color-opacity: #f7e4791c;

    /* change this according inputs count */
    --total-radio: 3;

    display: flex;
    flex-direction: column;
    position: relative;
    padding-left: 0.5rem;
  }
  .radio-container input {
    cursor: pointer;
    appearance: none;
  }
  .radio-container .glider-container {
    position: absolute;
    left: 0;
    top: 0;
    bottom: 0;
    background: linear-gradient(
      0deg,
      rgba(0, 0, 0, 0) 0%,
      rgba(27, 27, 27, 1) 50%,
      rgba(0, 0, 0, 0) 100%
    );
    width: 1px;
  }
  .radio-container .glider-container .glider {
    position: relative;
    height: calc(100% / var(--total-radio));
    width: 100%;
    background: linear-gradient(
      0deg,
      rgba(0, 0, 0, 0) 0%,
      var(--main-color) 50%,
      rgba(0, 0, 0, 0) 100%
    );
    transition: transform 0.5s cubic-bezier(0.37, 1.95, 0.66, 0.56);
  }
  .radio-container .glider-container .glider::before {
    content: "";
    position: absolute;
    height: 60%;
    width: 300%;
    top: 50%;
    transform: translateY(-50%);
    background: var(--main-color);
    filter: blur(10px);
  }
  .radio-container .glider-container .glider::after {
    content: "";
    position: absolute;
    left: 0;
    height: 100%;
    width: 150px;
    background: linear-gradient(
      90deg,
      var(--main-color-opacity) 0%,
      rgba(0, 0, 0, 0) 100%
    );
  }
  .radio-container label {
    cursor: pointer;
    padding: 1rem;
    position: relative;
    color: grey;
    transition: all 0.3s ease-in-out;
  }

  .radio-container input:checked + label {
    color: var(--main-color);
  }

  .radio-container input:nth-of-type(1):checked ~ .glider-container .glider {
    transform: translateY(0);
  }

  .radio-container input:nth-of-type(2):checked ~ .glider-container .glider {
    transform: translateY(100%);
  }

  .radio-container input:nth-of-type(3):checked ~ .glider-container .glider {
    transform: translateY(200%);
  }

  .radio-container input:nth-of-type(4):checked ~ .glider-container .glider {
    transform: translateY(300%);
  }

  .radio-container input:nth-of-type(5):checked ~ .glider-container .glider {
    transform: translateY(400%);
  }

  .radio-container input:nth-of-type(6):checked ~ .glider-container .glider {
    transform: translateY(500%);
  }

  .radio-container input:nth-of-type(7):checked ~ .glider-container .glider {
    transform: translateY(600%);
  }

  .radio-container input:nth-of-type(8):checked ~ .glider-container .glider {
    transform: translateY(700%);
  }

  .radio-container input:nth-of-type(9):checked ~ .glider-container .glider {
    transform: translateY(800%);
  }

  .radio-container input:nth-of-type(10):checked ~ .glider-container .glider {
    transform: translateY(900%);
  }
</style>

<template>
  <div class="radio-container">
    <input checked="" id="radio-free" name="radio" type="radio" />
    <label for="radio-free">Free</label>
    <input id="radio-basic" name="radio" type="radio" />
    <label for="radio-basic">Basic</label>
    <input id="radio-premium" name="radio" type="radio" />
    <label for="radio-premium">Premium</label>

    <div class="glider-container">
      <div class="glider"></div>
    </div>
  </div>
</template>
```

</details>

<a id="example-2"></a>

<details>
<summary>Free Basic Premium (neon)</summary>

```html
<style scoped>
  .radio-container {
    --main-color: #9f3dff;
    --main-color-opacity: #9f3dff1c;

    /* change this according inputs count */
    --total-radio: 3;

    display: flex;
    flex-direction: column;
    position: relative;
    padding-left: 0.5rem;
  }
  .radio-container input {
    cursor: pointer;
    appearance: none;
  }
  .radio-container .glider-container {
    position: absolute;
    left: 0;
    top: 0;
    bottom: 0;
    background: linear-gradient(
      0deg,
      rgba(0, 0, 0, 0) 0%,
      rgba(27, 27, 27, 1) 50%,
      rgba(0, 0, 0, 0) 100%
    );
    width: 1px;
  }
  .radio-container .glider-container .glider {
    position: relative;
    height: calc(100% / var(--total-radio));
    width: 100%;
    background: linear-gradient(
      0deg,
      rgba(0, 0, 0, 0) 0%,
      var(--main-color) 50%,
      rgba(0, 0, 0, 0) 100%
    );
    transition: transform 0.5s cubic-bezier(0.37, 1.95, 0.66, 0.56);
  }
  .radio-container .glider-container .glider::before {
    content: "";
    position: absolute;
    height: 60%;
    width: 300%;
    top: 50%;
    transform: translateY(-50%);
    background: var(--main-color);
    filter: blur(10px);
  }
  .radio-container .glider-container .glider::after {
    content: "";
    position: absolute;
    left: 0;
    height: 100%;
    width: 150px;
    background: linear-gradient(
      90deg,
      var(--main-color-opacity) 0%,
      rgba(0, 0, 0, 0) 100%
    );
  }
  .radio-container label {
    cursor: pointer;
    padding: 1rem;
    position: relative;
    color: grey;
    transition: all 0.3s ease-in-out;
  }

  .radio-container input:checked + label {
    color: var(--main-color);
  }

  .radio-container input:nth-of-type(1):checked ~ .glider-container .glider {
    transform: translateY(0);
  }

  .radio-container input:nth-of-type(2):checked ~ .glider-container .glider {
    transform: translateY(100%);
  }

  .radio-container input:nth-of-type(3):checked ~ .glider-container .glider {
    transform: translateY(200%);
  }

  .radio-container input:nth-of-type(4):checked ~ .glider-container .glider {
    transform: translateY(300%);
  }

  .radio-container input:nth-of-type(5):checked ~ .glider-container .glider {
    transform: translateY(400%);
  }

  .radio-container input:nth-of-type(6):checked ~ .glider-container .glider {
    transform: translateY(500%);
  }

  .radio-container input:nth-of-type(7):checked ~ .glider-container .glider {
    transform: translateY(600%);
  }

  .radio-container input:nth-of-type(8):checked ~ .glider-container .glider {
    transform: translateY(700%);
  }

  .radio-container input:nth-of-type(9):checked ~ .glider-container .glider {
    transform: translateY(800%);
  }

  .radio-container input:nth-of-type(10):checked ~ .glider-container .glider {
    transform: translateY(900%);
  }
</style>

<template>
  <div class="radio-container">
    <input checked="" id="radio-Home" name="radio" type="radio" />
    <label for="radio-Home">Home</label>
    <input id="radio-Works" name="radio" type="radio" />
    <label for="radio-Works">Works</label>
    <input id="radio-Models" name="radio" type="radio" />
    <label for="radio-Models">Models</label>

    <div class="glider-container">
      <div class="glider"></div>
    </div>
  </div>
</template>
```

</details>

<a id="example-3"></a>

<details>
<summary>Free Basic Premium gold cards</summary>

```html
<style scoped>
  .gl-radio-group {
    display: flex;
    flex-direction: column;
    gap: 0.65rem;
    font-family: -apple-system, "Segoe UI", system-ui, sans-serif;
  }

  .gl-radio {
    display: flex;
    align-items: center;
    gap: 0.9rem;
    padding: 0.85rem 1rem;
    background: rgba(255, 255, 255, 0.04);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 13px;
    cursor: pointer;
    transition:
      background 0.25s ease,
      border-color 0.25s ease,
      transform 0.35s cubic-bezier(0.34, 1.56, 0.64, 1),
      box-shadow 0.25s ease;
    position: relative;
    overflow: hidden;
  }

  .gl-radio::before {
    content: "";
    position: absolute;
    inset: 0;
    background: linear-gradient(135deg, rgba(200, 240, 96, 0.05), transparent);
    opacity: 0;
    transition: opacity 0.3s ease;
  }

  .gl-radio:hover {
    background: rgba(255, 255, 255, 0.07);
    border-color: rgba(255, 255, 255, 0.14);
    transform: translateX(3px);
  }

  .gl-radio__input {
    position: absolute;
    opacity: 0;
    width: 0;
    height: 0;
    pointer-events: none;
  }

  /* Checked state — card */
  .gl-radio__input:checked ~ .gl-radio__circle,
  .gl-radio:has(.gl-radio__input:checked) {
    /* handled below */
  }

  .gl-radio:has(.gl-radio__input:checked) {
    background: rgba(200, 240, 96, 0.06);
    border-color: rgba(200, 240, 96, 0.35);
    box-shadow:
      0 0 0 1px rgba(200, 240, 96, 0.15),
      inset 0 1px 0 rgba(200, 240, 96, 0.08);
    transform: translateX(3px);
  }

  .gl-radio:has(.gl-radio__input:checked)::before {
    opacity: 1;
  }

  /* Outer ring */
  .gl-radio__circle {
    width: 20px;
    height: 20px;
    min-width: 20px;
    border-radius: 50%;
    border: 2px solid rgba(255, 255, 255, 0.15);
    background: rgba(255, 255, 255, 0.04);
    display: flex;
    align-items: center;
    justify-content: center;
    transition:
      border-color 0.25s ease,
      background 0.25s ease,
      box-shadow 0.25s ease;
  }

  .gl-radio__circle::after {
    content: "";
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #c8f060;
    transform: scale(0);
    transition: transform 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
    box-shadow: 0 0 8px rgba(200, 240, 96, 0.6);
  }

  .gl-radio__input:checked ~ .gl-radio__circle {
    border-color: rgba(200, 240, 96, 0.6);
    background: rgba(200, 240, 96, 0.08);
    box-shadow: 0 0 0 3px rgba(200, 240, 96, 0.1);
  }

  .gl-radio__input:checked ~ .gl-radio__circle::after {
    transform: scale(1);
  }

  .gl-radio__content {
    display: flex;
    flex-direction: column;
    gap: 0.15rem;
  }

  .gl-radio__title {
    font-size: 0.875rem;
    font-weight: 600;
    color: rgba(255, 255, 255, 0.6);
    transition: color 0.25s ease;
    line-height: 1;
  }

  .gl-radio__desc {
    font-size: 0.72rem;
    color: rgba(255, 255, 255, 0.25);
    font-weight: 300;
    line-height: 1;
  }

  .gl-radio:has(.gl-radio__input:checked) .gl-radio__title {
    color: rgba(255, 255, 255, 0.92);
  }

  .gl-radio:has(.gl-radio__input:checked) .gl-radio__desc {
    color: rgba(200, 240, 96, 0.6);
  }
</style>

<template>
  <div class="gl-radio-group" role="radiogroup">
    <label class="gl-radio">
      <input class="gl-radio__input" type="radio" name="plan" value="free" />
      <span class="gl-radio__circle"></span>
      <span class="gl-radio__content">
        <span class="gl-radio__title">Free</span>
        <span class="gl-radio__desc">Up to 3 projects</span>
      </span>
    </label>

    <label class="gl-radio">
      <input
        class="gl-radio__input"
        type="radio"
        name="plan"
        value="pro"
        checked=""
      />
      <span class="gl-radio__circle"></span>
      <span class="gl-radio__content">
        <span class="gl-radio__title">Pro</span>
        <span class="gl-radio__desc">Unlimited projects</span>
      </span>
    </label>

    <label class="gl-radio">
      <input class="gl-radio__input" type="radio" name="plan" value="team" />
      <span class="gl-radio__circle"></span>
      <span class="gl-radio__content">
        <span class="gl-radio__title">Team</span>
        <span class="gl-radio__desc">Collaborative workspace</span>
      </span>
    </label>
  </div>
</template>
```

</details>

<a id="example-4"></a>

<details>
<summary>MCQ interactive</summary>

```html
<style scoped>
  .main-container {
    padding: 30px;
    display: flex;
    justify-content: center;
    align-items: center;
  }

  .quiz-card {
    width: 480px; /* 75% of 640px */
    background: white;
    border: 3.5px solid #2d3436;
    box-shadow: 15px 15px 0px rgba(0, 0, 0, 0.1);
    font-family: "Segoe UI", sans-serif;
    overflow: hidden;
  }

  .card-header {
    background-color: #2d3436;
    padding: 15px 22px;
    font-size: 18px;
    font-weight: 900;
    color: #95afc0;
    letter-spacing: 1.5px;
  }

  .question-number {
    color: #a55eea;
  }

  .question-body {
    min-height: 135px; /* Scaled height */
    padding: 22px;
    font-size: 18px;
    color: #2d3436;
    border-bottom: 3.5px solid #2d3436;
  }

  /* Options Styling */
  .option {
    display: flex;
    height: 60px; /* Scaled from 80px */
    border-bottom: 3.5px solid #2d3436;
    align-items: center;
    cursor: pointer;
    background-color: white;
    transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
    outline: none;
  }

  .option:last-child {
    border-bottom: none;
  }

  .label {
    background-color: #a55eea;
    color: white;
    width: 82px; /* Scaled from 110px */
    height: 100%;
    display: flex;
    align-items: center;
    padding-left: 20px;
    font-size: 22px;
    font-weight: bold;
    clip-path: polygon(0 0, 100% 0, 75% 100%, 0% 100%);
    transition: width 0.3s ease;
  }

  .option-text {
    flex: 1;
    padding-left: 15px;
    font-size: 16px;
    font-weight: 600;
    color: #2d3436;
  }

  /* --- INTERACTION: 75% Scale Expansion --- */

  .option:hover,
  .option:focus {
    height: 90px; /* Expanded height at 75% scale */
    background-color: #fcfcfc;
  }

  .option:focus .label,
  .option:hover .label {
    width: 105px;
    background-color: #8e44ad;
  }

  .option:focus .option-text,
  .option:hover .option-text {
    font-size: 18px;
  }
</style>

<template>
  <div class="main-container">
    <div class="quiz-card">
      <div class="card-header">
        QUESTION <span class="question-number">01</span>
      </div>

      <div class="question-body">
        <p class="question-text">Which property creates this slant?</p>
      </div>

      <div class="options-container">
        <div class="option" tabindex="0">
          <span class="label">A</span>
          <div class="option-text">Clip-path</div>
        </div>
        <div class="option" tabindex="0">
          <span class="label">B</span>
          <div class="option-text">SkewX</div>
        </div>
        <div class="option" tabindex="0">
          <span class="label">C</span>
          <div class="option-text">Flexbox</div>
        </div>
        <div class="option" tabindex="0">
          <span class="label">D</span>
          <div class="option-text">Grid</div>
        </div>
      </div>
    </div>
  </div>
</template>
```

</details>

<a id="example-5"></a>

<details>
<summary>Radio - horizontal</summary>

```html
<style scoped>
  .tabs {
    display: flex;
    position: relative;
    background-color: #fff;
    box-shadow: 0 0 1px 0 rgba(24, 94, 224, 0.15), 0 6px 12px 0 rgba(24, 94, 224, 0.15);
    padding: 0.75rem;
    border-radius: 99px;
  }

  .tabs * {
    z-index: 2;
  }

  .container input[type="radio"] {
    display: none;
  }

  .tab {
    display: flex;
    align-items: center;
    justify-content: center;
    height: 30px;
    width: 50px;
    font-size: .8rem;
    color: black;
    font-weight: 500;
    border-radius: 99px;
    cursor: pointer;
    transition: color 0.15s ease-in;
  }

  .notification {
    display: flex;
    align-items: center;
    justify-content: center;
    width: .8rem;
    height: .8rem;
    position: absolute;
    top: 10px;
    left: 30%;
    font-size: 10px;
    margin-left: 0.75rem;
    border-radius: 50%;
    margin: 0px;
    background-color: #e6eef9;
    transition: 0.15s ease-in;
  }

  .container input[type="radio"]:checked + label {
    color: #185ee0;
  }

  .container input[type="radio"]:checked + label > .notification {
    background-color: #185ee0;
    color: #fff;
    margin: 0px;
  }

  .container input[id="radio-1"]:checked ~ .glider {
    transform: translateX(0);
  }

  .container input[id="radio-2"]:checked ~ .glider {
    transform: translateX(100%);
  }

  .container input[id="radio-3"]:checked ~ .glider {
    transform: translateX(200%);
  }

  .glider {
    position: absolute;
    display: flex;
    height: 30px;
    width: 50px;
    background-color: #e6eef9;
    z-index: 1;
    border-radius: 99px;
    transition: 0.25s ease-out;
  }

  @media (max-width: 700px) {

    .tabs {
      transform: scale(0.6);
    }
  }
</style>

<template>
  <div class="container">
  	<div class="tabs">
  		<input type="radio" id="radio-1" name="tabs" checked="">
  		<label class="tab" for="radio-1">Hello<span class="notification">2</span></label>
  		<input type="radio" id="radio-2" name="tabs">
  		<label class="tab" for="radio-2">UI</label>
  		<input type="radio" id="radio-3" name="tabs">
  		<label class="tab" for="radio-3">World</label>
  		<span class="glider"></span>
  	</div>
  </div>
</template>
```

</details>

<a id="example-6"></a>

<details>
<summary>Silver Gold Platinum - horizontal</summary>

```html
<style scoped>
  .glass-radio-group {
    --bg: rgba(255, 255, 255, 0.06);
    --text: #e5e5e5;

    display: flex;
    position: relative;
    background: var(--bg);
    border-radius: 1rem;
    backdrop-filter: blur(12px);
    box-shadow:
      inset 1px 1px 4px rgba(255, 255, 255, 0.2),
      inset -1px -1px 6px rgba(0, 0, 0, 0.3),
      0 4px 12px rgba(0, 0, 0, 0.15);
    overflow: hidden;
    width: fit-content;
  }

  .glass-radio-group input {
    display: none;
  }

  .glass-radio-group label {
    flex: 1;
    display: flex;
    align-items: center;
    justify-content: center;
    min-width: 80px;
    font-size: 14px;
    padding: 0.8rem 1.6rem;
    cursor: pointer;
    font-weight: 600;
    letter-spacing: 0.3px;
    color: var(--text);
    position: relative;
    z-index: 2;
    transition: color 0.3s ease-in-out;
  }

  .glass-radio-group label:hover {
    color: white;
  }

  .glass-radio-group input:checked + label {
    color: #fff;
  }

  .glass-glider {
    position: absolute;
    top: 0;
    bottom: 0;
    width: calc(100% / 3);
    border-radius: 1rem;
    z-index: 1;
    transition:
      transform 0.5s cubic-bezier(0.37, 1.95, 0.66, 0.56),
      background 0.4s ease-in-out,
      box-shadow 0.4s ease-in-out;
  }

  /* Silver */
  #glass-silver:checked ~ .glass-glider {
    transform: translateX(0%);
    background: linear-gradient(135deg, #c0c0c055, #e0e0e0);
    box-shadow:
      0 0 18px rgba(192, 192, 192, 0.5),
      0 0 10px rgba(255, 255, 255, 0.4) inset;
  }

  /* Gold */
  #glass-gold:checked ~ .glass-glider {
    transform: translateX(100%);
    background: linear-gradient(135deg, #ffd70055, #ffcc00);
    box-shadow:
      0 0 18px rgba(255, 215, 0, 0.5),
      0 0 10px rgba(255, 235, 150, 0.4) inset;
  }

  /* Platinum */
  #glass-platinum:checked ~ .glass-glider {
    transform: translateX(200%);
    background: linear-gradient(135deg, #d0e7ff55, #a0d8ff);
    box-shadow:
      0 0 18px rgba(160, 216, 255, 0.5),
      0 0 10px rgba(200, 240, 255, 0.4) inset;
  }
</style>

<template>
  <div class="glass-radio-group">
    <input type="radio" name="plan" id="glass-silver" checked="" />
    <label for="glass-silver">Silver</label>

    <input type="radio" name="plan" id="glass-gold" />
    <label for="glass-gold">Gold</label>

    <input type="radio" name="plan" id="glass-platinum" />
    <label for="glass-platinum">Platinum</label>

    <div class="glass-glider"></div>
  </div>
</template>
```

</details>

<a id="example-7"></a>

<details>
<summary>autodrop</summary>

```html
<style scoped>
  .select {
    width: fit-content;
    cursor: pointer;
    position: relative;
    transition: 300ms;
    color: white;
    overflow: hidden;
  }

  .selected {
    background-color: #2a2f3b;
    padding: 5px;
    margin-bottom: 3px;
    border-radius: 5px;
    position: relative;
    z-index: 100000;
    font-size: 15px;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }

  .arrow {
    position: relative;
    right: 0px;
    height: 10px;
    transform: rotate(-90deg);
    width: 25px;
    fill: white;
    z-index: 100000;
    transition: 300ms;
  }

  .options {
    display: flex;
    flex-direction: column;
    border-radius: 5px;
    padding: 5px;
    background-color: #2a2f3b;
    position: relative;
    top: -100px;
    opacity: 0;
    transition: 300ms;
  }

  .select:hover > .options {
    opacity: 1;
    top: 0;
  }

  .select:hover > .selected .arrow {
    transform: rotate(0deg);
  }

  .option {
    border-radius: 5px;
    padding: 5px;
    transition: 300ms;
    background-color: #2a2f3b;
    width: 150px;
    font-size: 15px;
  }
  .option:hover {
    background-color: #323741;
  }

  .options input[type="radio"] {
    display: none;
  }

  .options label {
    display: inline-block;
  }
  .options label::before {
    content: attr(data-txt);
  }

  .options input[type="radio"]:checked + label {
    display: none;
  }

  .options input[type="radio"]#all:checked + label {
    display: none;
  }

  .select:has(.options input[type="radio"]#all:checked) .selected::before {
    content: attr(data-default);
  }
  .select:has(.options input[type="radio"]#option-1:checked) .selected::before {
    content: attr(data-one);
  }
  .select:has(.options input[type="radio"]#option-2:checked) .selected::before {
    content: attr(data-two);
  }
  .select:has(.options input[type="radio"]#option-3:checked) .selected::before {
    content: attr(data-three);
  }
</style>

<template>
  <div class="select">
    <div
      class="selected"
      data-default="All"
      data-one="option-1"
      data-two="option-2"
      data-three="option-3"
    >
      <svg
        xmlns="http://www.w3.org/2000/svg"
        height="1em"
        viewBox="0 0 512 512"
        class="arrow"
      >
        <path
          d="M233.4 406.6c12.5 12.5 32.8 12.5 45.3 0l192-192c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0L256 338.7 86.6 169.4c-12.5-12.5-32.8-12.5-45.3 0s-12.5 32.8 0 45.3l192 192z"
        ></path>
      </svg>
    </div>
    <div class="options">
      <div title="all">
        <input id="all" name="option" type="radio" checked="" />
        <label class="option" for="all" data-txt="All"></label>
      </div>
      <div title="option-1">
        <input id="option-1" name="option" type="radio" />
        <label class="option" for="option-1" data-txt="option-1"></label>
      </div>
      <div title="option-2">
        <input id="option-2" name="option" type="radio" />
        <label class="option" for="option-2" data-txt="option-2"></label>
      </div>
      <div title="option-3">
        <input id="option-3" name="option" type="radio" />
        <label class="option" for="option-3" data-txt="option-3"></label>
      </div>
    </div>
  </div>
</template>
```

</details>

<a id="example-8"></a>

<details>
<summary>colored icons</summary>

```html
<style scoped>
  .radio-input input {
    display: none;
  }

  .radio-input {
    --container_height: 300px;
    position: relative;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: space-between;
    border-radius: 10px;
    padding: 10px;
    gap: var(--padding);
    background-color: #fff;
    color: #000000;
    height: var(--container_height);
    overflow: hidden;
    border: 1px solid rgba(53, 52, 52, 0.226);
  }

  .radio-input label {
    width: 100%;
    cursor: pointer;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    gap: 4px;
    z-index: 1;
    font-weight: 600;
    font-size: 14px;
    height: 100%;
  }
  .radio-input label svg {
    width: 30px;
    height: 30px;
  }

  .selection {
    display: none;
    position: absolute;
    height: calc(var(--container_height) / 3 - 12px);
    z-index: 0;
    inset: 6px;
    border-radius: 10px;
    transition: 0.15s ease;
  }

  .radio-input label:has(input:checked) {
    color: #fff;
  }

  .radio-input label:has(input:checked) ~ .selection {
    display: inline-block;
  }
  .radio-input label:has(input:checked) svg {
    stroke: white;
    stroke-width: 10px;
  }

  .radio-input label:nth-child(1):has(input:checked) ~ .selection {
    transform: translateY(calc(var(--container_height) * 0 / 3));
    background-color: #000000;
  }

  .radio-input label:nth-child(2):has(input:checked) ~ .selection {
    transform: translateY(calc(var(--container_height) * 1 / 3));
    background-color: #1f9cf1;
  }

  .radio-input label:nth-child(3):has(input:checked) ~ .selection {
    transform: translateY(calc(var(--container_height) * 2 / 3));
    background-color: #ff9801;
  }
</style>

<template>
  <div class="radio-input">
    <label>
      <input
        value="value-1"
        checked=""
        name="value-radio"
        id="value-1"
        type="radio"
      />
      <svg
        xmlns="http://www.w3.org/2000/svg"
        preserveAspectRatio="xMidYMid"
        viewBox="0 0 256 256"
      >
        <defs>
          <linearGradient x1="37%" y1="51%" x2="178.1%" y2="41.9%" id="a">
            <stop stop-color="#FC801D" offset="9%"></stop>
            <stop stop-color="#B07F61" offset="23%"></stop>
            <stop stop-color="#577DB3" offset="41%"></stop>
            <stop stop-color="#1E7CE6" offset="53%"></stop>
            <stop stop-color="#087CFA" offset="59%"></stop>
          </linearGradient>
          <linearGradient x1="73.6%" y1="114.8%" x2="35.6%" y2="1.1%" id="b">
            <stop stop-color="#FE2857" offset="0%"></stop>
            <stop stop-color="#CB3979" offset="8%"></stop>
            <stop stop-color="#9E4997" offset="16%"></stop>
            <stop stop-color="#7557B2" offset="25%"></stop>
            <stop stop-color="#5362C8" offset="34%"></stop>
            <stop stop-color="#386CDA" offset="44%"></stop>
            <stop stop-color="#2373E8" offset="54%"></stop>
            <stop stop-color="#1478F2" offset="66%"></stop>
            <stop stop-color="#0B7BF8" offset="79%"></stop>
            <stop stop-color="#087CFA" offset="100%"></stop>
          </linearGradient>
          <linearGradient x1="28.6%" y1="23.6%" x2="81.8%" y2="129.8%" id="c">
            <stop stop-color="#FE2857" offset="0%"></stop>
            <stop stop-color="#FE295F" offset="8%"></stop>
            <stop stop-color="#FF2D76" offset="21%"></stop>
            <stop stop-color="#FF318C" offset="30%"></stop>
            <stop stop-color="#EA3896" offset="38%"></stop>
            <stop stop-color="#B248AE" offset="55%"></stop>
            <stop stop-color="#5A63D6" offset="79%"></stop>
            <stop stop-color="#087CFA" offset="100%"></stop>
          </linearGradient>
        </defs>
        <path fill="url(#a)" d="M40.5 180.6 2.9 150.8l22.1-41 33.3 11.1z"></path>
        <path fill="#087CFA" d="m256 68.2-4.6 148.3-98.6 39.5-53.7-34.7z"></path>
        <path fill="url(#b)" d="m256 68.2-48.8 47.6L144.5 39l31-34.8z"></path>
        <path
          fill="url(#c)"
          d="m99.1 221.3-78.5 28.4 16.5-57.5 21.2-71.3L0 101.4 37.1 0l83.8 9.9 86.3 105.9z"
        ></path>
        <path d="M49.1 48h160v160h-160z"></path>
        <path
          d="M69 177.8h60v10H69v-10ZM99 79V68H69.2v11h8.4v37.7h-8.4v11H99v-11h-8.3V79H99Zm28.5 49.4.2.1c-4.1.2-8.1-.8-11.8-2.6a27 27 0 0 1-7.7-6.3l8.2-9.2c1.5 1.7 3.2 3.1 5.2 4.3 1.7 1.1 3.7 1.7 5.7 1.6 2.2.2 4.3-.7 5.8-2.3a11 11 0 0 0 2.2-7.5V68h13.3v39a27 27 0 0 1-1.5 9.4c-1.7 5-5.7 9-10.8 10.6-2.8 1-5.8 1.5-8.8 1.4Z"
          fill="#FFF"
        ></path>
      </svg>

      <span>IntelliJ IDE</span>
    </label>
    <label>
      <input value="value-2" name="value-radio" id="value-2" type="radio" />
      <svg
        viewBox="0 0 256 254"
        xmlns="http://www.w3.org/2000/svg"
        xmlns:xlink="http://www.w3.org/1999/xlink"
        width="256"
        height="254"
        preserveAspectRatio="xMidYMid"
      >
        <defs>
          <linearGradient id="c" x1="50%" x2="50%" y1="0%" y2="100%">
            <stop offset="0%" stop-color="#FFF"></stop>
            <stop offset="100%" stop-color="#FFF" stop-opacity="0"></stop>
          </linearGradient>
          <path
            id="a"
            d="M180.828 252.605a15.872 15.872 0 0 0 12.65-.486l52.501-25.262a15.94 15.94 0 0 0 9.025-14.364V41.197a15.939 15.939 0 0 0-9.025-14.363l-52.5-25.263a15.877 15.877 0 0 0-18.115 3.084L74.857 96.35l-43.78-33.232a10.614 10.614 0 0 0-13.56.603L3.476 76.494c-4.63 4.211-4.635 11.495-.012 15.713l37.967 34.638-37.967 34.637c-4.623 4.219-4.618 11.502.012 15.714l14.041 12.772a10.614 10.614 0 0 0 13.56.604l43.78-33.233 100.507 91.695a15.853 15.853 0 0 0 5.464 3.571Zm10.464-183.649-76.262 57.889 76.262 57.888V68.956Z"
          ></path>
        </defs>
        <mask id="b" fill="#fff"></mask>
        <path
          fill="#0065A9"
          d="M246.135 26.873 193.593 1.575a15.885 15.885 0 0 0-18.123 3.08L3.466 161.482c-4.626 4.219-4.62 11.502.012 15.714l14.05 12.772a10.625 10.625 0 0 0 13.569.604L238.229 33.436c6.949-5.271 16.93-.315 16.93 8.407v-.61a15.938 15.938 0 0 0-9.024-14.36Z"
        ></path>
        <path
          fill="#007ACC"
          d="m246.135 226.816-52.542 25.298a15.887 15.887 0 0 1-18.123-3.08L3.466 92.207c-4.626-4.218-4.62-11.502.012-15.713l14.05-12.773a10.625 10.625 0 0 1 13.569-.603l207.132 157.135c6.949 5.271 16.93.315 16.93-8.408v.611a15.939 15.939 0 0 1-9.024 14.36Z"
        ></path>
        <path
          fill="#1F9CF0"
          d="M193.428 252.134a15.892 15.892 0 0 1-18.125-3.083c5.881 5.88 15.938 1.715 15.938-6.603V11.273c0-8.318-10.057-12.483-15.938-6.602a15.892 15.892 0 0 1 18.125-3.084l52.533 25.263a15.937 15.937 0 0 1 9.03 14.363V212.51c0 6.125-3.51 11.709-9.03 14.363l-52.533 25.262Z"
        ></path>
        <path
          fill="url(#c)"
          fill-opacity="0"
          d="M180.828 252.605a15.874 15.874 0 0 0 12.65-.486l52.5-25.263a15.938 15.938 0 0 0 9.026-14.363V41.197a15.939 15.939 0 0 0-9.025-14.363L193.477 1.57a15.877 15.877 0 0 0-18.114 3.084L74.857 96.35l-43.78-33.232a10.614 10.614 0 0 0-13.56.603L3.476 76.494c-4.63 4.211-4.635 11.495-.012 15.713l37.967 34.638-37.967 34.637c-4.623 4.219-4.618 11.502.012 15.714l14.041 12.772a10.614 10.614 0 0 0 13.56.604l43.78-33.233 100.506 91.695a15.857 15.857 0 0 0 5.465 3.571Zm10.464-183.65-76.262 57.89 76.262 57.888V68.956Z"
        ></path>
      </svg>

      <span>Vs Code</span>
    </label>
    <label>
      <input value="value-3" name="value-radio" id="value-3" type="radio" />
      <svg
        preserveAspectRatio="xMidYMid"
        xmlns="http://www.w3.org/2000/svg"
        height="332"
        width="256"
        viewBox="0 0 256 332"
      >
        <defs>
          <linearGradient
            id="a"
            y2="39.597%"
            x2="63.68%"
            y1="58.68%"
            x1="55.117%"
          >
            <stop offset="0%" stop-color="#FF9700"></stop>
            <stop offset="53%" stop-color="#F48E00"></stop>
            <stop offset="100%" stop-color="#D06F00"></stop>
          </linearGradient>
        </defs>
        <path
          fill="url(#a)"
          d="M255.288 166.795c0-3.887-2.872-6.128-6.397-5.015L6.397 238.675C2.865 239.796 0 243.86 0 247.74v78.59c0 3.887 2.865 6.135 6.397 5.015l242.494-76.888c3.525-1.12 6.397-5.185 6.397-9.071v-78.59Z"
        ></path>
        <path
          fill="#FF9800"
          d="M0 164.291c0 3.887 2.865 7.95 6.397 9.071l242.53 76.902c3.531 1.12 6.397-1.127 6.397-5.007V166.66c0-3.88-2.866-7.944-6.397-9.064L6.397 80.694C2.865 79.574 0 81.814 0 85.7v78.59Z"
        ></path>
        <path
          fill="#FF9800"
          d="M255.288 5.302c0-3.886-2.872-6.135-6.397-5.014L6.397 77.176C2.865 78.296 0 82.36 0 86.247v78.59c0 3.887 2.865 6.128 6.397 5.014l242.494-76.895c3.525-1.12 6.397-5.184 6.397-9.064V5.302Z"
        ></path>
      </svg>
      <span>Sublime Text</span>
    </label>
    <span class="selection"></span>
  </div>
</template>
```

</details>

<a id="example-9"></a>

<details>
<summary>colored two choice</summary>

```html
<style scoped>
  .radio-input input {
    display: none;
  }

  .radio-input {
    --container_width: 250px;
    position: relative;
    display: flex;
    align-items: center;
    border-radius: 10px;
    background-color: #212121;
    color: #eee;
    width: var(--container_width);
    overflow: hidden;
    border: 2px solid #fff;
  }

  .radio-input label {
    width: 100%;
    padding: 10px;
    cursor: pointer;
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 1;
    font-weight: 600;
    letter-spacing: -1px;
    font-size: 14px;
  }

  .selection {
    display: none;
    position: absolute;
    height: 100%;
    width: calc(var(--container_width) / 2);
    z-index: 0;
    left: 0;
    top: 0;
    transition: 0.15s ease;
  }

  .radio-input label:nth-child(1):has(input:checked) {
    color: #fff;
  }
  .radio-input label:nth-child(2):has(input:checked) {
    color: #212121;
  }
  .radio-input label:nth-child(1):has(input:checked) ~ .selection {
    background-color: #080;
    display: inline-block;
  }
  .radio-input label:nth-child(2):has(input:checked) ~ .selection {
    background-color: #fd0;
    display: inline-block;
  }
  .radio-input label:nth-child(1):has(input:checked) ~ .selection {
    transform: translateX(calc(var(--container_width) * 0 / 2));
  }

  .radio-input label:nth-child(2):has(input:checked) ~ .selection {
    transform: translateX(calc(var(--container_width) * 1 / 2));
  }
</style>

<template>
  <div class="radio-input">
    <label>
      <input type="radio" id="value-1" name="value-radio" value="1" />
      <span>Green</span>
    </label>
    <label>
      <input type="radio" id="value-2" name="value-radio" value="2" />
      <span>Yellow</span>
    </label>
    <span class="selection"></span>
  </div>
</template>
```

</details>

<a id="example-10"></a>

<details>
<summary>electric power lines</summary>

```html
<style scoped>
  .cont input[type="radio"] {
    display: none;
  }

  .cont {
    width: 140px;
    position: absolute;
    transform: translateX(-50%);
  }

  .cont label:before {
    cursor: pointer;
    content: '';
    display: block;
    height: 20px;
    width: 20px;
    border: 2px solid #111;
    border-radius: 50%;
    float: left;
    margin: 0 10px;
  }

  .cont .slider > .dot {
    height: 10px;
    width: 10px;
    border-radius: 50%;
    position: relative;
    top: 5px;
    left: 15px;
    opacity: 0;
    background-color: #111;
    transition: all 0.3s;
  }

  .cont input[type="radio"]:checked ~ .slider > .dot {
    opacity: 1;
  }

  .cont .line1 {
    height: 65px;
    width: 2px;
    background-color: #111;
    position: absolute;
    transform-origin: bottom;
    transform: translateX(65px) translateY(20px);
    transition: all 0.3s;
  }

  .cont .line2 {
    position: absolute;
    height: 150px;
    width: 2px;
    background-color: #111;
    transform: translateX(65px) translateY(80px);
  }

  .cont .dot2 {
    position: absolute;
    height: 6.66667px;
    width: 6.66667px;
    background-color: #111;
    border-radius: 50%;
    transform: translateX(62.66667px) translateY(76.66667px);
  }

  .cont #r1:checked ~ .slider > .dot, .cont #r4:checked ~ .slider > .dot {
    transform: translateX(2px) translateY(2px);
  }

  .cont #r1:checked ~ .slider > .line1, .cont #r4:checked ~ .slider > .line1 {
    transform: translateX(63px) translateY(13px) rotate(-32deg) scaleY(1.2)
  }

  .cont #r2:checked ~ .slider > .dot, .cont #r5:checked ~ .slider > .dot {
    transform: translateX(46px) translateY(2px);
  }

  .cont #r2:checked ~ .slider > .line1, .cont #r5:checked ~ .slider > .line1 {
    transform: translateX(65px) translateY(15px);
  }

  .cont #r3:checked ~ .slider > .dot, .cont #r6:checked ~ .slider > .dot {
    transform: translateX(90px) translateY(2px);
  }

  .cont #r3:checked ~ .slider > .line1, .cont #r6:checked ~ .slider > .line1 {
    transform: translateX(66px) translateY(16px) rotate(32deg) scaleY(1.3)
  }

  .cont:nth-of-type(2) {
    transform: translateX(-50%) scaleY(-1) translateY(37px);
  }

  .zapp, .zapp:after, .zapp:before {
    content: '';
    position: absolute;
    height: 40px;
    width: 4px;
    margin-left: -2px;
    background-color: #f00;
  }

  .zapp {
    transform: translateY(-40px);
  }

  .zapp:after {
    transform: translateX(42px);
  }

  .zapp:before {
    transform: translateX(-38px);
  }

  #c1:checked ~ #c4:checked ~ .zapp {
    display: none;
  }
</style>

<template>
  <div class="cont">
    <input name="radio" type="radio" id="r1">
    <label for="r1"></label>
    <input name="radio" type="radio" id="r2">
    <label for="r2"></label>
    <input checked="true" name="radio" type="radio" id="r3">
    <label for="r3"></label>
    <div class="slider">
      <div class="line1"></div>
      <div class="line2"></div>
      <div class="dot2"></div>
      <div class="dot"></div>
    </div>
  </div>
  <div class="cont">
    <input name="radio2" type="radio" id="r4">
    <label for="r4"></label>
    <input name="radio2" type="radio" id="r5">
    <label for="r5"></label>
    <input checked="true" name="radio2" type="radio" id="r6">
    <label for="r6"></label>
    <div class="slider">
      <div class="line1"></div>
      <div class="line2"></div>
      <div class="dot2"></div>
      <div class="dot"></div>
    </div>
  </div>
</template>
```

</details>

<a id="example-11"></a>

<details>
<summary>elegant simple</summary>

```html
<style scoped>
  .vista-radios {
    --vista-ink: #0c1320;
    --vista-slate: #1a2333;
    --vista-hairline: #2a3142;
    --vista-hairline-strong: #3a4256;
    --vista-parchment: #f4efe3;
    --vista-mist-muted: #9aa0b0;
    font-family: "Inter", system-ui, sans-serif;
    display: flex;
    flex-direction: column;
    gap: 10px;
    width: 280px;
  }

  .vista-radio {
    position: relative;
    display: flex;
    align-items: center;
    gap: 14px;
    padding: 14px 18px;
    background: var(--vista-slate);
    border: 1px solid var(--vista-hairline);
    border-radius: 12px;
    cursor: pointer;
    transition: border-color 220ms cubic-bezier(0.22, 0.61, 0.36, 1);
  }

  .vista-radio:hover {
    border-color: var(--vista-hairline-strong);
  }

  .vista-radio:has(input:checked) {
    border-color: var(--vista-parchment);
  }

  .vista-radio input {
    position: absolute;
    opacity: 0;
    pointer-events: none;
  }

  .vista-radio__mark {
    position: relative;
    width: 18px;
    height: 18px;
    border-radius: 999px;
    background: transparent;
    border: 1px solid var(--vista-hairline-strong);
    flex-shrink: 0;
    transition: border-color 180ms ease;
  }

  .vista-radio input:checked + .vista-radio__mark {
    border-color: var(--vista-parchment);
  }

  .vista-radio input:checked + .vista-radio__mark::after {
    content: "";
    position: absolute;
    top: 50%;
    left: 50%;
    width: 10px;
    height: 10px;
    border-radius: 999px;
    background: var(--vista-parchment);
    transform: translate(-50%, -50%);
  }

  .vista-radio input:focus-visible + .vista-radio__mark {
    box-shadow: 0 0 0 3px rgba(217, 138, 92, 0.22);
  }

  .vista-radio__copy {
    display: flex;
    flex-direction: column;
    gap: 2px;
  }

  .vista-radio__title {
    font-family: "Inter Tight", "Inter", sans-serif;
    font-weight: 600;
    font-size: 15px;
    letter-spacing: -0.005em;
    color: var(--vista-parchment);
  }

  .vista-radio__meta {
    font-size: 11px;
    color: var(--vista-mist-muted);
    letter-spacing: 0.08em;
    text-transform: uppercase;
    font-weight: 600;
  }
</style>

<template>
  <div class="vista-radios" role="radiogroup" aria-label="Pace">
    <label class="vista-radio">
      <input type="radio" name="vista-pace" checked="" />
      <span class="vista-radio__mark"></span>
      <span class="vista-radio__copy">
        <span class="vista-radio__title">Slow</span>
        <span class="vista-radio__meta">3 cities · 18 nights</span>
      </span>
    </label>
    <label class="vista-radio">
      <input type="radio" name="vista-pace" />
      <span class="vista-radio__mark"></span>
      <span class="vista-radio__copy">
        <span class="vista-radio__title">Moderate</span>
        <span class="vista-radio__meta">5 cities · 14 nights</span>
      </span>
    </label>
    <label class="vista-radio">
      <input type="radio" name="vista-pace" />
      <span class="vista-radio__mark"></span>
      <span class="vista-radio__copy">
        <span class="vista-radio__title">Quick</span>
        <span class="vista-radio__meta">7 cities · 10 nights</span>
      </span>
    </label>
  </div>
</template>
```

</details>

<a id="example-12"></a>

<details>
<summary>hr card choice</summary>

```html
<style scoped>
  .radio-inputs {
    display: flex;
    justify-content: center;
    align-items: center;
    max-width: 350px;
    -webkit-user-select: none;
    -moz-user-select: none;
    -ms-user-select: none;
    user-select: none;
  }

  .radio-inputs > * {
    margin: 6px;
  }

  .radio-input:checked + .radio-tile {
    border-color: #2260ff;
    box-shadow: 0 5px 10px rgba(0, 0, 0, 0.1);
    color: #2260ff;
  }

  .radio-input:checked + .radio-tile:before {
    transform: scale(1);
    opacity: 1;
    background-color: #2260ff;
    border-color: #2260ff;
  }

  .radio-input:checked + .radio-tile .radio-icon svg {
    fill: #2260ff;
  }

  .radio-input:checked + .radio-tile .radio-label {
    color: #2260ff;
  }

  .radio-input:focus + .radio-tile {
    border-color: #2260ff;
    box-shadow: 0 5px 10px rgba(0, 0, 0, 0.1), 0 0 0 4px #b5c9fc;
  }

  .radio-input:focus + .radio-tile:before {
    transform: scale(1);
    opacity: 1;
  }

  .radio-tile {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    width: 80px;
    min-height: 80px;
    border-radius: 0.5rem;
    border: 2px solid #b5bfd9;
    background-color: #fff;
    box-shadow: 0 5px 10px rgba(0, 0, 0, 0.1);
    transition: 0.15s ease;
    cursor: pointer;
    position: relative;
  }

  .radio-tile:before {
    content: "";
    position: absolute;
    display: block;
    width: 0.75rem;
    height: 0.75rem;
    border: 2px solid #b5bfd9;
    background-color: #fff;
    border-radius: 50%;
    top: 0.25rem;
    left: 0.25rem;
    opacity: 0;
    transform: scale(0);
    transition: 0.25s ease;
  }

  .radio-tile:hover {
    border-color: #2260ff;
  }

  .radio-tile:hover:before {
    transform: scale(1);
    opacity: 1;
  }

  .radio-icon svg {
    width: 2rem;
    height: 2rem;
    fill: #494949;
  }

  .radio-label {
    color: #707070;
    transition: 0.375s ease;
    text-align: center;
    font-size: 13px;
  }

  .radio-input {
    clip: rect(0 0 0 0);
    -webkit-clip-path: inset(100%);
    clip-path: inset(100%);
    height: 1px;
    overflow: hidden;
    position: absolute;
    white-space: nowrap;
    width: 1px;
  }
</style>

<template>
  <div class="radio-inputs">
  		<label>
  			<input class="radio-input" type="radio" name="engine">
  				<span class="radio-tile">
  					<span class="radio-icon">
  						<svg stroke="currentColor" xml:space="preserve" viewBox="0 0 493.407 493.407" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns="http://www.w3.org/2000/svg" id="Capa_1" version="1.1" width="200px" height="200px" fill="none"><g stroke-width="0" id="SVGRepo_bgCarrier"></g><g stroke-linejoin="round" stroke-linecap="round" id="SVGRepo_tracerCarrier"></g><g id="SVGRepo_iconCarrier"> <path d="M488.474,270.899c-12.647-37.192-47.527-62.182-86.791-62.182c-5.892,0-11.728,0.749-17.499,1.879l-34.324-100.94 c-1.71-5.014-6.417-8.392-11.721-8.392H315.02c-6.836,0-12.382,5.547-12.382,12.382c0,6.836,5.545,12.381,12.382,12.381h14.252 l12.462,36.645H206.069v-21.998l21.732-2.821c3.353-0.434,6.135-3.079,6.585-6.585c0.54-4.183-2.402-8.013-6.585-8.553l-68.929-8.94 c-1.362-0.168-2.853-0.185-4.281,0c-9.116,1.186-15.55,9.537-14.373,18.653c1.185,9.118,9.537,15.55,18.653,14.364l22.434-2.909 v26.004l-41.255,52.798c-14.059-8.771-30.592-13.93-48.349-13.93C41.135,208.757,0,249.885,0,300.443 c0,50.565,41.135,91.7,91.701,91.7c44.882,0,82.261-32.437,90.113-75.095h33.605v12.647h-5.909c-4.563,0-8.254,3.693-8.254,8.254 c0,4.563,3.691,8.254,8.254,8.254h36.58c4.563,0,8.254-3.691,8.254-8.254c0-4.561-3.691-8.254-8.254-8.254h-5.908v-12.647h5.545 c3.814,0,7.409-1.756,9.755-4.756l95.546-122.267l9.776,28.729c-17.854,8.892-32.444,22.965-41.409,41.168 c-10.825,21.973-12.438,46.842-4.553,70.034c12.662,37.201,47.55,62.189,86.815,62.189c10.021,0,19.951-1.645,29.519-4.9 c23.191-7.885,41.926-24.329,52.744-46.302C494.746,318.966,496.367,294.09,488.474,270.899z M143.46,258.542 c7.698,9.488,12.776,21.014,14.349,33.742h-40.717L143.46,258.542z M91.701,367.379c-36.912,0-66.938-30.026-66.938-66.936 c0-36.904,30.026-66.923,66.938-66.923c12.002,0,23.11,3.427,32.864,8.981l-42.619,54.54c-2.917,3.732-3.448,8.794-1.378,13.05 c2.08,4.256,6.4,6.957,11.134,6.957h64.592C148.861,345.906,122.84,367.379,91.701,367.379z M239.69,292.284h-56.707 c-1.839-20.667-10.586-39.329-23.868-53.782l22.191-28.398v32.47c0,6.836,5.545,12.381,12.381,12.381 c6.836,0,12.382-5.545,12.382-12.381v-55.138h115.553L239.69,292.284z M383.546,285.618l6.384,18.79 c1.75,5.151,6.562,8.392,11.721,8.392c1.321,0,2.667-0.21,3.99-0.661c6.471-2.201,9.93-9.23,7.729-15.711l-6.336-18.637 c7.731,1.838,14.221,7.312,16.855,15.083c2.024,5.94,1.613,12.309-1.161,17.935c-2.773,5.626-7.569,9.835-13.509,11.858 c-12.068,4.078-25.716-2.717-29.785-14.671C376.735,300.055,378.597,291.689,383.546,285.618z M461.712,329.994 c-7.908,16.042-21.579,28.044-38.507,33.808c-6.997,2.378-14.244,3.578-21.547,3.578c-28.664,0-54.129-18.249-63.374-45.399 c-5.757-16.926-4.571-35.081,3.328-51.112c6.047-12.27,15.494-22.112,27.165-28.666l8.981,26.416 c-13.414,10.108-19.644,27.931-13.954,44.691c5.522,16.227,20.732,27.124,37.853,27.124c4.378,0,8.707-0.725,12.882-2.145 c10.108-3.434,18.282-10.607,22.999-20.184c4.723-9.585,5.425-20.435,1.982-30.551c-5.545-16.299-21.57-26.787-38.289-26.818 l-8.997-26.472c3.128-0.453,6.28-0.783,9.448-0.783c28.658,0,54.112,18.242,63.351,45.399 C470.788,295.799,469.613,313.96,461.712,329.994z"></path> </g></svg>
  					</span>
  					<span class="radio-label">Bicycle</span>
  				</span>
  		</label>
  		<label>
  			<input checked="" class="radio-input" type="radio" name="engine">
  			<span class="radio-tile">
  				<span class="radio-icon">
     				<svg stroke="currentColor" xml:space="preserve" viewBox="0 0 467.168 467.168" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns="http://www.w3.org/2000/svg" id="Capa_1" version="1.1" fill="none"><g stroke-width="0" id="SVGRepo_bgCarrier"></g><g stroke-linejoin="round" stroke-linecap="round" id="SVGRepo_tracerCarrier"></g><g id="SVGRepo_iconCarrier"> <g> <g> <path d="M76.849,210.531C34.406,210.531,0,244.937,0,287.388c0,42.438,34.406,76.847,76.849,76.847 c30.989,0,57.635-18.387,69.789-44.819l18.258,14.078c0,0,134.168,0.958,141.538-3.206c0,0-16.65-45.469,4.484-64.688 c2.225-2.024,5.021-4.332,8.096-6.777c-3.543,8.829-5.534,18.45-5.534,28.558c0,42.446,34.403,76.846,76.846,76.846 c42.443,0,76.843-34.415,76.843-76.846c0-42.451-34.408-76.849-76.843-76.849c-0.697,0-1.362,0.088-2.056,0.102 c5.551-3.603,9.093-5.865,9.093-5.865l-5.763-5.127c0,0,16.651-3.837,12.816-12.167c-3.848-8.33-44.19-58.28-44.19-58.28 s7.146-15.373-7.634-26.261l-7.098,15.371c0,0-18.093-12.489-25.295-10.084c-7.205,2.398-18.005,3.603-21.379,8.884l-3.358,3.124 c0,0-0.95,5.528,4.561,13.693c0,0,55.482,17.05,58.119,29.537c0,0,3.848,7.933-12.728,9.844l-3.354,4.328l-8.896,0.479 l-16.082-36.748c0,0-15.381,4.082-23.299,10.323l1.201,6.24c0,0-64.599-43.943-125.362,21.137c0,0-44.909,12.966-76.37-26.897 c0,0-0.479-12.968-76.367-10.565l5.286,5.524c0,0-5.286,0.479-7.444,3.841c-2.158,3.358,1.2,6.961,18.494,6.961 c0,0,39.153,44.668,69.17,42.032l42.743,20.656l18.975,32.42c0,0,0.034,2.785,0.23,7.045c-4.404,0.938-9.341,1.979-14.579,3.09 C139.605,232.602,110.832,210.531,76.849,210.531z M390.325,234.081c29.395,0,53.299,23.912,53.299,53.299 c0,29.39-23.912,53.294-53.299,53.294c-29.394,0-53.294-23.912-53.294-53.294C337.031,257.993,360.932,234.081,390.325,234.081z M76.849,340.683c-29.387,0-53.299-23.913-53.299-53.295c0-29.395,23.912-53.299,53.299-53.299 c22.592,0,41.896,14.154,49.636,34.039c-28.26,6.011-56.31,11.99-56.31,11.99l3.619,19.933l55.339-2.444 C124.365,322.116,102.745,340.683,76.849,340.683z M169.152,295.835c1.571,5.334,3.619,9.574,6.312,11.394l-24.696,0.966 c1.058-3.783,1.857-7.666,2.338-11.662L169.152,295.835z"></path> </g> </g> </g></svg>
  				</span>
  				<span class="radio-label">Motorbike</span>
  			</span>
  		</label>
  		<label>
  			<input class="radio-input" type="radio" name="engine">
  			<span class="radio-tile">
  				<span class="radio-icon">
      			<svg stroke="currentColor" xml:space="preserve" viewBox="0 0 324.018 324.017" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns="http://www.w3.org/2000/svg" id="Capa_1" version="1.1" fill="none"><g stroke-width="0" id="SVGRepo_bgCarrier"></g><g stroke-linejoin="round" stroke-linecap="round" id="SVGRepo_tracerCarrier"></g><g id="SVGRepo_iconCarrier"> <g> <g> <path d="M317.833,197.111c3.346-11.148,2.455-20.541-2.65-27.945c-9.715-14.064-31.308-15.864-35.43-16.076l-8.077-4.352 l-0.528-0.217c-8.969-2.561-42.745-3.591-47.805-3.733c-7.979-3.936-14.607-7.62-20.475-10.879 c-20.536-11.413-34.107-18.958-72.959-18.958c-47.049,0-85.447,20.395-90.597,23.25c-2.812,0.212-5.297,0.404-7.646,0.59 l-6.455-8.733l7.34,0.774c2.91,0.306,4.267-1.243,3.031-3.459c-1.24-2.216-4.603-4.262-7.519-4.57l-23.951-2.524 c-2.91-0.305-4.267,1.243-3.026,3.459c1.24,2.216,4.603,4.262,7.519,4.57l3.679,0.386l8.166,11.05 c-13.823,1.315-13.823,2.139-13.823,4.371c0,18.331-2.343,22.556-2.832,23.369L0,164.443v19.019l2.248,2.89 c-0.088,2.775,0.823,5.323,2.674,7.431c5.981,6.804,19.713,7.001,21.256,7.001c4.634,0,14.211-2.366,20.78-4.153 c-0.456-0.781-0.927-1.553-1.3-2.392c-0.36-0.809-0.603-1.668-0.885-2.517c-0.811-2.485-1.362-5.096-1.362-7.845 c0-14.074,11.449-25.516,25.515-25.516s25.52,11.446,25.52,25.521c0,6.068-2.221,11.578-5.773,15.964 c-0.753,0.927-1.527,1.828-2.397,2.641c-1.022,0.958-2.089,1.859-3.254,2.641c29.332,0.109,112.164,0.514,168.708,1.771 c-0.828-0.823-1.533-1.771-2.237-2.703c-0.652-0.854-1.222-1.75-1.761-2.688c-2.164-3.744-3.5-8.025-3.5-12.655 c0-14.069,11.454-25.513,25.518-25.513c14.064,0,25.518,11.449,25.518,25.513c0,5.126-1.553,9.875-4.152,13.878 c-0.605,0.922-1.326,1.755-2.04,2.594c-0.782,0.922-1.616,1.781-2.527,2.584c5.209,0.155,9.699,0.232,13.546,0.232 c19.563,0,23.385-1.688,23.861-5.018C324.114,202.108,324.472,199.602,317.833,197.111z"></path> <path d="M52.17,195.175c3.638,5.379,9.794,8.922,16.756,8.922c0.228,0,0.44-0.062,0.663-0.073c2.576-0.083,5.043-0.61,7.291-1.574 c1.574-0.678,2.996-1.6,4.332-2.636c4.782-3.702,7.927-9.429,7.927-15.933c0-11.144-9.066-20.216-20.212-20.216 s-20.213,9.072-20.213,20.216c0,2.263,0.461,4.411,1.149,6.446c0.288,0.85,0.616,1.673,1.015,2.471 C51.279,193.606,51.667,194.434,52.17,195.175z"></path> <path d="M269.755,209.068c2.656,0,5.173-0.549,7.503-1.481c1.589-0.642,3.06-1.491,4.422-2.495 c1.035-0.767,1.988-1.616,2.863-2.559c3.34-3.604,5.432-8.389,5.432-13.681c0-11.144-9.071-20.21-20.215-20.21 s-20.216,9.066-20.216,20.21c0,4.878,1.812,9.3,4.702,12.801c0.818,0.989,1.719,1.89,2.708,2.713 c1.311,1.088,2.729,2.024,4.293,2.755C263.836,208.333,266.704,209.068,269.755,209.068z"></path> </g> </g> </g></svg>
  				</span>
  				<span class="radio-label">Car</span>
  			</span>
  		</label>
  </div>
</template>
```

</details>

<a id="example-13"></a>

<details>
<summary>mc neon</summary>

```html
<style scoped>
  .radio-input {
    display: flex;
    flex-direction: column;
    gap: 10px;
  }

  .radio-input * {
    box-sizing: border-box;
    padding: 0;
    margin: 0;
  }

  .radio-input label {
    display: flex;
    align-items: center;
    gap: 15px;
    padding: 0px 20px;
    width: 220px;
    cursor: pointer;
    height: 50px;
    position: relative;
  }

  .radio-input label::before {
    position: absolute;
    content: "";
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    width: 220px;
    height: 45px;
    z-index: -1;
    transition: all 0.3s cubic-bezier(0.68, -0.55, 0.265, 1.55);
    border-radius: 10px;
    border: 2px solid transparent;
  }
  .radio-input label:hover::before {
    transition: all 0.2s ease;
    background-color: #2a2e3c;
  }

  .radio-input .label:has(input:checked)::before {
    background-color: #2d3750;
    border-color: #435dd8;
    height: 50px;
  }
  .radio-input .label .text {
    color: #fff;
  }

  .radio-input .label input[type="radio"] {
    background-color: #202030;
    appearance: none;
    width: 17px;
    height: 17px;
    border-radius: 50%;
    display: flex;
    justify-content: center;
    align-items: center;
  }
  .radio-input .label input[type="radio"]:checked {
    background-color: #435dd8;
    -webkit-animation: puls 0.7s forwards;
    animation: pulse 0.7s forwards;
  }

  .radio-input .label input[type="radio"]:before {
    content: "";
    width: 6px;
    height: 6px;
    border-radius: 50%;
    transition: all 0.1s cubic-bezier(0.165, 0.84, 0.44, 1);
    background-color: #fff;
    transform: scale(0);
  }

  .radio-input .label input[type="radio"]:checked::before {
    transform: scale(1);
  }

  @keyframes pulse {
    0% {
      box-shadow: 0 0 0 0 rgba(255, 255, 255, 0.4);
    }
    70% {
      box-shadow: 0 0 0 8px rgba(255, 255, 255, 0);
    }
    100% {
      box-shadow: 0 0 0 0 rgba(255, 255, 255, 0);
    }
  }
</style>

<template>
  <div class="radio-input">
    <label class="label">
      <input
        type="radio"
        id="value-1"
        checked=""
        name="value-radio"
        value="value-1"
      />
      <p class="text">Designer</p>
    </label>
    <label class="label">
      <input type="radio" id="value-2" name="value-radio" value="value-2" />
      <p class="text">Student</p>
    </label>
    <label class="label">
      <input type="radio" id="value-3" name="value-radio" value="value-3" />
      <p class="text">Teacher</p>
    </label>
  </div>
</template>
```

</details>
