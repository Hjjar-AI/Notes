---
title: UI Templates - Backgrounds
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 15:22:07Z
---

# UI Templates - Backgrounds

7 complete examples. Use the index to jump to a design, then expand its source. Each example retains its code and comments.

## Example index

| Example | Example | Example |
|---|---|---|
| [dotted canva](#example-1) | [flashing symboles](#example-2) | [lined notebook paper](#example-3) |
| [lined paper](#example-4) | [matrix-like](#example-5) | [night crescent](#example-6) |
| [radar](#example-7) |  |  |

## Complete examples

<a id="example-1"></a>

<details>
<summary>dotted canva</summary>

```html
<style scoped>
  .container {
    width: 100%;
    height: 100%;
    /* Add your background pattern here */
    background-color: #313131;
    background-image: radial-gradient(rgba(255, 255, 255, 0.171) 2px, transparent 0);
    background-size: 30px 30px;
    background-position: -5px -5px
  }
</style>

<template>
  <div class="container"></div>
</template>
```

</details>

<a id="example-2"></a>

<details>
<summary>flashing symboles</summary>

```html
<style scoped>
  .jp-matrix {
    background-color: #05050a;
    width: 100%;
    height: 100%;
    overflow: hidden;
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(40px, 1fr));
    grid-auto-rows: 40px;
    min-width: 1920px;
    min-height: 1080px;
    font-size: 32px;
    color: rgba(0, 150, 255, 0.4);
    font-family: "Courier New", Courier, monospace;
    justify-content: center;
    align-content: center;
  }

  .jp-matrix > span {
    text-align: center;
    text-shadow: 0 0 5px rgba(0, 150, 255, 0.5);
    user-select: none;
    transition:
      color 0.5s,
      text-shadow 0.5s;
    line-height: 1;
  }

  .jp-matrix > span:nth-child(19n + 2) {
    animation: smooth-pulse 3.5s ease-in-out infinite 0.2s;
  }

  .jp-matrix > span:nth-child(29n + 1) {
    animation: smooth-pulse 4.1s ease-in-out infinite 0.7s;
  }

  .jp-matrix > span:nth-child(11n) {
    color: rgba(100, 200, 255, 0.7);
    animation: smooth-pulse 2.9s ease-in-out infinite 1.1s;
  }

  .jp-matrix > span:nth-child(37n + 10) {
    animation: smooth-pulse 5.3s ease-in-out infinite 1.5s;
  }

  .jp-matrix > span:nth-child(41n + 1) {
    animation: smooth-pulse 3.9s ease-in-out infinite 0.4s;
  }

  .jp-matrix > span:nth-child(17n + 9) {
    animation: smooth-pulse 2.8s ease-in-out infinite 0.9s;
  }

  .jp-matrix > span:nth-child(23n + 18) {
    animation: smooth-pulse 4.3s ease-in-out infinite 1.3s;
  }

  .jp-matrix > span:nth-child(31n + 4) {
    animation: smooth-pulse 5.6s ease-in-out infinite 0.1s;
  }

  .jp-matrix > span:nth-child(43n + 20) {
    animation: smooth-pulse 3.6s ease-in-out infinite 1.8s;
  }

  .jp-matrix > span:nth-child(13n + 6) {
    animation: smooth-pulse 3.2s ease-in-out infinite 1.2s;
  }

  .jp-matrix > span:nth-child(53n + 5) {
    animation: smooth-pulse 4.9s ease-in-out infinite 0.5s;
  }

  .jp-matrix > span:nth-child(47n + 15) {
    animation: smooth-pulse 5.9s ease-in-out infinite 1s;
  }

  @keyframes smooth-pulse {
    0%,
    100% {
      color: rgba(0, 150, 255, 0.4);
      text-shadow: 0 0 5px rgba(0, 150, 255, 0.5);
    }

    30% {
      color: rgba(100, 200, 255, 1);
      text-shadow:
        0 0 10px rgba(100, 200, 255, 1),
        0 0 15px rgba(100, 200, 255, 1);
    }

    50% {
      color: rgba(255, 105, 180, 1);
      text-shadow:
        0 0 10px rgba(255, 105, 180, 1),
        0 0 15px rgba(255, 105, 180, 1);
    }

    70% {
      color: #ffffff;
      text-shadow:
        0 0 10px #fff,
        0 0 15px #fff,
        0 0 20px #fff;
    }
  }
</style>

<template>
  <div class="jp-matrix">
    <span>+</span><span>−</span><span>×</span><span>÷</span><span>=</span
    ><span>≠</span><span>≈</span><span>∞</span><span>√</span><span>∑</span
    ><span>∏</span><span>∫</span><span>∂</span><span>∆</span><span>π</span
    ><span>θ</span><span>λ</span><span>μ</span><span>σ</span><span>ω</span
    ><span>α</span><span>β</span><span>γ</span><span>δ</span><span>ε</span
    ><span>ζ</span><span>η</span><span>ι</span><span>κ</span><span>ν</span
    ><span>ξ</span><span>ρ</span><span>τ</span><span>φ</span><span>χ</span
    ><span>ψ</span><span>∈</span><span>∉</span><span>∩</span><span>∪</span
    ><span>⊂</span><span>⊃</span><span>⊆</span><span>⊇</span><span>∧</span
    ><span>∨</span><span>¬</span><span>⇒</span><span>⇔</span><span>∀</span
    ><span>∃</span><span>ℕ</span><span>ℤ</span><span>ℚ</span><span>ℝ</span
    ><span>ℂ</span><span>|</span><span>∥</span><span>∠</span><span>⊥</span
    ><span>≅</span><span>∝</span><span>∴</span><span>∵</span><span>⊕</span
    ><span>⊗</span><span>⊥</span><span>⊢</span><span>⊨</span><span>∇</span
    ><span>+</span><span>−</span><span>×</span><span>÷</span><span>=</span
    ><span>≠</span><span>≈</span><span>∞</span><span>√</span><span>∑</span
    ><span>∏</span><span>∫</span><span>∂</span><span>∆</span><span>π</span
    ><span>θ</span><span>λ</span><span>μ</span><span>σ</span><span>ω</span
    ><span>α</span><span>β</span><span>γ</span><span>δ</span><span>ε</span
    ><span>ζ</span><span>η</span><span>ι</span><span>κ</span><span>ν</span
    ><span>ξ</span><span>ρ</span><span>τ</span><span>φ</span><span>χ</span
    ><span>ψ</span><span>∈</span><span>∉</span><span>∩</span><span>∪</span
    ><span>⊂</span><span>⊃</span><span>⊆</span><span>⊇</span><span>∧</span>
    <span>∨</span><span>¬</span><span>⇒</span><span>⇔</span><span>∀</span
    ><span>∃</span><span>ℕ</span><span>ℤ</span><span>ℚ</span><span>ℝ</span
    ><span>ℂ</span><span>|</span><span>∥</span><span>∠</span><span>⊥</span
    ><span>≅</span><span>∝</span><span>∴</span><span>∵</span><span>⊕</span
    ><span>⊗</span><span>⊥</span><span>⊢</span><span>⊨</span><span>∇</span>

    <span>+</span><span>−</span><span>×</span><span>÷</span><span>=</span
    ><span>≠</span><span>≈</span><span>∞</span><span>√</span><span>∑</span
    ><span>∏</span><span>∫</span><span>∂</span><span>∆</span><span>π</span
    ><span>θ</span><span>λ</span><span>μ</span><span>σ</span><span>ω</span
    ><span>α</span><span>β</span><span>γ</span><span>δ</span><span>ε</span
    ><span>ζ</span><span>η</span><span>ι</span><span>κ</span><span>ν</span
    ><span>ξ</span><span>ρ</span><span>τ</span><span>φ</span><span>χ</span
    ><span>ψ</span><span>∈</span><span>∉</span><span>∩</span><span>∪</span
    ><span>⊂</span><span>⊃</span><span>⊆</span><span>⊇</span><span>∧</span
    ><span>∨</span><span>¬</span><span>⇒</span><span>⇔</span><span>∀</span
    ><span>∃</span><span>ℕ</span><span>ℤ</span><span>ℚ</span><span>ℝ</span
    ><span>ℂ</span><span>|</span><span>∥</span><span>∠</span><span>⊥</span
    ><span>≅</span><span>∝</span><span>∴</span><span>∵</span><span>⊕</span
    ><span>⊗</span><span>⊥</span><span>⊢</span><span>⊨</span><span>∇</span
    ><span>+</span><span>−</span><span>×</span><span>÷</span><span>=</span
    ><span>≠</span><span>≈</span><span>∞</span><span>√</span><span>∑</span
    ><span>∏</span><span>∫</span><span>∂</span><span>∆</span><span>π</span
    ><span>θ</span><span>λ</span><span>μ</span><span>σ</span><span>ω</span
    ><span>α</span><span>β</span><span>γ</span><span>δ</span><span>ε</span
    ><span>ζ</span><span>η</span><span>ι</span><span>κ</span><span>ν</span
    ><span>ξ</span><span>ρ</span><span>τ</span><span>φ</span><span>χ</span
    ><span>ψ</span><span>∈</span><span>∉</span><span>∩</span><span>∪</span
    ><span>⊂</span><span>⊃</span><span>⊆</span><span>⊇</span><span>∧</span
    ><span>∨</span><span>¬</span><span>⇒</span><span>⇔</span><span>∀</span
    ><span>∃</span><span>ℕ</span><span>ℤ</span><span>ℚ</span><span>ℝ</span
    ><span>ℂ</span><span>|</span><span>∥</span><span>∠</span><span>⊥</span
    ><span>≅</span><span>∝</span><span>∴</span><span>∵</span><span>⊕</span
    ><span>⊗</span><span>⊥</span><span>⊢</span><span>⊨</span><span>∇</span>

    <span>+</span><span>−</span><span>×</span><span>÷</span><span>=</span
    ><span>≠</span><span>≈</span><span>∞</span><span>√</span><span>∑</span
    ><span>∏</span><span>∫</span><span>∂</span><span>∆</span><span>π</span
    ><span>θ</span><span>λ</span><span>μ</span><span>σ</span><span>ω</span
    ><span>α</span><span>β</span><span>γ</span><span>δ</span><span>ε</span
    ><span>ζ</span><span>η</span><span>ι</span><span>κ</span><span>ν</span
    ><span>ξ</span><span>ρ</span><span>τ</span><span>φ</span><span>χ</span
    ><span>ψ</span><span>∈</span><span>∉</span><span>∩</span><span>∪</span
    ><span>⊂</span><span>⊃</span><span>⊆</span><span>⊇</span><span>∧</span
    ><span>∨</span><span>¬</span><span>⇒</span><span>⇔</span><span>∀</span
    ><span>∃</span><span>ℕ</span><span>ℤ</span><span>ℚ</span><span>ℝ</span
    ><span>ℂ</span><span>|</span><span>∥</span><span>∠</span><span>⊥</span
    ><span>≅</span><span>∝</span><span>∴</span><span>∵</span><span>⊕</span
    ><span>⊗</span><span>⊥</span><span>⊢</span><span>⊨</span><span>∇</span
    ><span>+</span><span>−</span><span>×</span><span>÷</span><span>=</span
    ><span>≠</span><span>≈</span><span>∞</span><span>√</span><span>∑</span
    ><span>∏</span><span>∫</span><span>∂</span><span>∆</span><span>π</span
    ><span>θ</span><span>λ</span><span>μ</span><span>σ</span><span>ω</span
    ><span>α</span><span>β</span><span>γ</span><span>δ</span><span>ε</span
    ><span>ζ</span><span>η</span><span>ι</span><span>κ</span><span>ν</span
    ><span>ξ</span><span>ρ</span><span>τ</span><span>φ</span><span>χ</span
    ><span>ψ</span><span>∈</span><span>∉</span><span>∩</span><span>∪</span
    ><span>⊂</span><span>⊃</span><span>⊆</span><span>⊇</span><span>∧</span
    ><span>∨</span><span>¬</span><span>⇒</span><span>⇔</span><span>∀</span
    ><span>∃</span><span>ℕ</span><span>ℤ</span><span>ℚ</span><span>ℝ</span
    ><span>ℂ</span><span>|</span><span>∥</span><span>∠</span><span>⊥</span
    ><span>≅</span><span>∝</span><span>∴</span><span>∵</span><span>⊕</span
    ><span>⊗</span><span>⊥</span><span>⊢</span><span>⊨</span><span>∇</span>

    <span>+</span><span>−</span><span>×</span><span>÷</span><span>=</span
    ><span>≠</span><span>≈</span><span>∞</span><span>√</span><span>∑</span
    ><span>∏</span><span>∫</span><span>∂</span><span>∆</span><span>π</span
    ><span>θ</span><span>λ</span><span>μ</span><span>σ</span><span>ω</span
    ><span>α</span><span>β</span><span>γ</span><span>δ</span><span>ε</span
    ><span>ζ</span><span>η</span><span>ι</span><span>κ</span><span>ν</span
    ><span>ξ</span><span>ρ</span><span>τ</span><span>φ</span><span>χ</span
    ><span>ψ</span><span>∈</span><span>∉</span><span>∩</span><span>∪</span
    ><span>⊂</span><span>⊃</span><span>⊆</span><span>⊇</span><span>∧</span
    ><span>∨</span><span>¬</span><span>⇒</span><span>⇔</span><span>∀</span
    ><span>∃</span><span>ℕ</span><span>ℤ</span><span>ℚ</span><span>ℝ</span
    ><span>ℂ</span><span>|</span><span>∥</span><span>∠</span><span>⊥</span
    ><span>≅</span><span>∝</span><span>∴</span><span>∵</span><span>⊕</span
    ><span>⊗</span><span>⊥</span><span>⊢</span><span>⊨</span><span>∇</span
    ><span>+</span><span>−</span><span>×</span><span>÷</span><span>=</span
    ><span>≠</span><span>≈</span><span>∞</span><span>√</span><span>∑</span
    ><span>∏</span><span>∫</span><span>∂</span><span>∆</span><span>π</span
    ><span>θ</span><span>λ</span><span>μ</span><span>σ</span><span>ω</span
    ><span>α</span><span>β</span><span>γ</span><span>δ</span><span>ε</span
    ><span>ζ</span><span>η</span><span>ι</span><span>κ</span><span>ν</span
    ><span>ξ</span><span>ρ</span><span>τ</span><span>φ</span><span>χ</span
    ><span>ψ</span><span>∈</span><span>∉</span><span>∩</span><span>∪</span
    ><span>⊂</span><span>⊃</span><span>⊆</span><span>⊇</span><span>∧</span
    ><span>∨</span><span>¬</span><span>⇒</span><span>⇔</span><span>∀</span
    ><span>∃</span><span>ℕ</span><span>ℤ</span><span>ℚ</span><span>ℝ</span
    ><span>ℂ</span><span>|</span><span>∥</span><span>∠</span><span>⊥</span
    ><span>≅</span><span>∝</span><span>∴</span><span>∵</span><span>⊕</span
    ><span>⊗</span><span>⊥</span><span>⊢</span><span>⊨</span><span>∇</span>

    <span>+</span><span>−</span><span>×</span><span>÷</span><span>=</span
    ><span>≠</span><span>≈</span><span>∞</span><span>√</span><span>∑</span
    ><span>∏</span><span>∫</span><span>∂</span><span>∆</span><span>π</span
    ><span>θ</span><span>λ</span><span>μ</span><span>σ</span><span>ω</span
    ><span>α</span><span>β</span><span>γ</span><span>δ</span><span>ε</span
    ><span>ζ</span><span>η</span><span>ι</span><span>κ</span><span>ν</span
    ><span>ξ</span><span>ρ</span><span>τ</span><span>φ</span><span>χ</span
    ><span>ψ</span><span>∈</span><span>∉</span><span>∩</span><span>∪</span
    ><span>⊂</span><span>⊃</span><span>⊆</span><span>⊇</span><span>∧</span
    ><span>∨</span><span>¬</span><span>⇒</span><span>⇔</span><span>∀</span
    ><span>∃</span><span>ℕ</span><span>ℤ</span><span>ℚ</span><span>ℝ</span
    ><span>ℂ</span><span>|</span><span>∥</span><span>∠</span><span>⊥</span
    ><span>≅</span><span>∝</span><span>∴</span><span>∵</span><span>⊕</span
    ><span>⊗</span><span>⊥</span><span>⊢</span><span>⊨</span><span>∇</span
    ><span>+</span><span>−</span><span>×</span><span>÷</span><span>=</span
    ><span>≠</span><span>≈</span><span>∞</span><span>√</span><span>∑</span
    ><span>∏</span><span>∫</span><span>∂</span><span>∆</span><span>π</span
    ><span>θ</span><span>λ</span><span>μ</span><span>σ</span><span>ω</span
    ><span>α</span><span>β</span><span>γ</span><span>δ</span><span>ε</span
    ><span>ζ</span><span>η</span><span>ι</span><span>κ</span><span>ν</span
    ><span>ξ</span><span>ρ</span><span>τ</span><span>φ</span><span>χ</span
    ><span>ψ</span><span>∈</span><span>∉</span><span>∩</span><span>∪</span
    ><span>⊂</span><span>⊃</span><span>⊆</span><span>⊇</span><span>∧</span
    ><span>∨</span><span>¬</span><span>⇒</span><span>⇔</span><span>∀</span
    ><span>∃</span><span>ℕ</span><span>ℤ</span><span>ℚ</span><span>ℝ</span
    ><span>ℂ</span><span>|</span><span>∥</span><span>∠</span><span>⊥</span
    ><span>≅</span><span>∝</span><span>∴</span><span>∵</span><span>⊕</span
    ><span>⊗</span><span>⊥</span><span>⊢</span><span>⊨</span><span>∇</span>

    <span>+</span><span>−</span><span>×</span><span>÷</span><span>=</span
    ><span>≠</span><span>≈</span><span>∞</span><span>√</span><span>∑</span
    ><span>∏</span><span>∫</span><span>∂</span><span>∆</span><span>π</span
    ><span>θ</span><span>λ</span><span>μ</span><span>σ</span><span>ω</span
    ><span>α</span><span>β</span><span>γ</span><span>δ</span><span>ε</span
    ><span>ζ</span><span>η</span><span>ι</span><span>κ</span><span>ν</span
    ><span>ξ</span><span>ρ</span><span>τ</span><span>φ</span><span>χ</span
    ><span>ψ</span><span>∈</span><span>∉</span><span>∩</span><span>∪</span
    ><span>⊂</span><span>⊃</span><span>⊆</span><span>⊇</span><span>∧</span
    ><span>∨</span><span>¬</span><span>⇒</span><span>⇔</span><span>∀</span
    ><span>∃</span><span>ℕ</span><span>ℤ</span><span>ℚ</span><span>ℝ</span
    ><span>ℂ</span><span>|</span><span>∥</span><span>∠</span><span>⊥</span
    ><span>≅</span><span>∝</span><span>∴</span><span>∵</span><span>⊕</span
    ><span>⊗</span><span>⊥</span><span>⊢</span><span>⊨</span><span>∇</span>

    <span>+</span><span>−</span><span>×</span><span>÷</span><span>=</span
    ><span>≠</span><span>≈</span><span>∞</span><span>√</span><span>∑</span
    ><span>∏</span><span>∫</span><span>∂</span><span>∆</span><span>π</span
    ><span>θ</span><span>λ</span><span>μ</span><span>σ</span><span>ω</span
    ><span>α</span><span>β</span><span>γ</span><span>δ</span><span>ε</span
    ><span>ζ</span><span>η</span><span>ι</span><span>κ</span><span>ν</span
    ><span>ξ</span><span>ρ</span><span>τ</span><span>φ</span><span>χ</span
    ><span>ψ</span><span>∈</span><span>∉</span><span>∩</span><span>∪</span
    ><span>⊂</span><span>⊃</span><span>⊆</span><span>⊇</span><span>∧</span
    ><span>∨</span><span>¬</span><span>⇒</span><span>⇔</span><span>∀</span
    ><span>∃</span><span>ℕ</span><span>ℤ</span><span>ℚ</span><span>ℝ</span
    ><span>ℂ</span><span>|</span><span>∥</span><span>∠</span><span>⊥</span
    ><span>≅</span><span>∝</span><span>∴</span><span>∵</span><span>⊕</span
    ><span>⊗</span><span>⊥</span><span>⊢</span><span>⊨</span><span>∇</span>

    <span>+</span><span>−</span><span>×</span><span>÷</span><span>=</span
    ><span>≠</span><span>≈</span><span>∞</span><span>√</span><span>∑</span
    ><span>∏</span><span>∫</span><span>∂</span><span>∆</span><span>π</span
    ><span>θ</span><span>λ</span><span>μ</span><span>σ</span><span>ω</span
    ><span>α</span><span>β</span><span>γ</span><span>δ</span><span>ε</span
    ><span>ζ</span><span>η</span><span>ι</span><span>κ</span><span>ν</span
    ><span>ξ</span><span>ρ</span><span>τ</span><span>φ</span><span>χ</span
    ><span>ψ</span><span>∈</span><span>∉</span><span>∩</span><span>∪</span
    ><span>⊂</span><span>⊃</span><span>⊆</span><span>⊇</span><span>∧</span
    ><span>∨</span><span>¬</span><span>⇒</span><span>⇔</span><span>∀</span
    ><span>∃</span><span>ℕ</span><span>ℤ</span><span>ℚ</span><span>ℝ</span
    ><span>ℂ</span><span>|</span><span>∥</span><span>∠</span><span>⊥</span
    ><span>≅</span><span>∝</span><span>∴</span><span>∵</span><span>⊕</span
    ><span>⊗</span><span>⊥</span><span>⊢</span><span>⊨</span><span>∇</span>

    <span>+</span><span>−</span><span>×</span><span>÷</span><span>=</span
    ><span>≠</span><span>≈</span><span>∞</span><span>√</span><span>∑</span
    ><span>∏</span><span>∫</span><span>∂</span><span>∆</span><span>π</span
    ><span>θ</span><span>λ</span><span>μ</span><span>σ</span><span>ω</span
    ><span>α</span><span>β</span><span>γ</span><span>δ</span><span>ε</span
    ><span>ζ</span><span>η</span><span>ι</span><span>κ</span><span>ν</span
    ><span>ξ</span><span>ρ</span><span>τ</span><span>φ</span><span>χ</span
    ><span>ψ</span><span>∈</span><span>∉</span><span>∩</span><span>∪</span
    ><span>⊂</span><span>⊃</span><span>⊆</span><span>⊇</span><span>∧</span
    ><span>∨</span><span>¬</span><span>⇒</span><span>⇔</span><span>∀</span
    ><span>∃</span><span>ℕ</span><span>ℤ</span><span>ℚ</span><span>ℝ</span
    ><span>ℂ</span><span>|</span><span>∥</span><span>∠</span><span>⊥</span
    ><span>≅</span><span>∝</span><span>∴</span><span>∵</span><span>⊕</span
    ><span>⊗</span><span>⊥</span><span>⊢</span><span>⊨</span><span>∇</span>

    <span>+</span><span>−</span><span>×</span><span>÷</span><span>=</span
    ><span>≠</span><span>≈</span><span>∞</span><span>√</span><span>∑</span
    ><span>∏</span><span>∫</span><span>∂</span><span>∆</span><span>π</span
    ><span>θ</span><span>λ</span><span>μ</span><span>σ</span><span>ω</span
    ><span>α</span><span>β</span><span>γ</span><span>δ</span><span>ε</span
    ><span>ζ</span><span>η</span><span>ι</span><span>κ</span><span>ν</span
    ><span>ξ</span><span>ρ</span><span>τ</span><span>φ</span><span>χ</span
    ><span>ψ</span><span>∈</span><span>∉</span><span>∩</span><span>∪</span
    ><span>⊂</span><span>⊃</span><span>⊆</span><span>⊇</span><span>∧</span
    ><span>∨</span><span>¬</span><span>⇒</span><span>⇔</span><span>∀</span
    ><span>∃</span><span>ℕ</span><span>ℤ</span><span>ℚ</span><span>ℝ</span
    ><span>ℂ</span><span>|</span><span>∥</span><span>∠</span><span>⊥</span
    ><span>≅</span><span>∝</span><span>∴</span><span>∵</span><span>⊕</span
    ><span>⊗</span><span>⊥</span><span>⊢</span><span>⊨</span><span>∇</span>

    <span>+</span><span>−</span><span>×</span><span>÷</span><span>=</span
    ><span>≠</span><span>≈</span><span>∞</span><span>√</span><span>∑</span
    ><span>∏</span><span>∫</span><span>∂</span><span>∆</span><span>π</span
    ><span>θ</span><span>λ</span><span>μ</span><span>σ</span><span>ω</span
    ><span>α</span><span>β</span><span>γ</span><span>δ</span><span>ε</span
    ><span>ζ</span><span>η</span><span>ι</span><span>κ</span><span>ν</span
    ><span>ξ</span><span>ρ</span><span>τ</span><span>φ</span><span>χ</span
    ><span>ψ</span><span>∈</span><span>∉</span><span>∩</span><span>∪</span
    ><span>⊂</span><span>⊃</span><span>⊆</span><span>⊇</span><span>∧</span
    ><span>∨</span><span>¬</span><span>⇒</span><span>⇔</span><span>∀</span
    ><span>∃</span><span>ℕ</span><span>ℤ</span><span>ℚ</span><span>ℝ</span
    ><span>ℂ</span><span>|</span><span>∥</span><span>∠</span><span>⊥</span
    ><span>≅</span><span>∝</span><span>∴</span><span>∵</span><span>⊕</span
    ><span>⊗</span><span>⊥</span><span>⊢</span><span>⊨</span><span>∇</span>

    <span>+</span><span>−</span><span>×</span><span>÷</span><span>=</span
    ><span>≠</span><span>≈</span><span>∞</span><span>√</span><span>∑</span
    ><span>∏</span><span>∫</span><span>∂</span><span>∆</span><span>π</span
    ><span>θ</span><span>λ</span><span>μ</span><span>σ</span><span>ω</span
    ><span>α</span><span>β</span><span>γ</span><span>δ</span><span>ε</span
    ><span>ζ</span><span>η</span><span>ι</span><span>κ</span><span>ν</span
    ><span>ξ</span><span>ρ</span><span>τ</span><span>φ</span><span>χ</span
    ><span>ψ</span><span>∈</span><span>∉</span><span>∩</span><span>∪</span
    ><span>⊂</span><span>⊃</span><span>⊆</span><span>⊇</span><span>∧</span
    ><span>∨</span><span>¬</span><span>⇒</span><span>⇔</span><span>∀</span
    ><span>∃</span><span>ℕ</span><span>ℤ</span><span>ℚ</span><span>ℝ</span
    ><span>ℂ</span><span>|</span><span>∥</span><span>∠</span><span>⊥</span
    ><span>≅</span><span>∝</span><span>∴</span><span>∵</span><span>⊕</span
    ><span>⊗</span><span>⊥</span><span>⊢</span><span>⊨</span><span>∇</span>

    <span>+</span><span>−</span><span>×</span><span>÷</span><span>=</span
    ><span>≠</span><span>≈</span><span>∞</span><span>√</span><span>∑</span
    ><span>∏</span><span>∫</span><span>∂</span><span>∆</span><span>π</span
    ><span>θ</span><span>λ</span><span>μ</span><span>σ</span><span>ω</span
    ><span>α</span><span>β</span><span>γ</span><span>δ</span><span>ε</span
    ><span>ζ</span><span>η</span><span>ι</span><span>κ</span><span>ν</span
    ><span>ξ</span><span>ρ</span><span>τ</span><span>φ</span><span>χ</span
    ><span>ψ</span><span>∈</span><span>∉</span><span>∩</span><span>∪</span
    ><span>⊂</span><span>⊃</span><span>⊆</span><span>⊇</span><span>∧</span
    ><span>∨</span><span>¬</span><span>⇒</span><span>⇔</span><span>∀</span
    ><span>∃</span><span>ℕ</span><span>ℤ</span><span>ℚ</span><span>ℝ</span
    ><span>ℂ</span><span>|</span><span>∥</span><span>∠</span><span>⊥</span
    ><span>≅</span><span>∝</span><span>∴</span><span>∵</span><span>⊕</span
    ><span>⊗</span><span>⊥</span><span>⊢</span><span>⊨</span><span>∇</span>
  </div>
</template>
```

</details>

<a id="example-3"></a>

<details>
<summary>lined notebook paper</summary>

```html
<style scoped>
  .container {
    width: 100%;
    height: 100%;
    background: linear-gradient(#3f87a6 10%, #ebf8e1a2 10%),
      linear-gradient(to right, #ebf8e100 10%, #c73030 10% 10.2%, #ebf8e100 10.5%);
    background-size: 100% 25px, 100% 100%;
    background-repeat: repeat, no-repeat;
    /* Add your background pattern here */
  }
</style>

<template>
  <div class="container"></div>
</template>
```

</details>

<a id="example-4"></a>

<details>
<summary>lined paper</summary>

```html
<style scoped>
  .container {
    width: 100%;
    height: 100%;
    background-image: repeating-linear-gradient(
      0deg,
      black,
      1px,
      white 1px,
      white
    );
    background-size: 100% 30px;
    background-color: white;
  }
</style>

<template>
  <div class="container"></div>
</template>
```

</details>

<a id="example-5"></a>

<details>
<summary>matrix-like</summary>

```html
<style scoped>
  .matrix-container {
    position: relative;
    width: 100%;
    height: 100%;
    background: #000;
    display: flex;
  }

  .matrix-pattern {
    position: relative;
    width: 1000px;
    height: 100%;
    flex-shrink: 0;
  }

  .matrix-column {
    position: absolute;
    top: -100%;
    width: 20px;
    height: 100%;
    font-size: 16px;
    line-height: 18px;
    font-weight: bold;
    animation: fall linear infinite;
    white-space: nowrap;
  }

  .matrix-column::before {
    content: "アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲンABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789";
    position: absolute;
    top: 0;
    left: 0;
    background: linear-gradient(
      to bottom,
      #ffffff 0%,
      #ffffff 5%,
      #00ff41 10%,
      #00ff41 20%,
      #00dd33 30%,
      #00bb22 40%,
      #009911 50%,
      #007700 60%,
      #005500 70%,
      #003300 80%,
      rgba(0, 255, 65, 0.5) 90%,
      transparent 100%
    );
    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
    writing-mode: vertical-lr;
    letter-spacing: 1px;
    text-rendering: optimizeLegibility;
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
  }

  .matrix-column:nth-child(1) {
    left: 0px;
    animation-delay: -2.5s;
    animation-duration: 3s;
  }
  .matrix-column:nth-child(2) {
    left: 25px;
    animation-delay: -3.2s;
    animation-duration: 4s;
  }
  .matrix-column:nth-child(3) {
    left: 50px;
    animation-delay: -1.8s;
    animation-duration: 2.5s;
  }
  .matrix-column:nth-child(4) {
    left: 75px;
    animation-delay: -2.9s;
    animation-duration: 3.5s;
  }
  .matrix-column:nth-child(5) {
    left: 100px;
    animation-delay: -1.5s;
    animation-duration: 3s;
  }
  .matrix-column:nth-child(6) {
    left: 125px;
    animation-delay: -3.8s;
    animation-duration: 4.5s;
  }
  .matrix-column:nth-child(7) {
    left: 150px;
    animation-delay: -2.1s;
    animation-duration: 2.8s;
  }
  .matrix-column:nth-child(8) {
    left: 175px;
    animation-delay: -2.7s;
    animation-duration: 3.2s;
  }
  .matrix-column:nth-child(9) {
    left: 200px;
    animation-delay: -3.4s;
    animation-duration: 3.8s;
  }
  .matrix-column:nth-child(10) {
    left: 225px;
    animation-delay: -1.9s;
    animation-duration: 2.7s;
  }
  .matrix-column:nth-child(11) {
    left: 250px;
    animation-delay: -3.6s;
    animation-duration: 4.2s;
  }
  .matrix-column:nth-child(12) {
    left: 275px;
    animation-delay: -2.3s;
    animation-duration: 3.1s;
  }
  .matrix-column:nth-child(13) {
    left: 300px;
    animation-delay: -3.1s;
    animation-duration: 3.6s;
  }
  .matrix-column:nth-child(14) {
    left: 325px;
    animation-delay: -2.6s;
    animation-duration: 2.9s;
  }
  .matrix-column:nth-child(15) {
    left: 350px;
    animation-delay: -3.7s;
    animation-duration: 4.1s;
  }
  .matrix-column:nth-child(16) {
    left: 375px;
    animation-delay: -2.8s;
    animation-duration: 3.3s;
  }
  .matrix-column:nth-child(17) {
    left: 400px;
    animation-delay: -3.3s;
    animation-duration: 3.7s;
  }
  .matrix-column:nth-child(18) {
    left: 425px;
    animation-delay: -2.2s;
    animation-duration: 2.6s;
  }
  .matrix-column:nth-child(19) {
    left: 450px;
    animation-delay: -3.9s;
    animation-duration: 4.3s;
  }
  .matrix-column:nth-child(20) {
    left: 475px;
    animation-delay: -2.4s;
    animation-duration: 3.4s;
  }
  .matrix-column:nth-child(21) {
    left: 500px;
    animation-delay: -1.7s;
    animation-duration: 2.4s;
  }
  .matrix-column:nth-child(22) {
    left: 525px;
    animation-delay: -3.5s;
    animation-duration: 3.9s;
  }
  .matrix-column:nth-child(23) {
    left: 550px;
    animation-delay: -2s;
    animation-duration: 3s;
  }
  .matrix-column:nth-child(24) {
    left: 575px;
    animation-delay: -4s;
    animation-duration: 4.4s;
  }
  .matrix-column:nth-child(25) {
    left: 600px;
    animation-delay: -1.6s;
    animation-duration: 2.3s;
  }
  .matrix-column:nth-child(26) {
    left: 625px;
    animation-delay: -3s;
    animation-duration: 3.5s;
  }
  .matrix-column:nth-child(27) {
    left: 650px;
    animation-delay: -3.8s;
    animation-duration: 4s;
  }
  .matrix-column:nth-child(28) {
    left: 675px;
    animation-delay: -2.5s;
    animation-duration: 2.8s;
  }
  .matrix-column:nth-child(29) {
    left: 700px;
    animation-delay: -3.2s;
    animation-duration: 3.6s;
  }
  .matrix-column:nth-child(30) {
    left: 725px;
    animation-delay: -2.7s;
    animation-duration: 3.2s;
  }
  .matrix-column:nth-child(31) {
    left: 750px;
    animation-delay: -1.8s;
    animation-duration: 2.7s;
  }
  .matrix-column:nth-child(32) {
    left: 775px;
    animation-delay: -3.6s;
    animation-duration: 4.1s;
  }
  .matrix-column:nth-child(33) {
    left: 800px;
    animation-delay: -2.1s;
    animation-duration: 3.1s;
  }
  .matrix-column:nth-child(34) {
    left: 825px;
    animation-delay: -3.4s;
    animation-duration: 3.7s;
  }
  .matrix-column:nth-child(35) {
    left: 850px;
    animation-delay: -2.8s;
    animation-duration: 2.9s;
  }
  .matrix-column:nth-child(36) {
    left: 875px;
    animation-delay: -3.7s;
    animation-duration: 4.2s;
  }
  .matrix-column:nth-child(37) {
    left: 900px;
    animation-delay: -2.3s;
    animation-duration: 3.3s;
  }
  .matrix-column:nth-child(38) {
    left: 925px;
    animation-delay: -1.9s;
    animation-duration: 2.5s;
  }
  .matrix-column:nth-child(39) {
    left: 950px;
    animation-delay: -3.5s;
    animation-duration: 3.8s;
  }
  .matrix-column:nth-child(40) {
    left: 975px;
    animation-delay: -2.6s;
    animation-duration: 3.4s;
  }

  .matrix-column:nth-child(odd)::before {
    content: "アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲン123456789";
  }

  .matrix-column:nth-child(even)::before {
    content: "ガギグゲゴザジズゼゾダヂヅデドバビブベボパピプペポヴァィゥェォャュョッABCDEFGHIJKLMNOPQRSTUVWXYZ";
  }

  .matrix-column:nth-child(3n)::before {
    content: "アカサタナハマヤラワイキシチニヒミリウクスツヌフムユルエケセテネヘメレオコソトノホモヨロヲン0987654321";
  }

  .matrix-column:nth-child(4n)::before {
    content: "ンヲロヨモホノトソコオレメヘネテセケエルユムフヌツスクウリミヒニチシキイワラヤマハナタサカア";
  }

  .matrix-column:nth-child(5n)::before {
    content: "ガザダバパギジヂビピグズヅブプゲゼデベペゴゾドボポヴァィゥェォャュョッ!@#$%^&*()_+-=[]{}|;:,.<>?";
  }

  @keyframes fall {
    0% {
      transform: translateY(-10%);
      opacity: 1;
    }
    100% {
      transform: translateY(200%);
      opacity: 0;
    }
  }

  @media (max-width: 768px) {
    .matrix-column {
      font-size: 14px;
      line-height: 16px;
      width: 18px;
    }
  }

  @media (max-width: 480px) {
    .matrix-column {
      font-size: 12px;
      line-height: 14px;
      width: 15px;
    }
  }
</style>

<template>
  <div class="matrix-container">
    <div class="matrix-pattern">
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
    </div>
    <div class="matrix-pattern">
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
    </div>
    <div class="matrix-pattern">
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
    </div>
    <div class="matrix-pattern">
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
    </div>
    <div class="matrix-pattern">
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
      <div class="matrix-column"></div>
    </div>
  </div>
</template>
```

</details>

<a id="example-6"></a>

<details>
<summary>night crescent</summary>

```html
<style scoped>
  .uiverse-midnight-sky {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    width: 100%;
    height: 100%;
    min-height: 500px;
    overflow: hidden;
    background-color: #050505;
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
  }

  /* Base Sky Layer */
  .uiverse-midnight-sky .sky-canvas {
    width: 100%;
    height: 100%;
    position: absolute;
    inset: 0;
    background: #050505;
  }

  /* Generic star layer style */
  .uiverse-midnight-sky .stars {
    position: absolute;
    inset: 0;
    background-repeat: repeat;
    pointer-events: none;
  }

  /* Layer 1: Small fast twinkling stars - High density */
  .uiverse-midnight-sky .stars-1 {
    background-image: radial-gradient(1px 1px at 10% 10%, #fff, transparent),
      radial-gradient(1px 1px at 30% 20%, #fff, transparent),
      radial-gradient(1px 1px at 50% 50%, #fff, transparent),
      radial-gradient(1px 1px at 70% 30%, #fff, transparent),
      radial-gradient(1px 1px at 90% 10%, #fff, transparent);
    background-size: 200px 200px;
    animation: twinkle 3s ease-in-out infinite;
  }

  /* Layer 2: Medium slower twinkling stars */
  .uiverse-midnight-sky .stars-2 {
    background-image: radial-gradient(1.5px 1.5px at 20% 40%, #fff, transparent),
      radial-gradient(1.5px 1.5px at 60% 85%, #fff, transparent),
      radial-gradient(1.5px 1.5px at 85% 65%, #fff, transparent);
    background-size: 300px 300px;
    animation: twinkle 5s ease-in-out infinite 1s;
  }

  /* Layer 3: Larger, very slow twinkling stars */
  .uiverse-midnight-sky .stars-3 {
    background-image: radial-gradient(2px 2px at 40% 70%, #fff, transparent),
      radial-gradient(2px 2px at 10% 80%, #fff, transparent),
      radial-gradient(2px 2px at 80% 40%, #fff, transparent);
    background-size: 400px 400px;
    animation: twinkle 7s ease-in-out infinite 2s;
  }

  /* Meteor / Shooting Star Layer */
  .uiverse-midnight-sky .meteor {
    position: absolute;
    width: 2px;
    height: 2px;
    background: #fff;
    border-radius: 50%;
    box-shadow: 0 0 10px 2px rgba(255, 255, 255, 0.5);
    opacity: 0;
    pointer-events: none;
  }

  /* Meteor Tail */
  .uiverse-midnight-sky .meteor::after {
    content: "";
    position: absolute;
    top: 50%;
    transform: translateY(-50%);
    width: 80px;
    height: 1px;
    background: linear-gradient(90deg, #fff, transparent);
  }

  /* Meteor Instances with staggered starts */
  .uiverse-midnight-sky .m1 {
    top: 10%;
    left: 110%;
    animation: shoot 8s linear infinite;
  }
  .uiverse-midnight-sky .m2 {
    top: 30%;
    left: 110%;
    animation: shoot 12s linear infinite 4s;
  }
  .uiverse-midnight-sky .m3 {
    top: 50%;
    left: 110%;
    animation: shoot 10s linear infinite 2s;
  }

  /* The Moon */
  .uiverse-midnight-sky .moon {
    position: absolute;
    top: 15%;
    right: 15%;
    width: 80px;
    height: 80px;
    border-radius: 50%;
    background: transparent;
    box-shadow: 15px 15px 0 0 #fdfbd3;
    filter: drop-shadow(0 0 15px rgba(253, 251, 211, 0.4));
    z-index: 10;
  }

  /* Twinkle Animation */
  @keyframes twinkle {
    0%,
    100% {
      opacity: 1;
    }
    50% {
      opacity: 0.2;
    }
  }

  /* Shooting Star Animation - Using % instead of vw/vh */
  @keyframes shoot {
    0% {
      transform: translateX(0) translateY(0) rotate(-35deg);
      opacity: 0;
    }
    5% {
      opacity: 1;
    }
    15% {
      transform: translateX(-1500px) translateY(1000px) rotate(-35deg);
      opacity: 0;
    }
    100% {
      transform: translateX(-1500px) translateY(1000px) rotate(-35deg);
      opacity: 0;
    }
  }
</style>

<template>
  <div class="uiverse-midnight-sky">
    <div class="sky-canvas">
      <div class="stars stars-1"></div>
      <div class="stars stars-2"></div>
      <div class="stars stars-3"></div>

      <div class="meteor m1"></div>
      <div class="meteor m2"></div>
      <div class="meteor m3"></div>

      <div class="moon"></div>
    </div>
  </div>
</template>
```

</details>

<a id="example-7"></a>

<details>
<summary>radar</summary>

```html
<style scoped>
  .radar-pattern {
    position: relative;
    width: 100%;
    height: 100%;
    background-color: #09090b; /* Deep zinc black */

    /* Base square grid */
    background-image: linear-gradient(
        rgba(139, 92, 246, 0.1) 0.1em,
        transparent 0.1em
      ),
      linear-gradient(90deg, rgba(139, 92, 246, 0.1) 0.1em, transparent 0.1em);
    background-size: 3em 3em;
    overflow: hidden;
  }

  /* Concentric Radar Rings */
  .radar-pattern::before {
    content: "";
    position: absolute;
    top: 50%;
    left: 50%;
    width: 150vw; /* Ensures rings cover the screen even if rotated */
    height: 150vh;
    transform: translate(-50%, -50%);
    background: repeating-radial-gradient(
      circle,
      transparent 0,
      transparent 2.9em,
      rgba(139, 92, 246, 0.2) 3em
    );
    z-index: 1;
  }

  /* The Sweeping Radar Beam */
  .radar-pattern::after {
    content: "";
    position: absolute;
    top: 50%;
    left: 50%;
    width: 40em;
    height: 40em;
    margin-top: -20em;
    margin-left: -20em;
    border-radius: 50%;
    /* Conic gradient creates the sweeping beam light */
    background: conic-gradient(
      from 0deg,
      transparent 75%,
      rgba(139, 92, 246, 0.5) 100%
    );
    animation: radar-spin 4s linear infinite;
    z-index: 2;
  }

  /* Glowing Center Dot */
  .radar-center {
    position: absolute;
    top: 50%;
    left: 50%;
    width: 1em;
    height: 1em;
    transform: translate(-50%, -50%);
    background-color: #a78bfa;
    border-radius: 50%;
    z-index: 3;
    animation: pulse-dot 2s ease-in-out infinite;
  }

  /* Animations */
  @keyframes radar-spin {
    from {
      transform: rotate(0deg);
    }
    to {
      transform: rotate(360deg);
    }
  }

  @keyframes pulse-dot {
    0%,
    100% {
      box-shadow: 0 0 0.8em 0.2em rgba(139, 92, 246, 0.6);
    }
    50% {
      box-shadow: 0 0 2em 0.5em rgba(139, 92, 246, 1);
    }
  }
</style>

<template>
  <div class="radar-pattern">
    <div class="radar-center"></div>
  </div>
</template>
```

</details>
