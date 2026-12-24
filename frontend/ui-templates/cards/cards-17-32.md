# UI card examples 17–32

[Cards index](../cards.md)

<a id="example-17"></a>

<details>
<summary>buisness id Card</summary>

```html
<style scoped>
  .card-container {
    margin: 0;
    padding: 0;
    display: flex;
    justify-content: center;
    align-items: center;
    font-family: Arial, sans-serif;
    background: linear-gradient(135deg, #ffa07a 25%, transparent 25%) -50px 0,
      linear-gradient(225deg, #ffa07a 25%, transparent 25%) -50px 0,
      linear-gradient(315deg, #ffa07a 25%, transparent 25%),
      linear-gradient(45deg, #ffa07a 25%, transparent 25%);
    background-size: 100px 100px;
    background-color: #ffffff;
    perspective: 1000px;
  }

  .card {
    width: 400px;
    background-color: rgba(223, 216, 179, 0.9);
    border-radius: 20px;
    position: relative;
    border: 3px solid #000;
    box-shadow: 10px 10px 0 rgba(0, 0, 0, 0.1);
    overflow: hidden;
    transition: transform 0.5s cubic-bezier(0.23, 1, 0.32, 1),
      box-shadow 0.5s cubic-bezier(0.23, 1, 0.32, 1);
    transform-style: preserve-3d;
  }

  .card:hover {
    transform: translateZ(20px) rotateX(5deg) rotateY(-5deg);
    box-shadow: 20px 20px 0 rgba(0, 0, 0, 0.2);
  }

  .card .content {
    padding: 30px;
    padding-top: 60px;
  }

  .card .name {
    font-size: 36px;
    font-weight: bold;
    margin-bottom: 20px;
  }

  .card .handle {
    position: absolute;
    top: 0;
    right: 20px;
    background-color: #f4c430;
    padding: 10px 20px;
    border-radius: 0 0 15px 15px;
    border: 2px solid #000;
    border-top: none;
    font-weight: bold;
  }

  .card .title {
    font-size: 18px;
  }

  .card .emoji {
    font-size: 24px;
  }

  .card::before {
    content: "";
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: linear-gradient(
      to bottom right,
      rgba(255, 255, 255, 0.3),
      rgba(255, 255, 255, 0) 80%
    );
    transform: rotate(-30deg);
    pointer-events: none;
  }

  .card .name,
  .card .title {
    transition: transform 0.3s ease-out, opacity 0.3s ease-out;
  }

  .card:hover .name {
    transform: translateZ(30px);
  }

  .card:hover .title {
    transform: translateZ(20px);
  }

  .card .handle {
    transition: transform 0.3s ease-out, background-color 0.3s ease-out;
  }

  .card:hover .handle {
    transform: translateZ(40px) translateY(-5px);
    background-color: #ffdb58;
  }

  .card .emoji {
    display: inline-block;
    transition: transform 0.3s ease-out;
  }

  .card:hover .emoji {
    transform: translateZ(50px) rotate(15deg) scale(1.2);
  }

  @keyframes glitch {
    0% {
      clip-path: inset(50% 0 30% 0);
      transform: translate(-5px, 5px);
    }
    20% {
      clip-path: inset(10% 0 60% 0);
      transform: translate(5px, -5px);
    }
    40% {
      clip-path: inset(40% 0 20% 0);
      transform: translate(-5px, 5px);
    }
    60% {
      clip-path: inset(80% 0 5% 0);
      transform: translate(5px, -5px);
    }
    80% {
      clip-path: inset(15% 0 70% 0);
      transform: translate(-5px, 5px);
    }
    100% {
      clip-path: inset(50% 0 30% 0);
      transform: translate(5px, -5px);
    }
  }

  .card::after {
    content: attr(data-content);
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: rgba(255, 255, 255, 0.9);
    opacity: 0;
    z-index: -1;
  }

  .card:hover::after {
    opacity: 0.1;
  }
</style>

<template>
  <div class="card">
    <div class="content">
      <div class="name">Nihilist</div>
      <div class="handle">@0xNihilist</div>
      <div class="title">
        <span class="emoji">😊</span> Happy<br />
        Product Designer
      </div>
    </div>
    <div class="dots orange-dots"></div>
    <div class="dots pink-dots"></div>
  </div>
</template>
```

</details>

<a id="example-18"></a>

<details>
<summary>card stack</summary>

```html
<style scoped>
  .gallery {
    width: 100%;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    gap: 1em;
  }

  .slider {
    max-width: 1500px;
    margin: 0 auto;
    padding: 1em;
    width: 100%;
    height: 35em;
    position: relative;
    perspective: 1200px;
    display: flex;
    justify-content: center;
    align-items: center;
  }

  .wrapper {
    transform-style: preserve-3d;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    position: relative;
    width: 300px;
    height: 400px;
  }

  .slide {
    position: absolute;
    width: 150px;
    aspect-ratio: 3/4;
    transform-origin: bottom;
    animation: cardCycle 12s infinite;
  }

  .slide:nth-child(1) {
    animation-delay: 10s;
    background-color: #9b2948;
  }

  .slide:nth-child(2) {
    animation-delay: 8s;
    background-color: #ff7251;
  }

  .slide:nth-child(3) {
    animation-delay: 6s;
    background-color: #ffca7b;
  }

  .slide:nth-child(4) {
    animation-delay: 4s;
    background-color: #47894b;
  }

  .slide:nth-child(5) {
    animation-delay: 2s;
    background-color: #ffedbf;
  }

  .slide:nth-child(6) {
    animation-delay: 0s;
    background-color: #8d15ff;
  }

  @keyframes cardCycle {
    0% {
      transform: translateZ(0) rotateX(0);
      z-index: 2;
    }
    13.88% {
      transform: translateZ(600px) rotateX(90deg);
      z-index: 3;
    }
    16.66% {
      transform: translateZ(0px) rotateX(90deg);
      z-index: 1;
    }
    83.33% {
      transform: translateZ(0px) rotateX(0);
      z-index: 1;
    }
    97.22% {
      transform: translateZ(0) rotateX(0);
      z-index: 2;
    }
    100% {
      transform: translateZ(0) rotateX(0);
      z-index: 2;
    }
  }
</style>

<template>
  <section class="gallery">
    <div class="slider">
      <div class="wrapper">
        <div class="slide"></div>
        <div class="slide"></div>
        <div class="slide"></div>
        <div class="slide"></div>
        <div class="slide"></div>
        <div class="slide"></div>
      </div>
    </div>
  </section>
</template>
```

</details>

<a id="example-19"></a>

<details>
<summary>color slides picker</summary>

```html
<style scoped>
  .palette {
    display: flex;
    height: 300px;
    width: 100%;
    border-radius: 15px;
    overflow: hidden;
    margin: 10px;
   /* recomiendo quitar esto/quit this */
  }

  .color {
    height: 100%;
    flex: 1;
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-weight: 600;
    letter-spacing: 1px;
    transition: all 0.3s ease-out;
    cursor: pointer;
  }

  .color span {
    opacity: 0;
    transition: opacity 0.1s linear;
  }

  .color:nth-child(1) {
    background: #264653;
  }

  .color:nth-child(2) {
    background: #2a9d8f;
  }

  .color:nth-child(3) {
    background: #e9c46a;
  }

  .color:nth-child(4) {
    background: #f4a261;
  }

  .color:nth-child(5) {
    background: #e76f51;
  }

  .color:hover {
    flex: 2;
    box-shadow: rgba(100, 100, 111, 0.2) 0px 7px 29px 0px;
  }

  .color:hover span {
    opacity: 1;
  }
</style>

<template>
  <div class="palette">
    <div class="color"><span>#264653</span></div>
    <div class="color"><span>#2A9D8F</span></div>
    <div class="color"><span>#E9C46A</span></div>
    <div class="color"><span>#F4A261</span></div>
    <div class="color"><span>#E76F51</span></div>
  </div>
</template>
```

</details>

<a id="example-20"></a>

<details>
<summary>compact calender</summary>

```html
<style scoped>
  #night-mode-toggle {
    display: none;
  }
  .calendar {
    width: 180px;
    position: relative;
    box-shadow: -10px 5px 10px rgba(0, 0, 0, 0.2);
    background: #fff;
  }

  .calendar::after {
    content: "";
    display: block;
    position: absolute;
    top: -2px;
    left: -8px;
    width: 8px;
    height: 100%;
    background: #bbb;
    transform: skew(0, 20deg);
    border-left: 1px solid #999;
  }

  .header {
    padding: 5px 10px;
    background: #e3e3e3;
    color: #aaa;
    display: flex;
    justify-content: space-between;
    align-items: center;
    z-index: 2;
  }
  .header p {
    margin: 0;
    font-size: 11px;
    font-weight: bold;
  }
  .pin {
    width: 15px;
    height: 15px;
    background: #f6f6f6;
    border-radius: 50%;
  }

  .hook {
    width: 80%;
    height: 25px;
    background: linear-gradient(0deg, rgba(163, 163, 163, 0.3) 0%, #e3e3e3 100%);
    position: absolute;
    z-index: 1;
    left: 7%;
    top: -28px;
    border-radius: 4px 4px 0 0;
  }
  .hook::before {
    content: "";
    position: absolute;
    inset: 0;
    margin: auto;
    width: 10px;
    height: 12px;
    background: var(--bgLight);
    border-radius: 100%;
  }

  .body {
    background: linear-gradient(-30deg, #fff 20%, #f8f8f8 70%);
    padding: 15px 15px 10px;
    color: var(--mainColor);
    position: relative;
    z-index: 3;
  }
  .body::before,
  .body::after {
    content: "";
    position: absolute;
    left: 0;
    top: 50%;
    width: 4px;
    height: 10px;
  }
  .body::before {
    background: var(--secondColor);
    margin-top: -10px;
  }
  .body::after {
    background: var(--mainColor);
  }

  .month {
    font-weight: bold;
    font-size: 11px;
    text-transform: uppercase;
  }
  .month p {
    margin: 0;
  }

  .date {
    font-size: 110px;
    font-weight: 700;
    text-align: center;
    color: var(--secondColor);
    font-family: "Anton";
    margin: -20px 0 0 5px;
    transform: scale(1, 0.9);
    letter-spacing: 2px;
  }

  .footer {
    display: flex;
    justify-content: space-between;
    margin-top: 5px;
  }

  .fullMonth {
    width: 35%;
  }
  .fullMonth .title {
    font-size: 7px;
    font-weight: bold;
    color: #888;
  }
  .fullMonth table {
    font-size: 6px;
    border-collapse: collapse;
    transform: scale(0.95);
    transform-origin: left top;
    color: #666;
  }
  .fullMonth th {
    color: var(--secondColor);
  }
  .fullMonth .now {
    background: var(--secondColor);
    color: #000;
    border-radius: 50%;
  }

  .week {
    text-align: center;
    flex: 1;
  }
  .week .day {
    font-size: 18px;
    font-weight: bold;
    margin: 0;
    color: #333;
  }
  .week .lunar {
    font-family: "Oswald";
    font-size: 9px;
    color: #999;
  }

  .icons {
    display: flex;
    flex-direction: column;
    gap: 3px;
    color: var(--mainColor);
    opacity: 0.6;
  }
  .material-icons {
    font-size: 12px;
  }
</style>

<template>
  <input type="checkbox" id="night-mode-toggle" />

  <div class="calendar">
    <div class="header">
      <div class="pin"></div>
      <p>2026</p>
      <div class="pin"></div>
    </div>
    <div class="hook"></div>

    <div class="body">
      <div class="month">
        <p>03</p>
        <p>Mar</p>
      </div>

      <div class="date">27</div>

      <div class="footer">
        <div class="fullMonth">
          <div class="title">MARCH</div>
          <table>
            <tbody>
              <tr>
                <th>S</th>
                <th>M</th>
                <th>T</th>
                <th>W</th>
                <th>T</th>
                <th>F</th>
                <th>S</th>
              </tr>
              <tr>
                <td>1</td>
                <td>2</td>
                <td>3</td>
                <td>4</td>
                <td>5</td>
                <td>6</td>
                <td>7</td>
              </tr>
              <tr>
                <td>8</td>
                <td>9</td>
                <td>10</td>
                <td>11</td>
                <td>12</td>
                <td>13</td>
                <td>14</td>
              </tr>
              <tr>
                <td>15</td>
                <td>16</td>
                <td>17</td>
                <td>18</td>
                <td>19</td>
                <td>20</td>
                <td>21</td>
              </tr>
              <tr>
                <td>22</td>
                <td>23</td>
                <td>24</td>
                <td>25</td>
                <td>26</td>
                <td class="now">27</td>
                <td>28</td>
              </tr>
              <tr>
                <td>29</td>
                <td>30</td>
                <td>31</td>
                <td></td>
                <td></td>
                <td></td>
                <td></td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="week">
          <p class="day">Friday</p>
          <p class="lunar">Lunar Feb 9th</p>
        </div>
      </div>
    </div>
  </div>
</template>
```

</details>

<a id="example-21"></a>

<details>
<summary>confirmation modal small</summary>

```html
<style scoped>
  .card {
    overflow: hidden;
    position: relative;
    text-align: left;
    border-radius: 0.5rem;
    max-width: 290px;
    box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
    background-color: #fff;
  }

  .dismiss {
    position: absolute;
    right: 10px;
    top: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 0.5rem 1rem;
    background-color: #fff;
    color: black;
    border: 2px solid #D1D5DB;
    font-size: 1rem;
    font-weight: 300;
    width: 30px;
    height: 30px;
    border-radius: 7px;
    transition: .3s ease;
  }

  .dismiss:hover {
    background-color: #ee0d0d;
    border: 2px solid #ee0d0d;
    color: #fff;
  }

  .header {
    padding: 1.25rem 1rem 1rem 1rem;
  }

  .image {
    display: flex;
    margin-left: auto;
    margin-right: auto;
    background-color: #e2feee;
    flex-shrink: 0;
    justify-content: center;
    align-items: center;
    width: 3rem;
    height: 3rem;
    border-radius: 9999px;
    animation: animate .6s linear alternate-reverse infinite;
    transition: .6s ease;
  }

  .image svg {
    color: #0afa2a;
    width: 2rem;
    height: 2rem;
  }

  .content {
    margin-top: 0.75rem;
    text-align: center;
  }

  .title {
    color: #066e29;
    font-size: 1rem;
    font-weight: 600;
    line-height: 1.5rem;
  }

  .message {
    margin-top: 0.5rem;
    color: #595b5f;
    font-size: 0.875rem;
    line-height: 1.25rem;
  }

  .actions {
    margin: 0.75rem 1rem;
  }

  .history {
    display: inline-flex;
    padding: 0.5rem 1rem;
    background-color: #1aa06d;
    color: #ffffff;
    font-size: 1rem;
    line-height: 1.5rem;
    font-weight: 500;
    justify-content: center;
    width: 100%;
    border-radius: 0.375rem;
    border: none;
    box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
  }

  .track {
    display: inline-flex;
    margin-top: 0.75rem;
    padding: 0.5rem 1rem;
    color: #242525;
    font-size: 1rem;
    line-height: 1.5rem;
    font-weight: 500;
    justify-content: center;
    width: 100%;
    border-radius: 0.375rem;
    border: 1px solid #D1D5DB;
    background-color: #fff;
    box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
  }

  @keyframes animate {
    from {
      transform: scale(1);
    }

    to {
      transform: scale(1.09);
    }
  }
</style>

<template>
  <div class="card"> 
    <button class="dismiss" type="button">×</button> 
    <div class="header"> 
      <div class="image">
        <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"><g id="SVGRepo_bgCarrier" stroke-width="0"></g><g id="SVGRepo_tracerCarrier" stroke-linecap="round" stroke-linejoin="round"></g><g id="SVGRepo_iconCarrier"> <path d="M20 7L9.00004 18L3.99994 13" stroke="#000000" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"></path> </g></svg>
        </div> 
        <div class="content">
           <span class="title">Order validated</span> 
           <p class="message">Thank you for your purchase. you package will be delivered within 2 days of your purchase</p> 
           </div> 
           <div class="actions">
              <button class="history" type="button">History</button> 
              <button class="track" type="button">Track my package</button> 
              </div> 
              </div> 
              </div>
</template>
```

</details>

<a id="example-22"></a>

<details>
<summary>confirmation</summary>

```html
<style scoped>
  .notifications-container {
    width: 320px;
    height: auto;
    font-size: 0.875rem;
    line-height: 1.25rem;
    display: flex;
    flex-direction: column;
    gap: 1rem;
  }

  .flex {
    display: flex;
  }

  .flex-shrink-0 {
    flex-shrink: 0;
  }

  .success {
    padding: 1rem;
    border-radius: 0.375rem;
    background-color: rgb(240 253 244);
  }

  .succes-svg {
    color: rgb(74 222 128);
    width: 1.25rem;
    height: 1.25rem;
  }

  .success-prompt-wrap {
    margin-left: 0.75rem;
  }

  .success-prompt-heading {
    font-weight: bold;
    color: rgb(22 101 52);
  }

  .success-prompt-prompt {
    margin-top: 0.5rem;
    color: rgb(21 128 61);
  }

  .success-button-container {
    display: flex;
    margin-top: 0.875rem;
    margin-bottom: -0.375rem;
    margin-left: -0.5rem;
    margin-right: -0.5rem;
  }

  .success-button-main {
    padding-top: 0.375rem;
    padding-bottom: 0.375rem;
    padding-left: 0.5rem;
    padding-right: 0.5rem;
    background-color: #ECFDF5;
    color: rgb(22 101 52);
    font-size: 0.875rem;
    line-height: 1.25rem;
    font-weight: bold;
    border-radius: 0.375rem;
    border: none
  }

  .success-button-main:hover {
    background-color: #D1FAE5;
  }

  .success-button-secondary {
    padding-top: 0.375rem;
    padding-bottom: 0.375rem;
    padding-left: 0.5rem;
    padding-right: 0.5rem;
    margin-left: 0.75rem;
    background-color: #ECFDF5;
    color: #065F46;
    font-size: 0.875rem;
    line-height: 1.25rem;
    border-radius: 0.375rem;
    border: none;
  }
</style>

<template>
  <div class="notifications-container">
    <div class="success">
      <div class="flex">
        <div class="flex-shrink-0">
          <svg aria-hidden="true" fill="currentColor" viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg" class="succes-svg">
            <path clip-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" fill-rule="evenodd"></path>
          </svg>
        </div>
        <div class="success-prompt-wrap">
          <p class="success-prompt-heading">
            Why couldn't the bicycle stand up by itself?
          </p>
          <div class="success-prompt-prompt">
            <p>It was two-tired.</p>
          </div>
          <div class="success-button-container">
            <button class="success-button-main" type="button">
              View more Dad Jokes
            </button>
            <button class="success-button-secondary" type="button">
              Dismiss
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
```

</details>

<a id="example-23"></a>

<details>
<summary>continuous rotating card wheel</summary>

```html
<style scoped>
  @keyframes autoRun3d {
    from {
      transform: perspective(800px) rotateY(-360deg);
    }
    to {
      transform: perspective(800px) rotateY(0deg);
    }
  }

  @keyframes animateBrightness {
    10% {
      filter: brightness(1);
    }
    50% {
      filter: brightness(0.1);
    }
    90% {
      filter: brightness(1);
    }
  }

  .card-3d {
    position: relative;
    width: 400px;
    height: 200px;
    transform-style: preserve-3d;
    transform: perspective(800px);
    animation: autoRun3d 20s linear infinite;
    will-change: transform;
  }

  .card-3d div {
    position: absolute;
    width: 80px;
    height: 112px;
    background-color: rgb(199, 199, 199);
    border: solid 2px lightgray;
    border-radius: 0.5rem;
    top: 50%;
    left: 50%;
    transform-origin: center center;
    animation: animateBrightness 20s linear infinite;
    transition-duration: 200ms;
    will-change: transform, filter;
  }

  .card-3d:hover {
    animation-play-state: paused !important;
  }

  .card-3d:hover div {
    animation-play-state: paused !important;
  }

  .card-3d div:nth-child(1) {
    transform: translate(-50%, -50%) rotateY(0deg) translateZ(150px);
    animation-delay: -0s;
  }

  .card-3d div:nth-child(2) {
    transform: translate(-50%, -50%) rotateY(36deg) translateZ(150px);
    animation-delay: -2s;
  }

  .card-3d div:nth-child(3) {
    transform: translate(-50%, -50%) rotateY(72deg) translateZ(150px);
    animation-delay: -4s;
  }

  .card-3d div:nth-child(4) {
    transform: translate(-50%, -50%) rotateY(108deg) translateZ(150px);
    animation-delay: -6s;
  }

  .card-3d div:nth-child(5) {
    transform: translate(-50%, -50%) rotateY(144deg) translateZ(150px);
    animation-delay: -8s;
  }

  .card-3d div:nth-child(6) {
    transform: translate(-50%, -50%) rotateY(180deg) translateZ(150px);
    animation-delay: -10s;
  }

  .card-3d div:nth-child(7) {
    transform: translate(-50%, -50%) rotateY(216deg) translateZ(150px);
    animation-delay: -12s;
  }

  .card-3d div:nth-child(8) {
    transform: translate(-50%, -50%) rotateY(252deg) translateZ(150px);
    animation-delay: -14s;
  }

  .card-3d div:nth-child(9) {
    transform: translate(-50%, -50%) rotateY(288deg) translateZ(150px);
    animation-delay: -16s;
  }

  .card-3d div:nth-child(10) {
    transform: translate(-50%, -50%) rotateY(324deg) translateZ(150px);
    animation-delay: -18s;
  }
</style>

<template>
  <div class="card-3d">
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

<a id="example-24"></a>

<details>
<summary>continuous slide</summary>

```html
<style scoped>
  .card {
    width: 100%;
    height: 100%;
    padding: 15px;
    border: 1px solid #ccc;
    border-radius: 8px;
    box-shadow: 0 2px 5px rgba(0, 0, 0, 0.1);
    color: white;
    text-align: center;
  }

  .card p {
    font-size: 14px;
    color: white;
  }

  .slider {
    width: 100%;
    height: var(--height);
    overflow: hidden;
    mask-image: linear-gradient(to right, transparent, #000 10% 90%, transparent);
  }
  .slider .list {
    display: flex;
    width: 100%;
    min-width: calc(var(--width) * var(--quantity));
    position: relative;
  }
  .slider .list .item {
    width: var(--width);
    height: var(--height);
    position: absolute;
    left: 100%;
    animation: autoRun 10s linear infinite;
    transition: filter 0.5s;
    animation-delay: calc(
      (10s / var(--quantity)) * (var(--position) - 1) - 10s
    ) !important;
  }
  .slider .list .item img {
    width: 100%;
  }
  @keyframes autoRun {
    from {
      left: 100%;
    }
    to {
      left: calc(var(--width) * -1);
    }
  }
  .slider:hover .item {
    animation-play-state: paused !important;
    filter: grayscale(1);
  }
  .slider .item:hover {
    filter: grayscale(0);
  }
  .slider[reverse="true"] .item {
    animation: reversePlay 10s linear infinite;
  }
  @keyframes reversePlay {
    from {
      left: calc(var(--width) * -1);
    }
    to {
      left: 100%;
    }
  }
</style>

<template>
  <div
    class="slider"
    style="--width: 200px;
      --height: 200px;
      --quantity: 9;"
  >
    <div class="list">
      <div class="item" style="--position: 1">
        <div
          class="card"
          style="background: linear-gradient(to right, #ff7e5f, #feb47b)"
        >
          <p>HELLO THERE</p>
          <p>Am Ashwin.A</p>
        </div>
      </div>
      <div class="item" style="--position: 2">
        <div
          class="card"
          style="background: linear-gradient(to right, #6a11cb, #2575fc)"
        >
          <p>Do follow on Insta</p>
          <p>ashwin_ambar_</p>
        </div>
      </div>
      <div class="item" style="--position: 3">
        <div
          class="card"
          style="background: linear-gradient(to right, #00c6ff, #0072ff)"
        >
          <p>Replace cards with images</p>
          <p>for a image slider</p>
        </div>
      </div>
      <div class="item" style="--position: 4">
        <div
          class="card"
          style="background: linear-gradient(to right, #ff512f, #dd2476)"
        >
          <p>Html css only</p>
          <p>Hover to stop the slides</p>
        </div>
      </div>
      <div class="item" style="--position: 5">
        <div
          class="card"
          style="background: linear-gradient(to right, #ffb6c1, #ff69b4)"
        >
          <p>Card 5</p>
          <p>Content for card 5</p>
        </div>
      </div>
      <div class="item" style="--position: 6">
        <div
          class="card"
          style="background: linear-gradient(to right, #ff9a8b, #ffc3a0)"
        >
          <p>Card 6</p>
          <p>Content for card 6</p>
        </div>
      </div>
      <div class="item" style="--position: 7">
        <div
          class="card"
          style="background: linear-gradient(to right, #a1c4fd, #c2e9fb)"
        >
          <p>Card 7</p>
          <p>Modify it and use</p>
        </div>
      </div>
      <div class="item" style="--position: 8">
        <div
          class="card"
          style="background: linear-gradient(to right, #fbc2eb, #a18cd1)"
        >
          <p>Card 8</p>
          <p>Content for card 8</p>
        </div>
      </div>
      <div class="item" style="--position: 9">
        <div
          class="card"
          style="background: linear-gradient(to right, #84fab0, #8fd3f4)"
        >
          <p>card 9</p>
          <p>Content for card 9</p>
        </div>
      </div>
    </div>
  </div>
</template>
```

</details>

<a id="example-25"></a>

<details>
<summary>dark payment card</summary>

```html
<style scoped>
  .flip-card {
    background-color: transparent;
    width: 240px;
    height: 154px;
    perspective: 1000px;
    color: white;
  }

  .heading_8264 {
    position: absolute;
    letter-spacing: .2em;
    font-size: 0.5em;
    top: 2em;
    left: 18.6em;
  }

  .logo {
    position: absolute;
    top: 6.8em;
    left: 11.7em;
  }

  .chip {
    position: absolute;
    top: 2.3em;
    left: 1.5em;
  }

  .contactless {
    position: absolute;
    top: 3.5em;
    left: 12.4em;
  }

  .number {
    position: absolute;
    font-weight: bold;
    font-size: .6em;
    top: 8.3em;
    left: 1.6em;
  }

  .valid_thru {
    position: absolute;
    font-weight: bold;
    top: 635.8em;
    font-size: .01em;
    left: 140.3em;
  }

  .date_8264 {
    position: absolute;
    font-weight: bold;
    font-size: 0.5em;
    top: 13.6em;
    left: 3.2em;
  }

  .name {
    position: absolute;
    font-weight: bold;
    font-size: 0.5em;
    top: 16.1em;
    left: 2em;
  }

  .strip {
    position: absolute;
    background-color: black;
    width: 15em;
    height: 1.5em;
    top: 2.4em;
    background: repeating-linear-gradient(
      45deg,
      #303030,
      #303030 10px,
      #202020 10px,
      #202020 20px
    );
  }

  .mstrip {
    position: absolute;
    background-color: rgb(255, 255, 255);
    width: 8em;
    height: 0.8em;
    top: 5em;
    left: .8em;
    border-radius: 2.5px;
  }

  .sstrip {
    position: absolute;
    background-color: rgb(255, 255, 255);
    width: 4.1em;
    height: 0.8em;
    top: 5em;
    left: 10em;
    border-radius: 2.5px;
  }

  .code {
    font-weight: bold;
    text-align: center;
    margin: .2em;
    color: black;
  }

  .flip-card-inner {
    position: relative;
    width: 100%;
    height: 100%;
    text-align: center;
    transition: transform 0.8s;
    transform-style: preserve-3d;
  }

  .flip-card:hover .flip-card-inner {
    transform: rotateY(180deg);
  }

  .flip-card-front, .flip-card-back {
    box-shadow: 0 8px 14px 0 rgba(0,0,0,0.2);
    position: absolute;
    display: flex;
    flex-direction: column;
    justify-content: center;
    width: 100%;
    height: 100%;
    -webkit-backface-visibility: hidden;
    backface-visibility: hidden;
    border-radius: 1rem;
  }

  .flip-card-front {
    box-shadow: rgba(0, 0, 0, 0.4) 0px 2px 2px, rgba(0, 0, 0, 0.3) 0px 7px 13px -3px, rgba(0, 0, 0, 0.2) 0px -1px 0px inset;
    background-color: #171717;
  }

  .flip-card-back {
    box-shadow: rgba(0, 0, 0, 0.4) 0px 2px 2px, rgba(0, 0, 0, 0.3) 0px 7px 13px -3px, rgba(0, 0, 0, 0.2) 0px -1px 0px inset;
    background-color: #171717;
    transform: rotateY(180deg);
  }
</style>

<template>
  <div class="flip-card">
      <div class="flip-card-inner">
          <div class="flip-card-front">
              <p class="heading_8264">MASTERCARD</p>
              <svg class="logo" xmlns="http://www.w3.org/2000/svg" x="0px" y="0px" width="36" height="36" viewBox="0 0 48 48">
              <path fill="#ff9800" d="M32 10A14 14 0 1 0 32 38A14 14 0 1 0 32 10Z"></path><path fill="#d50000" d="M16 10A14 14 0 1 0 16 38A14 14 0 1 0 16 10Z"></path><path fill="#ff3d00" d="M18,24c0,4.755,2.376,8.95,6,11.48c3.624-2.53,6-6.725,6-11.48s-2.376-8.95-6-11.48 C20.376,15.05,18,19.245,18,24z"></path>
              </svg>
              <svg version="1.1" class="chip" id="Layer_1" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" x="0px" y="0px" width="30px" height="30px" viewBox="0 0 50 50" xml:space="preserve">  <image id="image0" width="50" height="50" x="0" y="0" href="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAADIAAAAyCAMAAAAp4XiDAAAABGdBTUEAALGPC/xhBQAAACBjSFJN
                AAB6JgAAgIQAAPoAAACA6AAAdTAAAOpgAAA6mAAAF3CculE8AAAB6VBMVEUAAACNcTiVeUKVeUOY
                fEaafEeUeUSYfEWZfEaykleyklaXe0SWekSZZjOYfEWYe0WXfUWXe0WcgEicfkiXe0SVekSXekSW
                ekKYe0a9nF67m12ZfUWUeEaXfESVekOdgEmVeUWWekSniU+VeUKVeUOrjFKYfEWliE6WeESZe0GS
                e0WYfES7ml2Xe0WXeESUeEOWfEWcf0eWfESXe0SXfEWYekSVeUKXfEWxklawkVaZfEWWekOUekOW
                ekSYfESZe0eXekWYfEWZe0WZe0eVeUSWeETAnmDCoWLJpmbxy4P1zoXwyoLIpWbjvXjivnjgu3bf
                u3beunWvkFWxkle/nmDivXiWekTnwXvkwHrCoWOuj1SXe0TEo2TDo2PlwHratnKZfEbQrWvPrWua
                fUfbt3PJp2agg0v0zYX0zYSfgkvKp2frxX7mwHrlv3rsxn/yzIPgvHfduXWXe0XuyIDzzISsjVO1
                lVm0lFitjVPzzIPqxX7duna0lVncuHTLqGjvyIHeuXXxyYGZfUayk1iyk1e2lln1zYTEomO2llrb
                tnOafkjFpGSbfkfZtXLhvHfkv3nqxH3mwXujhU3KqWizlFilh06khk2fgkqsjlPHpWXJp2erjVOh
                g0yWe0SliE+XekShhEvAn2D///+gx8TWAAAARnRSTlMACVCTtsRl7Pv7+vxkBab7pZv5+ZlL/UnU
                /f3SJCVe+Fx39naA9/75XSMh0/3SSkia+pil/KRj7Pr662JPkrbP7OLQ0JFOijI1MwAAAAFiS0dE
                orDd34wAAAAJcEhZcwAACxMAAAsTAQCanBgAAAAHdElNRQfnAg0IDx2lsiuJAAACLElEQVRIx2Ng
                GAXkAUYmZhZWPICFmYkRVQcbOwenmzse4MbFzc6DpIGXj8PD04sA8PbhF+CFaxEU8iWkAQT8hEVg
                OkTF/InR4eUVICYO1SIhCRMLDAoKDvFDVhUaEhwUFAjjSUlDdMiEhcOEItzdI6OiYxA6YqODIt3d
                I2DcuDBZsBY5eVTr4xMSYcyk5BRUOXkFsBZFJTQnp6alQxgZmVloUkrKYC0qqmji2WE5EEZuWB6a
                lKoKdi35YQUQRkFYPpFaCouKIYzi6EDitJSUlsGY5RWVRGjJLyxNy4ZxqtIqqvOxaVELQwZFZdkI
                JVU1RSiSalAt6rUwUBdWG1CP6pT6gNqwOrgCdQyHNYR5YQFhDXj8MiK1IAeyN6aORiyBjByVTc0F
                qBoKWpqwRCVSgilOaY2OaUPw29qjOzqLvTAchpos47u6EZyYnngUSRwpuTe6D+6qaFQdOPNLRzOM
                1dzhRZyW+CZouHk3dWLXglFcFIflQhj9YWjJGlZcaKAVSvjyPrRQ0oQVKDAQHlYFYUwIm4gqExGm
                BSkutaVQJeomwViTJqPK6OhCy2Q9sQBk8cY0DxjTJw0lAQWK6cOKfgNhpKK7ZMpUeF3jPa28BCET
                amiEqJKM+X1gxvWXpoUjVIVPnwErw71nmpgiqiQGBjNzbgs3j1nus+fMndc+Cwm0T52/oNR9lsdC
                S24ra7Tq1cbWjpXV3sHRCb1idXZ0sGdltXNxRateRwHRAACYHutzk/2I5QAAACV0RVh0ZGF0ZTpj
                cmVhdGUAMjAyMy0wMi0xM1QwODoxNToyOSswMDowMEUnN7UAAAAldEVYdGRhdGU6bW9kaWZ5ADIw
                MjMtMDItMTNUMDg6MTU6MjkrMDA6MDA0eo8JAAAAKHRFWHRkYXRlOnRpbWVzdGFtcAAyMDIzLTAy
                LTEzVDA4OjE1OjI5KzAwOjAwY2+u1gAAAABJRU5ErkJggg=="></image>
              </svg>
              <svg version="1.1" class="contactless" id="Layer_1" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" x="0px" y="0px" width="20px" height="20px" viewBox="0 0 50 50" xml:space="preserve">  <image id="image0" width="50" height="50" x="0" y="0" href="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAADIAAAAyCAQAAAC0NkA6AAAABGdBTUEAALGPC/xhBQAAACBjSFJN
                AAB6JgAAgIQAAPoAAACA6AAAdTAAAOpgAAA6mAAAF3CculE8AAAAAmJLR0QA/4ePzL8AAAAJcEhZ
                cwAACxMAAAsTAQCanBgAAAAHdElNRQfnAg0IEzgIwaKTAAADDklEQVRYw+1XS0iUURQ+f5qPyjQf
                lGRFEEFK76koKGxRbWyVVLSOgsCgwjZBJJYuKogSIoOonUK4q3U0WVBWFPZYiIE6kuArG3VGzK/F
                fPeMM/MLt99/NuHdfPd888/57jn3nvsQWWj/VcMlvMMd5KRTogqx9iCdIjUUmcGR9ImUYowyP3xN
                GQJoRLVaZ2DaZf8kyjEJALhI28ELioyiwC+Rc3QZwRYyO/DH51hQgWm6DMIh10KmD4u9O16K49it
                VoPOAmcGAWWOepXIRScAoJZ2Frro8oN+EyTT6lWkkg6msZfMSR35QTJmjU0g15tIGSJ08ZZMJkJk
                HpNZgSkyXosS13TkJpZ62mPIJvOSzC1bp8vRhhCakEk7G9/o4gmZdbpsTcKu0m63FbnBP9Qrc15z
                bkbemfgNDtEOI8NO5L5O9VYyRYgmJayZ9nPaxZrSjW4+F6Uw9yQqIiIZwhp2huQTf6OIvCZyGM6g
                DJBZbyXifJXr7FZjGXsdxADxI7HUJFB6iWvsIhFpkoiIiGTJfjJfiCuJg2ZEspq9EHGVpYgzKqwJ
                qSAOEwuJQ/pxPvE3cYltJCLdxBLiSKKIE5HxJKcTRNeadxfhDiuYw44zVs1dxKwRk/uCxIiQkxKB
                sSctRVAge9g1E15EHE6yRUaJecRxcWlukdRIbGFOSZCMWQA/iWauIP3slREHXPyliqBcrrD71Amz
                Z+rD1Mt2Yr8TZc/UR4/YtFnbijnHi3UrN9vKQ9rPaJf867ZiaqDB+czeKYmd3pNa6fuI75MiC0uX
                XSR5aEMf7s7a6r/PudVXkjFb/SsrCRfROk0Fx6+H1i9kkTGn/E1vEmt1m089fh+RKdQ5O+xNJPUi
                cUIjO0Dm7HwvErEr0YxeibL1StSh37STafE4I7zcBdRq1DiOkdmlTJVnkQTBTS7X1FYyvfO4piaI
                nKbDCDaT2anLudYXCRFsQBgAcIF2/Okwgvz5+Z4tsw118dzruvIvjhTB+HOuWy8UvovEH6beitBK
                xDyxm9MmISKCWrzB7bSlaqGlsf0FC0gMjzTg6GgAAAAldEVYdGRhdGU6Y3JlYXRlADIwMjMtMDIt
                MTNUMDg6MTk6NTYrMDA6MDCjlq7LAAAAJXRFWHRkYXRlOm1vZGlmeQAyMDIzLTAyLTEzVDA4OjE5
                OjU2KzAwOjAw0ssWdwAAACh0RVh0ZGF0ZTp0aW1lc3RhbXAAMjAyMy0wMi0xM1QwODoxOTo1Nisw
                MDowMIXeN6gAAAAASUVORK5CYII="></image>
              </svg>
              <p class="number">9759 2484 5269 6576</p>
              <p class="valid_thru">VALID THRU</p>
              <p class="date_8264">1 2 / 2 4</p>
              <p class="name">BRUCE WAYNE</p>
          </div>
          <div class="flip-card-back">
              <div class="strip"></div>
              <div class="mstrip"></div>
              <div class="sstrip">
                <p class="code">***</p>
              </div>
          </div>
      </div>
  </div>
</template>
```

</details>

<a id="example-26"></a>

<details>
<summary>day night switch</summary>

```html
<style scoped>
  /* GENERAL */

  .credit {
    position: fixed;
    right: 2rem;
    bottom: 2rem;
    color: white;
  }

  .credit a {
    color: inherit;
  }

  /* Main Circle */
  .main-circle {
    width: 40rem;
    height: 40rem;
    border-radius: 100%;
    background: linear-gradient(40deg, #FF0080,#FF8C00 70%);
    position: absolute;
    z-index: 1;
    left: 50%;
    -webkit-transform: translate(-50%, -70%);
    -ms-transform: translate(-50%, -70%);
    transform: translate(-50%, -70%)
  }

  /* Phone */
  .phone {
    position: relative;
    z-index: 2;
    width: 18rem;
    height: 17rem;
    background-color: inherit;
    -webkit-box-shadow: 0 4px 35px rgba(0,0,0,.1);
    box-shadow: 0 4px 35px rgba(0,0,0,.1);
    border-radius: 40px;
    display: -webkit-box;
    display: -ms-flexbox;
    display: flex;
    -webkit-box-orient: vertical;
    -webkit-box-direction: normal;
    -ms-flex-direction: column;
    flex-direction: column;
  }



  /* Top */
  .menu {
  /*   background-color: blue; */
    font-size: 80%;
    opacity: .4;
    padding: .8rem 1.8rem;
    display: -webkit-box;
    display: -ms-flexbox;
    display: flex;
    -webkit-box-pack: justify;
    -ms-flex-pack: justify;
    justify-content: space-between;
    -webkit-box-align: center;
    -ms-flex-align: center;
    align-items: center;
  }

  .icons {
    display: -webkit-box;
    display: -ms-flexbox;
    display: flex;
    margin-top: .5rem;
  }

  .battery {
    width: .85rem;
    height: .45rem;
    background-color: black;
  }

  .network {
    width: 0;
    height: 0;
    border-style: solid;
    border-width: 0 6.8px 7.2px 6.8px;
    border-color: transparent transparent black transparent;
    -webkit-transform: rotate(135deg);
    -ms-transform: rotate(135deg);
    transform: rotate(135deg);
    margin: .12rem .5rem;
  }

  /* Middle */
  .content {
    display: -webkit-box;
    display: -ms-flexbox;
    display: flex;
    -webkit-box-orient: vertical;
    -webkit-box-direction: normal;
    -ms-flex-direction: column;
    flex-direction: column;
    margin: auto;
    text-align: center;
    width: 70%;
    -webkit-transform: translateY(5%);
    -ms-transform: translateY(5%);
    transform: translateY(5%);
  }

  .circle {
    position: relative;
    border-radius: 100%;
    width: 8rem;
    height: 8rem;
    background: linear-gradient(40deg, #FF0080,#FF8C00 70%);
    margin: auto;
  }

  .crescent {
    position: absolute;
    border-radius: 100%;
    right: 0;
    width: 6rem;
    height: 6rem;
    background: white;
    -webkit-transform: scale(0);
    -ms-transform: scale(0);
    transform: scale(0);
    -webkit-transform-origin: top right;
    -ms-transform-origin: top right;
    transform-origin: top right;
    -webkit-transition: -webkit-transform .6s cubic-bezier(0.645, 0.045, 0.355, 1);
    transition: -webkit-transform .6s cubic-bezier(0.645, 0.045, 0.355, 1);
    transition: transform .6s cubic-bezier(0.645, 0.045, 0.355, 1);
    transition: transform .6s cubic-bezier(0.645, 0.045, 0.355, 1), -webkit-transform .6s cubic-bezier(0.645, 0.045, 0.355, 1);
  }

  label, .toggle {
    height: 2.8rem;
    border-radius: 100px;
  }

  label {
    width: 100%;
    background-color: rgba(0,0,0,.1);
    border-radius: 100px;
    position: relative;
    margin: 1.8rem 0 4rem 0;
    cursor: pointer;
  }

  .toggle {
    position: absolute;
    width: 50%;
    background-color: #fff;
    -webkit-box-shadow: 0 2px 15px rgba(0,0,0,.15);
    box-shadow: 0 2px 15px rgba(0,0,0,.15);
    -webkit-transition: -webkit-transform .3s cubic-bezier(0.25, 0.46, 0.45, 0.94);
    transition: -webkit-transform .3s cubic-bezier(0.25, 0.46, 0.45, 0.94);
    transition: transform .3s cubic-bezier(0.25, 0.46, 0.45, 0.94);
    transition: transform .3s cubic-bezier(0.25, 0.46, 0.45, 0.94), -webkit-transform .3s cubic-bezier(0.25, 0.46, 0.45, 0.94);
  }

  .names {
    font-size: 90%;
    font-weight: bolder;
    color: black;
    width: 65%;
    margin-left: 17.5%;
    margin-top: 6.5%;
    position: absolute;
    display: -webkit-box;
    display: -ms-flexbox;
    display: flex;
    -webkit-box-pack: justify;
    -ms-flex-pack: justify;
    justify-content: space-between;
    -webkit-user-select: none;
    -moz-user-select: none;
    -ms-user-select: none;
    user-select: none;
  }

  .dark {
    opacity: .5;
  }

  .mark {
    border-radius: 100px;
    background-color: black;
  }

  .time {
    color: black;
  }
  /* -------- Switch Styles ------------*/
  [type="checkbox"] {
    display: none;
  }
  /* Toggle */
  [type="checkbox"]:checked + .app .toggle {
    -webkit-transform: translateX(100%);
    -ms-transform: translateX(100%);
    transform: translateX(100%);
    background-color: #34323D;
  }

  [type="checkbox"]:checked + .app .dark {
    opacity: 1;
    color: white;
  }

  [type="checkbox"]:checked + .app .light {
    opacity: 1;
    color: white;
  }
  /* App */
  [type="checkbox"]:checked + .app .body {
    background-color: #26242E;
    color: white;
  }
  /* Circle */
  [type="checkbox"]:checked + .app .crescent {
    -webkit-transform: scale(1);
    -ms-transform: scale(1);
    transform: scale(1);
    background: #26242E;
  }

  [type="checkbox"]:checked + .app .circle {
    background: linear-gradient(40deg, #8983F7, #A3DAFB 70%);
  }

  [type="checkbox"]:checked + .app .main-circle {
    background: linear-gradient(40deg, #8983F7, #A3DAFB 70%);
  }

  [type="checkbox"]:checked + .time {
    color: white;
  }

  [type="checkbox"]:checked + .app .body .phone .menu .time {
    color: white;
  }

  [type="checkbox"]:checked + .app .body .phone .menu .icons .network {
    border-color: transparent transparent white transparent;
  }

  [type="checkbox"]:checked + .app .body .phone .menu .icons .battery {
    background-color: white;
  }

  [type="checkbox"]:checked + .app .body {
    border-radius: 40px;
    ;
  }

  .menu {
  /*   background-color: blue; */
    font-size: 80%;
    opacity: .4;
    padding: .8rem 1.8rem;
    display: -webkit-box;
    display: -ms-flexbox;
    display: flex;
    -webkit-box-pack: justify;
    -ms-flex-pack: justify;
    justify-content: space-between;
    -webkit-box-align: center;
    -ms-flex-align: center;
    align-items: center;
  }
</style>

<template>
  <input id="switch" type="checkbox">
  <div class="app">
    <div class="body">

      <div class="phone">

        <div class="menu">
          <div class="time">4:20</div>
          <div class="icons">
            <div class="network"></div>
            <div class="battery"></div>
          </div>
        </div>

        <div class="content">
          <div class="circle">
            <div class="crescent"></div>
          </div>

          <label for="switch">
            <div class="toggle"></div>
            <div class="names">
              <p class="light">Light</p>
              <p class="dark">Dark</p>
            </div>
          </label>


        </div>

      </div>
    </div>

  </div>
</template>
```

</details>

<a id="example-27"></a>

<details>
<summary>down-top ripple</summary>

```html
<style scoped>
  .card {
    width: 190px;
    height: 254px;
    background: lightgray;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 2em;
    color: #333;
    font-family: 'Gill Sans', 'Gill Sans MT', Calibri, 'Trebuchet MS', sans-serif;
    border-radius: 40px;
    cursor: pointer;
    position: relative;
    transition: all 0.7s ease-in-out;
    overflow: hidden;
  }

  .card::before {
    content: "";
    position: absolute;
    height: 40%;
    width: 100%;
    background-color: #088080;
    bottom: 0;
    right: 0;
    transform: translatey(70px);
    border-radius: 100%;
    transition: all 0.7s ease-in-out;
  }

  .c-txt {
    z-index: 2;
  }

  .card:hover::before {
    transform: scale(7) translate(-20px);
  }

  .card:hover {
    box-shadow: 1px -10px 500px 500px #9fe4e44a;
    color: #f3f3f3;
  }
</style>

<template>
  <div class="card">
    <p class="c-txt">Hover Me</p>
  </div>
</template>
```

</details>

<a id="example-28"></a>

<details>
<summary>expanding margin</summary>

```html
<style scoped>
  .card-container {
    width: 300px;
    height: 300px;
    position: relative;
    border-radius: 10px;
    box-shadow: 0 10px 20px rgba(0, 0, 0, 0.2);
    overflow: hidden;
  }

  .card {
    width: 100%;
    height: 100%;
    border-radius: inherit;
  }

  .card .front-content {
    width: 100%;
    height: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: all 0.6s cubic-bezier(0.23, 1, 0.320, 1)
  }

  .card .front-content p {
    font-size: 32px;
    font-weight: 700;
    opacity: 1;
    background: linear-gradient(-45deg, #f89b29 0%, #ff0f7b 100% );
    background-clip: text;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    transition: all 0.6s cubic-bezier(0.23, 1, 0.320, 1)
  }

  .card .content {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    gap: 10px;
    background: linear-gradient(-45deg, #f89b29 0%, #ff0f7b 100% );
    color: #e8e8e8;
    padding: 20px;
    line-height: 1.5;
    border-radius: 5px;
    pointer-events: none;
    transform: translateX(-96%);
    transition: all 0.6s cubic-bezier(0.23, 1, 0.320, 1);
  }

  .card .content .heading {
    font-size: 32px;
    font-weight: 700;
  }

  .card:hover .content {
    transform: translateY(0);
  }

  .card:hover .front-content {
    transform: translateX(-30%);
  }

  .card:hover .front-content p {
    opacity: 0;
  }
</style>

<template>
  <div class="card-container">
    <div class="card">
    <div class="front-content">
      <p>Hover me</p>
    </div>
    <div class="content">
      <p class="heading">Card Hover</p>
      <p>
        Lorem ipsum dolor sit amet, consectetur adipii
        voluptas ten mollitia pariatur odit, ab
        minus ratione adipisci accusamus vel est excepturi laboriosam magnam
        necessitatibus dignissimos molestias.
      </p>
    </div>
  </div>
  </div>
</template>
```

</details>

<a id="example-29"></a>

<details>
<summary>folder</summary>

```html
<style scoped>
  .folder {
    --folder-back-1: #f7c14b;
    --folder-back-2: #e9a52f;
    --folder-front-1: #ffd970;
    --folder-front-2: #fbc548;
    --folder-edge: #d68f23;
    --paper: #fdfdfb;
    --paper-2: #f1f0ea;
    --ink: #2a2520;
    --ink-soft: #7c736a;
    --ring: #1d6cf5;
    --radius: 0.875em;
    --ease: cubic-bezier(0.22, 0.61, 0.36, 1);

    position: relative;
    display: inline-block;
    width: 16em;
    font-size: 16px;
    font-family:
      system-ui,
      -apple-system,
      "Segoe UI",
      Roboto,
      sans-serif;
    color: var(--ink);
    cursor: pointer;
    user-select: none;
  }

  .folder__toggle {
    position: absolute;
    width: 1px;
    height: 1px;
    opacity: 0;
    pointer-events: none;
  }

  .folder__shape {
    position: relative;
    display: block;
    width: 100%;
    aspect-ratio: 5 / 4;
    transition: transform 0.45s var(--ease);
  }

  .folder__back {
    position: absolute;
    inset: 14% 0 0 0;
    background: linear-gradient(
      135deg,
      var(--folder-back-1),
      var(--folder-back-2)
    );
    border-radius: 0.25em var(--radius) var(--radius) var(--radius);
    box-shadow: inset 0 0 0 1px rgba(255, 255, 255, 0.25);
  }

  .folder__back::before {
    content: "";
    position: absolute;
    top: -13%;
    left: 0;
    width: 46%;
    height: 16%;
    background: linear-gradient(
      135deg,
      var(--folder-back-1),
      var(--folder-back-2)
    );
    border-radius: 0.375em 0.375em 0 0;
    clip-path: polygon(0 0, 82% 0, 100% 100%, 0 100%);
  }

  .folder__papers {
    position: absolute;
    inset: 6% 8% 12% 8%;
    z-index: 2;
    display: block;
  }

  .paper {
    position: absolute;
    left: 50%;
    bottom: 0;
    width: 86%;
    height: 78%;
    translate: -50% 0;
    background: var(--paper);
    border-radius: 0.375em;
    box-shadow: 0 0.25em 0.875em rgba(60, 40, 10, 0.12);
    transition:
      transform 0.45s var(--ease),
      bottom 0.45s var(--ease);
    overflow: hidden;
  }

  .paper::before,
  .paper::after {
    content: "";
    position: absolute;
    left: 14%;
    right: 24%;
    height: 6%;
    border-radius: 0.2em;
    background: var(--paper-2);
  }
  .paper::before {
    top: 22%;
  }
  .paper::after {
    top: 40%;
    right: 40%;
  }

  .paper--1 {
    width: 78%;
    height: 70%;
    background: #f6f4ee;
  }
  .paper--2 {
    width: 82%;
    height: 74%;
    background: #fbfaf6;
  }
  .paper--3 {
    width: 86%;
  }

  .folder__front {
    position: absolute;
    inset: 38% 0 0 0;
    z-index: 3;
    background: linear-gradient(
      150deg,
      var(--folder-front-1),
      var(--folder-front-2)
    );
    border-radius: var(--radius);
    box-shadow:
      inset 0 1px 0 rgba(255, 255, 255, 0.55),
      0 -1px 0 var(--folder-edge),
      0 0.875em 1.375em -0.75em rgba(120, 80, 10, 0.35);
    transform-origin: bottom center;
    transition: transform 0.45s var(--ease);
  }

  .folder__front::after {
    content: "";
    position: absolute;
    inset: 0;
    border-radius: var(--radius);
    background: linear-gradient(
      120deg,
      rgba(255, 255, 255, 0.35) 0%,
      transparent 45%
    );
    pointer-events: none;
  }

  .folder__meta {
    display: block;
    margin-top: 1.1em;
    text-align: center;
  }
  .folder__title {
    display: block;
    font-weight: 700;
    font-size: 1.05em;
    letter-spacing: -0.01em;
  }
  .folder__count {
    display: block;
    margin-top: 0.15em;
    font-size: 0.85em;
    color: var(--ink-soft);
  }

  @media (hover: hover) {
    .folder:hover .folder__shape {
      transform: translateY(-0.375em);
    }
    .folder:hover .folder__front {
      transform: rotateX(-32deg);
    }
    .folder:hover .paper {
      transform: translateY(-26%);
    }
    .folder:hover .paper--1 {
      transform: translate(-26%, -18%) rotate(-7deg);
    }
    .folder:hover .paper--2 {
      transform: translate(22%, -22%) rotate(6deg);
    }
  }

  .folder:active .folder__shape {
    transform: translateY(-0.125em) scale(0.99);
  }

  .folder__toggle:checked ~ .folder__shape {
    transform: translateY(-0.375em);
  }
  .folder__toggle:checked ~ .folder__shape .folder__front {
    transform: rotateX(-32deg);
  }
  .folder__toggle:checked ~ .folder__shape .paper {
    transform: translateY(-26%);
  }
  .folder__toggle:checked ~ .folder__shape .paper--1 {
    transform: translate(-26%, -18%) rotate(-7deg);
  }
  .folder__toggle:checked ~ .folder__shape .paper--2 {
    transform: translate(22%, -22%) rotate(6deg);
  }

  .folder__toggle:focus-visible ~ .folder__shape .folder__back {
    outline: 3px solid var(--ring);
    outline-offset: 4px;
    border-radius: var(--radius);
  }

  @media (prefers-reduced-motion: reduce) {
    .folder__shape,
    .folder__front,
    .paper {
      transition: none;
    }
  }
</style>

<template>
  <label class="folder">
    <input type="checkbox" class="folder__toggle" aria-label="Open folder" />
    <span class="folder__shape">
      <span class="folder__back"></span>
      <span class="folder__papers">
        <span class="paper paper--1"></span>
        <span class="paper paper--2"></span>
        <span class="paper paper--3"></span>
      </span>
      <span class="folder__front"></span>
    </span>
    <span class="folder__meta">
      <span class="folder__title">Documents</span>
      <span class="folder__count">128 items</span>
    </span>
  </label>
</template>
```

</details>

<a id="example-30"></a>

<details>
<summary>food order item</summary>

```html
<style scoped>
  .foodCard {
    height: 220px;
    width: 250px;
    border-radius: 20px;
    background-color: rgb(255, 255, 255);
    display: flex;
    align-items: center;
    justify-content: start;
    flex-direction: column;
    position: relative;
    outline: 2px solid rgb(48, 48, 48);
    user-select: none;
    box-shadow:
      rgba(50, 50, 93, 0.25) 0px 50px 100px -20px,
      rgba(0, 0, 0, 0.3) 0px 30px 60px -30px,
      rgba(10, 37, 64, 0.35) 0px -2px 6px 0px inset;
  }

  .Discount {
    position: absolute;
    left: 0;
    font-size: 15px;
    padding: 5px 10px 5px 10px;
    font-weight: 600;
    color: rgb(189, 189, 189);
    background-color: rgb(46, 46, 46);
    border-radius: 15px 0px 15px 0px;
    width: auto;
    height: auto;
    font-style: italic;
  }

  .Like {
    border: none;
    align-items: center;
    justify-content: center;
    display: flex;
    position: absolute;
    right: 0%;
    font-size: 15px;
    padding: 8px;
    color: rgb(210, 210, 210);
    background-color: rgb(48, 48, 48);
    border-radius: 0px 20px 0px 15px;
    width: 40px;
    height: 35px;
    cursor: pointer;
  }

  .Like > svg {
    transition: all 0.3s ease;
  }

  .Like:hover > svg {
    fill: rgb(190, 0, 0);
  }

  .Like:focus {
    outline: none;
  }

  .imageContainer {
    padding: 5px;
    height: 60%;
    width: 100%;
    padding-top: 35px;
    border-radius: 15px;
    display: flex;
    align-content: center;
    justify-content: center;
  }

  .imageContainer > img {
    height: 100%;
    width: 100%;
    object-fit: cover;
    border-radius: 15px;
  }

  .foodTitle {
    color: rgb(32, 32, 32);
    overflow: hidden;
    white-space: nowrap;
    text-overflow: ellipsis;
    max-width: 200px;
    font-weight: 800;
    padding-top: 5px;
  }

  .priceAndButton {
    position: absolute;
    bottom: 0;
    width: 95%;
    display: flex;
    align-items: center;
    justify-content: space-around;
    margin-bottom: 15px;
  }

  .Price {
    font-weight: 600;
    padding-left: 5px;
    color: rgb(0, 0, 0);
    font-variant-numeric: tabular-nums;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
  }

  .button {
    padding: 0px 15px;
    height: 25px;
    border: none;
    background-color: rgb(116, 219, 160);
    border-radius: 20px;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    font-weight: 600;
    transition: all 0.4s ease;
    opacity: 100%;
    font-size: 15px;
  }

  .button:hover {
    box-shadow: rgb(116, 219, 160) 0px 0px 15px;
  }

  .button:active {
    transform: scale(0.95);
  }
</style>

<template>
  <div class="foodCard">
    <button class="Like">
      <svg
        xmlns="http://www.w3.org/2000/svg"
        viewBox="0 0 24 24"
        fill="rgb(190,190,190)"
        width="25"
        height="25"
      >
        <path
          d="m11.645 20.91-.007-.003-.022-.012a15.247 15.247 0 0 1-.383-.218 25.18 25.18 0 0 1-4.244-3.17C4.688 15.36 2.25 12.174 2.25 8.25 2.25 5.322 4.714 3 7.688 3A5.5 5.5 0 0 1 12 5.052 5.5 5.5 0 0 1 16.313 3c2.973 0 5.437 2.322 5.437 5.25 0 3.925-2.438 7.111-4.739 9.256a25.175 25.175 0 0 1-4.244 3.17 15.247 15.247 0 0 1-.383.219l-.022.012-.007.004-.003.001a.752.752 0 0 1-.704 0l-.003-.001Z"
        ></path>
      </svg>
    </button>

    <div class="Discount">10% OFF</div>

    <picture class="imageContainer">
      <svg
        xmlns="http://www.w3.org/2000/svg"
        xmlns:xlink="http://www.w3.org/1999/xlink"
        id="Layer_1_1_"
        style="enable-background:new 0 0 64 64;"
        version="1.1"
        viewBox="0 0 64 64"
        xml:space="preserve"
      >
        <g>
          <g>
            <path
              d="M55,36c2.209,0,4,1.791,4,4v0c0,2.209-1.791,4-4,4H9c-2.209,0-4-1.791-4-4v0c0-2.209,1.791-4,4-4    H55z"
              style="fill:#FC6E51;"
            ></path>
            <path
              d="M9,38h46c1.049,0,2.036-0.272,2.895-0.748C57.166,36.484,56.142,36,55,36H9    c-1.142,0-2.166,0.484-2.895,1.252C6.964,37.728,7.951,38,9,38z"
              style="fill:#E9573F;"
            ></path>
            <path
              d="M9,28c-2.209,0-4,1.791-4,4v0c0,2.209,1.791,4,4,4h4h12h30c2.209,0,4-1.791,4-4v0    c0-2.209-1.791-4-4-4H9z"
              style="fill:#CF9E76;"
            ></path>
            <path
              d="M9.105,30h46c1.049,0,2.036-0.272,2.895-0.748C57.271,28.484,56.247,28,55.105,28h-46    c-1.142,0-2.166,0.484-2.895,1.252C7.069,29.728,8.056,30,9.105,30z"
              style="fill:#B27946;"
            ></path>
            <path
              d="M7.547,51.728C6.056,51.146,5,49.696,5,48v0c0-2.209,1.791-4,4-4h46c2.209,0,4,1.791,4,4v0    c0,1.696-1.056,3.146-2.546,3.728L55,54H9L7.547,51.728z"
              style="fill:#FFEAA7;"
            ></path>
            <path
              d="M56.452,20.272C57.943,20.853,59,22.303,59,24v0c0,2.209-1.791,4-4,4H27c-1.105,0-2,0.895-2,2l0,8    c0,1.105-0.895,2-2,2h0c-1.105,0-2-0.895-2-2v-6c0-1.105-0.895-2-2-2h0c-1.105,0-2,0.895-2,2v4c0,1.105-0.895,2-2,2h0    c-1.105,0-2-0.895-2-2l0-6c0-1.105-0.895-2-2-2H9c-2.209,0-4-1.791-4-4v0c0-1.657,1.007-3.078,2.443-3.686L8,18h47L56.452,20.272z"
              style="fill:#FFEAA7;"
            ></path>
            <path
              d="M5,54h54v0c0,4.418-3.582,8-8,8H13C8.582,62,5,58.418,5,54L5,54z"
              style="fill:#DFB28B;"
            ></path>
            <path
              d="M59,18H5v0C5,9.163,12.163,2,21,2h22C51.837,2,59,9.163,59,18L59,18z"
              style="fill:#DFB28B;"
            ></path>
            <path
              d="M58.077,21.46c-0.431-0.521-0.984-0.939-1.625-1.189L55,18H8l-0.557,2.314    c-0.597,0.253-1.113,0.652-1.521,1.145C7.129,23.57,9.399,25,12,25c1.957,0,3.729-0.807,5-2.105C18.271,24.193,20.043,25,22,25    s3.729-0.807,5-2.105C28.271,24.193,30.043,25,32,25s3.729-0.807,5-2.105C38.271,24.193,40.043,25,42,25s3.729-0.807,5-2.105    C48.271,24.193,50.043,25,52,25C54.6,25,56.87,23.571,58.077,21.46z"
              style="fill:#FCD770;"
            ></path>
            <polygon
              points="35,18 49,28 50,28 54,18"
              style="fill:#FFC729;"
            ></polygon>
            <path
              d="M7,18c0,2.761,2.239,5,5,5s5-2.239,5-5c0,2.761,2.239,5,5,5s5-2.239,5-5c0,2.761,2.239,5,5,5    s5-2.239,5-5c0,2.761,2.239,5,5,5s5-2.239,5-5c0,2.761,2.239,5,5,5s5-2.239,5-5H7z"
              style="fill:#A0D468;"
            ></path>
            <path
              d="M57,54c0-2.761-2.239-5-5-5c-2.761,0-5,2.239-5,5c0-2.761-2.239-5-5-5c-2.761,0-5,2.239-5,5    c0-2.761-2.239-5-5-5c-2.761,0-5,2.239-5,5c0-2.761-2.239-5-5-5s-5,2.239-5,5c0-2.761-2.239-5-5-5s-5,2.239-5,5H57z"
              style="fill:#A0D468;"
            ></path>
            <path
              d="M8.895,46h46c1.049,0,2.036-0.272,2.895-0.748C57.061,44.484,56.037,44,54.895,44h-46    C7.753,44,6.729,44.484,6,45.252C6.859,45.728,7.845,46,8.895,46z"
              style="fill:#FCD770;"
            ></path>
            <path
              d="M17.422,52C17.154,52.613,17,53.288,17,54h10c0-0.712-0.154-1.387-0.422-2H17.422z"
              style="fill:#8CC152;"
            ></path>
            <path
              d="M27.422,52C27.154,52.613,27,53.288,27,54h10c0-0.712-0.154-1.387-0.422-2H27.422z"
              style="fill:#8CC152;"
            ></path>
            <path
              d="M7.422,52C7.154,52.613,7,53.288,7,54h10c0-0.712-0.154-1.387-0.422-2H7.422z"
              style="fill:#8CC152;"
            ></path>
            <path
              d="M37.422,52C37.154,52.613,37,53.288,37,54h10c0-0.712-0.154-1.387-0.422-2H37.422z"
              style="fill:#8CC152;"
            ></path>
            <path
              d="M47.422,52C47.154,52.613,47,53.288,47,54h10c0-0.712-0.154-1.387-0.422-2H47.422z"
              style="fill:#8CC152;"
            ></path>
            <path
              d="M36.578,20C36.846,19.387,37,18.712,37,18H27c0,0.712,0.154,1.387,0.422,2H36.578z"
              style="fill:#8CC152;"
            ></path>
            <path
              d="M56.578,20C56.846,19.387,57,18.712,57,18H47c0,0.712,0.154,1.387,0.422,2H56.578z"
              style="fill:#8CC152;"
            ></path>
            <path
              d="M46.578,20C46.846,19.387,47,18.712,47,18H37c0,0.712,0.154,1.387,0.422,2H46.578z"
              style="fill:#8CC152;"
            ></path>
            <path
              d="M16.578,20C16.846,19.387,17,18.712,17,18H7c0,0.712,0.154,1.387,0.422,2H16.578z"
              style="fill:#8CC152;"
            ></path>
            <path
              d="M26.578,20C26.846,19.387,27,18.712,27,18H17c0,0.712,0.154,1.387,0.422,2H26.578z"
              style="fill:#8CC152;"
            ></path>
          </g>
          <g>
            <path
              d="M60,19v-1c0-9.374-7.626-17-17-17H21C11.626,1,4,8.626,4,18v1h2.09c0.047,0.277,0.107,0.549,0.191,0.812    C4.876,20.723,4,22.284,4,24c0,1.641,0.806,3.088,2.031,4C4.806,28.912,4,30.359,4,32s0.806,3.088,2.031,4    C4.806,36.912,4,38.359,4,40s0.806,3.088,2.031,4C4.806,44.912,4,46.359,4,48c0,1.729,0.875,3.277,2.282,4.185    C6.198,52.449,6.137,52.722,6.09,53H4v1c0,4.962,4.038,9,9,9h38c4.962,0,9-4.038,9-9v-1h-2.09    c-0.047-0.278-0.108-0.551-0.192-0.815C59.125,51.277,60,49.729,60,48c0-1.641-0.806-3.088-2.031-4C59.194,43.088,60,41.641,60,40    s-0.806-3.088-2.031-4C59.194,35.088,60,33.641,60,32s-0.806-3.088-2.031-4C59.194,27.088,60,25.641,60,24    c0-1.729-0.875-3.277-2.282-4.185c0.084-0.264,0.145-0.537,0.192-0.815H60z M21,3h22c7.935,0,14.45,6.194,14.967,14H6.033    C6.55,9.194,13.065,3,21,3z M50.592,23.827L49.323,27l-4.919-3.513c1.059-0.466,1.962-1.22,2.596-2.174    C47.825,22.555,49.102,23.467,50.592,23.827z M42,22c-1.858,0-3.411-1.28-3.858-3h7.716C45.411,20.72,43.858,22,42,22z M35.858,19    c-0.447,1.72-2,3-3.858,3s-3.411-1.28-3.858-3H35.858z M25.858,19c-0.447,1.72-2,3-3.858,3s-3.411-1.28-3.858-3H25.858z     M15.858,19c-0.447,1.72-2,3-3.858,3s-3.411-1.28-3.858-3H15.858z M6,24c0-0.964,0.462-1.843,1.211-2.4    C8.307,23.054,10.043,24,12,24c2.084,0,3.924-1.068,5-2.687C18.076,22.932,19.916,24,22,24s3.924-1.068,5-2.687    C28.076,22.932,29.916,24,32,24s3.924-1.068,5-2.687c1.014,1.526,2.711,2.55,4.648,2.664L45.88,27H27c-1.654,0-3,1.346-3,3v8    c0,0.551-0.449,1-1,1s-1-0.449-1-1v-6c0-1.654-1.346-3-3-3s-3,1.346-3,3v4c0,0.551-0.449,1-1,1s-1-0.449-1-1v-6    c0-1.654-1.346-3-3-3H9C7.346,27,6,25.654,6,24z M49.33,43c-1.466,0-2.284-1.313-3.456-3.477c-0.464-0.856-0.959-1.752-1.56-2.523    H54.34c-0.592,0.76-1.079,1.647-1.554,2.523C51.613,41.687,50.796,43,49.33,43z M44.115,40.477    c0.464,0.856,0.959,1.752,1.56,2.523H35.647c0.6-0.772,1.095-1.667,1.559-2.523C38.377,38.313,39.194,37,40.659,37    C42.125,37,42.943,38.313,44.115,40.477z M35.447,39.524C34.275,41.687,33.458,43,31.994,43c-1.465,0-2.283-1.313-3.455-3.477    c-0.474-0.875-0.961-1.763-1.553-2.523h10.018C36.405,37.772,35.911,38.667,35.447,39.524z M11.21,39.524    C10.736,38.648,10.249,37.76,9.658,37h2.526c0.414,1.161,1.514,2,2.816,2s2.402-0.839,2.816-2h1.846    c-0.591,0.761-1.075,1.653-1.547,2.524C16.944,41.687,16.127,43,14.662,43C13.198,43,12.381,41.687,11.21,39.524z M20,35h-2v-3    c0-0.551,0.449-1,1-1s1,0.449,1,1V35z M19.874,40.476c0.182-0.336,0.362-0.661,0.543-0.977C20.937,40.392,21.894,41,23,41    c1.351,0,2.482-0.903,2.857-2.132c0.322,0.503,0.626,1.058,0.924,1.608c0.464,0.857,0.959,1.752,1.559,2.524H18.315    C18.915,42.228,19.41,41.333,19.874,40.476z M6,32c0-1.654,1.346-3,3-3h2c0.551,0,1,0.449,1,1v5H9C7.346,35,6,33.654,6,32z M6,40    c0-1.052,0.547-1.976,1.368-2.511c0.8,0.623,1.426,1.775,2.083,2.987C9.915,41.333,10.41,42.228,11.01,43H9    C7.346,43,6,41.654,6,40z M51,61H13c-3.521,0-6.442-2.612-6.929-6h51.857C57.442,58.388,54.521,61,51,61z M8.142,53    c0.447-1.72,2-3,3.858-3s3.411,1.28,3.858,3H8.142z M18.142,53c0.447-1.72,2-3,3.858-3s3.411,1.28,3.858,3H18.142z M28.142,53    c0.447-1.72,2-3,3.858-3s3.411,1.28,3.858,3H28.142z M38.142,53c0.447-1.72,2-3,3.858-3s3.411,1.28,3.858,3H38.142z M48.142,53    c0.447-1.72,2-3,3.858-3s3.411,1.28,3.858,3H48.142z M58,48c0,0.971-0.459,1.847-1.209,2.403C55.695,48.947,53.958,48,52,48    c-2.084,0-3.924,1.068-5,2.687C45.924,49.068,44.084,48,42,48s-3.924,1.068-5,2.687C35.924,49.068,34.084,48,32,48    s-3.924,1.068-5,2.687C25.924,49.068,24.084,48,22,48s-3.924,1.068-5,2.687C15.924,49.068,14.084,48,12,48    c-1.958,0-3.695,0.947-4.791,2.403C6.459,49.847,6,48.971,6,48c0-1.654,1.346-3,3-3h46C56.654,45,58,46.346,58,48z M55,43h-2.016    c0.6-0.772,1.095-1.667,1.56-2.523c0.657-1.213,1.284-2.366,2.085-2.989C57.452,38.023,58,38.947,58,40C58,41.654,56.654,43,55,43    z M58,32c0,1.654-1.346,3-3,3H26v-5c0-0.551,0.449-1,1-1h21.68h1.998H55C56.654,29,58,30.346,58,32z M58,24c0,1.654-1.346,3-3,3    h-3.523l1.217-3.044c1.672-0.194,3.132-1.078,4.096-2.359C57.541,22.153,58,23.029,58,24z M52,22c-1.858,0-3.411-1.28-3.858-3    h7.716C55.411,20.72,53.858,22,52,22z"
            ></path>
            <rect height="2" width="2" x="31" y="13"></rect>
            <rect height="2" width="2" x="23" y="9"></rect>
            <rect height="2" width="2" x="34" y="5"></rect>
            <rect height="2" width="2" x="43" y="11"></rect>
            <rect height="2" width="2" x="8" y="13"></rect>
            <rect height="2" width="2" x="12" y="8"></rect>
            <rect height="2" width="2" x="17" y="11"></rect>
            <rect height="2" width="2" x="19" y="5"></rect>
            <rect height="2" width="2" x="29" y="7"></rect>
            <rect height="2" width="2" x="38" y="13"></rect>
            <rect height="2" width="2" x="44" y="5"></rect>
            <rect height="2" width="2" x="54" y="13"></rect>
            <rect height="2" width="2" x="51" y="9"></rect>
            <rect height="2" width="2" x="39" y="8"></rect>
          </g>
        </g>
      </svg>
    </picture>
    <p class="foodTitle">Cheese Burguer</p>
    <footer class="priceAndButton">
      <p class="Price">$7.99</p>
      <p style="{{">|</p>
      <button class="button">Order</button>
    </footer>
  </div>
</template>
```

</details>

<a id="example-31"></a>

<details>
<summary>glow with sliding tooltip</summary>

```html
<style scoped>
  .card {
   width: 190px;
   height: 254px;
   border-radius: 20px;
   background: #f5f5f5;
   position: relative;
   padding: 1.8rem;
   border: 2px solid #c3c6ce;
   transition: 0.5s ease-out;
   overflow: visible;
  }

  .card-details {
   color: black;
   height: 100%;
   gap: .5em;
   display: grid;
   place-content: center;
  }

  .card-button {
   transform: translate(-50%, 125%);
   width: 60%;
   border-radius: 1rem;
   border: none;
   background-color: #008bf8;
   color: #fff;
   font-size: 1rem;
   padding: .5rem 1rem;
   position: absolute;
   left: 50%;
   bottom: 0;
   opacity: 0;
   transition: 0.3s ease-out;
  }

  .text-body {
   color: rgb(134, 134, 134);
  }

  /*Text*/
  .text-title {
   font-size: 1.5em;
   font-weight: bold;
  }

  /*Hover*/
  .card:hover {
   border-color: #008bf8;
   box-shadow: 0 4px 18px 0 rgba(0, 0, 0, 0.25);
  }

  .card:hover .card-button {
   transform: translate(-50%, 50%);
   opacity: 1;
  }
</style>

<template>
  <div class="card">
    <div class="card-details">
      <p class="text-title">Card title</p>
      <p class="text-body">Here are the details of the card</p>
    </div>
    <button class="card-button">More info</button>
  </div>
</template>
```

</details>

<a id="example-32"></a>

<details>
<summary>golden payment card</summary>

```html
<style scoped>
  .flip-card {
    background-color: transparent;
    width: 240px;
    height: 154px;
    perspective: 1000px;
    color: white;
  }

  .heading_8264 {
    position: absolute;
    font-size: 1em;
    top: 0.75em;
    left: 1em;
    font-weight: 600;
    text-shadow: -0.2px -0.2px 0.2px white, 0.2px -0.2px 0.2px gray,
      -0.2px 0.2px 0.2px white, 0.2px 0.2px 0.2px gray;
  }

  .logo {
    position: absolute;
    top: 6.8em;
    left: 11.7em;
  }

  .chip {
    position: absolute;
    top: 2.3em;
    left: 1.5em;
  }

  .contactless {
    position: absolute;
    top: 3.5em;
    left: 12.4em;
  }

  .number {
    position: absolute;
    font-weight: 600;
    letter-spacing: 1px;
    font-size: 0.75em;
    top: 7em;
    left: 1.5em;
  }

  .date_8264 {
    position: absolute;
    font-weight: 600;
    font-size: 0.75em;
    top: 9em;
    left: 1.5em;
    letter-spacing: 2px;
  }

  .cvc_number {
    position: absolute;
    font-weight: 600;
    font-size: 0.75em;
    top: 9em;
    left: 8.5em;
    letter-spacing: 2px;
  }

  .cvc {
    position: absolute;
    font-weight: 600;
    font-size: 5px;
    top: 6.9rem;
    left: 8rem;
  }

  .exp {
    position: absolute;
    font-weight: 600;
    font-size: 5px;
    top: 6.9rem;
    left: 3.8rem;
  }

  .name {
    position: absolute;
    font-weight: 400;
    font-size: 8.5px;
    top: 15em;
    left: 2em;
    color: #bea35c;
  }

  .strip {
    position: absolute;
    background-color: white;
    width: 15em;
    height: 2.25em;
    top: 0;
    border-radius: 1rem 1rem 0 0;
  }

  .flip-card-inner {
    position: relative;
    width: 100%;
    height: 100%;
    text-align: center;
    transition: transform 0.8s;
    transform-style: preserve-3d;
  }

  .flip-card:hover .flip-card-inner {
    transform: rotateY(180deg);
  }

  .flip-card-front,
  .flip-card-back {
    box-shadow: 0 4px 10px 0 rgba(0, 0, 0, 0.1);
    position: absolute;
    display: flex;
    flex-direction: column;
    justify-content: center;
    width: 100%;
    height: 100%;
    -webkit-backface-visibility: hidden;
    backface-visibility: hidden;
    border-radius: 1rem;
  }

  .flip-card-front {
    background: linear-gradient(135deg, #edcb78, #f7e4b2, #fee08b);
    border: 1px solid white;
  }

  .flip-card-back {
    background: linear-gradient(135deg, #fee08b, #f7e4b2, #edcb78);
    transform: rotateY(180deg);
  }
</style>

<template>
  <div class="flip-card">
    <div class="flip-card-inner">
      <div class="flip-card-front">
        <p class="heading_8264">Gold Plated</p>
        <svg
          class="logo"
          xmlns="http://www.w3.org/2000/svg"
          x="0px"
          y="0px"
          width="36"
          height="36"
          viewBox="0 0 48 48"
        >
          <path
            fill="#e0e0e0"
            d="M32 10A14 14 0 1 0 32 38A14 14 0 1 0 32 10Z"
          ></path>
          <path
            fill="#c0c0c0"
            d="M16 10A14 14 0 1 0 16 38A14 14 0 1 0 16 10Z"
          ></path>
          <path
            fill="#d0d0d0"
            d="M18,24c0,4.755,2.376,8.95,6,11.48c3.624-2.53,6-6.725,6-11.48s-2.376-8.95-6-11.48 C20.376,15.05,18,19.245,18,24z"
          ></path>
        </svg>
        <svg
          version="1.1"
          class="chip"
          id="Layer_1"
          xmlns="http://www.w3.org/2000/svg"
          xmlns:xlink="http://www.w3.org/1999/xlink"
          x="0px"
          y="0px"
          width="30px"
          height="30px"
          viewBox="0 0 50 50"
          xml:space="preserve"
        >
          <image
            id="image0"
            width="50"
            height="50"
            x="0"
            y="0"
            href="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAADIAAAAyCAMAAAAp4XiDAAAABGdBTUEAALGPC/xhBQAAACBjSFJN
                AAB6JgAAgIQAAPoAAACA6AAAdTAAAOpgAAA6mAAAF3CculE8AAAB6VBMVEUAAACNcTiVeUKVeUOY
                fEaafEeUeUSYfEWZfEaykleyklaXe0SWekSZZjOYfEWYe0WXfUWXe0WcgEicfkiXe0SVekSXekSW
                ekKYe0a9nF67m12ZfUWUeEaXfESVekOdgEmVeUWWekSniU+VeUKVeUOrjFKYfEWliE6WeESZe0GS
                e0WYfES7ml2Xe0WXeESUeEOWfEWcf0eWfESXe0SXfEWYekSVeUKXfEWxklawkVaZfEWWekOUekOW
                ekSYfESZe0eXekWYfEWZe0WZe0eVeUSWeETAnmDCoWLJpmbxy4P1zoXwyoLIpWbjvXjivnjgu3bf
                u3beunWvkFWxkle/nmDivXiWekTnwXvkwHrCoWOuj1SXe0TEo2TDo2PlwHratnKZfEbQrWvPrWua
                fUfbt3PJp2agg0v0zYX0zYSfgkvKp2frxX7mwHrlv3rsxn/yzIPgvHfduXWXe0XuyIDzzISsjVO1
                lVm0lFitjVPzzIPqxX7duna0lVncuHTLqGjvyIHeuXXxyYGZfUayk1iyk1e2lln1zYTEomO2llrb
                tnOafkjFpGSbfkfZtXLhvHfkv3nqxH3mwXujhU3KqWizlFilh06khk2fgkqsjlPHpWXJp2erjVOh
                g0yWe0SliE+XekShhEvAn2D///+gx8TWAAAARnRSTlMACVCTtsRl7Pv7+vxkBab7pZv5+ZlL/UnU
                /f3SJCVe+Fx39naA9/75XSMh0/3SSkia+pil/KRj7Pr662JPkrbP7OLQ0JFOijI1MwAAAAFiS0dE
                orDd34wAAAAJcEhZcwAACxMAAAsTAQCanBgAAAAHdElNRQfnAg0IDx2lsiuJAAACLElEQVRIx2Ng
                GAXkAUYmZhZWPICFmYkRVQcbOwenmzse4MbFzc6DpIGXj8PD04sA8PbhF+CFaxEU8iWkAQT8hEVg
                OkTF/InR4eUVICYO1SIhCRMLDAoKDvFDVhUaEhwUFAjjSUlDdMiEhcOEItzdI6OiYxA6YqODIt3d
                I2DcuDBZsBY5eVTr4xMSYcyk5BRUOXkFsBZFJTQnp6alQxgZmVloUkrKYC0qqmji2WE5EEZuWB6a
                lKoKdi35YQUQRkFYPpFaCouKIYzi6EDitJSUlsGY5RWVRGjJLyxNy4ZxqtIqqvOxaVELQwZFZdkI
                JVU1RSiSalAt6rUwUBdWG1CP6pT6gNqwOrgCdQyHNYR5YQFhDXj8MiK1IAeyN6aORiyBjByVTc0F
                qBoKWpqwRCVSgilOaY2OaUPw29qjOzqLvTAchpos47u6EZyYnngUSRwpuTe6D+6qaFQdOPNLRzOM
                1dzhRZyW+CZouHk3dWLXglFcFIflQhj9YWjJGlZcaKAVSvjyPrRQ0oQVKDAQHlYFYUwIm4gqExGm
                BSkutaVQJeomwViTJqPK6OhCy2Q9sQBk8cY0DxjTJw0lAQWK6cOKfgNhpKK7ZMpUeF3jPa28BCET
                amiEqJKM+X1gxvWXpoUjVIVPnwErw71nmpgiqiQGBjNzbgs3j1nus+fMndc+Cwm0T52/oNR9lsdC
                S24ra7Tq1cbWjpXV3sHRCb1idXZ0sGdltXNxRateRwHRAACYHutzk/2I5QAAACV0RVh0ZGF0ZTpj
                cmVhdGUAMjAyMy0wMi0xM1QwODoxNToyOSswMDowMEUnN7UAAAAldEVYdGRhdGU6bW9kaWZ5ADIw
                MjMtMDItMTNUMDg6MTU6MjkrMDA6MDA0eo8JAAAAKHRFWHRkYXRlOnRpbWVzdGFtcAAyMDIzLTAy
                LTEzVDA4OjE1OjI5KzAwOjAwY2+u1gAAAABJRU5ErkJggg=="
          ></image>
        </svg>
        <p class="name">CARDHOLDER NAME</p>
      </div>
      <div class="flip-card-back">
        <div class="strip"></div>
        <svg
          version="1.1"
          class="contactless"
          id="Layer_1"
          xmlns="http://www.w3.org/2000/svg"
          xmlns:xlink="http://www.w3.org/1999/xlink"
          x="0px"
          y="0px"
          width="50px"
          height="50px"
          viewBox="0 0 50 50"
          xml:space="preserve"
        >
          <image
            id="image0"
            width="30"
            height="30"
            x="0"
            y="20"
            href="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAADIAAAAyCAQAAAC0NkA6AAAABGdBTUEAALGPC/xhBQAAACBjSFJN
        AAB6JgAAgIQAAPoAAACA6AAAdTAAAOpgAAA6mAAAF3CculE8AAAAAmJLR0QA/4ePzL8AAAAJcEhZ
        cwAACxMAAAsTAQCanBgAAAAHdElNRQfnAg0IEzgIwaKTAAADDklEQVRYw+1XS0iUURQ+f5qPyjQf
        lGRFEEFK76koKGxRbWyVVLSOgsCgwjZBJJYuKogSIoOonUK4q3U0WVBWFPZYiIE6kuArG3VGzK/F
        fPeMM/MLt99/NuHdfPd888/57jn3nvsQWWj/VcMlvMMd5KRTogqx9iCdIjUUmcGR9ImUYowyP3xN
        GQJoRLVaZ2DaZf8kyjEJALhI28ELioyiwC+Rc3QZwRYyO/DH51hQgWm6DMIh10KmD4u9O16K49it
        VoPOAmcGAWWOepXIRScAoJZ2Frro8oN+EyTT6lWkkg6msZfMSR35QTJmjU0g15tIGSJ08ZZMJkJk
        HpNZgSkyXosS13TkJpZ62mPIJvOSzC1bp8vRhhCakEk7G9/o4gmZdbpsTcKu0m63FbnBP9Qrc15z
        bkbemfgNDtEOI8NO5L5O9VYyRYgmJayZ9nPaxZrSjW4+F6Uw9yQqIiIZwhp2huQTf6OIvCZyGM6g
        DJBZbyXifJXr7FZjGXsdxADxI7HUJFB6iWvsIhFpkoiIiGTJfjJfiCuJg2ZEspq9EHGVpYgzKqwJ
        qSAOEwuJQ/pxPvE3cYltJCLdxBLiSKKIE5HxJKcTRNeadxfhDiuYw44zVs1dxKwRk/uCxIiQkxKB
        sSctRVAge9g1E15EHE6yRUaJecRxcWlukdRIbGFOSZCMWQA/iWauIP3slREHXPyliqBcrrD71Amz
        Z+rD1Mt2Yr8TZc/UR4/YtFnbijnHi3UrN9vKQ9rPaJf867ZiaqDB+czeKYmd3pNa6fuI75MiC0uX
        XSR5aEMf7s7a6r/PudVXkjFb/SsrCRfROk0Fx6+H1i9kkTGn/E1vEmt1m089fh+RKdQ5O+xNJPUi
        cUIjO0Dm7HwvErEr0YxeibL1StSh37STafE4I7zcBdRq1DiOkdmlTJVnkQTBTS7X1FYyvfO4piaI
        nKbDCDaT2anLudYXCRFsQBgAcIF2/Okwgvz5+Z4tsw118dzruvIvjhTB+HOuWy8UvovEH6beitBK
        xDyxm9MmISKCWrzB7bSlaqGlsf0FC0gMjzTg6GgAAAAldEVYdGRhdGU6Y3JlYXRlADIwMjMtMDIt
        MTNUMDg6MTk6NTYrMDA6MDCjlq7LAAAAJXRFWHRkYXRlOm1vZGlmeQAyMDIzLTAyLTEzVDA4OjE5
        OjU2KzAwOjAw0ssWdwAAACh0RVh0ZGF0ZTp0aW1lc3RhbXAAMjAyMy0wMi0xM1QwODoxOTo1Nisw
        MDowMIXeN6gAAAAASUVORK5CYII="
          ></image>
        </svg>
        <p class="number">9759 2484 5269 6576</p>
        <p class="date_8264">12/24</p>
        <p class="exp">EXP</p>
        <p class="cvc_number">123</p>
        <p class="cvc">CVC</p>
      </div>
    </div>
  </div>
</template>
```

</details>
