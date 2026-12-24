---
title: AI, Code Generation, and Certainty
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# AI, Code Generation, and Certainty

## Contents

- [1. What is Artificial Intelligence?](#note-section-1)
- [2. How AI Code Generation Works](#note-section-2)
- [3. The Attention Mechanism: The “Superpower” of Transformers](#note-section-3)
- [4. Why a Model Can Never Be 100% Certain](#note-section-4)
- [Wrapping Up](#note-section-5)


Welcome! This guide takes you on a journey from the basics of Artificial Intelligence through the inner workings of code‑generating models, and finally to the mathematical reason why no AI can ever be 100% sure of its next word. We’ll keep all the technical details but explain them in plain, friendly language – with lots of analogies and examples.

---

<a id="note-section-1"></a>

## 1. What is Artificial Intelligence?

**Artificial Intelligence (AI)** is about teaching computers to do things that normally require human intelligence. This includes:

- **Learning** from examples and experience
- **Reasoning** through problems
- **Understanding** language, images, or speech
- **Perceiving** the world and adapting
- **Creating** new content – like code, text, art, or music

### 1.1 The Big Branches of AI

| Branch | What it does | Everyday example |
|--------|--------------|------------------|
| **Machine Learning** | Learns patterns from data without being explicitly programmed. | Your email’s spam filter |
| **Deep Learning** | Uses layered neural networks to learn very complex patterns. | Face unlock on your phone |
| **Natural Language Processing (NLP)** | Helps machines understand and generate human language. | Chatbots, Google Translate |
| **Computer Vision** | Lets machines “see” and interpret images. | Self‑driving cars, medical scans |
| **Generative AI** | Creates brand‑new content by learning the style and structure of training data. | AI‑generated art, code assistants |

### 1.2 A Simple Analogy

Think of a traditional program like a recipe: every step is written down exactly. But an AI system is more like a chef who has watched thousands of cooking videos. The chef wasn’t given a rulebook; instead, by seeing many examples, they learned the patterns of good cooking. Similarly, AI models learn from millions of examples.

When it comes to code, an AI model studies millions of code files and learns the patterns of syntax, common algorithms, and even typical bugs.

---

<a id="note-section-2"></a>

## 2. How AI Code Generation Works

Code‑generating models (like DeepSeek, Codex, etc.) work on one simple idea: **predict the next token**. A *token* is a small chunk of text – it could be a word, a symbol, or even just a few characters. The model looks at everything that came before and guesses the most likely token to come next.

### 2.1 Autoregressive Prediction: One Token at a Time

The model doesn’t produce the entire answer at once. It works step by step, each time adding one new token to the sequence and using that as input for the next prediction.

**Example – completing a Python function:**
```
Input:  "def fibonacci(n):"
Step 1:  "def"               → predicts "fibonacci"
Step 2:  "def fibonacci"     → predicts "("
Step 3:  "def fibonacci("    → predicts "n"
Step 4:  "def fibonacci(n"   → predicts ")"
Step 5:  "def fibonacci(n)"  → predicts ":"
Step 6:  "def fibonacci(n):" → predicts a newline
Step 7:  "def fibonacci(n):\n" → predicts indentation
... and so on, until it predicts an end‑of‑sequence token.
```

This is like a super‑charged autocomplete that has read all of GitHub.

### 2.2 Training: Two Phases

#### Phase 1: Pre‑training (Learning from the Internet)
- **What it sees:** Billions of lines of public code from GitHub, Stack Overflow, and other sources.
- **Task:** Guess the next token given the previous ones.
- **Result:** The model learns the *statistical structure* of code – syntax, naming conventions, common patterns, and even common mistakes.
- After this phase, we have a **base model** that can autocomplete code but doesn’t necessarily follow instructions well.

#### Phase 2: Fine‑tuning (Learning to Be Helpful)
- **What it sees:** Carefully chosen examples of prompts and high‑quality code responses, often written or reviewed by humans.
- **Task:** Learn to follow instructions and produce helpful, safe, correct code.
- **Methods:**
  - **Supervised fine‑tuning:** Train on prompt‑response pairs.
  - **RLHF (Reinforcement Learning from Human Feedback):** Human raters rank model outputs, and the model is optimized to produce higher‑ranked responses.
- **Result:** A **chat/assistant model** that understands your requests and writes code accordingly.

### 2.3 What the Model “Sees”: Tokens and Embeddings

Computers don’t understand raw text. So the first step is to convert text into numbers.

#### Tokenization
The text is broken into **tokens**. In code, tokens often align with natural syntax elements:
```text
"def add(a, b):"
→ tokens: ["def", "add", "(", "a", ",", "b", ")", ":"]
```
Each token is then assigned a unique integer ID:
```text
["def", "add", "(", "a", ",", "b", ")", ":"]
→ [4299, 84, 334, 7, 323, 8, 2750, 26]
```

#### Embeddings
Each token ID is mapped to a **dense vector** of real numbers (usually 512 to 4096 dimensions). These vectors are learned during training and capture meaning. For example, the vector for `return` is closer to the vector for `yield` than to the vector for `print`. The model works with these continuous vectors, not with the raw text.

### 2.4 The Transformer Architecture

Modern code models are built on the **Transformer**, a neural network design introduced in 2017. It consists of many layers stacked on top of each other. Each layer has two main parts:

1. **Self‑Attention** – lets each token “look at” all other tokens and focus on what’s relevant.
2. **Feed‑Forward Network** – processes each token independently, adding non‑linear transformations.

```
Input tokens → [Embedding] → [Layer 1: Self‑Attention → Feed‑Forward] → ... → [Layer N] → Output probabilities
```

The number of layers and the size of the vectors determine the model’s “brain size.” A small 1.3B parameter model might have 24 layers and a hidden size of 2048; a large 67B model could have 60+ layers and a hidden size of 8192.

### 2.5 The Whole Pipeline in Action

When you ask the model to “Write a Python function to sort a list,” here’s what happens under the hood:

```python
# 1. Tokenize your prompt
tokens = tokenizer("Write a Python function to sort a list")
# → ["Write", "a", "Python", "function", "to", "sort", "a", "list"]

# 2. Convert tokens to embeddings
embeddings = embed(tokens)      # shape: (seq_len, hidden_dim)

# 3. Run through transformer layers
x = embeddings
for layer in transformer_layers:
    x = layer.self_attention(x)   # capture contextual relationships
    x = layer.feed_forward(x)     # transform features

# After the final layer, x contains rich contextual representations.

# 4. Project to vocabulary scores (logits)
logits = output_projection(x)    # shape: (seq_len, vocab_size)
# The logits at the last position indicate the model's raw preference for each possible next token.

# 5. Apply softmax to get probabilities
probs = softmax(logits[-1])      # a probability distribution over the whole vocabulary

# 6. Choose the next token (often the one with highest probability, or sample)
next_token_id = argmax(probs)
next_token = detokenizer(next_token_id)

# 7. Append next_token to the sequence and repeat until end‑of‑sequence.
```

### 2.6 Small vs. Large Models

| Aspect | Small model (e.g., 1.3B) | Large model (e.g., 30–70B) |
|--------|---------------------------|-----------------------------|
| **Parameters** | ~1.3 billion | 30–70 billion |
| **Context understanding** | Good for short snippets | Can handle larger projects |
| **Reasoning** | Mostly pattern matching | Some logical deduction |
| **Resource needs** | Can run on CPU with moderate RAM | Needs powerful GPUs or cloud |
| **Output quality** | Great for boilerplate, autocomplete | High‑quality, complex algorithms, debugging |

---

<a id="note-section-3"></a>

## 3. The Attention Mechanism: The “Superpower” of Transformers

Attention is the secret sauce that makes modern language models work so well. It answers the question: *When predicting the next token, which previous tokens should I focus on?*

### 3.1 The Problem

In a long code file, the token after a `return` statement depends on the function’s parameters – not on a comment 100 lines above. Attention lets each token directly “look at” every other token and decide how relevant each is.

### 3.2 Step‑by‑Step with an Example

Imagine the input:
```python
tokens = ["def", "add", "(", "a", ",", "b", ")", ":", "return"]
```
We want to predict the token after `return`. The model must figure out that `return` should relate to the function name `add` and the parameters `a` and `b`.

For every token, the model creates three special vectors by multiplying its embedding with three learned weight matrices:

- **Query (Q)** – “What am I looking for?”
- **Key (K)** – “What do I represent?”
- **Value (V)** – “What information do I carry?”

All vectors have the same dimension, say 64 for a single attention head.

#### Step 1: Compute Attention Scores

The score between token *i* (as a query) and token *j* (as a key) is just their dot product:
```
Score(q_i, k_j) = q_i · k_j
```
A high score means token *j* is very relevant to token *i*.

For the `return` token, the raw scores might look like:
```
Score(return → def)   = 0.68   (moderate – function context)
Score(return → add)   = 0.92   (high – function name)
Score(return → a)     = 0.71   (high – parameter to return)
Score(return → b)     = 0.67   (high – parameter to return)
Score(return → ,)     = 0.02   (low – just punctuation)
Score(return → ()     = 0.05   (low – syntax)
```

#### Step 2: Normalize with Softmax

The raw scores are turned into probabilities using the softmax function. We also scale the scores by the square root of the key dimension to prevent numbers from getting too large:
```
attention_weights = softmax(scores / sqrt(d_k))
```
For our example, the normalized weights might be:
```
[0.18, 0.25, 0.20, 0.19, 0.07, 0.08]
```
This means `return` pays 25% attention to `add`, 20% to `a`, 19% to `b`, and so on.

#### Step 3: Weighted Sum of Values

The output for the `return` token is the weighted sum of all Value vectors:
```
context_return = Σ attention_weight(j) * V_j
```
This new vector now contains a mixture of information: “The return should involve the function `add` and its parameters `a` and `b`.” The model can use this context to predict that the next token is probably `a`.

### 3.3 Multi‑Head Attention: Multiple Lenses

Instead of using just one set of Q/K/V, the Transformer uses **multiple attention heads** running in parallel. Each head learns to focus on different aspects:

- **Head 1:** Variable names and their relationships
- **Head 2:** Syntactic structure (indentation, colons, braces)
- **Head 3:** Function boundaries and scope
- **Head 4:** Arithmetic operators and types

The outputs of all heads are concatenated and projected back to the original dimension. This lets the model capture many different kinds of patterns at once – like having several specialists all looking at the same data.

### 3.4 A Minimal Implementation

Here’s a small Python implementation of scaled dot‑product attention (the core of attention):

```python
import numpy as np

def scaled_dot_product_attention(Q, K, V):
    """
    Q, K, V: matrices of shape (seq_len, d_k) or (batch, seq_len, d_k)
    Returns: attention output and attention weights.
    """
    d_k = K.shape[-1]
    # Step 1+2: Compute scaled dot-product scores
    scores = np.dot(Q, K.T) / np.sqrt(d_k)
    # Step 3: Apply softmax (with numerical stability)
    scores -= np.max(scores, axis=-1, keepdims=True)  # subtract max for stability
    exp_scores = np.exp(scores)
    attention_weights = exp_scores / np.sum(exp_scores, axis=-1, keepdims=True)
    # Step 4: Weighted sum of values
    output = np.dot(attention_weights, V)
    return output, attention_weights

# Simulate a sequence of 5 tokens with 4-dimensional embeddings
tokens = {
    "def": [0.1, 0.8, 0.0, 0.2],
    "add": [0.3, 0.5, 0.6, 0.2],
    "(":   [0.0, 0.1, 0.1, 0.9],
    "a":   [0.4, 0.4, 0.3, 0.2],
    ")":   [0.0, 0.1, 0.1, 0.8]
}
seq = np.array(list(tokens.values()))   # shape (5, 4)

# In self-attention, Q = K = V = the sequence itself
output, weights = scaled_dot_product_attention(seq, seq, seq)

print("Attention weights for token 'a' (index 3):", weights[3])
# Before training, weights are nearly uniform. After training, 'a' would attend strongly to relevant tokens.
```

### 3.5 The Full Transformer Layer

A single transformer block combines attention with a few extra tricks:

```python
def transformer_layer(x, multi_head_attention, feed_forward, norm):
    # 1. Self-attention with residual connection
    attn_out, _ = multi_head_attention(x, x, x)
    x = x + attn_out              # residual (skip) connection
    x = norm(x)                   # layer normalization

    # 2. Feed-forward network
    ff_out = feed_forward(x)     # usually two linear layers with GeLU activation
    x = x + ff_out               # another residual connection
    x = norm(x)                   # second normalization
    return x
```

**Residual connections** are like shortcuts: they let information flow through the network without being changed too much, which helps training and allows stacking many layers.

---

<a id="note-section-4"></a>

## 4. Why a Model Can Never Be 100% Certain

When a language model predicts the next token, it doesn’t just output one answer – it outputs a **probability distribution over every possible token** in its vocabulary. Even the most confident prediction never reaches exactly 100%. This is a direct consequence of the **softmax function** that converts raw model scores (logits) into probabilities.

### 4.1 The Softmax Formula

For token \( i \), its probability is calculated as:

\[
P(\text{token}_i) = \frac{e^{z_i}}{\sum_{j=1}^{V} e^{z_j}}
\]

where:
- \( z_i \) is the logit (raw score) for token \( i \),
- \( V \) is the vocabulary size (often 50,000 or more).

### 4.2 The Math: Why Exactly 1.0 Is Impossible

To get \( P(\text{token}_k) = 1.0 \), we would need:

\[
\frac{e^{z_k}}{\sum_{j} e^{z_j}} = 1
\]

This implies:

\[
e^{z_k} = \sum_{j} e^{z_j}
\]

which requires that:

\[
\sum_{j \neq k} e^{z_j} = 0
\]

But here’s the catch: \( e^{z_j} > 0 \) for **any real number** \( z_j \). Even if \( z_j = -10000 \), \( e^{-10000} \) is an incredibly tiny positive number, but it is **not zero**. So the sum of the exponentials for all other tokens is always greater than zero. Therefore, the denominator is always larger than the numerator, and the probability is always less than 1.

In short: **softmax guarantees every token gets at least a tiny sliver of probability.** So no token can ever grab all 100%.

### 4.3 A Concrete Numerical Example

Let’s push it to the extreme: one token has a massive logit, and all others are hugely negative:

```python
import math

logits = [50, -1000, -1000, -1000]   # token 0 dominates

exp_logits = [math.e**50, math.e**-1000, math.e**-1000, math.e**-1000]
# e^50 ≈ 5.18e21
# e^-1000 ≈ 0 (but still > 0)

numerator = exp_logits[0]      # 5.18e21
denominator = sum(exp_logits)  # 5.18e21 + 3 * (tiny positive)

prob = numerator / denominator
# = 0.999999999999999999999999999999999...
# Never exactly 1.0
```

Even with such an overwhelming advantage, the probability is just a hair below 1.0.

### 4.4 Practical Rounding and Display

In the real world, computers use floating‑point numbers with limited precision. When a probability gets extremely close to 1, the computer may **round** it to 1.0 for display purposes. But mathematically, the true value is still less than 1. If you could print out 100 decimal places, you’d see `0.999999999999999999999999999999999...`.

### 4.5 The Only Ways to See “100%”

There are three situations where something might *appear* to be 100% certain:

1. **Constrained decoding / post‑processing**  
   After the model produces its probabilities, an external rule can override them and force a particular token. For example:
   ```python
   output = model.predict(input)
   output["("] = 1.0   # artificially set – not a natural prediction
   ```
   This is like a teacher marking an answer correct regardless of what the model said – it’s not the model’s own confidence.

2. **Temperature = 0 (argmax sampling)**  
   Setting the sampling temperature to 0 makes the model always pick the token with the highest probability. That’s a *deterministic choice*, not a probability distribution. The underlying probabilities still sum to 1, and the chosen token’s probability is still less than 1.

3. **Only one valid option in the vocabulary**  
   If the training data is perfectly structured (e.g., there’s only ever one possible next token in a given context), the model might assign a probability so high that floating‑point rounding turns it into 1.0. But mathematically it’s still 0.999… because all other tokens still have a tiny, non‑zero probability.

### 4.6 Summary

- **Softmax guarantees every token receives a positive probability** because \( e^x > 0 \) for all real \( x \).
- Therefore, the most confident prediction can come *arbitrarily close* to 1.0, but can never equal 1.0 exactly.
- Any appearance of 100% certainty is due to rounding, constrained decoding, or deterministic selection – not the model’s natural output.

---

<a id="note-section-5"></a>

## Wrapping Up

We’ve covered a lot of ground, from the basics of AI to the mathematical guarantees of softmax. Here are the key takeaways:

- AI models are **statistical pattern recognizers** trained on massive datasets.
- The **Transformer architecture** with **self‑attention** lets them understand context and generate coherent code.
- **Probability distributions** are inherently fuzzy – no model can ever be absolutely certain about its next token.
