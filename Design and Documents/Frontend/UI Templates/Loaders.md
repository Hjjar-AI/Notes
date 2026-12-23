---
title: UI Templates - Loaders
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 15:22:07Z
---

# UI Templates - Loaders

29 complete examples. Use the index to jump to a design, then expand its source. Each example retains its code and comments.

## Example index

| Example | Example | Example |
|---|---|---|
| [0-9](#example-1) | [ECG](#example-2) | [basic rotatory dots](#example-3) |
| [circle to triangle hop](#example-4) | [circle with tip](#example-5) | [clock](#example-6) |
| [cogwheel-like sticks](#example-7) | [components loading](#example-8) | [fadding arrows](#example-9) |
| [flipping letters](#example-10) | [flying jetman](#example-11) | [gallery loading](#example-12) |
| [hello users](#example-13) | [moving circle over text](#example-14) | [reverse ecg](#example-15) |
| [rotatory smile](#example-16) | [simple num matrix](#example-17) | [standard circle](#example-18) |
| [standard thin bar](#example-19) | [striped hr bar](#example-20) | [sun cloud](#example-21) |
| [svg drawing](#example-22) | [tech transform](#example-23) | [thin bar](#example-24) |
| [thin blue circle](#example-25) | [two reverse short barts](#example-26) | [voice loading](#example-27) |
| [wheel elastic loader](#example-28) | [windmill toy](#example-29) |  |

## Complete examples

<a id="example-1"></a>

<details>
<summary>0-9</summary>

```html
<style scoped>
  #timer {
    display: grid;
    grid-template-columns: repeat(3, 25px);
    grid-template-rows: repeat(5, 25px);
    gap: 10px;
    position: absolute;
    grid-template-areas:
      "div1 div2 div3"
      "div4 div5 div6"
      "div7 div8 div9"
      "div10 div11 div12"
      "div13 div14 div15";
  }

  #div1,
  #div2,
  #div3,
  #div4,
  #div5,
  #div6,
  #div7,
  #div8,
  #div9,
  #div10,
  #div11,
  #div12,
  #div13,
  #div14,
  #div15 {
    background-color: rgb(243, 243, 243);
    border-radius: 5px;
  }

  #div1 {
    grid-area: div1;
    animation: div1 10s both infinite;
  }

  @keyframes div1 {
    0% {
      transform: translateX(0);
    }

    10% {
      transform: translateX(70px);
    }

    20% {
      transform: translateX(0);
    }

    30% {
      transform: translateX(0);
    }

    40% {
      transform: translateX(0);
    }

    50% {
      transform: translateX(0);
    }

    60% {
      transform: translateX(0);
    }

    70% {
      transform: translateX(0);
    }

    80% {
      transform: translateX(0);
    }

    90% {
      transform: translateX(0);
    }

    100% {
      transform: translateX(0);
    }
  }

  #div2 {
    grid-area: div2;
    animation: div2 10s both infinite;
  }

  @keyframes div2 {
    0% {
      transform: translateX(0);
    }

    10% {
      transform: translateX(35px);
    }

    20% {
      transform: translateX(0);
    }

    30% {
      transform: translateX(0);
    }

    40% {
      transform: translateX(35px);
    }

    50% {
      transform: translateX(0);
    }

    60% {
      transform: translateX(0);
    }

    70% {
      transform: translateX(0);
    }

    80% {
      transform: translateX(0);
    }

    90% {
      transform: translateX(0);
    }

    100% {
      transform: translateX(0);
    }
  }

  #div3 {
    grid-area: div3;
  }

  #div4 {
    grid-area: div4;
    animation: div4 10s both infinite;
  }

  @keyframes div4 {
    0% {
      transform: translateX(0);
    }

    10% {
      transform: translateX(70px);
    }

    20% {
      transform: translateX(70px);
    }

    30% {
      transform: translateX(70px);
    }

    40% {
      transform: translateX(0);
    }

    50% {
      transform: translateX(0);
    }

    60% {
      transform: translateX(0);
    }

    70% {
      transform: translateX(70px);
    }

    80% {
      transform: translateX(0);
    }

    90% {
      transform: translateX(0);
    }

    100% {
      transform: translateX(0);
    }
  }

  #div5 {
    grid-area: div5;
    display: none;
  }

  #div6 {
    grid-area: div6;
    animation: div6 10s both infinite;
  }

  @keyframes div6 {
    0% {
      transform: translateX(0);
    }

    10% {
      transform: translateX(0);
    }

    20% {
      transform: translateX(0);
    }

    30% {
      transform: translateX(0);
    }

    40% {
      transform: translateX(0);
    }

    50% {
      transform: translateX(-70px);
    }

    60% {
      transform: translateX(-70px);
    }

    70% {
      transform: translateX(0);
    }

    80% {
      transform: translateX(0);
    }

    90% {
      transform: translateX(0);
    }

    100% {
      transform: translateX(0);
    }
  }

  #div7 {
    grid-area: div7;
    animation: div7 10s both infinite;
  }

  @keyframes div7 {
    0% {
      transform: translateX(0);
    }

    10% {
      transform: translateX(70px);
    }

    20% {
      transform: translateX(0);
    }

    30% {
      transform: translateX(0);
    }

    40% {
      transform: translateX(0);
    }

    50% {
      transform: translateX(0);
    }

    60% {
      transform: translateX(0);
    }

    70% {
      transform: translateX(70px);
    }

    80% {
      transform: translateX(0);
    }

    90% {
      transform: translateX(0);
    }

    100% {
      transform: translateX(0);
    }
  }

  #div8 {
    grid-area: div8;
    animation: div8 10s both infinite;
  }

  @keyframes div8 {
    0% {
      transform: translateX(35px);
    }

    10% {
      transform: translateX(35px);
    }

    20% {
      transform: translateX(0);
    }

    30% {
      transform: translateX(0);
    }

    40% {
      transform: translateX(0);
    }

    50% {
      transform: translateX(0);
    }

    60% {
      transform: translateX(0);
    }

    70% {
      transform: translateX(35px);
    }

    80% {
      transform: translateX(0);
    }

    90% {
      transform: translateX(0);
    }

    100% {
      transform: translateX(35px);
    }
  }

  #div9 {
    grid-area: div9;
  }

  #div10 {
    grid-area: div10;
    animation: div10 10s both infinite;
  }

  @keyframes div10 {
    0% {
      transform: translateX(0);
    }

    10% {
      transform: translateX(70px);
    }

    20% {
      transform: translateX(0);
    }

    30% {
      transform: translateX(70px);
    }

    40% {
      transform: translateX(70px);
    }

    50% {
      transform: translateX(70px);
    }

    60% {
      transform: translateX(0);
    }

    70% {
      transform: translateX(70px);
    }

    80% {
      transform: translateX(0);
    }

    90% {
      transform: translateX(70px);
    }

    100% {
      transform: translateX(0);
    }
  }

  #div11 {
    grid-area: div11;
    display: none;
  }

  #div12 {
    grid-area: div12;
    animation: div12 10s both infinite;
  }

  @keyframes div12 {
    0% {
      transform: translateX(0);
    }

    10% {
      transform: translateX(0);
    }

    20% {
      transform: translateX(-70px);
    }

    30% {
      transform: translateX(0);
    }

    40% {
      transform: translateX(0);
    }

    50% {
      transform: translateX(0);
    }

    60% {
      transform: translateX(0);
    }

    70% {
      transform: translateX(0);
    }

    80% {
      transform: translateX(0);
    }

    90% {
      transform: translateX(0);
    }

    100% {
      transform: translateX(0);
    }
  }

  #div13 {
    grid-area: div13;
    animation: div13 10s both infinite;
  }

  @keyframes div13 {
    0% {
      transform: translateX(0);
    }

    10% {
      transform: translateX(70px);
    }

    20% {
      transform: translateX(0);
    }

    30% {
      transform: translateX(0);
    }

    40% {
      transform: translateX(70px);
    }

    50% {
      transform: translateX(0);
    }

    60% {
      transform: translateX(0);
    }

    70% {
      transform: translateX(70px);
    }

    80% {
      transform: translateX(0);
    }

    90% {
      transform: translateX(0);
    }

    100% {
      transform: translateX(0);
    }
  }

  #div14 {
    grid-area: div14;
    animation: div14 10s both infinite;
  }

  @keyframes div14 {
    0% {
      transform: translateX(0);
    }

    10% {
      transform: translateX(35px);
    }

    20% {
      transform: translateX(0);
    }

    30% {
      transform: translateX(0);
    }

    40% {
      transform: translateX(35px);
    }

    50% {
      transform: translateX(0);
    }

    60% {
      transform: translateX(0);
    }

    70% {
      transform: translateX(35px);
    }

    80% {
      transform: translateX(0);
    }

    90% {
      transform: translateX(0);
    }

    100% {
      transform: translateX(0);
    }
  }

  #div15 {
    grid-area: div15;
  }
</style>

<template>
  <div id="timer">
    <div id="div1"></div>
    <div id="div2"></div>
    <div id="div3"></div>
    <div id="div4"></div>
    <div id="div5"></div>
    <div id="div6"></div>
    <div id="div7"></div>
    <div id="div8"></div>
    <div id="div9"></div>
    <div id="div10"></div>
    <div id="div11"></div>
    <div id="div12"></div>
    <div id="div13"></div>
    <div id="div14"></div>
    <div id="div15"></div>
  </div>
</template>
```

</details>

<a id="example-2"></a>

<details>
<summary>ECG</summary>

```html
<style scoped>
  .loader {
    --dasharray: 814;
    position: relative;
    width: 100%;
    max-width: 550px;
    height: 206px;
    background: transparent none;
    display: flex;
    align-items: center;
    justify-content: center;
  }

  .loader svg {
    position: absolute;
    width: 100%;
    max-width: 550px;
    height: auto;
  }
  .loader svg path {
    stroke-dasharray: var(--dasharray);
    -webkit-animation: heartRate 5s infinite linear forwards;
    animation: heartRate 5s infinite linear forwards;
  }

  @-webkit-keyframes heartRate {
    from {
      stroke-dashoffset: var(--dasharray);
    }
    to {
      stroke-dashoffset: calc(var(--dasharray) * -1px);
    }
  }
  @keyframes heartRate {
    from {
      stroke-dashoffset: var(--dasharray);
    }
    to {
      stroke-dashoffset: calc(var(--dasharray) * -1px);
    }
  }
</style>

<template>
  <div class="loader">
    <svg
      xmlns:xlink="https://www.w3.org/1999/xlink"
      xmlns="https://www.w3.org/2000/svg"
      width="550"
      height="210"
      viewBox="0 0 550 210"
    >
      <path
        d="m0,130.08h44.51c7.08-3.45,11.54-24.65,19.42-24.81s13.23,22.54,21.03,24.81c10.03,2.92,29.69-14.6,39.91-12.4,4.58.98,9.34,12.36,14.02,12.4,3.54.03,7.25-9.31,10.79-9.17,3.24.13,6.17,7.93,9.17,9.17s9.68-1.48,12.4,0c2.4,1.3,3.45,10.3,5.93,9.17,3.23-1.48,2.82-103.01,8.09-103.01,6.96,0,12.35,137.53,16.72,137.53,3.9,0-.09-36.61,8.49-43.69,3.41-2.81,13.69,1.93,17.66,0,7.17-3.49,11.72-24.71,19.69-25.08,8.62-.4,15.39,22.86,23.73,25.08,8.99,2.38,26.51-12.76,35.6-10.79,5.58,1.21,11.46,15.82,17.12,15.1,3.88-.49,4.87-12.59,8.76-12.94,3.01-.28,5.7,7.46,8.49,8.63s9.75-1.43,12.54,0,4.03,9.39,7.01,9.71c4.98.54,2.64-103.55,8.63-103.55,5.16,0,8.8,111.51,12.94,111.64,5.02.16,5.01-15.2,9.3-17.8s15.02,2.06,19.42,0c7.39-3.46,12.74-25.17,20.9-25.08,8.97.09,13.68,25.85,22.38,28.04,9.17,2.31,25.4-15.93,34.79-14.83,4.95.58,11.31,10.3,16.04,11.87h44.51"
        stroke-linejoin="round"
        stroke-width="2"
        fill="none"
        stroke="#DE6262"
      ></path>
    </svg>
  </div>
</template>
```

</details>

<a id="example-3"></a>

<details>
<summary>basic rotatory dots</summary>

```html
<style scoped>
  .spinner {
    --d: 24.6px;
    width: 4.5px;
    height: 4.5px;
    border-radius: 50%;
    color: #474bff;
    box-shadow: calc(1*var(--d))      calc(0*var(--d))     0 0,
            calc(0.707*var(--d))  calc(0.707*var(--d)) 0 1.1px,
            calc(0*var(--d))      calc(1*var(--d))     0 2.2px,
            calc(-0.707*var(--d)) calc(0.707*var(--d)) 0 3.4px,
            calc(-1*var(--d))     calc(0*var(--d))     0 4.5px,
            calc(-0.707*var(--d)) calc(-0.707*var(--d))0 5.6px,
            calc(0*var(--d))      calc(-1*var(--d))    0 6.7px;
    animation: spinner-a90wxe 1s infinite steps(8);
  }

  @keyframes spinner-a90wxe {
    100% {
      transform: rotate(1turn);
    }
  }
</style>

<template>
  <div class="spinner"></div>
</template>
```

</details>

<a id="example-4"></a>

<details>
<summary>circle to triangle hop</summary>

```html
<style scoped>
  .pl,
  .pl__worm {
    animation-duration: 3s;
    animation-iteration-count: infinite;
  }

  .pl {
    animation-name: bump9;
    animation-timing-function: linear;
    width: 8em;
    height: 8em;
  }

  .pl__ring {
    stroke: hsla(var(--hue),10%,10%,0.1);
    transition: stroke 0.3s;
  }

  .pl__worm {
    animation-name: worm9;
    animation-timing-function: cubic-bezier(0.42,0.17,0.75,0.83);
  }

  /* Animations */
  @keyframes bump9 {
    from,
    42%,
    46%,
    51%,
    55%,
    59%,
    63%,
    67%,
    71%,
    74%,
    78%,
    81%,
    85%,
    88%,
    92%,
    to {
      transform: translate(0,0);
    }

    44% {
      transform: translate(1.33%,6.75%);
    }

    53% {
      transform: translate(-16.67%,-0.54%);
    }

    61% {
      transform: translate(3.66%,-2.46%);
    }

    69% {
      transform: translate(-0.59%,15.27%);
    }

    76% {
      transform: translate(-1.92%,-4.68%);
    }

    83% {
      transform: translate(9.38%,0.96%);
    }

    90% {
      transform: translate(-4.55%,1.98%);
    }
  }

  @keyframes worm9 {
    from {
      stroke-dashoffset: 10;
    }

    25% {
      stroke-dashoffset: 295;
    }

    to {
      stroke-dashoffset: 1165;
    }
  }
</style>

<template>
  <svg class="pl" viewBox="0 0 128 128" width="128px" height="128px" xmlns="http://www.w3.org/2000/svg">
      <defs>
          <linearGradient id="pl-grad" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="hsl(193,90%,55%)"></stop>
              <stop offset="100%" stop-color="hsl(223,90%,55%)"></stop>
          </linearGradient>
      </defs>
      <circle class="pl__ring" r="56" cx="64" cy="64" fill="none" stroke="hsla(0,10%,10%,0.1)" stroke-width="16" stroke-linecap="round"></circle>
      <path class="pl__worm" d="M92,15.492S78.194,4.967,66.743,16.887c-17.231,17.938-28.26,96.974-28.26,96.974L119.85,59.892l-99-31.588,57.528,89.832L97.8,19.349,13.636,88.51l89.012,16.015S81.908,38.332,66.1,22.337C50.114,6.156,36,15.492,36,15.492a56,56,0,1,0,56,0Z" fill="none" stroke="url(#pl-grad)" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="44 1111" stroke-dashoffset="10"></path>
  </svg>
</template>
```

</details>

<a id="example-5"></a>

<details>
<summary>circle with tip</summary>

```html
<style scoped>
  .loader {
    width: 4rem;
    height: 4rem;
    border-radius: 50%;
    box-sizing: border-box;
    border-top: 8px solid #fff;
    border-left: 8px solid #fff;
    border-right: 8px solid #ff00;
    animation: loader .7s infinite linear;
  }

  @keyframes loader {
    to {
      transform: rotate(360deg);
    }
  }
</style>

<template>
  <div class="loader"></div>
</template>
```

</details>

<a id="example-6"></a>

<details>
<summary>clock</summary>

```html
<style scoped>
  .loader {
    position: relative;
    transform: scale(2);
    border-radius: 50%;
    border: 1px solid;
    width: 30px;
    height: 30px;
    color: white;
  }

  .loader::after {
    position: absolute;
    width: 0px;
    height: 10px;
    display: block;
    border-left: 1px solid #fff;
    content: '';
    left: 14px;
    border-radius: 1px;
    top: 4px;
    animation-duration: 1s;
  }

  .loader::before {
    position: absolute;
    width: 0px;
    height: 10px;
    display: block;
    border-left: 1px solid #fff;
    content: '';
    left: 14px;
    border-radius: 1px;
    top: 4px;
    animation-duration: 40s;
  }

  .loader::before,.loader::after {
    transform-origin: bottom;
    animation-name: dial;
    animation-iteration-count: infinite;
    animation-timing-function: linear;
  }

  @keyframes dial {
    0% {
      transform: rotate(0deg);
    }

    100% {
      transform: rotate(360deg);
    }
  }
</style>

<template>
  <div class="loader"></div>
</template>
```

</details>

<a id="example-7"></a>

<details>
<summary>cogwheel-like sticks</summary>

```html
<style scoped>
  .spinner {
    position: absolute;
    width: 9px;
    height: 9px;
  }

  .spinner div {
    position: absolute;
    width: 50%;
    height: 150%;
    background: #000000;
    transform: rotate(calc(var(--rotation) * 1deg)) translate(0, calc(var(--translation) * 1%));
    animation: spinner-fzua35 1s calc(var(--delay) * 1s) infinite ease;
  }

  .spinner div:nth-child(1) {
    --delay: 0.1;
    --rotation: 36;
    --translation: 150;
  }

  .spinner div:nth-child(2) {
    --delay: 0.2;
    --rotation: 72;
    --translation: 150;
  }

  .spinner div:nth-child(3) {
    --delay: 0.3;
    --rotation: 108;
    --translation: 150;
  }

  .spinner div:nth-child(4) {
    --delay: 0.4;
    --rotation: 144;
    --translation: 150;
  }

  .spinner div:nth-child(5) {
    --delay: 0.5;
    --rotation: 180;
    --translation: 150;
  }

  .spinner div:nth-child(6) {
    --delay: 0.6;
    --rotation: 216;
    --translation: 150;
  }

  .spinner div:nth-child(7) {
    --delay: 0.7;
    --rotation: 252;
    --translation: 150;
  }

  .spinner div:nth-child(8) {
    --delay: 0.8;
    --rotation: 288;
    --translation: 150;
  }

  .spinner div:nth-child(9) {
    --delay: 0.9;
    --rotation: 324;
    --translation: 150;
  }

  .spinner div:nth-child(10) {
    --delay: 1;
    --rotation: 360;
    --translation: 150;
  }

  @keyframes spinner-fzua35 {
    0%, 10%, 20%, 30%, 50%, 60%, 70%, 80%, 90%, 100% {
      transform: rotate(calc(var(--rotation) * 1deg)) translate(0, calc(var(--translation) * 1%));
    }

    50% {
      transform: rotate(calc(var(--rotation) * 1deg)) translate(0, calc(var(--translation) * 1.5%));
    }
  }
</style>

<template>
  <div class="spinner">
    <div></div>   
    <div></div>    
    <div></div>    
    <div></div>    
    <div></div>    
    <div></div>    
    <div></div>    
    <div></div>    
    <div></div>    
    <div></div>    
  </div>
</template>
```

</details>

<a id="example-8"></a>

<details>
<summary>components loading</summary>

```html
<style scoped>
  .card {
    /* color used to softly clip top and bottom of the .words container */
    --bg-color: #111;
    background-color: var(--bg-color);
    padding: 1rem 2rem;
    border-radius: 1.25rem;
  }
  .loader {
    color: rgb(124, 124, 124);
    font-family: "Poppins", sans-serif;
    font-weight: 500;
    font-size: 25px;
    -webkit-box-sizing: content-box;
    box-sizing: content-box;
    height: 40px;
    padding: 10px 10px;
    display: -webkit-box;
    display: -ms-flexbox;
    display: flex;
    border-radius: 8px;
  }

  .words {
    overflow: hidden;
    position: relative;
  }
  .words::after {
    content: "";
    position: absolute;
    inset: 0;
    background: linear-gradient(
      var(--bg-color) 10%,
      transparent 30%,
      transparent 70%,
      var(--bg-color) 90%
    );
    z-index: 20;
  }

  .word {
    display: block;
    height: 100%;
    padding-left: 6px;
    color: #956afa;
    animation: spin_4991 4s infinite;
  }

  @keyframes spin_4991 {
    10% {
      -webkit-transform: translateY(-102%);
      transform: translateY(-102%);
    }

    25% {
      -webkit-transform: translateY(-100%);
      transform: translateY(-100%);
    }

    35% {
      -webkit-transform: translateY(-202%);
      transform: translateY(-202%);
    }

    50% {
      -webkit-transform: translateY(-200%);
      transform: translateY(-200%);
    }

    60% {
      -webkit-transform: translateY(-302%);
      transform: translateY(-302%);
    }

    75% {
      -webkit-transform: translateY(-300%);
      transform: translateY(-300%);
    }

    85% {
      -webkit-transform: translateY(-402%);
      transform: translateY(-402%);
    }

    100% {
      -webkit-transform: translateY(-400%);
      transform: translateY(-400%);
    }
  }
</style>

<template>
  <div class="card">
    <div class="loader">
      <p>loading</p>
      <div class="words">
        <span class="word">buttons</span>
        <span class="word">forms</span>
        <span class="word">switches</span>
        <span class="word">cards</span>
        <span class="word">buttons</span>
      </div>
    </div>
  </div>
</template>
```

</details>

<a id="example-9"></a>

<details>
<summary>fadding arrows</summary>

```html
<style scoped>
  .arrow {
    transform: rotate(90deg);
    cursor: pointer;
  }

  .arrow span {
    display: block;
    width: 15px;
    height: 15px;
    border-bottom: 5px solid red;
    border-right: 5px solid red;
    transform: rotate(45deg);
    margin: -15px;
    animation: animate28797 2s infinite;
  }

  .arrow span:nth-child(2) {
    animation-delay: -0.2s;
  }

  .arrow span:nth-child(3) {
    animation-delay: -0.4s;
  }

  @keyframes animate28797 {
    0% {
      opacity: 0;
      transform: rotate(45deg) translate(-20px, -20px);
    }

    50% {
      opacity: 1;
    }

    100% {
      opacity: 0;
      transform: rotate(45deg) translate(20px, 20px);
    }
  }
</style>

<template>
  <div class="arrow">
      <span></span>
      <span></span>
      <span></span>
  </div>
</template>
```

</details>

<a id="example-10"></a>

<details>
<summary>flipping letters</summary>

```html
<style scoped>
  #box div {
    display: inline-block;
    margin: 5px;
    font-size: 35px;
    animation: 2s obrot linear infinite;
  }

  #box {
    width: 500px;
    height: 500px;
    display: flex;
    justify-content: center;
    align-items: center;
  }

  @keyframes obrot {
    0% {
      transform: rotateX(0);
    }
    12.5% {
      transform: rotateX(90deg);
    }
    25% {
      transform: rotateX(180deg);
    }
    37.5% {
      transform: rotateX(270deg);
    }
    50% {
      transform: rotateX(360deg);
    }
    100% {
      transform: rotateX(360deg);
    }
  }

  #box div:nth-child(1) {
    animation-delay: 0s;
  }
  #box div:nth-child(2) {
    animation-delay: 0.1s;
  }
  #box div:nth-child(3) {
    animation-delay: 0.2s;
  }
  #box div:nth-child(4) {
    animation-delay: 0.3s;
  }
  #box div:nth-child(5) {
    animation-delay: 0.4s;
  }
  #box div:nth-child(6) {
    animation-delay: 0.5s;
  }
  #box div:nth-child(7) {
    animation-delay: 0.6s;
  }
</style>

<template>
  <div id="box">
    <div id="l1">L</div>
    <div id="l2">O</div>
    <div id="l3">A</div>
    <div id="l4">D</div>
    <div id="l5">I</div>
    <div id="l6">N</div>
    <div id="l7">G</div>
  </div>
</template>
```

</details>

<a id="example-11"></a>

<details>
<summary>flying jetman</summary>

```html
<style scoped>
  .loader {
    position: absolute;
    top: 50%;
    margin-left: -50px;
    left: 50%;
    animation: speeder 0.4s linear infinite;
  }
  .loader > span {
    height: 5px;
    width: 35px;
    background: #000;
    position: absolute;
    top: -19px;
    left: 60px;
    border-radius: 2px 10px 1px 0;
  }
  .base span {
    position: absolute;
    width: 0;
    height: 0;
    border-top: 6px solid transparent;
    border-right: 100px solid #000;
    border-bottom: 6px solid transparent;
  }
  .base span:before {
    content: "";
    height: 22px;
    width: 22px;
    border-radius: 50%;
    background: #000;
    position: absolute;
    right: -110px;
    top: -16px;
  }
  .base span:after {
    content: "";
    position: absolute;
    width: 0;
    height: 0;
    border-top: 0 solid transparent;
    border-right: 55px solid #000;
    border-bottom: 16px solid transparent;
    top: -16px;
    right: -98px;
  }
  .face {
    position: absolute;
    height: 12px;
    width: 20px;
    background: #000;
    border-radius: 20px 20px 0 0;
    transform: rotate(-40deg);
    right: -125px;
    top: -15px;
  }
  .face:after {
    content: "";
    height: 12px;
    width: 12px;
    background: #000;
    right: 4px;
    top: 7px;
    position: absolute;
    transform: rotate(40deg);
    transform-origin: 50% 50%;
    border-radius: 0 0 0 2px;
  }
  .loader > span > span:nth-child(1),
  .loader > span > span:nth-child(2),
  .loader > span > span:nth-child(3),
  .loader > span > span:nth-child(4) {
    width: 30px;
    height: 1px;
    background: #000;
    position: absolute;
    animation: fazer1 0.2s linear infinite;
  }
  .loader > span > span:nth-child(2) {
    top: 3px;
    animation: fazer2 0.4s linear infinite;
  }
  .loader > span > span:nth-child(3) {
    top: 1px;
    animation: fazer3 0.4s linear infinite;
    animation-delay: -1s;
  }
  .loader > span > span:nth-child(4) {
    top: 4px;
    animation: fazer4 1s linear infinite;
    animation-delay: -1s;
  }
  @keyframes fazer1 {
    0% {
      left: 0;
    }
    100% {
      left: -80px;
      opacity: 0;
    }
  }
  @keyframes fazer2 {
    0% {
      left: 0;
    }
    100% {
      left: -100px;
      opacity: 0;
    }
  }
  @keyframes fazer3 {
    0% {
      left: 0;
    }
    100% {
      left: -50px;
      opacity: 0;
    }
  }
  @keyframes fazer4 {
    0% {
      left: 0;
    }
    100% {
      left: -150px;
      opacity: 0;
    }
  }
  @keyframes speeder {
    0% {
      transform: translate(2px, 1px) rotate(0deg);
    }
    10% {
      transform: translate(-1px, -3px) rotate(-1deg);
    }
    20% {
      transform: translate(-2px, 0px) rotate(1deg);
    }
    30% {
      transform: translate(1px, 2px) rotate(0deg);
    }
    40% {
      transform: translate(1px, -1px) rotate(1deg);
    }
    50% {
      transform: translate(-1px, 3px) rotate(-1deg);
    }
    60% {
      transform: translate(-1px, 1px) rotate(0deg);
    }
    70% {
      transform: translate(3px, 1px) rotate(-1deg);
    }
    80% {
      transform: translate(-2px, -1px) rotate(1deg);
    }
    90% {
      transform: translate(2px, 1px) rotate(0deg);
    }
    100% {
      transform: translate(1px, -2px) rotate(-1deg);
    }
  }
  .longfazers {
    position: absolute;
    width: 100%;
    height: 100%;
  }
  .longfazers span {
    position: absolute;
    height: 2px;
    width: 20%;
    background: #000;
  }
  .longfazers span:nth-child(1) {
    top: 20%;
    animation: lf 0.6s linear infinite;
    animation-delay: -5s;
  }
  .longfazers span:nth-child(2) {
    top: 40%;
    animation: lf2 0.8s linear infinite;
    animation-delay: -1s;
  }
  .longfazers span:nth-child(3) {
    top: 60%;
    animation: lf3 0.6s linear infinite;
  }
  .longfazers span:nth-child(4) {
    top: 80%;
    animation: lf4 0.5s linear infinite;
    animation-delay: -3s;
  }
  @keyframes lf {
    0% {
      left: 200%;
    }
    100% {
      left: -200%;
      opacity: 0;
    }
  }
  @keyframes lf2 {
    0% {
      left: 200%;
    }
    100% {
      left: -200%;
      opacity: 0;
    }
  }
  @keyframes lf3 {
    0% {
      left: 200%;
    }
    100% {
      left: -100%;
      opacity: 0;
    }
  }
  @keyframes lf4 {
    0% {
      left: 200%;
    }
    100% {
      left: -100%;
      opacity: 0;
    }
  }
</style>

<template>
  <div class="loader">
    <span><span></span><span></span><span></span><span></span></span>
    <div class="base">
      <span></span>
      <div class="face"></div>
    </div>
  </div>
  <div class="longfazers">
    <span></span><span></span><span></span><span></span>
  </div>
</template>
```

</details>

<a id="example-12"></a>

<details>
<summary>gallery loading</summary>

```html
<style scoped>
  .loader {
    width: 64px;
    height: 64px;
    position: relative;
    background: #fff;
    border-radius: 4px;
    overflow: hidden;
  }

  .loader:before {
    content: "";
    position: absolute;
    left: 0;
    bottom: 0;
    width: 40px;
    height: 40px;
    transform: rotate(45deg) translate(30%, 40%);
    background: #7adb90;
    box-shadow: 32px -34px 0 5px #278c3e;
    animation: slide 2s infinite ease-in-out alternate;
  }

  .loader:after {
    content: "";
    position: absolute;
    left: 10px;
    top: 10px;
    width: 16px;
    height: 16px;
    border-radius: 50%;
    background: #278c3e;
    transform: rotate(0deg);
    transform-origin: 35px 145px;
    animation: rotate 2s infinite ease-in-out;
  }

  @keyframes slide {
    0%,
    100% {
      bottom: -35px;
    }

    25%,
    75% {
      bottom: -2px;
    }

    20%,
    80% {
      bottom: 2px;
    }
  }

  @keyframes rotate {
    0% {
      transform: rotate(-15deg);
    }

    25%,
    75% {
      transform: rotate(0deg);
    }

    100% {
      transform: rotate(25deg);
    }
  }
</style>

<template>
  <div class="loader"></div>
</template>
```

</details>

<a id="example-13"></a>

<details>
<summary>hello users</summary>

```html
<style scoped>
  .container {
    width: 307px;
    height: 50px;
  }

  .content {
    display: block;
    position: sticky;
    overflow: hidden;
    font-family: 'Lato', sans-serif;
    font-size: 35px;
    line-height: 40px;
    color: #ecf0f1;
  }

  .content__container {
    font-weight: 600;
    overflow: hidden;
    height: 40px;
    padding: 0 40px;
  }

  .content__container:before {
    content: '[';
    left: 0;
  }

  .content__container:after {
    content: ']';
    position: absolute;
    right: 0;
  }

  .content__container:after, .content__container:before {
    position: absolute;
    top: -2px;
    color: #16a085;
    font-size: 42px;
    line-height: 40px;
    -webkit-animation-name: opacity;
    -webkit-animation-duration: 2s;
    -webkit-animation-iteration-count: infinite;
    animation-name: opacity;
    animation-duration: 2s;
    animation-iteration-count: infinite;
  }

  .content__container__text {
    display: inline;
    float: left;
    margin: 0;
  }

  .content__container__list {
    margin-top: 0;
    padding-left: 110px;
    text-align: left;
    list-style: none;
    -webkit-animation-name: change;
    -webkit-animation-duration: 10s;
    -webkit-animation-iteration-count: infinite;
    animation-name: change;
    animation-duration: 10s;
    animation-iteration-count: infinite;
  }

  .content__container__list__item {
    line-height: 40px;
    margin: 0;
  }

  @keyframes opacity {
    0%, 100% {
      opacity: 0;
    }

    50% {
      opacity: 1;
    }
  }

  @keyframes change {
    0%, 12.66%, 100% {
      transform: translate3d(0, 0, 0);
    }

    16.66%, 29.32% {
      transform: translate3d(0, -25%, 0);
    }

    33.32%, 45.98% {
      transform: translate3d(0, -50%, 0);
    }

    49.98%, 62.64% {
      transform: translate3d(0, -75%, 0);
    }

    66.64%, 79.3% {
      transform: translate3d(0, -50%, 0);
    }

    83.3%, 95.96% {
      transform: translate3d(0, -25%, 0);
    }
  }
</style>

<template>
  <div class="container">
    <div class="content">
      <div class="content__container">
        <p class="content__container__text">
          Hello
        </p>

        <ul class="content__container__list">
          <li class="content__container__list__item">world !</li>
          <li class="content__container__list__item">coder !</li>
          <li class="content__container__list__item">users !</li>
          <li class="content__container__list__item">uiverse</li>
        </ul>
      </div>
    </div>
  </div>
</template>
```

</details>

<a id="example-14"></a>

<details>
<summary>moving circle over text</summary>

```html
<style scoped>
  .loader {
    width: fit-content;
    font-weight: bold;
    font-family: monospace;
    font-size: 30px;
    background: radial-gradient(circle closest-side,#000 94%,#0000) right/calc(200% - 1em) 100%;
    animation: l24 1s infinite alternate linear;
  }

  .loader::before {
    content: "Loading...";
    line-height: 1em;
    color: #0000;
    background: inherit;
    background-image: radial-gradient(circle closest-side,#fff 94%,#000);
    -webkit-background-clip: text;
    background-clip: text;
  }

  @keyframes l24 {
    100% {
      background-position: left
    }
  }
</style>

<template>
  <div class="loader"></div>
</template>
```

</details>

<a id="example-15"></a>

<details>
<summary>reverse ecg</summary>

```html
<style scoped>
  /* Specific styles for .container */
  .container {
    background: #e8e8e8 none repeat scroll 0 0;
    color: #999;
    font-size: 100%;
    line-height: 24px;
    margin: 0;
    padding: 0;
    font-family: sans-serif;
  }

  /* Specific styles for .heart-rate container */
  .container .heart-rate {
    width: 150px;
    height: 73px;
    position: relative;
    margin: 20px auto;
  }

  /* Styles for the fade-in animation */
  .container .heart-rate .fade-in {
    position: absolute;
    width: 100%;
    height: 100%;
    background-color: #e8e8e8;
    top: 0;
    right: 0;
    animation: heartRateIn 2.5s linear infinite;
  }

  /* Styles for the fade-out animation */
  .container .heart-rate .fade-out {
    position: absolute;
    width: 120%; /* Adjusted width to ensure animation space */
    height: 100%;
    background-color: #e8e8e8;
    top: 0;
    right: -120%;
    animation: heartRateOut 2.5s linear infinite;
  }

  /* Keyframes for the heartRateIn animation */
  @keyframes heartRateIn {
    0% {
      width: 100%;
    }
    50% {
      width: 0;
    }
    100% {
      width: 0;
    }
  }

  /* Keyframes for the heartRateOut animation */
  @keyframes heartRateOut {
    0% {
      left: -120%;
    }
    30% {
      left: -120%;
    }
    100% {
      left: 0;
    }
  }
</style>

<template>
  <section>
    <div class="container">
      <div class="content">
        <div class="heart-rate">
          <svg
            xml:space="preserve"
            viewBox="0 0 150 73"
            height="73px"
            width="150px"
            y="0px"
            x="0px"
            xmlns:xlink="http://www.w3.org/1999/xlink"
            xmlns="http://www.w3.org/2000/svg"
            version="1.0"
          >
            <polyline
              points="0,45.486 38.514,45.486 44.595,33.324 50.676,45.486 57.771,45.486 62.838,55.622 71.959,9 80.067,
      63.729 84.122,45.486 97.297,45.486 103.379,40.419 110.473,45.486 150,45.486"
              stroke-miterlimit="10"
              stroke-width="3"
              stroke="#009B9E"
              fill="none"
            ></polyline>
          </svg>

          <div class="fade-in"></div>

          <div class="fade-out"></div>
        </div>
      </div>
    </div>
  </section>
</template>
```

</details>

<a id="example-16"></a>

<details>
<summary>rotatory smile</summary>

```html
<style scoped>
  .loader {
    width: 8em;
    height: 8em;
  }

  .loader__eye1,
    .loader__eye2,
    .loader__mouth1,
    .loader__mouth2 {
    animation: eye1 3s ease-in-out infinite;
  }

  .loader__eye1,
    .loader__eye2 {
    transform-origin: 64px 64px;
  }

  .loader__eye2 {
    animation-name: eye2;
  }

  .loader__mouth1 {
    animation-name: mouth1;
  }

  .loader__mouth2 {
    animation-name: mouth2;
    visibility: hidden;
  }

  @media (prefers-color-scheme: dark) {
    :root {
      --bg: hsl(var(--hue), 90%, 10%);
      --fg: hsl(var(--hue), 90%, 90%);
    }
  }

  @keyframes eye1 {
    from {
      transform: rotate(-260deg) translate(0, -56px);
    }

    50%,
      60% {
      animation-timing-function: cubic-bezier(0.17, 0, 0.58, 1);
      transform: rotate(-40deg) translate(0, -56px) scale(1);
    }

    to {
      transform: rotate(225deg) translate(0, -56px) scale(0.35);
    }
  }

  @keyframes eye2 {
    from {
      transform: rotate(-260deg) translate(0, -56px);
    }

    50% {
      transform: rotate(40deg) translate(0, -56px) rotate(-40deg) scale(1);
    }

    52.5% {
      transform: rotate(40deg) translate(0, -56px) rotate(-40deg) scale(1, 0);
    }

    55%,
      70% {
      animation-timing-function: cubic-bezier(0, 0, 0.28, 1);
      transform: rotate(40deg) translate(0, -56px) rotate(-40deg) scale(1);
    }

    to {
      transform: rotate(150deg) translate(0, -56px) scale(0.4);
    }
  }

  @keyframes eyeBlink {
    from,
      25%,
      75%,
      to {
      transform: scaleY(1);
    }

    50% {
      transform: scaleY(0);
    }
  }

  @keyframes mouth1 {
    from {
      animation-timing-function: ease-in;
      stroke-dasharray: 0 351.86;
      stroke-dashoffset: 0;
    }

    25% {
      animation-timing-function: ease-out;
      stroke-dasharray: 175.93 351.86;
      stroke-dashoffset: 0;
    }

    50% {
      animation-timing-function: steps(1, start);
      stroke-dasharray: 175.93 351.86;
      stroke-dashoffset: -175.93;
      visibility: visible;
    }

    75%,
      to {
      visibility: hidden;
    }
  }

  @keyframes mouth2 {
    from {
      animation-timing-function: steps(1, end);
      visibility: hidden;
    }

    50% {
      animation-timing-function: ease-in-out;
      visibility: visible;
      stroke-dashoffset: 0;
    }

    to {
      stroke-dashoffset: -351.86;
    }
  }
</style>

<template>
  <div>
    <svg height="108px" width="108px" viewBox="0 0 128 128" class="loader">
      <defs>
        <clipPath id="loader-eyes">
          <circle transform="rotate(-40,64,64) translate(0,-56)" r="8" cy="64" cx="64" class="loader__eye1"></circle>
          <circle transform="rotate(40,64,64) translate(0,-56)" r="8" cy="64" cx="64" class="loader__eye2"></circle>
        </clipPath>
        <linearGradient y2="1" x2="0" y1="0" x1="0" id="loader-grad">
          <stop stop-color="#000" offset="0%"></stop>
          <stop stop-color="#fff" offset="100%"></stop>
        </linearGradient>
        <mask id="loader-mask">
          <rect fill="url(#loader-grad)" height="128" width="128" y="0" x="0"></rect>
        </mask>
      </defs>
      <g stroke-dasharray="175.93 351.86" stroke-width="12" stroke-linecap="round">
        <g>
          <rect clip-path="url(#loader-eyes)" height="64" width="128" fill="hsl(193,90%,50%)"></rect>
          <g stroke="hsl(193,90%,50%)" fill="none">
            <circle transform="rotate(180,64,64)" r="56" cy="64" cx="64" class="loader__mouth1"></circle>
            <circle transform="rotate(0,64,64)" r="56" cy="64" cx="64" class="loader__mouth2"></circle>
          </g>
        </g>
        <g mask="url(#loader-mask)">
          <rect clip-path="url(#loader-eyes)" height="64" width="128" fill="hsl(223,90%,50%)"></rect>
          <g stroke="hsl(223,90%,50%)" fill="none">
            <circle transform="rotate(180,64,64)" r="56" cy="64" cx="64" class="loader__mouth1"></circle>
            <circle transform="rotate(0,64,64)" r="56" cy="64" cx="64" class="loader__mouth2"></circle>
          </g>
        </g>
      </g>
    </svg>
  </div>
</template>
```

</details>

<a id="example-17"></a>

<details>
<summary>simple num matrix</summary>

```html
<style scoped>
  .ai-matrix-loader {
    width: 120px;
    height: 160px;
    margin: 30px auto;
    position: relative;
    perspective: 800px;
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 5px;
  }

  .digit {
    color: #00ff88;
    font-family: monospace;
    font-size: 18px;
    text-align: center;
    text-shadow: 0 0 5px #00ff88;
    animation:
      matrix-fall 2s infinite,
      matrix-flicker 0.5s infinite;
    opacity: 0;
  }

  .digit:nth-child(1) {
    animation-delay: 0.1s;
  }
  .digit:nth-child(2) {
    animation-delay: 0.3s;
  }
  .digit:nth-child(3) {
    animation-delay: 0.5s;
  }
  .digit:nth-child(4) {
    animation-delay: 0.7s;
  }
  .digit:nth-child(5) {
    animation-delay: 0.9s;
  }
  .digit:nth-child(6) {
    animation-delay: 1.1s;
  }
  .digit:nth-child(7) {
    animation-delay: 1.3s;
  }
  .digit:nth-child(8) {
    animation-delay: 1.5s;
  }

  .glow {
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: radial-gradient(
      circle,
      rgba(0, 255, 136, 0.1) 0%,
      transparent 70%
    );
    animation: matrix-pulse 2s infinite;
  }

  @keyframes matrix-fall {
    0% {
      transform: translateY(-50px) rotateX(90deg);
      opacity: 0;
    }
    20%,
    80% {
      transform: translateY(0) rotateX(0deg);
      opacity: 0.8;
    }
    100% {
      transform: translateY(50px) rotateX(-90deg);
      opacity: 0;
    }
  }

  @keyframes matrix-flicker {
    0%,
    19%,
    21%,
    100% {
      opacity: 0.8;
    }
    20% {
      opacity: 0.2;
    }
  }

  @keyframes matrix-pulse {
    0%,
    100% {
      opacity: 0.3;
    }
    50% {
      opacity: 0.7;
    }
  }
</style>

<template>
  <div class="ai-matrix-loader">
    <div class="digit">0</div>
    <div class="digit">1</div>
    <div class="digit">0</div>
    <div class="digit">1</div>
    <div class="digit">1</div>
    <div class="digit">0</div>
    <div class="digit">0</div>
    <div class="digit">1</div>
    <div class="glow"></div>
  </div>
</template>
```

</details>

<a id="example-18"></a>

<details>
<summary>standard circle</summary>

```html
<style scoped>
  .windows-loading-spinner {
    box-sizing: border-box;
    width: 3rem;
    height: 3rem;
    padding: 2px;
    overflow: visible;
  }

  .windows-loading-spinner > circle {
    stroke: #fff;
    fill: none;
    stroke-width: 2px;
    stroke-linecap: round;
    transform-origin: 50% 50%;
    transition: all 0.2s ease-in-out 0s;
    animation: 2s linear 0s infinite normal none running loading-spinner;
  }

  @keyframes loading-spinner {
    0% {
      stroke-dasharray: 0.01px, 43.97px;
      transform: rotate(0);
    }

    50% {
      stroke-dasharray: 21.99px, 21.99px;
      transform: rotate(450deg);
    }

    100% {
      stroke-dasharray: 0.01px, 43.97px;
      transform: rotate(1080deg);
    }
  }
</style>

<template>
  <svg viewBox="0 0 16 16" height="48" width="48" class="windows-loading-spinner">
    <circle r="7px" cy="8px" cx="8px"></circle>
  </svg>
</template>
```

</details>

<a id="example-19"></a>

<details>
<summary>standard thin bar</summary>

```html
<style scoped>
  .progress-loader {
    top: 50%;
    left: 50%;
    position: absolute;
    transform: translate(-50%, -50%);
  }

  .progress-loader {
    width: 150px;
    background: rgba(236, 236, 238, 0.253);
    height: 3px;
    border-radius: 7px;
  }

  .progress {
    content: '';
    width: 1px;
    height: 3px;
    border-radius: 7px;
    background: rgb(255, 255, 255);
    transition: 0.5s;
    animation: loading1274 2s ease infinite;
  }

  @keyframes loading1274 {
    0% {
      width: 0%;
    }

    10% {
      width: 10%;
    }

    50% {
      width: 40%;
    }

    60% {
      width: 60%;
    }

    100% {
      width: 100%;
    }
  }
</style>

<template>
  <div class="progress-loader">
      <div class="progress"></div>
  </div>
</template>
```

</details>

<a id="example-20"></a>

<details>
<summary>striped hr bar</summary>

```html
<style scoped>
  .loaderBar {
    width: calc(160px / 0.707);
    height: 10px;
    background: #F9F9F9;
    border-radius: 10px;
    border: 1px solid #006DFE;
    position: relative;
    overflow: hidden;
  }

  .loaderBar::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    height: 100%;
    border-radius: 5px;
    background: repeating-linear-gradient(45deg, #0031F2 0 30px, #006DFE 0 40px) right/200% 100%;
    animation: fillProgress 6s ease-in-out infinite, lightEffect 1s infinite linear;
    animation-fill-mode: forwards;
  }

  @keyframes fillProgress {
    0% {
      width: 0;
    }

    33% {
      width: 33.333%;
    }

    66% {
      width: 66.67%;
    }

    100% {
      width: 100%;
    }
  }

  @keyframes lightEffect {
    0%, 20%, 40%, 60%, 80%, 100% {
      background: repeating-linear-gradient(45deg, #0031F2 0 30px, #006DFE 0 40px) right/200% 100%;
    }

    10%, 30%, 50%, 70%, 90% {
      background: repeating-linear-gradient(45deg, #0031F2 0 30px, #006DFE 0 40px, rgba(255, 255, 255, 0.3) 0 40px) right/200% 100%;
    }
  }
</style>

<template>
  <div class="loaderBar"></div>
</template>
```

</details>

<a id="example-21"></a>

<details>
<summary>sun cloud</summary>

```html
<style scoped>
  .container {
    width: 250px;
    height: 250px;
    padding: 15px;
    display: flex;
    align-items: center;
    justify-content: center;
  }

  .cloud {
    width: 250px;
  }

  .front {
    padding-top: 45px;
    margin-left: 25px;
    display: inline;
    position: absolute;
    z-index: 11;
    animation: clouds 8s infinite;
    animation-timing-function: ease-in-out;
  }

  .back {
    margin-top: -30px;
    margin-left: 150px;
    z-index: 12;
    animation: clouds 12s infinite;
    animation-timing-function: ease-in-out;
  }

  .right-front {
    width: 45px;
    height: 45px;
    border-radius: 50% 50% 50% 0%;
    background-color: #4c9beb;
    display: inline-block;
    margin-left: -25px;
    z-index: 5;
  }

  .left-front {
    width: 65px;
    height: 65px;
    border-radius: 50% 50% 0% 50%;
    background-color: #4c9beb;
    display: inline-block;
    z-index: 5;
  }

  .right-back {
    width: 50px;
    height: 50px;
    border-radius: 50% 50% 50% 0%;
    background-color: #4c9beb;
    display: inline-block;
    margin-left: -20px;
    z-index: 5;
  }

  .left-back {
    width: 30px;
    height: 30px;
    border-radius: 50% 50% 0% 50%;
    background-color: #4c9beb;
    display: inline-block;
    z-index: 5;
  }

  .sun {
    width: 120px;
    height: 120px;
    background: -webkit-linear-gradient(to right, #fcbb04, #fffc00);
    background: linear-gradient(to right, #fcbb04, #fffc00);
    border-radius: 60px;
    display: inline;
    position: absolute;
  }

  .sunshine {
    animation: sunshines 2s infinite;
  }

  @keyframes sunshines {
    0% {
      transform: scale(1);
      opacity: 0.6;
    }

    100% {
      transform: scale(1.4);
      opacity: 0;
    }
  }

  @keyframes clouds {
    0% {
      transform: translateX(15px);
    }

    50% {
      transform: translateX(0px);
    }

    100% {
      transform: translateX(15px);
    }
  }
</style>

<template>
  <div class="container">
    <div class="cloud front">
      <span class="left-front"></span>
      <span class="right-front"></span>
    </div>
    <span class="sun sunshine"></span>
    <span class="sun"></span>
    <div class="cloud back">
      <span class="left-back"></span>
      <span class="right-back"></span>
    </div>
  </div>
</template>
```

</details>

<a id="example-22"></a>

<details>
<summary>svg drawing</summary>

```html
<style scoped>
  /* SVG loader made by: csozi | Website: www.csozi.hu*/

  /*You dont need this "p" style*/
  .text {
    font-weight: bolder;
    font-size: 17px;
    color: black;
    position: absolute;
    translate: -50% 0px;
    top: 20px;
    left: 50%;
    text-align: center;
  }

  .loader {
    overflow: visible;
    height: fit-content;
    width: fit-content;
    padding: 20px;
    display: flex;
  }

  .logo {
    fill: none;
    stroke-dasharray: 20px;
    /*<-- Play with this number until it look cool */
    stroke: black;
    animation: load 15s infinite linear;
  }

  @keyframes load {
    0% {
      stroke-dashoffset: 0px;
    }

    100% {
      stroke-dashoffset: 200px;
      /* <-- This number should always be 10 times the number up there*/
    }
  }
</style>

<template>
  <p class="text">Works with any svg logo</p>
  <div class="loader">
    <svg
      class="logo"
      xmlns="http://www.w3.org/2000/svg"
      width="150"
      height="150"
      fill="currentColor"
      viewBox="-1 -1 18 18"
    >
      <path
        d="M13.545 2.907a13.227 13.227 0 0 0-3.257-1.011.05.05 0 0 0-.052.025c-.141.25-.297.577-.406.833a12.19 12.19 0 0 0-3.658 0 8.258 8.258 0 0 0-.412-.833.051.051 0 0 0-.052-.025c-1.125.194-2.22.534-3.257 1.011a.041.041 0 0 0-.021.018C.356 6.024-.213 9.047.066 12.032c.001.014.01.028.021.037a13.276 13.276 0 0 0 3.995 2.02.05.05 0 0 0 .056-.019c.308-.42.582-.863.818-1.329a.05.05 0 0 0-.01-.059.051.051 0 0 0-.018-.011 8.875 8.875 0 0 1-1.248-.595.05.05 0 0 1-.02-.066.051.051 0 0 1 .015-.019c.084-.063.168-.129.248-.195a.05.05 0 0 1 .051-.007c2.619 1.196 5.454 1.196 8.041 0a.052.052 0 0 1 .053.007c.08.066.164.132.248.195a.051.051 0 0 1-.004.085 8.254 8.254 0 0 1-1.249.594.05.05 0 0 0-.03.03.052.052 0 0 0 .003.041c.24.465.515.909.817 1.329a.05.05 0 0 0 .056.019 13.235 13.235 0 0 0 4.001-2.02.049.049 0 0 0 .021-.037c.334-3.451-.559-6.449-2.366-9.106a.034.034 0 0 0-.02-.019Zm-8.198 7.307c-.789 0-1.438-.724-1.438-1.612 0-.889.637-1.613 1.438-1.613.807 0 1.45.73 1.438 1.613 0 .888-.637 1.612-1.438 1.612Zm5.316 0c-.788 0-1.438-.724-1.438-1.612 0-.889.637-1.613 1.438-1.613.807 0 1.451.73 1.438 1.613 0 .888-.631 1.612-1.438 1.612Z"
      ></path>
    </svg>
  </div>
</template>
```

</details>

<a id="example-23"></a>

<details>
<summary>tech transform</summary>

```html
<style scoped>
  .loader {
    position: absolute;
    top: 50%;
    left: 50%;
    z-index: 10;
    width: 160px;
    height: 100px;
    margin-left: -80px;
    margin-top: -50px;
    border-radius: 5px;
    background: #1e3f57;
    animation: dot1_ 3s cubic-bezier(0.55,0.3,0.24,0.99) infinite;
  }

  .loader:nth-child(2) {
    z-index: 11;
    width: 150px;
    height: 90px;
    margin-top: -45px;
    margin-left: -75px;
    border-radius: 3px;
    background: #3c517d;
    animation-name: dot2_;
  }

  .loader:nth-child(3) {
    z-index: 12;
    width: 40px;
    height: 20px;
    margin-top: 50px;
    margin-left: -20px;
    border-radius: 0 0 5px 5px;
    background: #6bb2cd;
    animation-name: dot3_;
  }

  @keyframes dot1_ {
    3%,97% {
      width: 160px;
      height: 100px;
      margin-top: -50px;
      margin-left: -80px;
    }

    30%,36% {
      width: 80px;
      height: 120px;
      margin-top: -60px;
      margin-left: -40px;
    }

    63%,69% {
      width: 40px;
      height: 80px;
      margin-top: -40px;
      margin-left: -20px;
    }
  }

  @keyframes dot2_ {
    3%,97% {
      height: 90px;
      width: 150px;
      margin-left: -75px;
      margin-top: -45px;
    }

    30%,36% {
      width: 70px;
      height: 96px;
      margin-left: -35px;
      margin-top: -48px;
    }

    63%,69% {
      width: 32px;
      height: 60px;
      margin-left: -16px;
      margin-top: -30px;
    }
  }

  @keyframes dot3_ {
    3%,97% {
      height: 20px;
      width: 40px;
      margin-left: -20px;
      margin-top: 50px;
    }

    30%,36% {
      width: 8px;
      height: 8px;
      margin-left: -5px;
      margin-top: 49px;
      border-radius: 8px;
    }

    63%,69% {
      width: 16px;
      height: 4px;
      margin-left: -8px;
      margin-top: -37px;
      border-radius: 10px;
    }
  }
</style>

<template>
  <div class="container">
  	<div class="loader"></div>
  	<div class="loader"></div>
  	<div class="loader"></div>
  </div>
</template>
```

</details>

<a id="example-24"></a>

<details>
<summary>thin bar</summary>

```html
<style scoped>
  .loader {
    display: block;
    --height-of-loader: 4px;
    --loader-color: #0071e2;
    width: 130px;
    height: var(--height-of-loader);
    border-radius: 30px;
    background-color: rgba(0,0,0,0.2);
    position: relative;
  }

  .loader::before {
    content: "";
    position: absolute;
    background: var(--loader-color);
    top: 0;
    left: 0;
    width: 0%;
    height: 100%;
    border-radius: 30px;
    animation: moving 1s ease-in-out infinite;
    ;
  }

  @keyframes moving {
    50% {
      width: 100%;
    }

    100% {
      width: 0;
      right: 0;
      left: unset;
    }
  }
</style>

<template>
  <div class="loader"></div>
</template>
```

</details>

<a id="example-25"></a>

<details>
<summary>thin blue circle</summary>

```html
<style scoped>
  .loader {
   width: 60px;
   height: 60px;
  }

  .loader::before {
   content: "";
   box-sizing: border-box;
   position: absolute;
   width: 60px;
   height: 60px;
   border-radius: 50%;
   border-top: 2px solid #8900FF;
   border-right: 2px solid transparent;
   animation: spinner8217 0.8s linear infinite;
  }

  @keyframes spinner8217 {
   to {
    transform: rotate(360deg);
   }
  }
</style>

<template>
  <div class="loader"></div>
</template>
```

</details>

<a id="example-26"></a>

<details>
<summary>two reverse short barts</summary>

```html
<style scoped>
  .loader {
    position: absolute;
  }

  .loader:before {
    content: "";
    position: absolute;
    top: 50%;
    left: 50%;
    display: block;
    width: 5em;
    height: 0.5em;
    border-radius: 0.5em;
    transform: translate(-50%, -50%);
    animation: slide 2.5s infinite;
  }

  @keyframes slide {
    0% {
      width: 5em;
      box-shadow:
        1em -0.5em #2b546b,
        -1em 0.5em #aabbc4;
    }

    35% {
      width: 0.5em;
      box-shadow:
        0 -0.5em #2b546b,
        0 0.5em #aabbc4;
    }

    70% {
      width: 0.5em;
      box-shadow:
        -1em -0.5em #2b546b,
        1em 0.5em #aabbc4;
    }

    100% {
      width: 5em;
      box-shadow:
        1em -0.5em #2b546b,
        -1em 0.5em #aabbc4;
    }
  }
</style>

<template>
  <div class="loader"></div>
</template>
```

</details>

<a id="example-27"></a>

<details>
<summary>voice loading</summary>

```html
<style scoped>
  .loader {
    width: 8px;
    height: 40px;
    border-radius: 4px;
    display: block;
    background-color: currentColor;
    margin: 20px auto;
    position: relative;
    color: #f2f2f2;
    animation: animloader 0.3s 0.3s linear infinite alternate;
  }

  .loader::after,
  .loader::before {
    content: '';
    width: 8px;
    height: 40px;
    border-radius: 4px;
    background: currentColor;
    position: absolute;
    top: 50%;
    transform: translateY(-50%);
    left: 20px;
    animation: animloader 0.3s 0.45s linear infinite alternate;
  }

  .loader::before {
    left: -20px;
    animation-delay: 0s;
  }

  @keyframes animloader {
    0% {
      height: 48px;
    }

    100% {
      height: 4px;
    }
  }
</style>

<template>
  <div class="loader"></div>
</template>
```

</details>

<a id="example-28"></a>

<details>
<summary>wheel elastic loader</summary>

```html
<style scoped>
  .loader {
    display: flex;
    justify-content: center;
    align-items: center;
    top: 0;
    left: 0;
    width: 100px;
    height: 100px;
  }

  .loader::after {
    content: "";
    width: 75px;
    height: 75px;
    border: 15px solid #dddddd;
    border-top-color: #46C380;
    border-radius: 50%;
    animation: loading 0.75s ease-out infinite;
  }

  @keyframes loading {
    from {
      transform: rotate(0turn);
    }

    to {
      transform: rotate(1turn);
    }
  }
</style>

<template>
  <div class="loader"></div>
</template>
```

</details>

<a id="example-29"></a>

<details>
<summary>windmill toy</summary>

```html
<style scoped>
  .loader {
    position: relative;
    width: 20px;
    height: 20px;
  }

  .stick {
    width: 5px;
    height: 150px;
    background-color: #a3541c;
    position: absolute;
    top: 0;
    left: 50%;
    transform: translate(-50%, 0%);
    z-index: -1;
  }

  .container {
    position: relative;
    width: 20px;
    height: 20px;
    transform: rotate(30deg) scale(0.77);
    animation: rotateAnimation 3s infinite linear;
  }

  .pin {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    width: 8px;
    height: 8px;
    background-color: white;
    z-index: 10;
    border-radius: 999px;
  }

  .paper-container {
    position: absolute;
    scale: 1.5;
  }

  .paper-leaf-1 {
    position: relative;
    width: 0;
    height: 0;
    clip-path: ellipse(50% 50% at 50% 109%);
    border-left: 30px solid transparent;
    border-right: 30px solid transparent;
    border-top-left-radius: 222px;
    border-top-right-radius: 222px;
  }

  .paper-leaf-2 {
    position: absolute;
    right: -1px;
    bottom: 0;
    width: 30px;
    height: 20.5px;
    border-bottom-right-radius: 2px;
    z-index: 2;
  }

  .paper-leaf-2::before {
    content: "";
    position: absolute;
    right: 1/2;
    bottom: 0;
    width: 24.5px;
    height: 20.5px;
    clip-path: ellipse(100% 100% at 0% 100%);
    border-top-right-radius: 999px;
    box-shadow:
      inset -5px 0px 3px -3px rgba(0, 0, 0, 0.2),
      10px -10px 10px 0px rgba(255, 255, 255, 0.1);
    z-index: 1;
  }

  .red {
    top: 50%;
    left: 50%;
    transform: translate(-80%, -85%);
    z-index: 2;
  }

  .red-1 {
    border-bottom: 50px solid #ff5733;
  }

  .red-2 {
    background-color: #ff5733;
  }

  .rotate-90 {
    transform: rotate(90deg) translate(-75%, -10%);
    top: 50%;
    left: 50%;
    z-index: 3;
  }

  .yellow-1 {
    border-bottom: 50px solid #ffc300;
  }

  .yellow-2 {
    background-color: #ffc300;
  }

  .rotate-180 {
    transform: rotate(180deg) translate(-16%, -17%);
    top: 50%;
    left: 50%;
    z-index: 4;
  }

  .green-1 {
    border-bottom: 50px solid #2ecc71;
  }

  .green-2 {
    background-color: #2ecc71;
  }

  .rotate-270 {
    transform: rotate(270deg) translate(-22%, -90%);
    top: 50%;
    left: 50%;
    z-index: 5;
  }

  .blue-1 {
    border-bottom: 50px solid #3498db;
  }

  .blue-2 {
    background-color: #3498db;
  }

  .grass-container {
    position: absolute;
    top: 500%;
    display: flex;
    align-items: end;
    justify-content: center;
    z-index: -2;
  }

  .line {
    position: absolute;
    right: 150px;
    top: 150px;
    z-index: -2;
  }

  .line:before {
    content: "";
    position: absolute;
    background-color: #6a994e;
    width: 100px;
    height: 50px;
    border-radius: 50px 50px 0 0;
    top: -50px;
    left: 50px;
    box-shadow: 100px 0 #78a85b;
  }

  .line:after {
    content: "";
    position: absolute;
    background-color: #78a85b;
    width: 50px;
    height: 25px;
    border-radius: 50px 50px 0 0;
    top: -25px;
    left: 10px;
    box-shadow:
      50px 0 #55803c,
      105px 0 #6a994e,
      195px 0 #6a994e,
      225px 0 #a7c957;
  }

  @keyframes rotateAnimation {
    from {
      transform: rotate(30deg) scale(0.77);
    }
    to {
      transform: rotate(390deg) scale(0.77);
    }
  }
</style>

<template>
  <div class="loader">
    <div class="stick"></div>

    <div class="container">
      <div class="pin"></div>

      <div class="paper-container red">
        <div class="paper-leaf-1 red-1"></div>
        <div class="paper-leaf-2 red-2"></div>
      </div>

      <div class="paper-container rotate-90">
        <div class="paper-leaf-1 yellow-1"></div>
        <div class="paper-leaf-2 yellow-2"></div>
      </div>

      <div class="paper-container rotate-180">
        <div class="paper-leaf-1 green-1"></div>
        <div class="paper-leaf-2 green-2"></div>
      </div>

      <div class="paper-container rotate-270">
        <div class="paper-leaf-1 blue-1"></div>
        <div class="paper-leaf-2 blue-2"></div>
      </div>
    </div>

    <div class="line"></div>
  </div>
</template>
```

</details>
