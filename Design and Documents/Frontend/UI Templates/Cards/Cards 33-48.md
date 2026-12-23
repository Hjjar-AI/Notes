# UI card examples 33–48

[Cards index](../Cards.md)

<a id="example-33"></a>

<details>
<summary>green card shadow fade- hover arrow</summary>

```html
<style scoped>
  .card {
    width: 190px;
    height: 254px;
    position: relative;
    border-radius: 16px;
    background: #f5f5f5;
    transition: box-shadow .3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    overflow: hidden;
    cursor: pointer;
  }

  .card-img {
    position: absolute;
    height: 100%;
    width: 100%;
    background-color: #6eee87;
  }

  .card-info {
    position: absolute;
    width: 100%;
    bottom: 0;
    padding: 1rem;
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
  }

  .card-icon {
    opacity: 0;
    transform: translateX(-20%);
    width: 2em;
    height: 2em;
    transition: all .3s ease-in-out;
  }

  .icon {
    --size: 20px;
    width: var(--size);
    height: var(--size);
  }

  /*Text*/
  .card-text p {
    line-height: 140%;
   /*Delete this line for multi-line text*/
    white-space: nowrap;
  }

  .text-title {
    font-weight: 900;
    font-size: 1.2rem;
    color: #222;
  }

  .text-subtitle {
    color: #333;
    font-weight: 500;
    font-size: 1rem;
  }

  /*Hover*/
  .card:hover {
    box-shadow: 0 10px 20px 4px rgba(35, 35, 35, .1);
  }

  .card:hover .card-icon {
    opacity: 1;
    transform: translateX(20%);
  }
</style>

<template>
  <div class="card">
  <div class="card-img"></div>
    <div class="card-info">
      <div class="card-text">
        <p class="text-title">This is a title</p>
        <p class="text-subtitle">This is a subtitle</p>
      </div>
      <div class="card-icon">
        <svg viewBox="0 0 28 25" class="icon">
          <path d="M13.145 2.13l1.94-1.867 12.178 12-12.178 12-1.94-1.867 8.931-8.8H.737V10.93h21.339z"></path>
        </svg>
      </div>
    </div>
  </div>
</template>
```

</details>

<a id="example-34"></a>

<details>
<summary>hover content change dark</summary>

```html
<style scoped>
  .card {
    width: 190px;
    height: 254px;
    background: rgb(45, 45, 45);
    transition: all 0.4s;
    border-radius: 10px;
    box-shadow: 0px 0px 10px 5px  rgba(0, 0, 0, 0.705);
    font-size: 30px;
    font-weight: 900;
  }

  .card:hover {
    border-radius: 15px;
    cursor: pointer;
    transform: scale(1.2);
    box-shadow: 0px 0px 10px 5px  rgba(0, 0, 0, 0.705);
    background: rgb(0, 0, 0);
  }

  .first-content {
    height: 100%;
    width: 100%;
    transition: all 0.4s;
    display: flex;
    justify-content: center;
    align-items: center;
    opacity: 1;
    border-radius: 15px;
  }

  .card:hover .first-content {
    height: 0px;
    opacity: 0;
  }

  .second-content {
    height: 0%;
    width: 100%;
    opacity: 0;
    display: flex;
    justify-content: center;
    align-items: center;
    border-radius: 15px;
    transition: all 0.4s;
    font-size: 0px;
    transform: rotate(90deg) scale(-1);
  }

  .card:hover .second-content {
    opacity: 1;
    height: 100%;
    font-size: 1.8rem;
    transform: rotate(0deg);
  }
</style>

<template>
  <div class="card">
    <div class="first-content">
      <span>First</span>
    </div>
    <div class="second-content">
  <span>Second</span>
    </div>


  </div>
</template>
```

</details>

<a id="example-35"></a>

<details>
<summary>hover content push</summary>

```html
<style scoped>
  .card {
    width: 190px;
    height: 254px;
    background: rgb(103, 225, 255);
    transition: all 0.4s;
    border-radius: 10px;
    box-shadow: 0px 0px 10px 5px  rgba(0, 0, 0, 0.705);
    font-size: 30px;
    font-weight: 900;
  }

  .card:hover {
    border-radius: 15px;
    cursor: pointer;
    transform: scale(1.2);
    box-shadow: 0px 0px 10px 5px  rgba(0, 0, 0, 0.705);
    background: rgb(103, 151, 255);
  }

  .first-content {
    height: 100%;
    width: 100%;
    transition: all 0.4s;
    display: flex;
    justify-content: center;
    align-items: center;
    opacity: 1;
    border-radius: 15px;
  }

  .card:hover .first-content {
    height: 0px;
    opacity: 0;
  }

  .second-content {
    height: 0%;
    width: 100%;
    opacity: 0;
    display: flex;
    justify-content: center;
    align-items: center;
    border-radius: 15px;
    transition: all 0.4s;
    font-size: 0px;
    transform: rotate(90deg) scale(-1);
  }

  .card:hover .second-content {
    opacity: 1;
    height: 100%;
    font-size: 1.8rem;
    transform: rotate(0deg);
  }
</style>

<template>
  <div class="card">
    <div class="first-content">
      <span>First</span>
    </div>
    <div class="second-content">
  <span>Second</span>
    </div>


  </div>
</template>
```

</details>

<a id="example-36"></a>

<details>
<summary>hover to reveal</summary>

```html
<style scoped>
  .card {
    overflow: visible;
    width: 190px;
    height: 254px;
  }

  .content {
    width: 100%;
    height: 100%;
    transform-style: preserve-3d;
    transition: transform 300ms;
    box-shadow: 0px 0px 10px 1px #000000ee;
    border-radius: 5px;
  }

  .front, .back {
    background-color: #151515;
    position: absolute;
    width: 100%;
    height: 100%;
    backface-visibility: hidden;
    -webkit-backface-visibility: hidden;
    border-radius: 5px;
    overflow: hidden;
  }

  .back {
    width: 100%;
    height: 100%;
    justify-content: center;
    display: flex;
    align-items: center;
    overflow: hidden;
  }

  .back::before {
    position: absolute;
    content: ' ';
    display: block;
    width: 160px;
    height: 160%;
    background: linear-gradient(90deg, transparent, #ff9966, #ff9966, #ff9966, #ff9966, transparent);
    animation: rotation_481 5000ms infinite linear;
  }

  .back-content {
    position: absolute;
    width: 99%;
    height: 99%;
    background-color: #151515;
    border-radius: 5px;
    color: white;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    gap: 30px;
  }

  .card:hover .content {
    transform: rotateY(180deg);
  }

  @keyframes rotation_481 {
    0% {
      transform: rotateZ(0deg);
    }

    0% {
      transform: rotateZ(360deg);
    }
  }

  .front {
    transform: rotateY(180deg);
    color: white;
  }

  .front .front-content {
    position: absolute;
    width: 100%;
    height: 100%;
    padding: 10px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }

  .front-content .badge {
    background-color: #00000055;
    padding: 2px 10px;
    border-radius: 10px;
    backdrop-filter: blur(2px);
    width: fit-content;
  }

  .description {
    box-shadow: 0px 0px 10px 5px #00000088;
    width: 100%;
    padding: 10px;
    background-color: #00000099;
    backdrop-filter: blur(5px);
    border-radius: 5px;
  }

  .title {
    font-size: 11px;
    max-width: 100%;
    display: flex;
    justify-content: space-between;
  }

  .title p {
    width: 50%;
  }

  .card-footer {
    color: #ffffff88;
    margin-top: 5px;
    font-size: 8px;
  }

  .front .img {
    position: absolute;
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center;
  }

  .circle {
    width: 90px;
    height: 90px;
    border-radius: 50%;
    background-color: #ffbb66;
    position: relative;
    filter: blur(15px);
    animation: floating 2600ms infinite linear;
  }

  #bottom {
    background-color: #ff8866;
    left: 50px;
    top: 0px;
    width: 150px;
    height: 150px;
    animation-delay: -800ms;
  }

  #right {
    background-color: #ff2233;
    left: 160px;
    top: -80px;
    width: 30px;
    height: 30px;
    animation-delay: -1800ms;
  }

  @keyframes floating {
    0% {
      transform: translateY(0px);
    }

    50% {
      transform: translateY(10px);
    }

    100% {
      transform: translateY(0px);
    }
  }
</style>

<template>
  <div class="card">
    <div class="content">
      <div class="back">
        <div class="back-content">
          <svg stroke="#ffffff" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 50 50" height="50px" width="50px" fill="#ffffff">

          <g stroke-width="0" id="SVGRepo_bgCarrier"></g>

          <g stroke-linejoin="round" stroke-linecap="round" id="SVGRepo_tracerCarrier"></g>

          <g id="SVGRepo_iconCarrier">

          <path d="M20.84375 0.03125C20.191406 0.0703125 19.652344 0.425781 19.21875 1.53125C18.988281 2.117188 18.5 3.558594 18.03125 4.9375C17.792969 5.636719 17.570313 6.273438 17.40625 6.75C17.390625 6.796875 17.414063 6.855469 17.40625 6.90625C17.398438 6.925781 17.351563 6.949219 17.34375 6.96875L17.25 7.25C18.566406 7.65625 19.539063 8.058594 19.625 8.09375C22.597656 9.21875 28.351563 11.847656 33.28125 16.78125C38.5 22 41.183594 28.265625 42.09375 30.71875C42.113281 30.761719 42.375 31.535156 42.75 32.84375C42.757813 32.839844 42.777344 32.847656 42.78125 32.84375C43.34375 32.664063 44.953125 32.09375 46.3125 31.625C47.109375 31.351563 47.808594 31.117188 48.15625 31C49.003906 30.714844 49.542969 30.292969 49.8125 29.6875C50.074219 29.109375 50.066406 28.429688 49.75 27.6875C49.605469 27.347656 49.441406 26.917969 49.25 26.4375C47.878906 23.007813 45.007813 15.882813 39.59375 10.46875C33.613281 4.484375 25.792969 1.210938 22.125 0.21875C21.648438 0.0898438 21.234375 0.0078125 20.84375 0.03125 Z M 16.46875 9.09375L0.0625 48.625C-0.09375 48.996094 -0.00390625 49.433594 0.28125 49.71875C0.472656 49.910156 0.738281 50 1 50C1.128906 50 1.253906 49.988281 1.375 49.9375L40.90625 33.59375C40.523438 32.242188 40.222656 31.449219 40.21875 31.4375C39.351563 29.089844 36.816406 23.128906 31.875 18.1875C27.035156 13.34375 21.167969 10.804688 18.875 9.9375C18.84375 9.925781 17.8125 9.5 16.46875 9.09375 Z M 17 16C19.761719 16 22 18.238281 22 21C22 23.761719 19.761719 26 17 26C15.140625 26 13.550781 24.972656 12.6875 23.46875L15.6875 16.1875C16.101563 16.074219 16.550781 16 17 16 Z M 31 22C32.65625 22 34 23.34375 34 25C34 25.917969 33.585938 26.730469 32.9375 27.28125L32.90625 27.28125C33.570313 27.996094 34 28.949219 34 30C34 32.210938 32.210938 34 30 34C27.789063 34 26 32.210938 26 30C26 28.359375 26.996094 26.960938 28.40625 26.34375L28.3125 26.3125C28.117188 25.917969 28 25.472656 28 25C28 23.34375 29.34375 22 31 22 Z M 21 32C23.210938 32 25 33.789063 25 36C25 36.855469 24.710938 37.660156 24.25 38.3125L20.3125 39.9375C18.429688 39.609375 17 37.976563 17 36C17 33.789063 18.789063 32 21 32 Z M 9 34C10.65625 34 12 35.34375 12 37C12 38.65625 10.65625 40 9 40C7.902344 40 6.960938 39.414063 6.4375 38.53125L8.25 34.09375C8.488281 34.03125 8.742188 34 9 34Z"></path>

          </g>

          </svg>
          <strong>Hover Me</strong>
        </div>
      </div>
      <div class="front">

        <div class="img">
          <div class="circle">
          </div>
          <div class="circle" id="right">
          </div>
          <div class="circle" id="bottom">
          </div>
        </div>

        <div class="front-content">
          <small class="badge">Pasta</small>
          <div class="description">
            <div class="title">
              <p class="title">
                <strong>Spaguetti Bolognese</strong>
              </p>
              <svg fill-rule="nonzero" height="15px" width="15px" viewBox="0,0,256,256" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns="http://www.w3.org/2000/svg"><g style="mix-blend-mode: normal" text-anchor="none" font-size="none" font-weight="none" font-family="none" stroke-dashoffset="0" stroke-dasharray="" stroke-miterlimit="10" stroke-linejoin="miter" stroke-linecap="butt" stroke-width="1" stroke="none" fill-rule="nonzero" fill="#20c997"><g transform="scale(8,8)"><path d="M25,27l-9,-6.75l-9,6.75v-23h18z"></path></g></g></svg>
            </div>
            <p class="card-footer">
              30 Mins &nbsp; | &nbsp; 1 Serving
            </p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
```

</details>

<a id="example-37"></a>

<details>
<summary>hr bar notification</summary>

```html
<style scoped>
  .info {
    font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
    width: 320px;
    padding: 12px;
    display: flex;
    flex-direction: row;
    align-items: center;
    justify-content: start;
    background: #509AF8;
    border-radius: 8px;
    box-shadow: 0px 0px 5px -3px #111;
  }

  .info__icon {
    width: 20px;
    height: 20px;
    transform: translateY(-2px);
    margin-right: 8px;
  }

  .info__icon path {
    fill: #fff;
  }

  .info__title {
    font-weight: 500;
    font-size: 14px;
    color: #fff;
  }

  .info__close {
    width: 20px;
    height: 20px;
    cursor: pointer;
    margin-left: auto;
  }

  .info__close path {
    fill: #fff;
  }
</style>

<template>
  <div class="info">
      <div class="info__icon">
        <svg xmlns="http://www.w3.org/2000/svg" width="24" viewBox="0 0 24 24" height="24" fill="none"><path fill="#393a37" d="m12 1.5c-5.79844 0-10.5 4.70156-10.5 10.5 0 5.7984 4.70156 10.5 10.5 10.5 5.7984 0 10.5-4.7016 10.5-10.5 0-5.79844-4.7016-10.5-10.5-10.5zm.75 15.5625c0 .1031-.0844.1875-.1875.1875h-1.125c-.1031 0-.1875-.0844-.1875-.1875v-6.375c0-.1031.0844-.1875.1875-.1875h1.125c.1031 0 .1875.0844.1875.1875zm-.75-8.0625c-.2944-.00601-.5747-.12718-.7808-.3375-.206-.21032-.3215-.49305-.3215-.7875s.1155-.57718.3215-.7875c.2061-.21032.4864-.33149.7808-.3375.2944.00601.5747.12718.7808.3375.206.21032.3215.49305.3215.7875s-.1155.57718-.3215.7875c-.2061.21032-.4864.33149-.7808.3375z"></path></svg>
      </div>
      <div class="info__title">lorem ipsum dolor sit amet</div>
      <div class="info__close"><svg height="20" viewBox="0 0 20 20" width="20" xmlns="http://www.w3.org/2000/svg"><path d="m15.8333 5.34166-1.175-1.175-4.6583 4.65834-4.65833-4.65834-1.175 1.175 4.65833 4.65834-4.65833 4.6583 1.175 1.175 4.65833-4.6583 4.6583 4.6583 1.175-1.175-4.6583-4.6583z" fill="#393a37"></path></svg></div>
  </div>
</template>
```

</details>

<a id="example-38"></a>

<details>
<summary>hr expanding 4 cards</summary>

```html
<style scoped>
  .container {
    display: flex;
    gap: 10px;
  }

  .card {
    background-color: #fff;
    height: 100px;
    width: 100px;
    flex: 1;
    border-radius: 16px;
    transition: all 0.3s ease;
    display: flex;
    align-items: center;
    justify-content: center;
  }

  .card:hover {
    flex: 2;
    background-color: #b8b8b8;
  }
</style>

<template>
  <div class="container">
    <div class="card">1</div>
    <div class="card">2</div>
    <div class="card">3</div>
    <div class="card">4</div>
  </div>
</template>
\447
```

</details>

<a id="example-39"></a>

<details>
<summary>id placeholders</summary>

```html
<style scoped>
  .card {
    width: 190px;
    height: 190px;
    border-radius: 44px;
    background: lightgrey;
    background: linear-gradient(145deg, #ff6b6b, #d43636);
    box-shadow: 2px 3px 3px #ba2f2f,
               2px 3px 3px #ff4949;
  }

  .avatar {
    width: 45px;
    height: 45px;
    display: inline-block;
    background-color: rgba(255,255,255,0.9);
    margin: 30px 15px 20px 25px;
    border-radius: 14px;
  }

  .info {
    display: inline-block;
    vertical-align: top;
    margin-top: 33px;
    width: 85px;
  }

  .info-1, .info-2 {
    display: inline-block;
    height: 20px;
    width: 100%;
    border-radius: 6px;
    background: rgba(255,255,255,0.9);
  }

  .info-2 {
    height: 11px;
    width: 50%;
    border-radius: 3px;
  }

  .content-1 {
    width: 80%;
    border-radius: 12px;
    background: rgba(255,255,255,0.9);
    height: 40px;
    margin: auto;
  }

  .content-2 {
    width: 60%;
    border-radius: 6px;
    background: rgba(255,255,255,0.9);
    height: 18px;
    margin: 10px 0 0 20px;
  }
</style>

<template>
  <div class="card">
    <label class="avatar"></label>
    <label class="info">
      <span class="info-1"></span>
      <span class="info-2"></span>
    </label>
    <div class="content-1"></div>
    <div class="content-2"></div>
  </div>
</template>
```

</details>

<a id="example-40"></a>

<details>
<summary>inside pull text hover</summary>

```html
<style scoped>
  .card {
    width: 320px;
    background: #fff480;
    color: black;
    position: relative;
    border-radius: 2.5em;
    padding: 2em;
    transition: transform 0.4s ease;
  }

  .card .card-content {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 5em;
    height: 100%;
    transition: transform 0.4s ease;
  }

  .card .card-top, .card .card-bottom {
    display: flex;
    justify-content: space-between;
  }

  .card .card-top p, .card .card-top .card-title, .card .card-bottom p, .card .card-bottom .card-title {
    margin: 0;
  }

  .card .card-title {
    font-weight: bold;
  }

  .card .card-top p, .card .card-bottom p {
    font-weight: 600;
  }

  .card .card-bottom {
    align-items: flex-end;
  }

  .card .card-image {
    position: absolute;
    width: 100%;
    height: 100%;
    top: 0;
    left: 0;
    display: grid;
    place-items: center;
    pointer-events: none;
  }

  .card .card-image svg {
    width: 4em;
    height: 4em;
    transition: transform 0.4s ease;
  }

  .card:hover {
    cursor: pointer;
    transform: scale(0.97);
  }

  .card:hover .card-content {
    transform: scale(0.96);
  }

  .card:hover .card-image svg {
    transform: scale(1.05);
  }

  .card:active {
    transform: scale(0.9);
  }
</style>

<template>
  <div class="card">
    <div class="card-content">
      <div class="card-top">
        <span class="card-title">01.</span>
        <p>Lightning.</p>
      </div>
      <div class="card-bottom">
        <p>Hover Me?</p>
        <svg width="32" viewBox="0 -960 960 960" height="32" xmlns="http://www.w3.org/2000/svg"><path d="M226-160q-28 0-47-19t-19-47q0-28 19-47t47-19q28 0 47 19t19 47q0 28-19 47t-47 19Zm254 0q-28 0-47-19t-19-47q0-28 19-47t47-19q28 0 47 19t19 47q0 28-19 47t-47 19Zm254 0q-28 0-47-19t-19-47q0-28 19-47t47-19q28 0 47 19t19 47q0 28-19 47t-47 19ZM226-414q-28 0-47-19t-19-47q0-28 19-47t47-19q28 0 47 19t19 47q0 28-19 47t-47 19Zm254 0q-28 0-47-19t-19-47q0-28 19-47t47-19q28 0 47 19t19 47q0 28-19 47t-47 19Zm254 0q-28 0-47-19t-19-47q0-28 19-47t47-19q28 0 47 19t19 47q0 28-19 47t-47 19ZM226-668q-28 0-47-19t-19-47q0-28 19-47t47-19q28 0 47 19t19 47q0 28-19 47t-47 19Zm254 0q-28 0-47-19t-19-47q0-28 19-47t47-19q28 0 47 19t19 47q0 28-19 47t-47 19Zm254 0q-28 0-47-19t-19-47q0-28 19-47t47-19q28 0 47 19t19 47q0 28-19 47t-47 19Z"></path></svg>
      </div>
    </div>
    <div class="card-image">
      <svg width="48" viewBox="0 -960 960 960" height="48" xmlns="http://www.w3.org/2000/svg"><path d="m393-165 279-335H492l36-286-253 366h154l-36 255Zm-73 85 40-280H160l360-520h80l-40 320h240L400-80h-80Zm153-395Z"></path></svg>
    </div>
  </div>
</template>
```

</details>

<a id="example-41"></a>

<details>
<summary>learn js</summary>

```html
<style scoped>
  .card {
    background-color: #25241c;
    border: 3px solid #f7df1e;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    font-size: 26px;
    font-weight: 700;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
    padding: 30px 40px;
    color: #f7df1e;
    border-radius: 45px;
  }

  .App-logo {
    pointer-events: none;
    width: 120px;
    margin-bottom: 20px;
  }

  .App-button {
    padding: 10px 20px;
    background-color: transparent;
    color: #f7df1e;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
    font-size: 15px;
    border: 3px solid #f7df1e;
    border-radius: 5em;
    margin-top: 20px;
    transition: 0.2s;
  }

  .App-button:hover {
    color: #2e2d23;
    background-color: #f7df1e;
  }
</style>

<template>
  <div class="card">
    <svg class="App-logo" xmlns="http://www.w3.org/2000/svg" aria-label="JavaScript" role="img" viewBox="0 0 512 512">
      <rect width="512" height="512" rx="15%" fill="#f7df1e"></rect>
      <path fill="#25241c" d="M324 370c10 17 24 29 47 29c20 0 33-10 33 -24c0-16 -13 -22 -35 -32l-12-5c-35-15 -58 -33 -58 -72c0-36 27 -64 70 -64c31 0 53 11 68 39l-37 24c-8-15 -17 -21 -31 -21c-14 0-23 9 -23 21c0 14 9 20 30 29l12 5c41 18 64 35 64 76c0 43-34 67 -80 67c-45 0-74 -21 -88 -49zm-170 4c8 13 14 25 31 25c16 0 26-6 26 -30V203h48v164c0 50-29 72 -72 72c-39 0-61 -20 -72 -44z"></path>
    </svg>
    <div class="header">
      <center>Welcome to<br> JavaScript</center>
    </div>
    <button class="App-button">Start learning now</button>
  </div>
</template>
```

</details>

<a id="example-42"></a>

<details>
<summary>learn py</summary>

```html
<style scoped>
  .card {
    background-color: #191e24;
    border: 3px solid #387EB8;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    font-size: 26px;
    font-weight: 700;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
    padding: 25px 5px;
    color: white;
    border-radius: 45px;
  }

  .App-logo {
    pointer-events: none;
    margin-top: -40px;
    margin-bottom: -40px;
    width: 250px;
  }

  .App-button {
    padding: 10px 20px;
    background-color: transparent;
    color: #FFE052;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
    font-size: 15px;
    border: 3px solid #FFE052;
    border-radius: 5em;
    margin-top: 20px;
    transition: 0.2s;
  }

  .App-button:hover {
    color: #191e24;
    background-color: #FFE052;
  }

  .welcometo {
    color: #387EB8;
  }

  .python {
    color: #FFE052;
  }
</style>

<template>
  <div class="card">
    <svg class="App-logo" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M31.885 16c-8.124 0-7.617 3.523-7.617 3.523l.01 3.65h7.752v1.095H21.197S16 23.678 16 31.876c0 8.196 4.537 7.906 4.537 7.906h2.708v-3.804s-.146-4.537 4.465-4.537h7.688s4.32.07 4.32-4.175v-7.019S40.374 16 31.885 16zm-4.275 2.454c.771 0 1.395.624 1.395 1.395s-.624 1.395-1.395 1.395a1.393 1.393 0 0 1-1.395-1.395c0-.771.624-1.395 1.395-1.395z" fill="url(#a)"></path><path d="M32.115 47.833c8.124 0 7.617-3.523 7.617-3.523l-.01-3.65H31.97v-1.095h10.832S48 40.155 48 31.958c0-8.197-4.537-7.906-4.537-7.906h-2.708v3.803s.146 4.537-4.465 4.537h-7.688s-4.32-.07-4.32 4.175v7.019s-.656 4.247 7.833 4.247zm4.275-2.454a1.393 1.393 0 0 1-1.395-1.395c0-.77.624-1.394 1.395-1.394s1.395.623 1.395 1.394c0 .772-.624 1.395-1.395 1.395z" fill="url(#b)"></path><defs><linearGradient id="a" x1="19.075" y1="18.782" x2="34.898" y2="34.658" gradientUnits="userSpaceOnUse"><stop stop-color="#387EB8"></stop><stop offset="1" stop-color="#366994"></stop></linearGradient><linearGradient id="b" x1="28.809" y1="28.882" x2="45.803" y2="45.163" gradientUnits="userSpaceOnUse"><stop stop-color="#FFE052"></stop><stop offset="1" stop-color="#FFC331"></stop></linearGradient></defs></svg>
    <div class="header"><center><span class="welcometo">Welcome to</span> <br> <span class="python">Python</span></center></div>
    <button class="App-button">Start learning now</button>
  </div>
</template>
```

</details>

<a id="example-43"></a>

<details>
<summary>papers open</summary>

```html
<style scoped>
  .book {
    position: relative;
    border-radius: 10px;
    width: 180px;
    height: 250px;
    background-color: whitesmoke;
    -webkit-box-shadow: 1px 1px 12px #000;
    box-shadow: 1px 1px 12px #000;
    -webkit-transform: preserve-3d;
    -ms-transform: preserve-3d;
    transform: preserve-3d;
    -webkit-perspective: 2000px;
    perspective: 600px;
    display: -webkit-box;
    display: -ms-flexbox;
    display: flex;
    -webkit-box-align: center;
    -ms-flex-align: center;
    align-items: center;
    -webkit-box-pack: center;
    -ms-flex-pack: center;
    justify-content: center;
    color: #000;
    transition-duration: 0.5s;
  }

  .cover,
  .inner {
    top: 0;
    position: absolute;
    background-color: lightgray;
    width: 100%;
    height: 100%;
    border-radius: 10px;
    cursor: pointer;
    -webkit-transition: all 0.5s;
    transition: all 0.5s;
    -webkit-transform-origin: 0;
    -ms-transform-origin: 0;
    transform-origin: 0;
    -webkit-box-shadow: 1px 1px 12px #000;
    box-shadow: 1px 1px 12px #000;
    display: -webkit-box;
    display: -ms-flexbox;
    display: flex;
    -webkit-box-align: center;
    -ms-flex-align: center;
    align-items: center;
    -webkit-box-pack: center;
    -ms-flex-pack: center;
    justify-content: center;
  }

  .book:hover .cover {
    -webkit-transition: all 0.5s;
    transition: all 0.5s;
    -webkit-transform: rotatey(70deg);
    -ms-transform: rotatey(70deg);
    transform: rotatey(-70deg);
  }

  .inner {
    transform-origin: 100%;
  }
  .book:hover .inner {
    -webkit-transition: all 0.5s;
    transition: all 0.5s;
    -webkit-transform: rotateZ(25deg) rotateX(-30deg) rotateY(-10deg)
      translateX(140px);
    -ms-transform: rotateZ(25deg) rotateX(-30deg) rotateY(-10deg)
      translateX(140px);
    transform: rotateZ(25deg) rotateX(-30deg) rotateY(-10deg) translateX(140px);
    -webkit-box-shadow: 1px 1px 20px #000a;
    box-shadow: 1px 1px 20px #000a;
  }

  .book:hover {
    transform: rotateZ(-10deg);
  }
  .text {
    font-size: 20px;
    font-weight: 100;
  }
</style>

<template>
  <div class="book">
    <p class="text">Hello</p>
    <div class="inner">
      <p class="text">World</p>
    </div>
    <div class="cover">
      <p class="text">Hover Me</p>
    </div>
  </div>
</template>
```

</details>

<a id="example-44"></a>

<details>
<summary>photo frame</summary>

```html
<style scoped>
  img {
    display: block;
    max-width: 60%;
  }

  .stack {
    width: 55%;
    max-width: 400px;
    transition: 0.25s ease;
    &:hover {
      transform: rotate(5deg);
      .card:before {
        transform: translatey(-2%) rotate(-4deg);
      }
      .card:after {
        transform: translatey(2%) rotate(4deg);
      }
    }
  }

  .card {
    aspect-ratio: 3 / 2;
    border: 4px solid;
    background-color: #fff;
    position: relative;
    transition: 0.15s ease;
    cursor: pointer;
    padding: 5% 5% 15% 5%;
    &:before,
    &:after {
      content: "";
      display: block;
      position: absolute;
      height: 100%;
      width: 100%;
      border: 4px solid;
      background-color: #fff;
      transform-origin: center center;
      z-index: -1;
      transition: 0.15s ease;
      top: 0;
      left: 0;
    }

    &:before {
      transform: translatey(-2%) rotate(-6deg);
    }

    &:after {
      transform: translatey(2%) rotate(6deg);
    }
  }
  .image {
    width: 100%;
    border: 4px solid;
    background-color: #eee;
    aspect-ratio: 1 / 1;
    position: relative;
  }

  .browser-warning {
    margin-bottom: 4rem;
  }

  @supports (aspect-ratio: 1 / 1) {
    .browser-warning {
      display: none;
    }
  }
</style>

<template>
  <p class="browser-warning">
    If this looks wonky to you it's because this browser doesn't support the CSS
    property 'aspect-ratio'.
  </p>
  <div class="stack">
    <div class="card">
      <div class="image"></div>
    </div>
  </div>
</template>
```

</details>

<a id="example-45"></a>

<details>
<summary>playlist</summary>

```html
<style scoped>
  .main {
    background-color: white;
    padding: 1em;
    padding-bottom: 1.1em;
    border-radius: 15px;
    margin: 1em;
  }

  .loader {
    display: flex;
    flex-direction: row;
    height: 4em;
    padding-left: 1em;
    padding-right: 1em;
    transform: rotate(180deg);
    justify-content: right;
    border-radius: 10px;
    transition: .4s ease-in-out;
  }

  .loader:hover {
    cursor: pointer;
    background-color: lightgray;
  }

  .currentplaying {
    display: flex;
    margin: 1em;
  }

  .soundcloud {
    width: 50px;
    height: 50px;
    margin-right: 0.6em;
  }

  .heading {
    color: black;
    font-size: 1.1em;
    font-weight: bold;
    align-self: center;
  }

  .loading {
    display: flex;
    margin-top: 1em;
    margin-left: 0.3em;
  }

  .load {
    width: 2px;
    height: 33px;
    background-color: #ff8800;
    animation: 1s move6 infinite;
    border-radius: 5px;
    margin: 0.1em;
  }

  .load:nth-child(1) {
    animation-delay: 0.2s;
  }

  .load:nth-child(2) {
    animation-delay: 0.4s;
  }

  .load:nth-child(3) {
    animation-delay: 0.6s;
  }

  .play {
    position: relative;
    left: 0.35em;
    height: 1.6em;
    width: 1.6em;
    clip-path: polygon(50% 50%, 100% 50%, 75% 6.6%);
    background-color: black;
    transform: rotate(-90deg);
    align-self: center;
    margin-top: 0.7em;
    justify-self: center;
  }

  .albumcover {
    position: relative;
    margin-right: 1em;
    height: 40px;
    width: 40px;
    background-color: rgb(233, 232, 232);
    align-self: center;
    border-radius: 5px;
  }

  .song {
    position: relative;
    transform: rotate(180deg);
    margin-right: 1em;
    color: black;
    align-self: center;
  }

  .artist {
    font-size: 0.6em;
  }

  @keyframes move6 {
    0% {
      height: 0.2em;
    }

    25% {
      height: 0.7em;
    }

    50% {
      height: 1.5em;
    }

    100% {
      height: 0.2em;
    }
  }
</style>

<template>
  <div class="main">
    <div class="currentplaying">
      <svg viewBox="0 0 640 512" height="1em" xmlns="http://www.w3.org/2000/svg" fill="#ff8800" class="soundcloud"><path d="M111.4 256.3l5.8 65-5.8 68.3c-.3 2.5-2.2 4.4-4.4 4.4s-4.2-1.9-4.2-4.4l-5.6-68.3 5.6-65c0-2.2 1.9-4.2 4.2-4.2 2.2 0 4.1 2 4.4 4.2zm21.4-45.6c-2.8 0-4.7 2.2-5 5l-5 105.6 5 68.3c.3 2.8 2.2 5 5 5 2.5 0 4.7-2.2 4.7-5l5.8-68.3-5.8-105.6c0-2.8-2.2-5-4.7-5zm25.5-24.1c-3.1 0-5.3 2.2-5.6 5.3l-4.4 130 4.4 67.8c.3 3.1 2.5 5.3 5.6 5.3 2.8 0 5.3-2.2 5.3-5.3l5.3-67.8-5.3-130c0-3.1-2.5-5.3-5.3-5.3zM7.2 283.2c-1.4 0-2.2 1.1-2.5 2.5L0 321.3l4.7 35c.3 1.4 1.1 2.5 2.5 2.5s2.2-1.1 2.5-2.5l5.6-35-5.6-35.6c-.3-1.4-1.1-2.5-2.5-2.5zm23.6-21.9c-1.4 0-2.5 1.1-2.5 2.5l-6.4 57.5 6.4 56.1c0 1.7 1.1 2.8 2.5 2.8s2.5-1.1 2.8-2.5l7.2-56.4-7.2-57.5c-.3-1.4-1.4-2.5-2.8-2.5zm25.3-11.4c-1.7 0-3.1 1.4-3.3 3.3L47 321.3l5.8 65.8c.3 1.7 1.7 3.1 3.3 3.1 1.7 0 3.1-1.4 3.1-3.1l6.9-65.8-6.9-68.1c0-1.9-1.4-3.3-3.1-3.3zm25.3-2.2c-1.9 0-3.6 1.4-3.6 3.6l-5.8 70 5.8 67.8c0 2.2 1.7 3.6 3.6 3.6s3.6-1.4 3.9-3.6l6.4-67.8-6.4-70c-.3-2.2-2-3.6-3.9-3.6zm241.4-110.9c-1.1-.8-2.8-1.4-4.2-1.4-2.2 0-4.2.8-5.6 1.9-1.9 1.7-3.1 4.2-3.3 6.7v.8l-3.3 176.7 1.7 32.5 1.7 31.7c.3 4.7 4.2 8.6 8.9 8.6s8.6-3.9 8.6-8.6l3.9-64.2-3.9-177.5c-.4-3-2-5.8-4.5-7.2zm-26.7 15.3c-1.4-.8-2.8-1.4-4.4-1.4s-3.1.6-4.4 1.4c-2.2 1.4-3.6 3.9-3.6 6.7l-.3 1.7-2.8 160.8s0 .3 3.1 65.6v.3c0 1.7.6 3.3 1.7 4.7 1.7 1.9 3.9 3.1 6.4 3.1 2.2 0 4.2-1.1 5.6-2.5 1.7-1.4 2.5-3.3 2.5-5.6l.3-6.7 3.1-58.6-3.3-162.8c-.3-2.8-1.7-5.3-3.9-6.7zm-111.4 22.5c-3.1 0-5.8 2.8-5.8 6.1l-4.4 140.6 4.4 67.2c.3 3.3 2.8 5.8 5.8 5.8 3.3 0 5.8-2.5 6.1-5.8l5-67.2-5-140.6c-.2-3.3-2.7-6.1-6.1-6.1zm376.7 62.8c-10.8 0-21.1 2.2-30.6 6.1-6.4-70.8-65.8-126.4-138.3-126.4-17.8 0-35 3.3-50.3 9.4-6.1 2.2-7.8 4.4-7.8 9.2v249.7c0 5 3.9 8.6 8.6 9.2h218.3c43.3 0 78.6-35 78.6-78.3.1-43.6-35.2-78.9-78.5-78.9zm-296.7-60.3c-4.2 0-7.5 3.3-7.8 7.8l-3.3 136.7 3.3 65.6c.3 4.2 3.6 7.5 7.8 7.5 4.2 0 7.5-3.3 7.5-7.5l3.9-65.6-3.9-136.7c-.3-4.5-3.3-7.8-7.5-7.8zm-53.6-7.8c-3.3 0-6.4 3.1-6.4 6.7l-3.9 145.3 3.9 66.9c.3 3.6 3.1 6.4 6.4 6.4 3.6 0 6.4-2.8 6.7-6.4l4.4-66.9-4.4-145.3c-.3-3.6-3.1-6.7-6.7-6.7zm26.7 3.4c-3.9 0-6.9 3.1-6.9 6.9L227 321.3l3.9 66.4c.3 3.9 3.1 6.9 6.9 6.9s6.9-3.1 6.9-6.9l4.2-66.4-4.2-141.7c0-3.9-3-6.9-6.9-6.9z"></path></svg>
      <p class="heading">Currently Playing</p>
    </div>
    <div class="loader">
      <div class="song">
        <p class="name">Time in a Bottle</p>
        <p class="artist">Jim Corce</p>
      </div>
      <div class="albumcover"></div>
      <div class="loading">
        <div class="load"></div>
        <div class="load"></div>
        <div class="load"></div>
        <div class="load"></div>
      </div>
    </div>
    <div class="loader">
      <div class="song">
        <p class="name">My Way</p>
        <p class="artist">Frank Sinatra</p>
      </div>
      <div class="albumcover"></div>
      <div class="play"></div>
    </div>
    <div class="loader">
      <div class="song">
        <p class="name">Lemon Tree</p>
        <p class="artist">Fools Garden</p>
      </div>
      <div class="albumcover"></div>
      <div class="play"></div>
    </div>
  </div>
</template>
```

</details>

<a id="example-46"></a>

<details>
<summary>read code</summary>

```html
<style scoped>
  .whoami-code {
    background: #121317;
    color: #e6e6e6;
    font-family: "Fira Mono", "Consolas", monospace;
    font-size: 1.12em;
    border-radius: 14px;
    padding: 2.2em 0 2.2em 4.4em;
    margin: 2.5em auto;
    max-width: 800px;
    overflow-x: auto;
    box-shadow:
      0 6px 28px rgba(0, 0, 0, 0.2),
      0 1.5px 0 #191a1f inset;
    border: 1.5px solid #181a20;
    position: relative;
    counter-reset: code-line;
    line-height: 1.55;
  }

  .whoami-code span.code-line {
    display: block;
    padding: 0;
    margin: 0;
    position: relative;
    min-height: 1.45em;
    white-space: pre;
  }

  .whoami-code span.code-line::before {
    counter-increment: code-line;
    content: counter(code-line);
    position: absolute;
    left: -3.2em;
    width: 2.4em;
    text-align: right;
    color: #3a3d4a;
    font-size: 0.99em;
    font-family: inherit;
    border-right: 1.5px solid #22232a;
    padding-right: 0.6em;
    user-select: none;
    transition: color 0.17s;
  }

  .whoami-code span.code-line:hover::before {
    color: #7dd3fc;
  }

  .function-name {
    color: #6ddcff;
  }
  .var {
    color: #e2777a;
  }
  .string {
    color: #fcd66d;
    position: relative;
    cursor: pointer;
    transition: color 0.2s;
  }
  .class {
    color: #6ddcff;
  }
  .comment {
    color: #697098;
    font-style: italic;
  }
  .param {
    color: #e1e1e6;
  }

  .icon {
    vertical-align: middle;
    width: 22px;
    height: 22px;
    margin-left: 0.3em;
    margin-right: 0.2em;
    filter: drop-shadow(0 1px 3px #1116);
    color: #43fe97;
    background: transparent;
    border-radius: 4px;
    transition:
      opacity 0.18s cubic-bezier(0.4, 0, 0.2, 1),
      transform 0.18s cubic-bezier(0.4, 0, 0.2, 1),
      color 0.18s ease;
    opacity: 0;
    pointer-events: none;
    position: absolute;
    top: 50%;
    left: 110%;
    transform: translateY(-50%) scale(0.9);
    z-index: 10;
  }

  .string:hover .icon,
  .string:focus .icon {
    opacity: 1;
    pointer-events: auto;
    transform: translateY(-50%) scale(1.08);
    color: #ffffff;
  }

  .string:hover,
  .string:focus {
    color: #f9b572;
    background: rgba(36, 40, 46, 0.28);
    border-radius: 6px;
    transition:
      background 0.2s,
      color 0.2s;
  }

  @media (max-width: 600px) {
    .whoami-code {
      padding: 1.1em 0 1.1em 2.4em;
      font-size: 1em;
      border-radius: 8px;
      margin: 1em 0.1em;
    }
    .icon {
      width: 18px;
      height: 18px;
      left: 104%;
    }
  }
  .keyword {
    color: rgb(254, 67, 95);
    font-weight: bold;
  }
  .function-name {
    color: #9a8fff;
  }
  .var {
    color: rgba(255, 255, 255, 0.9);
  }
  .string {
    color: #43fe97;
    position: relative;
    cursor: pointer;
    transition: color 0.2s;
  }
  .class {
    color: #5643fe;
  }
  .comment {
    color: #697098;
    font-style: italic;
  }
  .param {
    color: #e1e1e6;
  }
  .operator {
    color: #fefe43;
  }
  .punctuation {
    color: #727272;
  }
  .console {
    color: #fe9a43;
  }
</style>

<template>
  <pre
    class="whoami-code"
  ><span class="code-line"><span class="keyword">function</span> <span class="function-name">age</span><span class="punctuation">(</span><span class="param">date: Date</span><span class="punctuation">)</span> <span class="punctuation">{</span></span><span class="code-line">  <span class="keyword">return</span> <span class="keyword">new</span> Date<span class="punctuation">()</span><span class="punctuation">.</span><span class="function-name">getFullYear</span><span class="punctuation">()</span> <span class="operator">-</span> <span class="console">date</span><span class="punctuation">.</span><span class="function-name">getFullYear</span><span class="punctuation">()</span><span class="punctuation">;</span></span><span class="code-line"><span class="punctuation">}</span></span><span class="code-line"><span class="keyword">const</span> <span class="var">name</span> <span class="operator">=</span> <span class="string">"Louis"</span><span class="punctuation">;</span></span><span class="code-line"><span class="keyword">const</span> <span class="var">birthDate</span> <span class="operator">=</span> <span class="keyword">new</span> <span class="class">Date</span><span class="punctuation">(</span><span class="string">"2003-09-23"</span><span class="punctuation">)</span><span class="punctuation">;</span></span><span class="code-line"><span class="keyword">const</span> <span class="var">languages</span> <span class="operator">=</span> <span class="punctuation">[</span><span class="string">"French"</span><span class="punctuation">,</span> <span class="string">"English"</span><span class="punctuation">]</span><span class="punctuation">;</span></span><span class="code-line"><span class="keyword">const</span> <span class="var">skills</span> <span class="operator">=</span> <span class="punctuation">[</span></span><span class="code-line">  <span class="string">"Python <svg viewBox="0 0 448 512" xmlns="http://www.w3.org/2000/svg" class="icon"><path d="M439.8 200.5c-7.7-30.9-22.3-54.2-53.4-54.2h-40.1v47.4c0 36.8-31.2 67.8-66.8 67.8H172.7c-29.2 0-53.4 25-53.4 54.3v101.8c0 29 25.2 46 53.4 54.3 33.8 9.9 66.3 11.7 106.8 0 26.9-7.8 53.4-23.5 53.4-54.3v-40.7H226.2v-13.6h160.2c31.1 0 42.6-21.7 53.4-54.2 11.2-33.5 10.7-65.7 0-108.6zM286.2 404c11.1 0 20.1 9.1 20.1 20.3 0 11.3-9 20.4-20.1 20.4-11 0-20.1-9.2-20.1-20.4.1-11.3 9.1-20.3 20.1-20.3zM167.8 248.1h106.8c29.7 0 53.4-24.5 53.4-54.3V91.9c0-29-24.4-50.7-53.4-55.6-35.8-5.9-74.7-5.6-106.8.2-45.2 8-53.4 24.7-53.4 55.4v40.7h106.9v13.6h-147c-31.1 0-58.3 18.7-66.8 54.2-9.8 40.7-10.2 66.1 0 108.6 7.6 31.6 25.7 54.2 56.8 54.2H101v-48.8c0-35.3 30.5-66.4 66.8-66.4zm-6.7-142.6c-11.1 0-20.1-9.1-20.1-20.3.1-11.3 9-20.4 20.1-20.4 11 0 20.1 9.2 20.1 20.4s-9 20.3-20.1 20.3z" fill="currentColor"></path></svg>"</span><span class="punctuation">,</span></span><span class="code-line">  <span class="string">"JavaScript <svg viewBox="0 0 448 512" xmlns="http://www.w3.org/2000/svg" class="icon"><path d="M400 32H48C21.5 32 0 53.5 0 80v352c0 26.5 21.5 48 48 48h352c26.5 0 48-21.5 48-48V80c0-26.5-21.5-48-48-48zM243.8 381.4c0 43.6-25.6 63.5-62.9 63.5-33.7 0-53.2-17.4-63.2-38.5l34.3-20.7c6.6 11.7 12.6 21.6 27.1 21.6 13.8 0 22.6-5.4 22.6-26.5V237.7h42.1v143.7zm99.6 63.5c-39.1 0-64.4-18.6-76.7-43l34.3-19.8c9 14.7 20.8 25.6 41.5 25.6 17.4 0 28.6-8.7 28.6-20.8 0-14.4-11.4-19.5-30.7-28l-10.5-4.5c-30.4-12.9-50.5-29.2-50.5-63.5 0-31.6 24.1-55.6 61.6-55.6 26.8 0 46 9.3 59.8 33.7L368 290c-7.2-12.9-15-18-27.1-18-12.3 0-20.1 7.8-20.1 18 0 12.6 7.8 17.7 25.9 25.6l10.5 4.5c35.8 15.3 55.9 31 55.9 66.2 0 37.8-29.8 58.6-69.7 58.6z" fill="currentColor"></path></svg>"</span><span class="punctuation">,</span></span><span class="code-line"><span class="punctuation">]</span><span class="punctuation">;</span></span><span class="code-line"><span class="console">console</span><span class="punctuation">.</span><span class="function-name">log</span><span class="punctuation">(</span><span class="punctuation">{</span></span><span class="code-line">  <span class="var">name</span><span class="punctuation">,</span></span><span class="code-line">  <span class="var">birthDate</span><span class="punctuation">,</span></span><span class="code-line">  <span class="var">age</span><span class="punctuation">:</span> <span class="function-name">age</span><span class="punctuation">(</span><span class="var">birthDate</span><span class="punctuation">)</span><span class="punctuation">,</span> <span class="comment">// 21</span></span><span class="code-line">  <span class="var">languages</span><span class="punctuation">,</span></span><span class="code-line">  <span class="var">skills</span><span class="punctuation">,</span></span><span class="code-line"><span class="punctuation">}</span><span class="punctuation">)</span><span class="punctuation">;</span></span></pre>
</template>
```

</details>

<a id="example-47"></a>

<details>
<summary>rect to circle id card</summary>

```html
<style scoped>
  .card {
    width: 350px;
    height: 300px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    gap: 10px;
    background-color: #fffffe;
    border-radius: 15px;
    position: relative;
    overflow: hidden;
    transition: all 0.5s ease;
  }

  .card::before {
    content: "";
    width: 350px;
    height: 100px;
    position: absolute;
    top: 0;
    border-top-left-radius: 15px;
    border-top-right-radius: 15px;
    border-bottom: 3px solid #fefefe;
    background: linear-gradient(40deg, rgba(131,58,180,1) 0%, rgba(253,29,29,1) 50%, rgba(252,176,69,1) 100%);
    transition: all 0.3s ease;
  }

  .card * {
    z-index: 1;
  }

  .image {
    width: 90px;
    height: 90px;
    background-color: #1468BF;
    border-radius: 50%;
    border: 4px solid #fefefe;
    margin-top: 30px;
    transition: all 0.5s ease;
  }

  .card-info {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 15px;
    transition: all 0.5s ease;
  }

  .card-info span {
    font-weight: 600;
    font-size: 24px;
    color: #161A42;
    margin-top: 15px;
    line-height: 5px;
  }

  .card-info p {
    color: rgba(0, 0, 0, 0.5);
  }

  .button {
    text-decoration: none;
    background-color: #1468BF;
    color: white;
    padding: 5px 20px;
    border-radius: 5px;
    border: 1px solid white;
    transition: all 0.5s ease;
  }

  .card:hover {
    width: 300px;
    border-radius: 250px;
  }

  .card:hover::before {
    width: 300px;
    height: 300px;
    border-radius: 50%;
    border-bottom: none;
    transform: scale(0.95);
  }

  .card:hover .card-info {
    transform: translate(0%,-15%);
  }

  .button:hover {
    background-color: #FF6844;
    transform: scale(1.1);
  }
</style>

<template>
  <div class="card">
    <div class="image"></div>
    <div class="card-info">
      <span>George Johnson</span>
      <p>Support Specialist</p>
    </div>
    <a class="button" href="#">Folow</a>
  </div>
</template>
```

</details>

<a id="example-48"></a>

<details>
<summary>simple slide wave</summary>

```html
<style scoped>
  .card {
    position: relative;
    width: 190px;
    height: 254px;
    background-color: #fff;
    border-radius: 20px;
    /*box-shadow: 0px 5px 5px #313131;*/
    overflow: hidden;
  }

  .top-card {
    border-top-left-radius: 20px;
    border-top-right-radius: 20px;
    height: 65%;
    transition: height 0.3s ease;
    background-color: #fff;
  }

  .bottom-card {
    border-top-right-radius: 20px;
    border-bottom-left-radius: 20px;
    border-bottom-right-radius: 20px;
    height: 35%;
    transition: height 0.3s ease;
    background-color: #0a3cff;
  }

  .bottom-card::before {
    content: "";
    position: absolute;
    background-color: transparent;
    bottom: 89px;
    height: 50px;
    width: 175px;
    transition: bottom 0.3s ease;
    border-bottom-left-radius: 20px;
    box-shadow: 0 30px 0 0 #0a3cff;
  }

  .card-content {
    padding-top: 13%;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    color: #fff;
  }
  .card-title {
    font-weight: 700;
    font-size: 18px;
  }
  .card-txt {
    font-size: 14px;
  }

  .card-btn {
    font-size: 13px;
    margin-top: 15%;
    text-decoration: none;
    color: white;
    background-color: transparent;
    border: solid 2px #fff;
    border-radius: 15px;
    padding: 5%;
  }

  .card:hover {
    box-shadow: 0px 2px 2px #0a3bffa1;
    border: solid 1px #0a3cff;
  }

  .card:hover .top-card {
    height: 35%;
    transition: height 0.3s ease;
  }
  .card:hover .bottom-card {
    height: 65%;
    transition: height 0.3s ease;
  }
  .card:hover .bottom-card::before {
    bottom: 164px;
    transition: bottom 0.3s ease;
  }

  .card-btn:hover {
    color: black;
    background-color: #fff;
    transition: background-color 0.4s ease;
  }
</style>

<template>
  <div class="card">
    <div class="top-card"></div>
    <div class="bottom-card">
      <div class="card-content">
        <span class="card-title">Card Title</span>
        <p class="card-txt">A simple card</p>
        <a href="#" class="card-btn">Read More</a>
      </div>
    </div>
  </div>
</template>
```

</details>
