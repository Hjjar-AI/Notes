---
title: UI Templates - Forms
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 15:22:07Z
---

# UI Templates - Forms

14 complete examples. Use the index to jump to a design, then expand its source. Each example retains its code and comments.

## Example index

| Example | Example | Example |
|---|---|---|
| [Choose your plan](#example-1) | [Comments](#example-2) | [Github style](#example-3) |
| [Register + dot flash](#example-4) | [Uploaded Files (4)](#example-5) | [basic input](#example-6) |
| [blue white input](#example-7) | [excel icon upload](#example-8) | [flipping login_signup](#example-9) |
| [invoice](#example-10) | [stacked skewed form ltr](#example-11) | [stacked skewed form rtl](#example-12) |
| [standard material login](#example-13) | [subscribe email](#example-14) |  |

## Complete examples

<a id="example-1"></a>

<details>
<summary>Choose your plan</summary>

```html
<style scoped>
  .plan-chooser {
    background-color: rgba(255, 255, 255, 1);
    max-width: 320px;
    border-radius: 10px;
    padding: 20px;
    color: #000;
    box-shadow: 0px 87px 78px -39px rgba(0,0,0,0.4);
  }

  .header {
    text-align: center;
    margin-top: 0.75rem;
  }

  .plan-chooser .title {
    font-size: 1.875rem;
    font-weight: 700;
    line-height: 1.25rem;
    color: rgba(0, 0, 0, 1);
  }

  .plan-chooser .desc {
    margin-top: 0.4rem;
    font-size: 1rem;
    line-height: 1.5rem;
    color: rgba(75, 85, 99, 1);
  }

  .plan-option {
    margin-top: 1rem;
    margin-bottom: 15px;
  }

  .plan-option label {
    cursor: pointer;
    overflow: hidden;
    border: 2px solid rgba(229, 231, 235, 1);
    border-radius: 0.375rem;
    background-color: rgba(249, 250, 251, 1);
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 1rem .4rem;
    margin: 10px 0;
    transform: all .15s ease;
  }

  .plan-option label .plan-info {
    display: flex;
    flex-direction: column;
    margin-left: 10px;
  }

  .plan-cost {
    font-size: 1.25rem;
    line-height: 1.75rem;
    font-weight: 600;
    color: rgba(0, 0, 0, 1);
  }

  .plan-name {
    font-size: 0.875rem;
    line-height: 1.25rem;
    color: rgba(75, 85, 99, 1);
  }

  .reduction {
    display: inline-block;
    border-radius: 9999px;
    border: 1px solid rgba(22, 163, 74, 1);
    background-color: rgba(220, 252, 231, 1);
    padding: 0.2rem .4rem;
    font-size: 0.675rem;
    line-height: 1.25rem;
    font-weight: 600;
    color: rgba(22, 163, 74, 1);
  }

  .plan-option input:checked + label {
    border-color: rgba(37, 99, 235, 1);
  }

  .choose-btn {
    width: 100%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    border-radius: 0.375rem;
    background-color: rgba(37, 99, 235, 1);
    padding: 1rem 3rem;
    font-weight: 600;
    color: #fff;
    transform: all .15s ease;
  }

  .choose-btn:hover {
    opacity: .9;
  }

  .plan-option input {
    display: none;
  }
</style>

<template>
  <form class="plan-chooser">
    <div class="header">
    <span class="title">Choose your plan</span>
    <p class="desc">Amet minim mollit non deserunt ullamco est sit .</p>
    </div>
    <div class="plan-option">
        <input value="free" id="free" name="plan" type="radio">
      <label for="free">
        <div class="plan-info">
        <span class="plan-cost">$0</span>
        <span class="plan-name">Try Free</span>
        </div>
      </label>
    </div>
    <div class="plan-option">
        <input value="monthly" id="monthly" name="plan" type="radio">
      <label for="monthly">
        <div class="plan-info">
        <span class="plan-cost">$29/month</span>
        <span class="plan-name">Monthly plan</span>
        </div>
      </label>
    </div>
    <div class="plan-option">
        <input value="annual" id="annual" name="plan" type="radio">
      <label for="annual">
         <div class="plan-info">
        <span class="plan-cost">$19/month</span>
        <span class="plan-name">$228 billed in a year</span>
        </div>
        <span class="reduction"> Save 20% </span>
      </label>
    </div>
              <a href="#" title="" class="choose-btn"> Start </a>

  </form>
</template>
```

</details>

<a id="example-2"></a>

<details>
<summary>Comments</summary>

```html
<style scoped>
  .card {
    width: 450px;
    height: fit-content;
    background-color: white;
    box-shadow: 0px 187px 75px rgba(0, 0, 0, 0.01), 0px 105px 63px rgba(0, 0, 0, 0.05), 0px 47px 47px rgba(0, 0, 0, 0.09), 0px 12px 26px rgba(0, 0, 0, 0.1), 0px 0px 0px rgba(0, 0, 0, 0.1);
    border-radius: 17px 17px 27px 27px;
  }

  .title {
    width: 100%;
    height: 50px;
    position: relative;
    display: flex;
    align-items: center;
    padding-left: 20px;
    border-bottom: 1px solid #f1f1f1;
    font-weight: 700;
    font-size: 13px;
    color: #47484b;
  }

  .title::after {
    content: '';
    width: 8ch;
    height: 1px;
    position: absolute;
    bottom: -1px;
    background-color: #47484b;
  }

  .comments {
    display: grid;
    grid-template-columns: 35px 1fr;
    gap: 20px;
    padding: 20px;
  }

  .comment-react {
    width: 35px;
    height: fit-content;
    display: grid;
    grid-template-columns: auto;
    margin: 0;
    background-color: #f1f1f1;
    border-radius: 5px;
  }

  .comment-react button {
    width: 35px;
    height: 35px;
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
    background-color: transparent;
    border: 0;
    outline: none;
  }

  .comment-react button:after {
    content: '';
    width: 40px;
    height: 40px;
    position: absolute;
    left: -2.5px;
    top: -2.5px;
    background-color: #f5356e;
    border-radius: 50%;
    z-index: 0;
    transform: scale(0);
  }

  .comment-react button svg {
    position: relative;
    z-index: 9;
  }

  .comment-react button:hover:after {
    animation: ripple 0.6s ease-in-out forwards;
  }

  .comment-react button:hover svg {
    fill: #f5356e;
  }

  .comment-react button:hover svg path {
    stroke: #f5356e;
    fill: #f5356e;
  }

  .comment-react hr {
    width: 80%;
    height: 1px;
    background-color: #dfe1e6;
    margin: auto;
    border: 0;
  }

  .comment-react span {
    height: 35px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: auto;
    font-size: 13px;
    font-weight: 600;
    color: #707277;
  }

  .comment-container {
    display: flex;
    flex-direction: column;
    gap: 15px;
    padding: 0;
    margin: 0;
  }

  .comment-container .user {
    display: grid;
    grid-template-columns: 40px 1fr;
    gap: 10px;
  }

  .comment-container .user .user-pic {
    width: 40px;
    height: 40px;
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
    background-color: #f1f1f1;
    border-radius: 50%;
  }

  .comment-container .user .user-pic:after {
    content: '';
    width: 9px;
    height: 9px;
    position: absolute;
    right: 0px;
    bottom: 0px;
    border-radius: 50%;
    background-color: #0fc45a;
    border: 2px solid #ffffff;
  }

  .comment-container .user .user-info {
    width: 100%;
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    justify-content: center;
    gap: 3px;
  }

  .comment-container .user .user-info span {
    font-weight: 700;
    font-size: 12px;
    color: #47484b;
  }

  .comment-container .user .user-info p {
    font-weight: 600;
    font-size: 10px;
    color: #acaeb4;
  }

  .comment-container .comment-content {
    font-size: 12px;
    line-height: 16px;
    font-weight: 600;
    color: #5f6064;
  }

  .text-box {
    width: 100%;
    height: fit-content;
    background-color: #f1f1f1;
    padding: 8px;
  }

  .text-box .box-container {
    background-color: #ffffff;
    border-radius: 8px 8px 21px 21px;
    padding: 8px;
  }

  .text-box textarea {
    width: 100%;
    height: 40px;
    resize: none;
    border: 0;
    border-radius: 6px;
    padding: 12px 12px 10px 12px;
    font-size: 13px;
    outline: none;
    caret-color: #0a84ff;
  }

  .text-box .formatting {
    display: grid;
    grid-template-columns: auto auto auto auto auto 1fr;
  }

  .text-box .formatting button {
    width: 30px;
    height: 30px;
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
    background-color: transparent;
    border-radius: 50%;
    border: 0;
    outline: none;
  }

  .text-box .formatting button:hover {
    background-color: #f1f1f1;
  }

  .text-box .formatting .send {
    width: 30px;
    height: 30px;
    background-color: #0a84ff;
    margin: 0 0 0 auto;
  }

  .text-box .formatting .send:hover {
    background-color: #026eda;
  }

  @keyframes ripple {
    0% {
      transform: scale(0);
      opacity: 0.6;
    }

    100% {
      transform: scale(1);
      opacity: 0;
    }
  }
</style>

<template>
  <div class="card">
    <span class="title">Comments</span>
    <div class="comments">
      <div class="comment-react">
        <button>
          <svg fill="none" viewBox="0 0 24 24" height="16" width="16" xmlns="http://www.w3.org/2000/svg">
            <path fill="#707277" stroke-linecap="round" stroke-width="2" stroke="#707277" d="M19.4626 3.99415C16.7809 2.34923 14.4404 3.01211 13.0344 4.06801C12.4578 4.50096 12.1696 4.71743 12 4.71743C11.8304 4.71743 11.5422 4.50096 10.9656 4.06801C9.55962 3.01211 7.21909 2.34923 4.53744 3.99415C1.01807 6.15294 0.221721 13.2749 8.33953 19.2834C9.88572 20.4278 10.6588 21 12 21C13.3412 21 14.1143 20.4278 15.6605 19.2834C23.7783 13.2749 22.9819 6.15294 19.4626 3.99415Z"></path>
          </svg>
        </button>
        <hr>
        <span>14</span>
      </div>
      <div class="comment-container">
        <div class="user">
          <div class="user-pic">
            <svg fill="none" viewBox="0 0 24 24" height="20" width="20" xmlns="http://www.w3.org/2000/svg">
              <path stroke-linejoin="round" fill="#707277" stroke-linecap="round" stroke-width="2" stroke="#707277" d="M6.57757 15.4816C5.1628 16.324 1.45336 18.0441 3.71266 20.1966C4.81631 21.248 6.04549 22 7.59087 22H16.4091C17.9545 22 19.1837 21.248 20.2873 20.1966C22.5466 18.0441 18.8372 16.324 17.4224 15.4816C14.1048 13.5061 9.89519 13.5061 6.57757 15.4816Z"></path>
              <path stroke-width="2" fill="#707277" stroke="#707277" d="M16.5 6.5C16.5 8.98528 14.4853 11 12 11C9.51472 11 7.5 8.98528 7.5 6.5C7.5 4.01472 9.51472 2 12 2C14.4853 2 16.5 4.01472 16.5 6.5Z"></path>
            </svg>
          </div>
          <div class="user-info">
            <span>Yassine Zanina</span>
            <p>Wednesday, March 13th at 2:45pm</p>
          </div>
        </div>
        <p class="comment-content">
          I've been using this product for a few days now and I'm really impressed! The interface is intuitive and easy to
          use, and the features are exactly what I need to streamline my workflow.
        </p>
      </div>
    </div>

    <div class="text-box">
      <div class="box-container">
        <textarea placeholder="Reply"></textarea>
        <div>
          <div class="formatting">
            <button type="button">
              <svg fill="none" viewBox="0 0 24 24" height="16" width="16" xmlns="http://www.w3.org/2000/svg">
                <path stroke-linejoin="round" stroke-linecap="round" stroke-width="2.5" stroke="#707277" d="M5 6C5 4.58579 5 3.87868 5.43934 3.43934C5.87868 3 6.58579 3 8 3H12.5789C15.0206 3 17 5.01472 17 7.5C17 9.98528 15.0206 12 12.5789 12H5V6Z" clip-rule="evenodd" fill-rule="evenodd"></path>
                <path stroke-linejoin="round" stroke-linecap="round" stroke-width="2.5" stroke="#707277" d="M12.4286 12H13.6667C16.0599 12 18 14.0147 18 16.5C18 18.9853 16.0599 21 13.6667 21H8C6.58579 21 5.87868 21 5.43934 20.5607C5 20.1213 5 19.4142 5 18V12"></path>
              </svg>
            </button>
            <button type="button">
              <svg fill="none" viewBox="0 0 24 24" height="16" width="16" xmlns="http://www.w3.org/2000/svg">
                <path stroke-linecap="round" stroke-width="2.5" stroke="#707277" d="M12 4H19"></path>
                <path stroke-linecap="round" stroke-width="2.5" stroke="#707277" d="M8 20L16 4"></path>
                <path stroke-linecap="round" stroke-width="2.5" stroke="#707277" d="M5 20H12"></path>
              </svg>
            </button>
            <button type="button">
              <svg fill="none" viewBox="0 0 24 24" height="16" width="16" xmlns="http://www.w3.org/2000/svg">
                <path stroke-linejoin="round" stroke-linecap="round" stroke-width="2.5" stroke="#707277" d="M5.5 3V11.5C5.5 15.0899 8.41015 18 12 18C15.5899 18 18.5 15.0899 18.5 11.5V3"></path>
                <path stroke-linecap="round" stroke-width="2.5" stroke="#707277" d="M3 21H21"></path>
              </svg>
            </button>
            <button type="button">
              <svg fill="none" viewBox="0 0 24 24" height="16" width="16" xmlns="http://www.w3.org/2000/svg">
              <path stroke-linejoin="round" stroke-linecap="round" stroke-width="2.5" stroke="#707277" d="M4 12H20"></path>
              <path stroke-linecap="round" stroke-width="2.5" stroke="#707277" d="M17.5 7.66667C17.5 5.08934 15.0376 3 12 3C8.96243 3 6.5 5.08934 6.5 7.66667C6.5 8.15279 6.55336 8.59783 6.6668 9M6 16.3333C6 18.9107 8.68629 21 12 21C15.3137 21 18 19.6667 18 16.3333C18 13.9404 16.9693 12.5782 14.9079 12"></path>
              </svg>
            </button>
            <button type="button">
              <svg fill="none" viewBox="0 0 24 24" height="16" width="16" xmlns="http://www.w3.org/2000/svg">
  <circle stroke-linejoin="round" stroke-linecap="round" stroke-width="2.5" stroke="#707277" r="10" cy="12" cx="12"></circle>
  <path stroke-linejoin="round" stroke-linecap="round" stroke-width="2.5" stroke="#707277" d="M8 15C8.91212 16.2144 10.3643 17 12 17C13.6357 17 15.0879 16.2144 16 15"></path>
  <path stroke-linejoin="round" stroke-linecap="round" stroke-width="3" stroke="#707277" d="M8.00897 9L8 9M16 9L15.991 9"></path>
  </svg>
            </button>
            <button type="submit" class="send" title="Send">
              <svg fill="none" viewBox="0 0 24 24" height="18" width="18" xmlns="http://www.w3.org/2000/svg">
                <path stroke-linejoin="round" stroke-linecap="round" stroke-width="2.5" stroke="#ffffff" d="M12 5L12 20"></path>
                <path stroke-linejoin="round" stroke-linecap="round" stroke-width="2.5" stroke="#ffffff" d="M7 9L11.2929 4.70711C11.6262 4.37377 11.7929 4.20711 12 4.20711C12.2071 4.20711 12.3738 4.37377 12.7071 4.70711L17 9"></path>
              </svg>
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
```

</details>

<a id="example-3"></a>

<details>
<summary>Github style</summary>

```html
<style scoped>
  .form-container {
    width: 320px;
    border-radius: 0.75rem;
    background-color: rgba(17, 24, 39, 1);
    padding: 2rem;
    color: rgba(243, 244, 246, 1);
  }

  .title {
    text-align: center;
    font-size: 1.5rem;
    line-height: 2rem;
    font-weight: 700;
  }

  .form {
    margin-top: 1.5rem;
  }

  .input-group {
    margin-top: 0.25rem;
    font-size: 0.875rem;
    line-height: 1.25rem;
  }

  .input-group label {
    display: block;
    color: rgba(156, 163, 175, 1);
    margin-bottom: 4px;
  }

  .input-group input {
    width: 100%;
    border-radius: 0.375rem;
    border: 1px solid rgba(55, 65, 81, 1);
    outline: 0;
    background-color: rgba(17, 24, 39, 1);
    padding: 0.75rem 1rem;
    color: rgba(243, 244, 246, 1);
  }

  .input-group input:focus {
    border-color: rgba(167, 139, 250);
  }

  .forgot {
    display: flex;
    justify-content: flex-end;
    font-size: 0.75rem;
    line-height: 1rem;
    color: rgba(156, 163, 175,1);
    margin: 8px 0 14px 0;
  }

  .forgot a,.signup a {
    color: rgba(243, 244, 246, 1);
    text-decoration: none;
    font-size: 14px;
  }

  .forgot a:hover, .signup a:hover {
    text-decoration: underline rgba(167, 139, 250, 1);
  }

  .sign {
    display: block;
    width: 100%;
    background-color: rgba(167, 139, 250, 1);
    padding: 0.75rem;
    text-align: center;
    color: rgba(17, 24, 39, 1);
    border: none;
    border-radius: 0.375rem;
    font-weight: 600;
  }

  .social-message {
    display: flex;
    align-items: center;
    padding-top: 1rem;
  }

  .line {
    height: 1px;
    flex: 1 1 0%;
    background-color: rgba(55, 65, 81, 1);
  }

  .social-message .message {
    padding-left: 0.75rem;
    padding-right: 0.75rem;
    font-size: 0.875rem;
    line-height: 1.25rem;
    color: rgba(156, 163, 175, 1);
  }

  .social-icons {
    display: flex;
    justify-content: center;
  }

  .social-icons .icon {
    border-radius: 0.125rem;
    padding: 0.75rem;
    border: none;
    background-color: transparent;
    margin-left: 8px;
  }

  .social-icons .icon svg {
    height: 1.25rem;
    width: 1.25rem;
    fill: #fff;
  }

  .signup {
    text-align: center;
    font-size: 0.75rem;
    line-height: 1rem;
    color: rgba(156, 163, 175, 1);
  }
</style>

<template>
  <div class="form-container">
  	<p class="title">Login</p>
  	<form class="form">
  		<div class="input-group">
  			<label for="username">Username</label>
  			<input type="text" name="username" id="username" placeholder="">
  		</div>
  		<div class="input-group">
  			<label for="password">Password</label>
  			<input type="password" name="password" id="password" placeholder="">
  			<div class="forgot">
  				<a rel="noopener noreferrer" href="#">Forgot Password ?</a>
  			</div>
  		</div>
  		<button class="sign">Sign in</button>
  	</form>
  	<div class="social-message">
  		<div class="line"></div>
  		<p class="message">Login with social accounts</p>
  		<div class="line"></div>
  	</div>
  	<div class="social-icons">
  		<button aria-label="Log in with Google" class="icon">
  			<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" class="w-5 h-5 fill-current">
  				<path d="M16.318 13.714v5.484h9.078c-0.37 2.354-2.745 6.901-9.078 6.901-5.458 0-9.917-4.521-9.917-10.099s4.458-10.099 9.917-10.099c3.109 0 5.193 1.318 6.38 2.464l4.339-4.182c-2.786-2.599-6.396-4.182-10.719-4.182-8.844 0-16 7.151-16 16s7.156 16 16 16c9.234 0 15.365-6.49 15.365-15.635 0-1.052-0.115-1.854-0.255-2.651z"></path>
  			</svg>
  		</button>
  		<button aria-label="Log in with Twitter" class="icon">
  			<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" class="w-5 h-5 fill-current">
  				<path d="M31.937 6.093c-1.177 0.516-2.437 0.871-3.765 1.032 1.355-0.813 2.391-2.099 2.885-3.631-1.271 0.74-2.677 1.276-4.172 1.579-1.192-1.276-2.896-2.079-4.787-2.079-3.625 0-6.563 2.937-6.563 6.557 0 0.521 0.063 1.021 0.172 1.495-5.453-0.255-10.287-2.875-13.52-6.833-0.568 0.964-0.891 2.084-0.891 3.303 0 2.281 1.161 4.281 2.916 5.457-1.073-0.031-2.083-0.328-2.968-0.817v0.079c0 3.181 2.26 5.833 5.26 6.437-0.547 0.145-1.131 0.229-1.724 0.229-0.421 0-0.823-0.041-1.224-0.115 0.844 2.604 3.26 4.5 6.14 4.557-2.239 1.755-5.077 2.801-8.135 2.801-0.521 0-1.041-0.025-1.563-0.088 2.917 1.86 6.36 2.948 10.079 2.948 12.067 0 18.661-9.995 18.661-18.651 0-0.276 0-0.557-0.021-0.839 1.287-0.917 2.401-2.079 3.281-3.396z"></path>
  			</svg>
  		</button>
  		<button aria-label="Log in with GitHub" class="icon">
  			<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" class="w-5 h-5 fill-current">
  				<path d="M16 0.396c-8.839 0-16 7.167-16 16 0 7.073 4.584 13.068 10.937 15.183 0.803 0.151 1.093-0.344 1.093-0.772 0-0.38-0.009-1.385-0.015-2.719-4.453 0.964-5.391-2.151-5.391-2.151-0.729-1.844-1.781-2.339-1.781-2.339-1.448-0.989 0.115-0.968 0.115-0.968 1.604 0.109 2.448 1.645 2.448 1.645 1.427 2.448 3.744 1.74 4.661 1.328 0.14-1.031 0.557-1.74 1.011-2.135-3.552-0.401-7.287-1.776-7.287-7.907 0-1.751 0.62-3.177 1.645-4.297-0.177-0.401-0.719-2.031 0.141-4.235 0 0 1.339-0.427 4.4 1.641 1.281-0.355 2.641-0.532 4-0.541 1.36 0.009 2.719 0.187 4 0.541 3.043-2.068 4.381-1.641 4.381-1.641 0.859 2.204 0.317 3.833 0.161 4.235 1.015 1.12 1.635 2.547 1.635 4.297 0 6.145-3.74 7.5-7.296 7.891 0.556 0.479 1.077 1.464 1.077 2.959 0 2.14-0.020 3.864-0.020 4.385 0 0.416 0.28 0.916 1.104 0.755 6.4-2.093 10.979-8.093 10.979-15.156 0-8.833-7.161-16-16-16z"></path>
  			</svg>
  		</button>
  	</div>
  	<p class="signup">Don't have an account?
  		<a rel="noopener noreferrer" href="#" class="">Sign up</a>
  	</p>
  </div>
</template>
```

</details>

<a id="example-4"></a>

<details>
<summary>Register + dot flash</summary>

```html
<style scoped>
  .form {
    display: flex;
    flex-direction: column;
    gap: 10px;
    max-width: 350px;
    padding: 20px;
    border-radius: 20px;
    position: relative;
    background-color: whitesmoke;
    color: #212121;
    border: 1px solid #333;
  }

  .title {
    font-size: 28px;
    font-weight: 600;
    letter-spacing: -1px;
    position: relative;
    display: flex;
    align-items: center;
    padding-left: 30px;
    color: #d30073;
  }

  .title::before {
    width: 18px;
    height: 18px;
  }

  .title::after {
    width: 18px;
    height: 18px;
    animation: pulse 1s linear infinite;
  }

  .title::before,
  .title::after {
    position: absolute;
    content: "";
    height: 16px;
    width: 16px;
    border-radius: 50%;
    left: 0px;
    background-color: #d30073;
  }

  .message,
  .signin {
    font-size: 14.5px;
    color: #333;
  }

  .signin {
    text-align: center;
  }

  .signin a:hover {
    text-decoration: underline green;
  }

  .signin a {
    color: #d30073;
  }

  .flex {
    display: flex;
    width: 100%;
    gap: 6px;
  }

  .form label {
    position: relative;
  }

  .form label .input {
    background-color: #333;
    color: #fff;
    width: 100%;
    padding: 20px 05px 05px 10px;
    outline: 0;
    border: 1px solid rgba(105, 105, 105, 0.397);
    border-radius: 10px;
  }

  .form label .input + span {
    color: rgba(255, 255, 255, 0.5);
    position: absolute;
    left: 10px;
    top: 0px;
    font-size: 0.9em;
    cursor: text;
    transition: 0.3s ease;
  }

  .form label .input:placeholder-shown + span {
    top: 12.5px;
    font-size: 0.9em;
  }

  .form label .input:focus + span,
  .form label .input:valid + span {
    color: #d30073;
    top: 0px;
    font-size: 0.7em;
    font-weight: 600;
  }

  .input {
    font-size: medium;
  }

  .submit {
    border: none;
    outline: none;
    padding: 10px;
    border-radius: 10px;
    color: #d30073;
    font-size: 16px;
    transform: 0.3s ease;
    background-color: whitesmoke;
    border: 1px solid #d30073;
  }

  .submit:hover {
    background-color: #d30073;
    color: whitesmoke;
  }

  @keyframes pulse {
    from {
      transform: scale(0.9);
      opacity: 1;
    }

    to {
      transform: scale(1.8);
      opacity: 0;
    }
  }
</style>

<template>
  <form class="form">
    <p class="title">Register</p>
    <p class="message">Signup now and get full access to our app.</p>
    <div class="flex">
      <label>
        <input required="" placeholder="" type="text" class="input" />
        <span>Firstname</span>
      </label>

      <label>
        <input required="" placeholder="" type="text" class="input" />
        <span>Lastname</span>
      </label>
    </div>

    <label>
      <input required="" placeholder="" type="email" class="input" />
      <span>Email</span>
    </label>

    <label>
      <input required="" placeholder="" type="password" class="input" />
      <span>Password</span>
    </label>
    <label>
      <input required="" placeholder="" type="password" class="input" />
      <span>Confirm password</span>
    </label>
    <button class="submit">Submit</button>
    <p class="signin">Already have an acount ? <a href="#">Signin</a></p>
  </form>
</template>
```

</details>

<a id="example-5"></a>

<details>
<summary>Uploaded Files (4)</summary>

```html
<style scoped>
  .container {
    padding: 20px;
    display: flex;
    flex-direction: column;
    gap: 16px;
  }

  .drop-area {
    border: 2px dashed #444;
    border-radius: 12px;
    padding: 16px;
    min-height: 200px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    position: relative;
    overflow: hidden;
    background-color: #1a1a1a;
  }

  .file-input {
    display: none;
  }

  .file-section {
    width: 100%;
    display: flex;
    flex-direction: column;
    gap: 12px;
  }

  .file-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
  }

  .file-title {
    font-size: 14px;
    font-weight: 500;
    color: #ccc;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }

  .add-button {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 6px 10px;
    font-size: 14px;
    color: #ccc;
    border: 1px solid #555;
    border-radius: 6px;
    background-color: transparent;
    cursor: pointer;
  }

  .add-button:hover {
    background-color: #2a2a2a;
  }

  .icon {
    width: 18px;
    height: 18px;
    opacity: 0.6;
  }

  .file-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(100px, 1fr));
    gap: 16px;
  }

  .file-box {
    position: relative;
    width: 100px;
    height: 100px;
    background-color: #2a2a2a;
    border-radius: 8px;
  }

  .preview-box {
    width: 100%;
    height: 100%;
    background-color: #444;
    border-radius: inherit;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 11px;
    color: #aaa;
  }

  .remove-button {
    position: absolute;
    top: -8px;
    right: -8px;
    width: 24px;
    height: 24px;
    border-radius: 50%;
    background-color: white;
    color: black;
    border: 2px solid white;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
  }

  .remove-button .icon {
    width: 14px;
    height: 14px;
    opacity: 1;
  }
</style>

<template>
  <div class="container">
    <div class="drop-area">
      <input
        type="file"
        class="file-input"
        aria-label="Upload image file"
        accept="image/svg+xml,image/png,image/jpeg,image/jpg,image/gif"
        multiple=""
      />

      <div class="file-section">
        <div class="file-header">
          <p class="file-title">Uploaded Files (4)</p>
          <button class="add-button">
            <svg
              class="icon"
              fill="none"
              stroke="currentColor"
              stroke-width="2"
              viewBox="0 0 24 24"
            >
              <path d="M4 4v16h16V4H4zm8 1v14m7-7H5"></path>
            </svg>
            Add more
          </button>
        </div>

        <div class="file-grid">
          <div class="file-box">
            <div class="preview-box">Image Preview</div>
            <button class="remove-button" aria-label="Remove image">
              <svg
                class="icon"
                fill="none"
                stroke="currentColor"
                stroke-width="2"
                viewBox="0 0 24 24"
              >
                <path d="M18 6L6 18M6 6l12 12"></path>
              </svg>
            </button>
          </div>

          <div class="file-box">
            <div class="preview-box">Image Preview</div>
            <button class="remove-button" aria-label="Remove image">
              <svg
                class="icon"
                fill="none"
                stroke="currentColor"
                stroke-width="2"
                viewBox="0 0 24 24"
              >
                <path d="M18 6L6 18M6 6l12 12"></path>
              </svg>
            </button>
          </div>

          <div class="file-box">
            <div class="preview-box">Image Preview</div>
            <button class="remove-button" aria-label="Remove image">
              <svg
                class="icon"
                fill="none"
                stroke="currentColor"
                stroke-width="2"
                viewBox="0 0 24 24"
              >
                <path d="M18 6L6 18M6 6l12 12"></path>
              </svg>
            </button>
          </div>

          <div class="file-box">
            <div class="preview-box">Image Preview</div>
            <button class="remove-button" aria-label="Remove image">
              <svg
                class="icon"
                fill="none"
                stroke="currentColor"
                stroke-width="2"
                viewBox="0 0 24 24"
              >
                <path d="M18 6L6 18M6 6l12 12"></path>
              </svg>
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
```

</details>

<a id="example-6"></a>

<details>
<summary>basic input</summary>

```html
<style scoped>
  .inputGroup {
    font-family: 'Segoe UI', sans-serif;
    margin: 1em 0 1em 0;
    max-width: 190px;
    position: relative;
  }

  .inputGroup input {
    font-size: 100%;
    padding: 0.8em;
    outline: none;
    border: 2px solid rgb(200, 200, 200);
    background-color: transparent;
    border-radius: 20px;
    width: 100%;
  }

  .inputGroup label {
    font-size: 100%;
    position: absolute;
    left: 0;
    padding: 0.8em;
    margin-left: 0.5em;
    pointer-events: none;
    transition: all 0.3s ease;
    color: rgb(100, 100, 100);
  }

  .inputGroup :is(input:focus, input:valid)~label {
    transform: translateY(-50%) scale(.9);
    margin: 0em;
    margin-left: 1.3em;
    padding: 0.4em;
    background-color: #e8e8e8;
  }

  .inputGroup :is(input:focus, input:valid) {
    border-color: rgb(150, 150, 200);
  }
</style>

<template>
  <div class="inputGroup">
      <input type="text" required="" autocomplete="off">
      <label for="name">Name</label>
  </div>
</template>
```

</details>

<a id="example-7"></a>

<details>
<summary>blue white input</summary>

```html
<style scoped>
  .coolinput {
    display: flex;
    flex-direction: column;
    width: fit-content;
    position: static;
    max-width: 240px;
  }

  .coolinput label.text {
    font-size: 0.75rem;
    color: #818CF8;
    font-weight: 700;
    position: relative;
    top: 0.5rem;
    margin: 0 0 0 7px;
    padding: 0 3px;
    background: #e8e8e8;
    width: fit-content;
  }

  .coolinput input[type=text].input {
    padding: 11px 10px;
    font-size: 0.75rem;
    border: 2px #818CF8 solid;
    border-radius: 5px;
    background: #e8e8e8;
  }

  .coolinput input[type=text].input:focus {
    outline: none;
  }
</style>

<template>
  <div class="coolinput">
      <label for="input" class="text">Name:</label>
      <input type="text" placeholder="Write here..." name="input" class="input">
  </div>
</template>
```

</details>

<a id="example-8"></a>

<details>
<summary>excel icon upload</summary>

```html
<style scoped>
  .container-btn-file {
    display: flex;
    position: relative;
    justify-content: center;
    align-items: center;
    background-color: #307750;
    color: #fff;
    border-style: none;
    padding: 1em 2em;
    border-radius: 0.5em;
    overflow: hidden;
    z-index: 1;
    box-shadow: 4px 8px 10px -3px rgba(0, 0, 0, 0.356);
    transition: all 250ms;
  }
  .container-btn-file input[type="file"] {
    position: absolute;
    width: 100%;
    height: 100%;
    opacity: 0;
    cursor: pointer;
  }
  .container-btn-file > svg {
    margin-right: 1em;
  }
  .container-btn-file::before {
    content: "";
    position: absolute;
    height: 100%;
    width: 0;
    border-radius: 0.5em;
    background-color: #469b61;
    z-index: -1;
    transition: all 350ms;
  }
  .container-btn-file:hover::before {
    width: 100%;
  }
</style>

<template>
  <button class="container-btn-file">
    <svg
      fill="#fff"
      xmlns="http://www.w3.org/2000/svg"
      width="20"
      height="20"
      viewBox="0 0 50 50"
    >
      <path
        d="M28.8125 .03125L.8125 5.34375C.339844 
      5.433594 0 5.863281 0 6.34375L0 43.65625C0 
      44.136719 .339844 44.566406 .8125 44.65625L28.8125 
      49.96875C28.875 49.980469 28.9375 50 29 50C29.230469 
      50 29.445313 49.929688 29.625 49.78125C29.855469 49.589844 
      30 49.296875 30 49L30 1C30 .703125 29.855469 .410156 29.625 
      .21875C29.394531 .0273438 29.105469 -.0234375 28.8125 .03125ZM32 
      6L32 13L34 13L34 15L32 15L32 20L34 20L34 22L32 22L32 27L34 27L34 
      29L32 29L32 35L34 35L34 37L32 37L32 44L47 44C48.101563 44 49 
      43.101563 49 42L49 8C49 6.898438 48.101563 6 47 6ZM36 13L44 
      13L44 15L36 15ZM6.6875 15.6875L11.8125 15.6875L14.5 21.28125C14.710938 
      21.722656 14.898438 22.265625 15.0625 22.875L15.09375 22.875C15.199219 
      22.511719 15.402344 21.941406 15.6875 21.21875L18.65625 15.6875L23.34375 
      15.6875L17.75 24.9375L23.5 34.375L18.53125 34.375L15.28125 
      28.28125C15.160156 28.054688 15.035156 27.636719 14.90625 
      27.03125L14.875 27.03125C14.8125 27.316406 14.664063 27.761719 
      14.4375 28.34375L11.1875 34.375L6.1875 34.375L12.15625 25.03125ZM36 
      20L44 20L44 22L36 22ZM36 27L44 27L44 29L36 29ZM36 35L44 35L44 37L36 37Z"
      ></path>
    </svg>
    Upload File
    <input class="file" name="text" type="file" />
  </button>
</template>
```

</details>

<a id="example-9"></a>

<details>
<summary>flipping login_signup</summary>

```html
<style scoped>
  .wrapper {
    --input-focus: #2d8cf0;
    --font-color: #323232;
    --font-color-sub: #666;
    --bg-color: #fff;
    --bg-color-alt: #666;
    --main-color: #323232;
      /* display: flex; */
      /* flex-direction: column; */
      /* align-items: center; */
  }
  /* switch card */
  .switch {
    transform: translateY(-200px);
    position: relative;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    gap: 30px;
    width: 50px;
    height: 20px;
  }

  .card-side::before {
    position: absolute;
    content: 'Log in';
    left: -70px;
    top: 0;
    width: 100px;
    text-decoration: underline;
    color: var(--font-color);
    font-weight: 600;
  }

  .card-side::after {
    position: absolute;
    content: 'Sign up';
    left: 70px;
    top: 0;
    width: 100px;
    text-decoration: none;
    color: var(--font-color);
    font-weight: 600;
  }

  .toggle {
    opacity: 0;
    width: 0;
    height: 0;
  }

  .slider {
    box-sizing: border-box;
    border-radius: 5px;
    border: 2px solid var(--main-color);
    box-shadow: 4px 4px var(--main-color);
    position: absolute;
    cursor: pointer;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background-color: var(--bg-colorcolor);
    transition: 0.3s;
  }

  .slider:before {
    box-sizing: border-box;
    position: absolute;
    content: "";
    height: 20px;
    width: 20px;
    border: 2px solid var(--main-color);
    border-radius: 5px;
    left: -2px;
    bottom: 2px;
    background-color: var(--bg-color);
    box-shadow: 0 3px 0 var(--main-color);
    transition: 0.3s;
  }

  .toggle:checked + .slider {
    background-color: var(--input-focus);
  }

  .toggle:checked + .slider:before {
    transform: translateX(30px);
  }

  .toggle:checked ~ .card-side:before {
    text-decoration: none;
  }

  .toggle:checked ~ .card-side:after {
    text-decoration: underline;
  }

  /* card */ 

  .flip-card__inner {
    width: 300px;
    height: 350px;
    position: relative;
    background-color: transparent;
    perspective: 1000px;
      /* width: 100%;
      height: 100%; */
    text-align: center;
    transition: transform 0.8s;
    transform-style: preserve-3d;
  }

  .toggle:checked ~ .flip-card__inner {
    transform: rotateY(180deg);
  }

  .toggle:checked ~ .flip-card__front {
    box-shadow: none;
  }

  .flip-card__front, .flip-card__back {
    padding: 20px;
    position: absolute;
    display: flex;
    flex-direction: column;
    justify-content: center;
    -webkit-backface-visibility: hidden;
    backface-visibility: hidden;
    background: lightgrey;
    gap: 20px;
    border-radius: 5px;
    border: 2px solid var(--main-color);
    box-shadow: 4px 4px var(--main-color);
  }

  .flip-card__back {
    width: 100%;
    transform: rotateY(180deg);
  }

  .flip-card__form {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 20px;
  }

  .title {
    margin: 20px 0 20px 0;
    font-size: 25px;
    font-weight: 900;
    text-align: center;
    color: var(--main-color);
  }

  .flip-card__input {
    width: 250px;
    height: 40px;
    border-radius: 5px;
    border: 2px solid var(--main-color);
    background-color: var(--bg-color);
    box-shadow: 4px 4px var(--main-color);
    font-size: 15px;
    font-weight: 600;
    color: var(--font-color);
    padding: 5px 10px;
    outline: none;
  }

  .flip-card__input::placeholder {
    color: var(--font-color-sub);
    opacity: 0.8;
  }

  .flip-card__input:focus {
    border: 2px solid var(--input-focus);
  }

  .flip-card__btn:active, .button-confirm:active {
    box-shadow: 0px 0px var(--main-color);
    transform: translate(3px, 3px);
  }

  .flip-card__btn {
    margin: 20px 0 20px 0;
    width: 120px;
    height: 40px;
    border-radius: 5px;
    border: 2px solid var(--main-color);
    background-color: var(--bg-color);
    box-shadow: 4px 4px var(--main-color);
    font-size: 17px;
    font-weight: 600;
    color: var(--font-color);
    cursor: pointer;
  }
</style>

<template>
  <div class="wrapper">
          <div class="card-switch">
              <label class="switch">
                 <input class="toggle" type="checkbox">
                 <span class="slider"></span>
                 <span class="card-side"></span>
                 <div class="flip-card__inner">
                    <div class="flip-card__front">
                       <div class="title">Log in</div>
                       <form action="" class="flip-card__form">
                          <input type="email" placeholder="Email" name="email" class="flip-card__input">
                          <input type="password" placeholder="Password" name="password" class="flip-card__input">
                          <button class="flip-card__btn">Let`s go!</button>
                       </form>
                    </div>
                    <div class="flip-card__back">
                       <div class="title">Sign up</div>
                       <form action="" class="flip-card__form">
                          <input type="name" placeholder="Name" class="flip-card__input">
                          <input type="email" placeholder="Email" name="email" class="flip-card__input">
                          <input type="password" placeholder="Password" name="password" class="flip-card__input">
                          <button class="flip-card__btn">Confirm!</button>
                       </form>
                    </div>
                 </div>
              </label>
          </div>   
     </div>
</template>
```

</details>

<a id="example-10"></a>

<details>
<summary>invoice</summary>

```html
<style scoped>
  /* Body */
  .container {
    display: grid;
    grid-template-columns: auto;
    gap: 0px;
  }

  hr {
    height: 1px;
    background-color: rgba(16, 86, 82, .75);
    ;
    border: none;
  }

  .card {
    width: 400px;
    background: rgb(255, 250, 235);
    box-shadow: 0px 187px 75px rgba(0, 0, 0, 0.01), 0px 105px 63px rgba(0, 0, 0, 0.05), 0px 47px 47px rgba(0, 0, 0, 0.09), 0px 12px 26px rgba(0, 0, 0, 0.1), 0px 0px 0px rgba(0, 0, 0, 0.1);
  }

  .title {
    width: 100%;
    height: 40px;
    position: relative;
    display: flex;
    align-items: center;
    padding-left: 20px;
    border-bottom: 1px solid rgba(16, 86, 82, .75);
    ;
    font-weight: 700;
    font-size: 11px;
    color: #000000;
  }

  /* Cart */
  .cart {
    border-radius: 19px 19px 0px 0px;
  }

  .cart .steps {
    display: flex;
    flex-direction: column;
    padding: 20px;
  }

  .cart .steps .step {
    display: grid;
    gap: 10px;
  }

  .cart .steps .step span {
    font-size: 13px;
    font-weight: 600;
    color: #000000;
    margin-bottom: 8px;
    display: block;
  }

  .cart .steps .step p {
    font-size: 11px;
    font-weight: 600;
    color: #000000;
  }

  /* Promo */
  .promo form {
    display: grid;
    grid-template-columns: 1fr 80px;
    gap: 10px;
    padding: 0px;
  }

  .input_field {
    width: auto;
    height: 36px;
    padding: 0 0 0 12px;
    border-radius: 5px;
    outline: none;
    border: 1px solid  rgb(16, 86, 82);
    background-color: rgb(251, 243, 228);
    transition: all 0.3s cubic-bezier(0.15, 0.83, 0.66, 1);
  }

  .input_field:focus {
    border: 1px solid transparent;
    box-shadow: 0px 0px 0px 2px rgb(251, 243, 228);
    background-color: rgb(201, 193, 178);
  }

  .promo form button {
    display: flex;
    flex-direction: row;
    justify-content: center;
    align-items: center;
    padding: 10px 18px;
    gap: 10px;
    width: 100%;
    height: 36px;
    background: rgba(16, 86, 82, .75);
    box-shadow: 0px 0.5px 0.5px #F3D2C9, 0px 1px 0.5px rgba(239, 239, 239, 0.5);
    border-radius: 5px;
    border: 0;
    font-style: normal;
    font-weight: 600;
    font-size: 12px;
    line-height: 15px;
    color: #000000;
  }

  /* Checkout */
  .payments .details {
    display: grid;
    grid-template-columns: 10fr 1fr;
    padding: 0px;
    gap: 5px;
  }

  .payments .details span:nth-child(odd) {
    font-size: 12px;
    font-weight: 600;
    color: #000000;
    margin: auto auto auto 0;
  }

  .payments .details span:nth-child(even) {
    font-size: 13px;
    font-weight: 600;
    color: #000000;
    margin: auto 0 auto auto;
  }

  .checkout .footer {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 10px 10px 10px 20px;
    background-color: rgba(16, 86, 82, .5);
  }

  .price {
    position: relative;
    font-size: 22px;
    color: #2B2B2F;
    font-weight: 900;
  }

  .checkout .checkout-btn {
    display: flex;
    flex-direction: row;
    justify-content: center;
    align-items: center;
    width: 150px;
    height: 36px;
    background: rgba(16, 86, 82, .55);
    box-shadow: 0px 0.5px 0.5px rgba(16, 86, 82, .75), 0px 1px 0.5px rgba(16, 86, 82, .75);
    ;
    border-radius: 7px;
    border: 1px solid rgb(16, 86, 82);
    ;
    color: #000000;
    font-size: 13px;
    font-weight: 600;
    transition: all 0.3s cubic-bezier(0.15, 0.83, 0.66, 1);
  }
</style>

<template>
  <div class="container">
    <div class="card cart">
      <label class="title">CHECKOUT</label>
      <div class="steps">
        <div class="step">
          <div>
            <span>SHIPPING</span>
            <p>221B Baker Street, W1U 8ED</p>
            <p>London, United Kingdom</p>
          </div>
          <hr>
          <div>
            <span>PAYMENT METHOD</span>
            <p>Visa</p>
            <p>**** **** **** 4243</p>
          </div>
          <hr>
          <div class="promo">
            <span>HAVE A PROMO CODE?</span>
            <form class="form">
              <input type="text" placeholder="Enter a Promo Code" class="input_field">
              <button>Apply</button>
            </form>
          </div>
          <hr>
          <div class="payments">
            <span>PAYMENT</span>
            <div class="details">
              <span>Subtotal:</span>
              <span>$240.00</span>
              <span>Shipping:</span>
              <span>$10.00</span>
              <span>Tax:</span>
              <span>$30.40</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="card checkout">
      <div class="footer">
        <label class="price">$280.40</label>
        <button class="checkout-btn">Checkout</button>
      </div>
    </div>
  </div>
</template>
```

</details>

<a id="example-11"></a>

<details>
<summary>stacked skewed form ltr</summary>

```html
<style scoped>
  /* you can choose any color you want. don't be afraid to experiment  */

  .input, button {
    width: 100%;
    height: 40px;
    position: relative;
    padding: 10px;
    border: 0.1px solid #575cb5;
  }

  button {
    background: #6d74e3;
    border: none;
  }

  .wrapper {
    position: relative;
    transform: skewY(-14deg);
  }

  .wrapper li, button {
    position: relative;
    list-style: none;
    width: 200px;
    z-index: var(--i);
    transition: 0.3s;
    color: white;
  }

  .wrapper li::before, button::before {
    position: absolute;
    content: '';
    background: #6d74e3;
    top: 0;
    left: -40px;
    width: 40px;
    height: 40px;
    transform-origin: right;
    transform: skewY(45deg);
    transition: 0.3s;
  }

  .wrapper li::after, button::after {
    position: absolute;
    content: '';
    background: #6d74e3;
    width: 200px;
    height: 40px;
    top: -40px;
    left: 0;
    transform-origin: bottom;
    transform: skewX(45deg);
    transition: 0.3s;
  }

  .wrapper li:nth-child(1)::after, .wrapper li:nth-child(1)::before {
    background-color: #d8daf7;
  }

  .wrapper li:nth-child(2)::after, .wrapper li:nth-child(2)::before {
    background-color: #c2c5f3;
  }

  .wrapper li:nth-child(3)::after, .wrapper li:nth-child(3)::before {
    background-color: #989deb;
  }

  li .input {
    outline: none;
    border: none;
    color: black;
  }

  li .input::placeholder {
    color: black;
  }

  li:nth-child(1) .input {
    background: #d8daf7;
  }

  li:nth-child(2) .input {
    background: #c2c5f3;
  }

  li:nth-child(3) .input {
    background: #989deb;
  }


  li:nth-child(1) .input:focus {
    outline: none;
    border: 3.5px solid #d8daf7;
  }

  li:nth-child(2) .input:focus {
    outline: none;
    border: 3.5px solid #c2c5f3;
  }

  li:nth-child(3) .input:focus {
    outline: none;
    border: 3.5px solid #989deb;
  }

  .wrapper li:hover, button:hover {
    transform: translateX(-20px);
  }

  button:hover, button:hover::before, button:hover::after {
    background: #575cb5;
  }

  button:active {
    transform: translateX(0px);
  }
</style>

<template>
  <form class="form">
    <ul class="wrapper">

      <li style="--i:4;"><input class="input" type="text" placeholder="Name" required=""></li>
      <li style="--i:3;"><input class="input" placeholder="Phone number" required="" name="phone"></li>
      <li style="--i:2;"><input class="input" type="email" placeholder="E-mail" required="" name="email"></li>
      <button style="--i:1;">Submit</button>
    </ul>
  </form>
</template>
```

</details>

<a id="example-12"></a>

<details>
<summary>stacked skewed form rtl</summary>

```html
<style scoped>
  /* Don't be afraid to experiment by
   * changing the following properties:
   */
  .stackedForm {
    --form-btn-color-3: #d8f7de;
    --form-btn-color-2: #c2f3ca;
    --form-btn-color-1: #9beb98;
    --form-btn-color: #12a422;
    --form-btn-active-color: #21f438;
    --form-rotation: rotate3d(0, 1, 0, 180deg);
    --form-text-padding-left: 10px;
  }

  .stackedForm {
    transform: var(--form-rotation);
  }

  .stackedForm .input,
  .stackedForm button {
    width: 100%;
    height: 40px;
    position: relative;
    padding: 10px;
    border: 0.1px solid var(--form-btn-active-color);
  }

  .stackedForm button {
    background: var(--form-btn-color);
    border: none;
  }

  .stackedForm button span {
    display: block;
    transform: var(--form-rotation);
  }

  .stackedForm .wrapper {
    position: relative;
    transform: skewY(-14deg);
  }

  .stackedForm .wrapper li,
  .stackedForm button {
    position: relative;
    list-style: none;
    width: 200px;
    z-index: var(--i);
    transition: 0.3s;
    color: white;
  }

  .stackedForm .wrapper li::before,
  .stackedForm button::before {
    position: absolute;
    content: "";
    background: var(--form-btn-color);
    top: 0;
    left: -40px;
    width: 40px;
    height: 40px;
    transform-origin: right;
    transform: skewY(45deg);
    transition: 0.3s;
  }

  .stackedForm .wrapper li::after,
  .stackedForm button::after {
    position: absolute;
    content: "";
    background: var(--form-btn-color);
    width: 200px;
    height: 40px;
    top: -40px;
    left: 0;
    transform-origin: bottom;
    transform: skewX(45deg);
    transition: 0.3s;
  }

  .stackedForm .wrapper li:nth-child(1)::after,
  .stackedForm .wrapper li:nth-child(1)::before {
    background-color: var(--form-btn-color-3);
  }

  .stackedForm .wrapper li:nth-child(2)::after,
  .stackedForm .wrapper li:nth-child(2)::before {
    background-color: var(--form-btn-color-2);
  }

  .stackedForm .wrapper li:nth-child(3)::after,
  .stackedForm .wrapper li:nth-child(3)::before {
    background-color: var(--form-btn-color-1);
  }

  .stackedForm li .input {
    outline: none;
    border: none;
    padding: 0;
    padding-left: var(--form-text-padding-left);
    width: calc(100%);
    color: black;
    transform: var(--form-rotation);
  }

  .stackedForm li .input::placeholder {
    color: black;
  }

  .stackedForm li:nth-child(1) .input {
    background: var(--form-btn-color-3);
  }

  .stackedForm li:nth-child(2) .input {
    background: var(--form-btn-color-2);
  }

  .stackedForm li:nth-child(3) .input {
    background: var(--form-btn-color-1);
  }

  .stackedForm li:nth-child(1) .input:focus {
    outline: none;
    border: 0px solid var(--form-btn-color-3);
  }

  .stackedForm li:nth-child(2) .input:focus {
    outline: none;
    border: 0px solid var(--form-btn-color-2);
  }

  li:nth-child(3) .input:focus {
    outline: none;
    border: 0px solid var(--form-btn-color-1);
  }

  .stackedForm .wrapper li:hover,
  .stackedForm button:hover,
  .stackedForm .wrapper li:has(input:focus),
  .stackedForm button:focus {
    transform: translateX(-20px);
  }

  .stackedForm button:hover,
  .stackedForm button:hover::before,
  .stackedForm button:hover::after,
  .stackedForm button:focus,
  .stackedForm button:focus::before,
  .stackedForm button:focus::after {
    background: var(--form-btn-active-color);
  }

  .stackedForm button:active {
    transform: translateX(0px);
  }
</style>

<template>
  <form class="stackedForm">
    <ul class="wrapper">
      <li style="--i:4;">
        <input required="" placeholder="Name" type="text" class="input" />
      </li>
      <li style="--i:3;">
        <input
          name="phone"
          required=""
          placeholder="Phone number"
          class="input"
        />
      </li>
      <li style="--i:2;">
        <input
          name="email"
          required=""
          placeholder="E-mail"
          type="email"
          class="input"
        />
      </li>
      <button style="--i:1;"><span>Submit</span></button>
    </ul>
  </form>
</template>
```

</details>

<a id="example-13"></a>

<details>
<summary>standard material login</summary>

```html
<style scoped>
  .form_container {
    width: fit-content;
    height: fit-content;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 15px;
    padding: 50px 40px 20px 40px;
    background-color: #ffffff;
    box-shadow: 0px 106px 42px rgba(0, 0, 0, 0.01),
      0px 59px 36px rgba(0, 0, 0, 0.05), 0px 26px 26px rgba(0, 0, 0, 0.09),
      0px 7px 15px rgba(0, 0, 0, 0.1), 0px 0px 0px rgba(0, 0, 0, 0.1);
    border-radius: 11px;
    font-family: "Inter", sans-serif;
  }

  .logo_container {
    box-sizing: border-box;
    width: 80px;
    height: 80px;
    background: linear-gradient(180deg, rgba(248, 248, 248, 0) 50%, #F8F8F888 100%);
    border: 1px solid #F7F7F8;
    filter: drop-shadow(0px 0.5px 0.5px #EFEFEF) drop-shadow(0px 1px 0.5px rgba(239, 239, 239, 0.5));
    border-radius: 11px;
  }

  .title_container {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 10px;
  }

  .title {
    margin: 0;
    font-size: 1.25rem;
    font-weight: 700;
    color: #212121;
  }

  .subtitle {
    font-size: 0.725rem;
    max-width: 80%;
    text-align: center;
    line-height: 1.1rem;
    color: #8B8E98
  }

  .input_container {
    width: 100%;
    height: fit-content;
    position: relative;
    display: flex;
    flex-direction: column;
    gap: 5px;
  }

  .icon {
    width: 20px;
    position: absolute;
    z-index: 99;
    left: 12px;
    bottom: 9px;
  }

  .input_label {
    font-size: 0.75rem;
    color: #8B8E98;
    font-weight: 600;
  }

  .input_field {
    width: auto;
    height: 40px;
    padding: 0 0 0 40px;
    border-radius: 7px;
    outline: none;
    border: 1px solid #e5e5e5;
    filter: drop-shadow(0px 1px 0px #efefef)
      drop-shadow(0px 1px 0.5px rgba(239, 239, 239, 0.5));
    transition: all 0.3s cubic-bezier(0.15, 0.83, 0.66, 1);
  }

  .input_field:focus {
    border: 1px solid transparent;
    box-shadow: 0px 0px 0px 2px #242424;
    background-color: transparent;
  }

  .sign-in_btn {
    width: 100%;
    height: 40px;
    border: 0;
    background: #115DFC;
    border-radius: 7px;
    outline: none;
    color: #ffffff;
    cursor: pointer;
  }

  .sign-in_ggl {
    width: 100%;
    height: 40px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
    background: #ffffff;
    border-radius: 7px;
    outline: none;
    color: #242424;
    border: 1px solid #e5e5e5;
    filter: drop-shadow(0px 1px 0px #efefef)
      drop-shadow(0px 1px 0.5px rgba(239, 239, 239, 0.5));
    cursor: pointer;
  }

  .sign-in_apl {
    width: 100%;
    height: 40px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
    background: #212121;
    border-radius: 7px;
    outline: none;
    color: #ffffff;
    border: 1px solid #e5e5e5;
    filter: drop-shadow(0px 1px 0px #efefef)
      drop-shadow(0px 1px 0.5px rgba(239, 239, 239, 0.5));
    cursor: pointer;
  }

  .separator {
    width: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 30px;
    color: #8B8E98;
  }

  .separator .line {
    display: block;
    width: 100%;
    height: 1px;
    border: 0;
    background-color: #e8e8e8;
  }

  .note {
    font-size: 0.75rem;
    color: #8B8E98;
    text-decoration: underline;
  }
</style>

<template>
  <form class="form_container">
    <div class="logo_container"></div>
    <div class="title_container">
      <p class="title">Login to your Account</p>
      <span class="subtitle">Get started with our app, just create an account and enjoy the experience.</span>
    </div>
    <br>
    <div class="input_container">
      <label class="input_label" for="email_field">Email</label>
      <svg fill="none" viewBox="0 0 24 24" height="24" width="24" xmlns="http://www.w3.org/2000/svg" class="icon">
        <path stroke-linejoin="round" stroke-linecap="round" stroke-width="1.5" stroke="#141B34" d="M7 8.5L9.94202 10.2394C11.6572 11.2535 12.3428 11.2535 14.058 10.2394L17 8.5"></path>
        <path stroke-linejoin="round" stroke-width="1.5" stroke="#141B34" d="M2.01577 13.4756C2.08114 16.5412 2.11383 18.0739 3.24496 19.2094C4.37608 20.3448 5.95033 20.3843 9.09883 20.4634C11.0393 20.5122 12.9607 20.5122 14.9012 20.4634C18.0497 20.3843 19.6239 20.3448 20.7551 19.2094C21.8862 18.0739 21.9189 16.5412 21.9842 13.4756C22.0053 12.4899 22.0053 11.5101 21.9842 10.5244C21.9189 7.45886 21.8862 5.92609 20.7551 4.79066C19.6239 3.65523 18.0497 3.61568 14.9012 3.53657C12.9607 3.48781 11.0393 3.48781 9.09882 3.53656C5.95033 3.61566 4.37608 3.65521 3.24495 4.79065C2.11382 5.92608 2.08114 7.45885 2.01576 10.5244C1.99474 11.5101 1.99475 12.4899 2.01577 13.4756Z"></path>
      </svg>
      <input placeholder="name@mail.com" title="Inpit title" name="input-name" type="text" class="input_field" id="email_field">
    </div>
    <div class="input_container">
      <label class="input_label" for="password_field">Password</label>
      <svg fill="none" viewBox="0 0 24 24" height="24" width="24" xmlns="http://www.w3.org/2000/svg" class="icon">
        <path stroke-linecap="round" stroke-width="1.5" stroke="#141B34" d="M18 11.0041C17.4166 9.91704 16.273 9.15775 14.9519 9.0993C13.477 9.03404 11.9788 9 10.329 9C8.67911 9 7.18091 9.03404 5.70604 9.0993C3.95328 9.17685 2.51295 10.4881 2.27882 12.1618C2.12602 13.2541 2 14.3734 2 15.5134C2 16.6534 2.12602 17.7727 2.27882 18.865C2.51295 20.5387 3.95328 21.8499 5.70604 21.9275C6.42013 21.9591 7.26041 21.9834 8 22"></path>
        <path stroke-linejoin="round" stroke-linecap="round" stroke-width="1.5" stroke="#141B34" d="M6 9V6.5C6 4.01472 8.01472 2 10.5 2C12.9853 2 15 4.01472 15 6.5V9"></path>
        <path fill="#141B34" d="M21.2046 15.1045L20.6242 15.6956V15.6956L21.2046 15.1045ZM21.4196 16.4767C21.7461 16.7972 22.2706 16.7924 22.5911 16.466C22.9116 16.1395 22.9068 15.615 22.5804 15.2945L21.4196 16.4767ZM18.0228 15.1045L17.4424 14.5134V14.5134L18.0228 15.1045ZM18.2379 18.0387C18.5643 18.3593 19.0888 18.3545 19.4094 18.028C19.7299 17.7016 19.7251 17.1771 19.3987 16.8565L18.2379 18.0387ZM14.2603 20.7619C13.7039 21.3082 12.7957 21.3082 12.2394 20.7619L11.0786 21.9441C12.2794 23.1232 14.2202 23.1232 15.4211 21.9441L14.2603 20.7619ZM12.2394 20.7619C11.6914 20.2239 11.6914 19.358 12.2394 18.82L11.0786 17.6378C9.86927 18.8252 9.86927 20.7567 11.0786 21.9441L12.2394 20.7619ZM12.2394 18.82C12.7957 18.2737 13.7039 18.2737 14.2603 18.82L15.4211 17.6378C14.2202 16.4587 12.2794 16.4587 11.0786 17.6378L12.2394 18.82ZM14.2603 18.82C14.8082 19.358 14.8082 20.2239 14.2603 20.7619L15.4211 21.9441C16.6304 20.7567 16.6304 18.8252 15.4211 17.6378L14.2603 18.82ZM20.6242 15.6956L21.4196 16.4767L22.5804 15.2945L21.785 14.5134L20.6242 15.6956ZM15.4211 18.82L17.8078 16.4767L16.647 15.2944L14.2603 17.6377L15.4211 18.82ZM17.8078 16.4767L18.6032 15.6956L17.4424 14.5134L16.647 15.2945L17.8078 16.4767ZM16.647 16.4767L18.2379 18.0387L19.3987 16.8565L17.8078 15.2945L16.647 16.4767ZM21.785 14.5134C21.4266 14.1616 21.0998 13.8383 20.7993 13.6131C20.4791 13.3732 20.096 13.1716 19.6137 13.1716V14.8284C19.6145 14.8284 19.619 14.8273 19.6395 14.8357C19.6663 14.8466 19.7183 14.8735 19.806 14.9391C19.9969 15.0822 20.2326 15.3112 20.6242 15.6956L21.785 14.5134ZM18.6032 15.6956C18.9948 15.3112 19.2305 15.0822 19.4215 14.9391C19.5091 14.8735 19.5611 14.8466 19.5879 14.8357C19.6084 14.8273 19.6129 14.8284 19.6137 14.8284V13.1716C19.1314 13.1716 18.7483 13.3732 18.4281 13.6131C18.1276 13.8383 17.8008 14.1616 17.4424 14.5134L18.6032 15.6956Z"></path>
      </svg>
      <input placeholder="Password" title="Inpit title" name="input-name" type="password" class="input_field" id="password_field">
    </div>
    <button title="Sign In" type="submit" class="sign-in_btn">
      <span>Sign In</span>
    </button>

    <div class="separator">
      <hr class="line">
      <span>Or</span>
      <hr class="line">
    </div>
    <button title="Sign In" type="submit" class="sign-in_ggl">
      <svg height="18" width="18" viewBox="0 0 32 32" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <path d="M44.5 20H24v8.5h11.8C34.7 33.9 30.1 37 24 37c-7.2 0-13-5.8-13-13s5.8-13 13-13c3.1 0 5.9 1.1 8.1 2.9l6.4-6.4C34.6 4.1 29.6 2 24 2 11.8 2 2 11.8 2 24s9.8 22 22 22c11 0 21-8 21-22 0-1.3-.2-2.7-.5-4z" id="A"></path>
        </defs>
        <clipPath id="B">

        </clipPath>
        <g transform="matrix(.727273 0 0 .727273 -.954545 -1.45455)">
          <path fill="#fbbc05" clip-path="url(#B)" d="M0 37V11l17 13z"></path>
          <path fill="#ea4335" clip-path="url(#B)" d="M0 11l17 13 7-6.1L48 14V0H0z"></path>
          <path fill="#34a853" clip-path="url(#B)" d="M0 37l30-23 7.9 1L48 0v48H0z"></path>
          <path fill="#4285f4" clip-path="url(#B)" d="M48 48L17 24l-4-3 35-10z"></path>
        </g>
      </svg>
      <span>Sign In with Google</span>
    </button>
    <button title="Sign In" type="submit" class="sign-in_apl">
      <svg preserveAspectRatio="xMidYMid" version="1.1" viewBox="0 0 256 315" height="20px" width="16px" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns="http://www.w3.org/2000/svg">
        <g>
          <path fill="#ffffff" d="M213.803394,167.030943 C214.2452,214.609646 255.542482,230.442639 256,230.644727 C255.650812,231.761357 249.401383,253.208293 234.24263,275.361446 C221.138555,294.513969 207.538253,313.596333 186.113759,313.991545 C165.062051,314.379442 158.292752,301.507828 134.22469,301.507828 C110.163898,301.507828 102.642899,313.596301 82.7151126,314.379442 C62.0350407,315.16201 46.2873831,293.668525 33.0744079,274.586162 C6.07529317,235.552544 -14.5576169,164.286328 13.147166,116.18047 C26.9103111,92.2909053 51.5060917,77.1630356 78.2026125,76.7751096 C98.5099145,76.3877456 117.677594,90.4371851 130.091705,90.4371851 C142.497945,90.4371851 165.790755,73.5415029 190.277627,76.0228474 C200.528668,76.4495055 229.303509,80.1636878 247.780625,107.209389 C246.291825,108.132333 213.44635,127.253405 213.803394,167.030988 M174.239142,50.1987033 C185.218331,36.9088319 192.607958,18.4081019 190.591988,0 C174.766312,0.636050225 155.629514,10.5457909 144.278109,23.8283506 C134.10507,35.5906758 125.195775,54.4170275 127.599657,72.4607932 C145.239231,73.8255433 163.259413,63.4970262 174.239142,50.1987249"></path>
        </g>
      </svg>
      <span>Sign In with Apple</span>
    </button>
    <p class="note">Terms of use &amp; Conditions</p>
  </form>
</template>
```

</details>

<a id="example-14"></a>

<details>
<summary>subscribe email</summary>

```html
<style scoped>
  .card {
    width: 240px;
    height: 254px;
    padding: 0 15px;
    text-align: center;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-direction: column;
    gap: 12px;
    background: #fff;
    border-radius: 20px;
  }

  .card > * {
    margin: 0;
  }

  .card__title {
    font-size: 23px;
    font-weight: 900;
    color: #333;
  }

  .card__content {
    font-size: 13px;
    line-height: 18px;
    color: #333;
  }

  .card__form {
    display: flex;
    flex-direction: column;
    gap: 10px;
  }

  .card__form input {
    margin-top: 10px;
    outline: 0;
    background: rgb(255, 255, 255);
    box-shadow: transparent 0px 0px 0px 1px inset;
    padding: 0.6em;
    border-radius: 14px;
    border: 1px solid #333;
    color: black;
  }

  .card__form button {
    border: 0;
    background: #111;
    color: #fff;
    padding: 0.68em;
    border-radius: 14px;
    font-weight: bold;
  }

  .sign-up:hover {
    opacity: 0.8;
  }
</style>

<template>
  <div class="card">
      <span class="card__title">Subscribe</span>
      <p class="card__content">Get fresh web design resources delivered straight to your inbox every week.
      </p>
      <div class="card__form">
          <input placeholder="Your Email" type="text">
          <button class="sign-up"> Sign up</button>
      </div>
  </div>
</template>
```

</details>
