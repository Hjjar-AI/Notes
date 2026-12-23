---
title: UI Templates - Checkboxes
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 15:22:07Z
---

# UI Templates - Checkboxes

14 complete examples. Use the index to jump to a design, then expand its source. Each example retains its code and comments.

## Example index

| Example | Example | Example |
|---|---|---|
| [ToDo list](#example-1) | [bookmark done](#example-2) | [burger to undone](#example-3) |
| [day picker](#example-4) | [done rect](#example-5) | [dropdown menu](#example-6) |
| [lock 2](#example-7) | [lock](#example-8) | [neon checklist](#example-9) |
| [ripple checklist](#example-10) | [shape box to done](#example-11) | [simple play stop](#example-12) |
| [sketch done](#example-13) | [star](#example-14) |  |

## Complete examples

<a id="example-1"></a>

<details>
<summary>ToDo list</summary>

```html
<style scoped>
  .sketch-background {
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 100%;
    background-color: #f4f1ea;
  }

  .sketch-container {
    width: 300px;
    height: 300px;
    background-color: #ffffff;
    border: 2px solid #4a4a4a;
    border-radius: 8px 6px 10px 7px;
    box-shadow: 5px 5px 0px #d1ccc1;
    padding: 20px;
    display: flex;
    flex-direction: column;
    gap: 20px;
    font-family: "Comic Sans MS", "Chalkduster", "cursive";
  }

  .sketch-title {
    font-size: 24px;
    font-weight: bold;
    color: #333;
    margin-bottom: 10px;
    text-align: center;
  }

  .sketch-label {
    display: flex;
    align-items: center;
    cursor: pointer;
  }

  .sketch-input {
    position: absolute;
    opacity: 0;
    width: 0;
    height: 0;
  }

  .custom-checkbox-sketch {
    width: 24px;
    height: 24px;
    border: 3px solid #4a4a4a;
    border-radius: 5px 4px 6px 3px;
    margin-right: 12px;
    flex-shrink: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: transform 0.2s ease;
  }

  .sketch-label:hover .custom-checkbox-sketch {
    transform: rotate(-5deg) scale(1.1);
  }

  .checkmark-svg-sketch {
    width: 20px;
    height: 20px;
    stroke: #2980b9;
    stroke-width: 4;
    stroke-linecap: round;
    stroke-linejoin: round;
    fill: none;
    stroke-dasharray: 30;
    stroke-dashoffset: 30;
    transition: stroke-dashoffset 0.4s ease-in-out;
  }

  .sketch-text {
    color: #333;
    font-size: 18px;
    position: relative;
    transition: color 0.4s ease;
  }

  .sketch-text::after {
    content: "";
    position: absolute;
    left: -5%;
    top: 50%;
    height: 100%;
    width: 110%;
    background-image: url("data:image/svg+xml,%3Csvg xmlns='://www.w3.org/2000/svg' viewBox='0 0 100 20'%3E%3Cpath d='M0 10 Q 20 5, 40 10 T 80 10 T 100 10' stroke='%23d35400' stroke-width='3' fill='none' stroke-linecap='round'/%3E%3C/svg%3E");
    background-repeat: no-repeat;
    background-size: 100% 100%;
    transform: scaleX(0);
    transform-origin: left;
    transition: transform 0.4s cubic-bezier(0.68, -0.55, 0.27, 1.55);
    opacity: 0;
  }

  .sketch-input:checked + .custom-checkbox-sketch .checkmark-svg-sketch {
    stroke-dashoffset: 0;
  }

  .sketch-input:checked ~ .sketch-text {
    color: #999;
  }

  .sketch-input:checked ~ .sketch-text::after {
    transform: scaleX(1);
    opacity: 1;
  }
</style>

<template>
  <div class="sketch-background">
    <div class="sketch-container">
      <div class="sketch-title">To-Do List!</div>

      <label class="sketch-label">
        <input type="checkbox" class="sketch-input" />
        <div class="custom-checkbox-sketch">
          <svg class="checkmark-svg-sketch" viewBox="0 0 24 24">
            <polyline points="20 6 9 17 4 12"></polyline>
          </svg>
        </div>
        <span class="sketch-text">Water the plants</span>
      </label>

      <label class="sketch-label">
        <input type="checkbox" class="sketch-input" checked="" />
        <div class="custom-checkbox-sketch">
          <svg class="checkmark-svg-sketch" viewBox="0 0 24 24">
            <polyline points="20 6 9 17 4 12"></polyline>
          </svg>
        </div>
        <span class="sketch-text">Sketch a new idea</span>
      </label>

      <label class="sketch-label">
        <input type="checkbox" class="sketch-input" />
        <div class="custom-checkbox-sketch">
          <svg class="checkmark-svg-sketch" viewBox="0 0 24 24">
            <polyline points="20 6 9 17 4 12"></polyline>
          </svg>
        </div>
        <span class="sketch-text">Buy more coffee</span>
      </label>

      <label class="sketch-label">
        <input type="checkbox" class="sketch-input" />
        <div class="custom-checkbox-sketch">
          <svg class="checkmark-svg-sketch" viewBox="0 0 24 24">
            <polyline points="20 6 9 17 4 12"></polyline>
          </svg>
        </div>
        <span class="sketch-text">Read a chapter</span>
      </label>
    </div>
  </div>
</template>
```

</details>

<a id="example-2"></a>

<details>
<summary>bookmark done</summary>

```html
<style scoped>
  .bookmark-checkbox {
    display: inline-block;
  }

  .bookmark-checkbox__input {
    display: none;
  }

  .bookmark-checkbox__label {
    cursor: pointer;
  }

  .bookmark-checkbox__icon {
    width: 2em;
    height: 2em;
    fill: none;
    stroke-width: 2;
    stroke-linecap: round;
    stroke-linejoin: round;
    transition: stroke 0.3s, fill 0.3s;
  }

  .bookmark-checkbox__icon-back {
    stroke: #333;
    transition: transform 0.3s;
  }

  .bookmark-checkbox__icon-check {
    stroke: #fff;
    stroke-dasharray: 16;
    stroke-dashoffset: 16;
    transition: stroke-dashoffset 0.3s, transform 0.3s;
    transform: translateX(2px);
  }

  .bookmark-checkbox__input:checked
    + .bookmark-checkbox__label
    .bookmark-checkbox__icon {
    fill: #ff5a5f;
  }

  .bookmark-checkbox__input:checked
    + .bookmark-checkbox__label
    .bookmark-checkbox__icon-back {
    stroke: #ff5a5f;
    transform: scale(1.1);
    animation: bookmark-pop 0.4s ease;
  }

  .bookmark-checkbox__input:checked
    + .bookmark-checkbox__label
    .bookmark-checkbox__icon-check {
    stroke-dashoffset: 0;
    transition-delay: 0.2s;
  }

  @keyframes bookmark-pop {
    0% {
      transform: scale(1);
    }
    50% {
      transform: scale(1.2);
    }
    100% {
      transform: scale(1.1);
    }
  }
</style>

<template>
  <div class="bookmark-checkbox">
    <input
      type="checkbox"
      id="bookmark-toggle"
      class="bookmark-checkbox__input"
    />
    <label for="bookmark-toggle" class="bookmark-checkbox__label">
      <svg class="bookmark-checkbox__icon" viewBox="0 0 24 24">
        <path
          class="bookmark-checkbox__icon-back"
          d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"
        ></path>
        <path class="bookmark-checkbox__icon-check" d="M8 11l3 3 5-5"></path>
      </svg>
    </label>
  </div>
</template>
```

</details>

<a id="example-3"></a>

<details>
<summary>burger to undone</summary>

```html
<style scoped>
  .hamburger {
    cursor: pointer;
  }

  .hamburger input {
    display: none;
  }

  .hamburger svg {
    /* The size of the SVG defines the overall size */
    height: 3em;
    /* Define the transition for transforming the SVG */
    transition: transform 600ms cubic-bezier(0.4, 0, 0.2, 1);
  }

  .line {
    fill: none;
    stroke: white;
    stroke-linecap: round;
    stroke-linejoin: round;
    stroke-width: 3;
    /* Define the transition for transforming the Stroke */
    transition: stroke-dasharray 600ms cubic-bezier(0.4, 0, 0.2, 1),
                stroke-dashoffset 600ms cubic-bezier(0.4, 0, 0.2, 1);
  }

  .line-top-bottom {
    stroke-dasharray: 12 63;
  }

  .hamburger input:checked + svg {
    transform: rotate(-45deg);
  }

  .hamburger input:checked + svg .line-top-bottom {
    stroke-dasharray: 20 300;
    stroke-dashoffset: -32.42;
  }
</style>

<template>
  <label class="hamburger">
    <input type="checkbox">
    <svg viewBox="0 0 32 32">
      <path class="line line-top-bottom" d="M27 10 13 10C10.8 10 9 8.2 9 6 9 3.5 10.8 2 13 2 15.2 2 17 3.8 17 6L17 26C17 28.2 18.8 30 21 30 23.2 30 25 28.2 25 26 25 23.8 23.2 22 21 22L7 22"></path>
      <path class="line" d="M7 16 27 16"></path>
    </svg>
  </label>
</template>
```

</details>

<a id="example-4"></a>

<details>
<summary>day picker</summary>

```html
<style scoped>
  .days-btn-container {
    display: flex;
    width: 300px;
    align-items: center;
    justify-content: space-evenly;
    height: 34px;
  }

  .day-btn {
    display: none; /* Hide the original checkbox */
  }

  .day-label {
    background-color: transparent;
    font-size: 11px;
    font-weight: 600;
    color: #ff5b22;
    cursor: pointer;
    border: 2px solid #ff5b22;
    border-radius: 50%;
    width: 28px;
    height: 28px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 5px;
  }

  /* Apply styles for the selected state */
  .day-btn:checked + .day-label {
    background-color: #ffe53b;
    background-image: linear-gradient(147deg, #ffe53b 0%, #ff2525 74%);
    border: none;
    color: white;
  }
</style>

<template>
  <div class="days-btn-container">
    <input class="day-btn" id="monday" type="checkbox" checked="true" />
    <label class="day-label" for="monday">M</label>

    <input class="day-btn" id="tuesday" type="checkbox" checked="true" />
    <label class="day-label" for="tuesday">T</label>

    <input class="day-btn" id="wednesday" type="checkbox" checked="true" />
    <label class="day-label" for="wednesday">W</label>

    <input class="day-btn" id="thursday" type="checkbox" checked="true" />
    <label class="day-label" for="thursday">T</label>

    <input class="day-btn" id="friday" type="checkbox" checked="true" />
    <label class="day-label" for="friday">F</label>

    <input class="day-btn" id="saturday" type="checkbox" checked="true" />
    <label class="day-label" for="saturday">S</label>

    <input class="day-btn" id="sunday" type="checkbox" checked="true" />
    <label class="day-label" for="sunday">S</label>
  </div>
</template>
```

</details>

<a id="example-5"></a>

<details>
<summary>done rect</summary>

```html
<style scoped>
  /* Hide the default checkbox */
  .container input {
    position: absolute;
    opacity: 0;
    cursor: pointer;
    height: 0;
    width: 0;
  }

  .container {
    display: block;
    position: relative;
    cursor: pointer;
    font-size: 1.5rem;
    user-select: none;
  }

  /* Create a custom checkbox */
  .checkmark {
    --clr: #0B6E4F;
    position: relative;
    top: 0;
    left: 0;
    height: 1.3em;
    width: 1.3em;
    background-color: #ccc;
    border-radius: 50%;
    transition: 300ms;
  }

  /* When the checkbox is checked, add a blue background */
  .container input:checked ~ .checkmark {
    background-color: var(--clr);
    border-radius: .5rem;
    animation: pulse 500ms ease-in-out;
  }

  /* Create the checkmark/indicator (hidden when not checked) */
  .checkmark:after {
    content: "";
    position: absolute;
    display: none;
  }

  /* Show the checkmark when checked */
  .container input:checked ~ .checkmark:after {
    display: block;
  }

  /* Style the checkmark/indicator */
  .container .checkmark:after {
    left: 0.45em;
    top: 0.25em;
    width: 0.25em;
    height: 0.5em;
    border: solid #E0E0E2;
    border-width: 0 0.15em 0.15em 0;
    transform: rotate(45deg);
  }

  @keyframes pulse {
    0% {
      box-shadow: 0 0 0 #0B6E4F90;
      rotate: 20deg;
    }

    50% {
      rotate: -20deg;
    }

    75% {
      box-shadow: 0 0 0 10px #0B6E4F60;
    }

    100% {
      box-shadow: 0 0 0 13px #0B6E4F30;
      rotate: 0;
    }
  }
</style>

<template>
  <label class="container">
    <input checked="checked" type="checkbox">
    <div class="checkmark"></div>
  </label>
</template>
```

</details>

<a id="example-6"></a>

<details>
<summary>dropdown menu</summary>

```html
<style scoped>
  .main > .inp {
    display: none;
  }
  .main {
    font-weight: 800;
    color: white;
    background-color: darkviolet;
    padding: 3px 15px;
    border-radius: 10px;

    display: flex;
    align-items: center;
    height: 2.5rem;
    width: 12rem;
    position: relative;
    cursor: pointer;
    justify-content: space-between;
  }

  .arrow {
    height: 34%;
    aspect-ratio: 1;
    margin-block: auto;
    position: relative;
    display: flex;
    justify-content: center;
    transition: all 0.3s;
  }

  .arrow::after,
  .arrow::before {
    content: "";
    position: absolute;
    background-color: white;
    height: 100%;
    width: 2.5px;
    border-radius: 500px;
    transform-origin: bottom;
  }

  .arrow::after {
    transform: rotate(35deg) translateX(-0.5px);
  }
  .arrow::before {
    transform: rotate(-35deg) translateX(0.5px);
  }

  .main > .inp:checked + .arrow {
    transform: rotateX(180deg);
  }

  .menu-container {
    background-color: white;
    color: darkviolet;
    border-radius: 10px;
    position: absolute;
    width: 100%;
    left: 0;
    top: 130%;
    overflow: hidden;
    clip-path: inset(0% 0% 0% 0% round 10px);
    transition: all 0.4s;
  }

  .menu-list {
    --delay: 0.4s;
    --trdelay: 0.15s;
    padding: 8px 10px;
    border-radius: inherit;
    transition: background-color 0.2s 0s;
    position: relative;
    transform: translateY(30px);
    opacity: 0;
  }

  .menu-list::after {
    content: "";
    position: absolute;
    top: 100%;
    left: 50%;
    transform: translateX(-50%);
    height: 1px;
    background-color: rgba(0, 0, 0, 0.3);
    width: 95%;
  }

  .menu-list:hover {
    background-color: rgb(223, 223, 223);
  }

  .inp:checked ~ .menu-container {
    clip-path: inset(10% 50% 90% 50% round 10px);
  }

  .inp:not(:checked) ~ .menu-container .menu-list {
    transform: translateY(0);
    opacity: 1;
  }

  .inp:not(:checked) ~ .menu-container .menu-list:nth-child(1) {
    transition:
      transform 0.4s var(--delay),
      opacity 0.4s var(--delay);
  }

  .inp:not(:checked) ~ .menu-container .menu-list:nth-child(2) {
    transition:
      transform 0.4s calc(var(--delay) + (var(--trdelay) * 1)),
      opacity 0.4s calc(var(--delay) + (var(--trdelay) * 1));
  }

  .inp:not(:checked) ~ .menu-container .menu-list:nth-child(3) {
    transition:
      transform 0.4s calc(var(--delay) + (var(--trdelay) * 2)),
      opacity 0.4s calc(var(--delay) + (var(--trdelay) * 2));
  }

  .inp:not(:checked) ~ .menu-container .menu-list:nth-child(4) {
    transition:
      transform 0.4s calc(var(--delay) + (var(--trdelay) * 3)),
      opacity 0.4s calc(var(--delay) + (var(--trdelay) * 3));
  }

  .bar-inp {
    -webkit-appearance: none;
    display: none;
    visibility: hidden;
  }

  .bar {
    display: flex;
    height: 50%;
    width: 20px;
    flex-direction: column;
    gap: 3px;
  }

  .bar-list {
    --transform: -25%;
    display: block;
    width: 100%;
    height: 3px;
    border-radius: 50px;
    background-color: white;
    transition: all 0.4s;
    position: relative;
  }

  .inp:not(:checked) ~ .bar > .top {
    transform-origin: top right;
    transform: translateY(var(--transform)) rotate(-45deg);
  }

  .inp:not(:checked) ~ .bar > .middle {
    transform: translateX(-50%);
    opacity: 0;
  }

  .inp:not(:checked) ~ .bar > .bottom {
    transform-origin: bottom right;
    transform: translateY(calc(var(--transform) * -1)) rotate(45deg);
  }
</style>

<template>
  <label class="main">
    Menu
    <input class="inp" checked="" type="checkbox" />
    <div class="bar">
      <span class="top bar-list"></span>
      <span class="middle bar-list"></span>
      <span class="bottom bar-list"></span>
    </div>
    <section class="menu-container">
      <div class="menu-list">Food</div>
      <div class="menu-list">Entertainment</div>
      <div class="menu-list">Blog</div>
      <div class="menu-list">Location</div>
    </section>
  </label>
</template>
```

</details>

<a id="example-7"></a>

<details>
<summary>lock 2</summary>

```html
<style scoped>
  /*------ Settings ------*/
  .container {
    --color: #a5a5b0;
    --size: 30px;
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
    cursor: pointer;
    font-size: var(--size);
    user-select: none;
    fill: var(--color);
  }

  .container .lock-open {
    position: absolute;
    animation: keyframes-fill .5s;
  }

  .container .lock {
    position: absolute;
    display: none;
    animation: keyframes-fill .5s;
  }

  /* ------ On check event ------ */
  .container input:checked ~ .lock-open {
    display: none;
  }

  .container input:checked ~ .lock {
    display: block;
  }

  /* ------ Hide the default checkbox ------ */
  .container input {
    position: absolute;
    opacity: 0;
    cursor: pointer;
    height: 0;
    width: 0;
  }

  /* ------ Animation ------ */
  @keyframes keyframes-fill {
    0% {
      transform: scale(0);
      opacity: 0;
    }

    50% {
      transform: scale(1.2);
    }
  }
</style>

<template>
  <label class="container">
    <input checked="checked" type="checkbox">
      <svg viewBox="0 0 576 512" height="1em" xmlns="http://www.w3.org/2000/svg" class="lock-open"><path d="M352 144c0-44.2 35.8-80 80-80s80 35.8 80 80v48c0 17.7 14.3 32 32 32s32-14.3 32-32V144C576 64.5 511.5 0 432 0S288 64.5 288 144v48H64c-35.3 0-64 28.7-64 64V448c0 35.3 28.7 64 64 64H384c35.3 0 64-28.7 64-64V256c0-35.3-28.7-64-64-64H352V144z"></path></svg>
      <svg viewBox="0 0 448 512" height="1em" xmlns="http://www.w3.org/2000/svg" class="lock"><path d="M144 144v48H304V144c0-44.2-35.8-80-80-80s-80 35.8-80 80zM80 192V144C80 64.5 144.5 0 224 0s144 64.5 144 144v48h16c35.3 0 64 28.7 64 64V448c0 35.3-28.7 64-64 64H64c-35.3 0-64-28.7-64-64V256c0-35.3 28.7-64 64-64H80z"></path></svg>
      </label>
</template>
```

</details>

<a id="example-8"></a>

<details>
<summary>lock</summary>

```html
<style scoped>
  /* From Uiverse.io by mobinkakei */
  .btn-lock {
    position: absolute;
    top: calc(50% - 32px);
    left: calc(50% - 32px);
    display: inline-block;
    background: #ffff;
    width: 64px;
    height: 64px;
    box-sizing: border-box;
    padding: 12px 0 0 18px;
    border-radius: 50%;
    cursor: pointer;
    -webkit-tap-highlight-color: transparent;
  }

  .btn-lock svg {
    fill: none;
    transform: translate3d(0, 0, 0);
  }

  .btn-lock svg .bling {
    stroke: #2d32aa;
    stroke-width: 2.5;
    stroke-linecap: round;
    stroke-dasharray: 3;
    stroke-dashoffset: 15;
    transition: all 0.3s ease;
  }

  .btn-lock svg .lock {
    stroke: #2d32aa;
    stroke-width: 4;
    stroke-linejoin: round;
    stroke-linecap: round;
    stroke-dasharray: 36;
    transition: all 0.4s ease;
  }

  .btn-lock svg .lockb {
    fill: #2d32aa;
    fill-rule: evenodd;
    clip-rule: evenodd;
    transform: rotate(8deg);
    transform-origin: 14px 20px;
    transition: all 0.2s ease;
  }

  #inpLock {
    display: none;
  }

  #inpLock:checked + label {
    background: #ffff;
  }

  #inpLock:checked + label svg {
    opacity: 1;
  }

  #inpLock:checked + label svg .bling {
    animation: bling6132 0.3s linear forwards;
    animation-delay: 0.2s;
  }

  #inpLock:checked + label svg .lock {
    stroke-dasharray: 48;
    animation: locked 0.3s linear forwards;
  }

  #inpLock:checked + label svg .lockb {
    transform: rotate(0);
    transform-origin: 14px 22px;
  }

  @keyframes bling6132 {
    50% {
      stroke-dasharray: 3;
      stroke-dashoffset: 12;
    }

    100% {
      stroke-dasharray: 3;
      stroke-dashoffset: 9;
    }
  }

  @keyframes locked {
    50% {
      transform: translateY(1px);
    }
  }
</style>

<template>
  <input id="inpLock" type="checkbox" />
  <label class="btn-lock" for="inpLock">
    <svg width="36" height="40" viewBox="0 0 36 40">
      <path
        class="lockb"
        d="M27 27C27 34.1797 21.1797 40 14 40C6.8203 40 1 34.1797 1 27C1 19.8203 6.8203 14 14 14C21.1797 14 27 19.8203 27 27ZM15.6298 26.5191C16.4544 25.9845 17 25.056 17 24C17 22.3431 15.6569 21 14 21C12.3431 21 11 22.3431 11 24C11 25.056 11.5456 25.9845 12.3702 26.5191L11 32H17L15.6298 26.5191Z"
      ></path>
      <path
        class="lock"
        d="M6 21V10C6 5.58172 9.58172 2 14 2V2C18.4183 2 22 5.58172 22 10V21"
      ></path>
      <path class="bling" d="M29 20L31 22"></path>
      <path class="bling" d="M31.5 15H34.5"></path>
      <path class="bling" d="M29 10L31 8"></path>
    </svg>
  </label>
</template>
```

</details>

<a id="example-9"></a>

<details>
<summary>neon checklist</summary>

```html
<style scoped>
  #checklist {
    --background: #303952;
    --text: #5d6474;
    --check: #cc29f0;
    --disabled: #d3c8de;
    --width: 100px;
    --height: 180px;
    --border-radius: 10px;
    background: var(--background);
    width: var(--width);
    height: var(--height);
    border-radius: var(--border-radius);
    position: relative;
    box-shadow: 0 10px 30px rgba(65, 72, 86, 0.05);
    padding: 30px 85px;
    display: grid;
    grid-template-columns: 30px auto;
    align-items: center;
    justify-content: center;
  }

  #checklist label {
    color: var(--text);
    position: relative;
    cursor: pointer;
    display: grid;
    align-items: center;
    width: fit-content;
    transition: color 0.3s ease;
    margin-right: 20px;
  }

  #checklist label::before,
  #checklist label::after {
    content: "";
    position: absolute;
  }

  #checklist label::before {
    height: 2px;
    width: 8px;
    left: -27px;
    background: var(--check);
    border-radius: 2px;
    transition: background 0.3s ease;
  }

  #checklist label:after {
    height: 4px;
    width: 4px;
    top: 8px;
    left: -25px;
    border-radius: 50%;
  }

  #checklist input[type="checkbox"] {
    -webkit-appearance: none;
    -moz-appearance: none;
    position: relative;
    height: 15px;
    width: 15px;
    outline: none;
    border: 0;
    margin: 0 15px 0 0;
    cursor: pointer;
    background: var(--background);
    display: grid;
    align-items: center;
    margin-right: 20px;
  }

  #checklist input[type="checkbox"]::before,
  #checklist input[type="checkbox"]::after {
    content: "";
    position: absolute;
    height: 2px;
    top: auto;
    background: var(--check);
    border-radius: 2px;
  }

  #checklist input[type="checkbox"]::before {
    width: 0px;
    right: 60%;
    transform-origin: right bottom;
  }

  #checklist input[type="checkbox"]::after {
    width: 0px;
    left: 40%;
    transform-origin: left bottom;
  }

  #checklist input[type="checkbox"]:checked::before {
    animation: check-01 0.4s ease forwards;
  }

  #checklist input[type="checkbox"]:checked::after {
    animation: check-02 0.4s ease forwards;
  }

  #checklist input[type="checkbox"]:checked + label {
    color: var(--disabled);
    animation: move 0.3s ease 0.1s forwards;
  }

  #checklist input[type="checkbox"]:checked + label::before {
    background: var(--disabled);
    animation: slice 0.4s ease forwards;
  }

  #checklist input[type="checkbox"]:checked + label::after {
    animation: firework 0.5s ease forwards 0.1s;
  }

  @keyframes move {
    50% {
      padding-left: 8px;
      padding-right: 0px;
    }

    100% {
      padding-right: 4px;
    }
  }

  @keyframes slice {
    60% {
      width: 100%;
      left: 4px;
    }

    100% {
      width: 100%;
      left: -2px;
      padding-left: 0;
    }
  }

  @keyframes check-01 {
    0% {
      width: 4px;
      top: auto;
      transform: rotate(0);
    }

    50% {
      width: 0px;
      top: auto;
      transform: rotate(0);
    }

    51% {
      width: 0px;
      top: 8px;
      transform: rotate(45deg);
    }

    100% {
      width: 5px;
      top: 8px;
      transform: rotate(45deg);
    }
  }

  @keyframes check-02 {
    0% {
      width: 4px;
      top: auto;
      transform: rotate(0);
    }

    50% {
      width: 0px;
      top: auto;
      transform: rotate(0);
    }

    51% {
      width: 0px;
      top: 8px;
      transform: rotate(-45deg);
    }

    100% {
      width: 10px;
      top: 8px;
      transform: rotate(-45deg);
    }
  }

  @keyframes firework {
    0% {
      opacity: 1;
      box-shadow: 0 0 0 -2px #4f29f0, 0 0 0 -2px #4f29f0, 0 0 0 -2px #4f29f0,
        0 0 0 -2px #4f29f0, 0 0 0 -2px #4f29f0, 0 0 0 -2px #4f29f0;
    }

    30% {
      opacity: 1;
    }

    100% {
      opacity: 0;
      box-shadow: 0 -15px 0 0px #4f29f0, 14px -8px 0 0px #4f29f0,
        14px 8px 0 0px #4f29f0, 0 15px 0 0px #4f29f0, -14px 8px 0 0px #4f29f0,
        -14px -8px 0 0px #4f29f0;
    }
  }
</style>

<template>
  <div id="checklist">
    <input checked="" value="1" name="r" type="checkbox" id="01" />
    <label for="01">Bread</label>
    <input value="2" name="r" type="checkbox" id="02" />
    <label for="02">Cheese</label>
    <input value="3" name="r" type="checkbox" id="03" />
    <label for="03">Coffee</label>
  </div>
</template>
```

</details>

<a id="example-10"></a>

<details>
<summary>ripple checklist</summary>

```html
<style scoped>
  :root {
    --paper: #f4ecd8;
    --paper-edge: #e8dcbe;
    --ink: #23324a;
    --ink-soft: #5b6b85;
    --stamp-red: #a13d2b;
    --line: rgba(35, 50, 74, 0.22);
  }

  .sheet {
    position: relative;
    width: 380px;
    padding: 46px 52px;
    background: repeating-linear-gradient(
        0deg,
        rgba(35, 50, 74, 0.025) 0px,
        rgba(35, 50, 74, 0.025) 1px,
        transparent 1px,
        transparent 26px
      ),
      radial-gradient(
        ellipse at 15% 10%,
        rgba(255, 255, 255, 0.5),
        transparent 45%
      ),
      radial-gradient(
        ellipse at 85% 90%,
        rgba(120, 90, 50, 0.08),
        transparent 50%
      ),
      var(--paper);
    box-shadow:
      0 1px 0 rgba(255, 255, 255, 0.5) inset,
      0 2px 4px rgba(90, 70, 40, 0.15),
      0 25px 45px -25px rgba(35, 25, 10, 0.45);
    border-radius: 2px;
  }

  .sheet::before,
  .sheet::after {
    content: "";
    position: absolute;
    left: 0;
    right: 0;
    height: 10px;
    background: var(--paper);
    background-image: linear-gradient(135deg, var(--paper) 50%, transparent 50%),
      linear-gradient(45deg, var(--paper) 50%, transparent 50%);
    background-size: 14px 14px;
    background-repeat: repeat-x;
  }
  .sheet::before {
    top: -9px;
  }
  .sheet::after {
    bottom: -9px;
    transform: scaleY(-1);
  }

  .sheet h1 {
    margin: 0 0 26px;
    font-size: 15px;
    font-weight: 600;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: var(--ink-soft);
    border-bottom: 1px dashed var(--line);
    padding-bottom: 14px;
  }

  .item {
    display: flex;
    align-items: flex-start;
    gap: 16px;
    padding: 11px 0;
  }

  .stamp-checkbox {
    position: relative;
    width: 28px;
    height: 28px;
    flex-shrink: 0;
    margin-top: 1px;
  }

  .stamp-checkbox input {
    position: absolute;
    inset: 0;
    opacity: 0;
    margin: 0;
    cursor: pointer;
    z-index: 2;
  }

  .stamp-checkbox .box {
    position: absolute;
    inset: 0;
    border: 2px solid var(--ink-soft);
    border-radius: 3px 5px 4px 6px;
    background: radial-gradient(
        ellipse at 30% 20%,
        rgba(255, 255, 255, 0.6),
        transparent 60%
      ),
      var(--paper-edge);
    box-shadow: inset 0 1px 2px rgba(35, 50, 74, 0.12);
    transition:
      border-color 0.25s ease,
      transform 0.15s ease,
      background 0.25s ease;
  }

  .stamp-checkbox input:active ~ .box {
    transform: scale(0.9);
  }

  .stamp-checkbox .mark {
    position: absolute;
    inset: -6px;
    pointer-events: none;
  }

  .stamp-checkbox .mark path {
    fill: none;
    stroke: var(--stamp-red);
    stroke-width: 5;
    stroke-linecap: round;
    stroke-linejoin: round;
    stroke-dasharray: 40;
    stroke-dashoffset: 40;
    transition: stroke-dashoffset 0.35s ease 0.05s;
  }

  .stamp-checkbox .ring {
    position: absolute;
    inset: -8px;
    border-radius: 50%;
    border: 2px solid var(--stamp-red);
    opacity: 0;
    transform: scale(0.6);
  }

  .stamp-checkbox input:checked ~ .box {
    border-color: var(--stamp-red);
    background: #f9f1e2;
  }

  .stamp-checkbox input:checked ~ .mark path {
    stroke-dashoffset: 0;
  }

  .stamp-checkbox input:checked ~ .ring {
    animation: stampThump 0.5s ease forwards;
  }

  .stamp-checkbox input:focus-visible ~ .box {
    outline: 2px solid var(--ink);
    outline-offset: 3px;
  }

  @keyframes stampThump {
    0% {
      opacity: 0.9;
      transform: scale(1.4);
    }
    60% {
      opacity: 0.5;
      transform: scale(0.95);
    }
    100% {
      opacity: 0;
      transform: scale(1.1);
    }
  }

  .item label {
    color: var(--ink);
    font-size: 16px;
    line-height: 28px;
    cursor: pointer;
    user-select: none;
    transition: color 0.25s ease;
  }

  .stamp-checkbox input:checked ~ label {
    color: var(--ink-soft);
    text-decoration: line-through;
    text-decoration-color: var(--stamp-red);
    text-decoration-thickness: 1.5px;
  }
</style>

<template>
  <div class="sheet">
    <div class="item">
      <span class="stamp-checkbox">
        <input type="checkbox" id="c1" />
        <span class="box"></span>
        <svg class="mark" viewBox="0 0 30 30">
          <path d="M7 15 L13 21 L23 8"></path>
        </svg>
        <span class="ring"></span>
      </span>
      <label for="c1">Brew some tea</label>
    </div>

    <div class="item">
      <span class="stamp-checkbox">
        <input type="checkbox" id="c2" />
        <span class="box"></span>
        <svg class="mark" viewBox="0 0 30 30">
          <path d="M7 15 L13 21 L23 8"></path>
        </svg>
        <span class="ring"></span>
      </span>
      <label for="c2">Read a chapter</label>
    </div>

    <div class="item">
      <span class="stamp-checkbox">
        <input type="checkbox" id="c3" />
        <span class="box"></span>
        <svg class="mark" viewBox="0 0 30 30">
          <path d="M7 15 L13 21 L23 8"></path>
        </svg>
        <span class="ring"></span>
      </span>
      <label for="c3">Water the plants</label>
    </div>
  </div>
</template>
```

</details>

<a id="example-11"></a>

<details>
<summary>shape box to done</summary>

```html
<style scoped>
  .container {
    cursor: pointer;
  }

  .container input {
    display: none;
  }

  .container svg {
    overflow: visible;
  }

  .path {
    fill: none;
    stroke: white;
    stroke-width: 6;
    stroke-linecap: round;
    stroke-linejoin: round;
    transition: stroke-dasharray 0.5s ease, stroke-dashoffset 0.5s ease;
    stroke-dasharray: 241 9999999;
    stroke-dashoffset: 0;
  }

  .container input:checked ~ svg .path {
    stroke-dasharray: 70.5096664428711 9999999;
    stroke-dashoffset: -262.2723388671875;
  }
</style>

<template>
  <label class="container">
    <input type="checkbox">
    <svg viewBox="0 0 64 64" height="2em" width="2em">
      <path d="M 0 16 V 56 A 8 8 90 0 0 8 64 H 56 A 8 8 90 0 0 64 56 V 8 A 8 8 90 0 0 56 0 H 8 A 8 8 90 0 0 0 8 V 16 L 32 48 L 64 16 V 8 A 8 8 90 0 0 56 0 H 8 A 8 8 90 0 0 0 8 V 56 A 8 8 90 0 0 8 64 H 56 A 8 8 90 0 0 64 56 V 16" pathLength="575.0541381835938" class="path"></path>
    </svg>
  </label>
</template>
```

</details>

<a id="example-12"></a>

<details>
<summary>simple play stop</summary>

```html
<style scoped>
  /*------ Settings ------*/
  .container {
    --color: #ffffff;
    --size: 45px;
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
    cursor: pointer;
    font-size: var(--size);
    user-select: none;
    fill: var(--color);
  }

  .container .play {
    position: absolute;
    animation: keyframes-fill 0.3s;
  }

  .container .pause {
    position: absolute;
    display: none;
    animation: keyframes-fill 0.3s;
  }

  /* ------ On check event ------ */
  .container input:checked ~ .play {
    display: none;
  }

  .container input:checked ~ .pause {
    display: block;
  }

  /* ------ Hide the default checkbox ------ */
  .container input {
    position: absolute;
    opacity: 0;
    cursor: pointer;
    height: 0;
    width: 0;
  }

  /* ------ Animation ------ */
  @keyframes keyframes-fill {
    0% {
      transform: scale(0.5);
      opacity: 0;
    }

    50% {
      transform: scale(1.1);
    }
  }
</style>

<template>
  <label class="container">
    <input checked="checked" type="checkbox" />
    <svg
      viewBox="0 0 384 512"
      height="1em"
      xmlns="http://www.w3.org/2000/svg"
      class="play"
    >
      <path
        d="M73 39c-14.8-9.1-33.4-9.4-48.5-.9S0 62.6 0 80V432c0 17.4 9.4 33.4 24.5 41.9s33.7 8.1 48.5-.9L361 297c14.3-8.7 23-24.2 23-41s-8.7-32.2-23-41L73 39z"
      ></path>
    </svg>
    <svg
      viewBox="0 0 320 512"
      height="1em"
      xmlns="http://www.w3.org/2000/svg"
      class="pause"
    >
      <path
        d="M48 64C21.5 64 0 85.5 0 112V400c0 26.5 21.5 48 48 48H80c26.5 0 48-21.5 48-48V112c0-26.5-21.5-48-48-48H48zm192 0c-26.5 0-48 21.5-48 48V400c0 26.5 21.5 48 48 48h32c26.5 0 48-21.5 48-48V112c0-26.5-21.5-48-48-48H240z"
      ></path>
    </svg>
  </label>
</template>
```

</details>

<a id="example-13"></a>

<details>
<summary>sketch done</summary>

```html
<style scoped>
  .checkbox-wrapper input[type="checkbox"] {
    visibility: hidden;
    display: none;
  }

  .checkbox-wrapper *,
    .checkbox-wrapper ::after,
    .checkbox-wrapper ::before {
    box-sizing: border-box;
    user-select: none;
  }

  .checkbox-wrapper {
    position: relative;
    display: block;
    overflow: hidden;
  }

  .checkbox-wrapper .label {
    cursor: pointer;
  }

  .checkbox-wrapper .check {
    width: 50px;
    height: 50px;
    position: absolute;
    opacity: 0;
  }

  .checkbox-wrapper .label svg {
    vertical-align: middle;
  }

  .checkbox-wrapper .path1 {
    stroke-dasharray: 400;
    stroke-dashoffset: 400;
    transition: .5s stroke-dashoffset;
    opacity: 0;
  }

  .checkbox-wrapper .check:checked + label svg g path {
    stroke-dashoffset: 0;
    opacity: 1;
  }
</style>

<template>
  <div class="checkbox-wrapper">
    <input checked="" type="checkbox" class="check" id="check1-61">
    <label for="check1-61" class="label">
      <svg width="45" height="45" viewBox="0 0 95 95">
        <rect x="30" y="20" width="50" height="50" stroke="black" fill="none"></rect>
        <g transform="translate(0,-952.36222)">
          <path d="m 56,963 c -102,122 6,9 7,9 17,-5 -66,69 -38,52 122,-77 -7,14 18,4 29,-11 45,-43 23,-4" stroke="black" stroke-width="3" fill="none" class="path1"></path>
        </g>
      </svg>
      <span>Checkbox</span>
    </label>
  </div>
</template>
```

</details>

<a id="example-14"></a>

<details>
<summary>star</summary>

```html
<style scoped>
  .container input {
    position: absolute;
    opacity: 0;
    cursor: pointer;
    height: 0;
    width: 0;
  }

  .container {
    display: block;
    position: relative;
    cursor: pointer;
    user-select: none;
  }

  .container svg {
    position: relative;
    top: 0;
    left: 0;
    height: 50px;
    width: 50px;
    transition: all 0.3s;
    fill: #666;
  }

  .container svg:hover {
    transform: scale(1.1);
  }

  .container input:checked ~ svg {
    fill: #ffeb49;
  }
</style>

<template>
  <label class="container">
    <input type="checkbox">
    <svg height="24px" id="Layer_1" version="1.2" viewBox="0 0 24 24" width="24px" xml:space="preserve" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"><g><g><path d="M9.362,9.158c0,0-3.16,0.35-5.268,0.584c-0.19,0.023-0.358,0.15-0.421,0.343s0,0.394,0.14,0.521    c1.566,1.429,3.919,3.569,3.919,3.569c-0.002,0-0.646,3.113-1.074,5.19c-0.036,0.188,0.032,0.387,0.196,0.506    c0.163,0.119,0.373,0.121,0.538,0.028c1.844-1.048,4.606-2.624,4.606-2.624s2.763,1.576,4.604,2.625    c0.168,0.092,0.378,0.09,0.541-0.029c0.164-0.119,0.232-0.318,0.195-0.505c-0.428-2.078-1.071-5.191-1.071-5.191    s2.353-2.14,3.919-3.566c0.14-0.131,0.202-0.332,0.14-0.524s-0.23-0.319-0.42-0.341c-2.108-0.236-5.269-0.586-5.269-0.586    s-1.31-2.898-2.183-4.83c-0.082-0.173-0.254-0.294-0.456-0.294s-0.375,0.122-0.453,0.294C10.671,6.26,9.362,9.158,9.362,9.158z"></path></g></g></svg>
  </label>
</template>
```

</details>
