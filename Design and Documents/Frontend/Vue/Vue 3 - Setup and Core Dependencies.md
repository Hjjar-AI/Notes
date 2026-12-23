---
title: Vue 3 - Setup and Core Dependencies
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# Vue 3 - Setup and Core Dependencies

## Contents

- [🚀 Part 1: Prerequisites & Environment Check](#note-section-1)
- [🏗️ Part 2: Creating the Vue 3 Project](#note-section-2)
- [📦 Part 3: Installing the Core Dependencies](#note-section-3)
- [⚙️ Part 4: Detailed Step-by-Step Configuration](#note-section-4)
- [🚀 Part 5: Using Them in Your Project](#note-section-5)
- [💎 Part 6: Best Practices & Additional Important Details](#note-section-6)
- [🎯 Final Summary](#note-section-7)


Here’s a final, long, and comprehensive guide—in **English**—covering everything from project initialization to production-ready best practices for **Vue 3 + Pinia + Vue Router + Axios**, based on our entire conversation.

This is a **manual setup guide** (no CLI auto-includes) so you understand exactly *why* and *how* everything fits together.

---

<a id="note-section-1"></a>

## 🚀 Part 1: Prerequisites & Environment Check

Before you start, verify your development environment:

- **Node.js**: Version **18.3 or higher**. Check with `node -v`.
- **Package Manager**: This guide uses **pnpm** (faster, disk-space efficient, strict dependency handling). Equivalent `npm` commands are provided.
- **Terminal**: Basic familiarity with command-line operations.

---

<a id="note-section-2"></a>

## 🏗️ Part 2: Creating the Vue 3 Project

If you don't have a project yet, use Vite (the official Vue build tool).

**With pnpm (recommended):**
```bash
pnpm create vite my-vue3-app -- --template vue
```

**With npm:**
```bash
npm create vite@latest my-vue3-app -- --template vue
```

Navigate into the project folder and install the base dependencies:
```bash
cd my-vue3-app
pnpm install   # or npm install
```

---

<a id="note-section-3"></a>

## 📦 Part 3: Installing the Core Dependencies

Now, install **Vue Router**, **Pinia**, and **Axios**.

**With pnpm (default saves to dependencies):**
```bash
pnpm add vue-router pinia axios
```

**With npm:**
```bash
npm install vue-router pinia axios --save
```

> **Quick recap on `--save`**: In **pnpm**, `add` saves by default. In **npm v5+**, `install` also saves by default. So `--save` is completely **redundant** today and often shows a deprecation warning in pnpm. Use `-D` (or `--save-dev`) only for dev dependencies.

---

<a id="note-section-4"></a>

## ⚙️ Part 4: Detailed Step-by-Step Configuration

### 1. 🗃️ Configuring Pinia (State Management)

Pinia is the official Vue state management library for sharing data across components.

**Step 1.1: Create the Pinia instance**

Create a `stores` folder inside `src`, and add an `index.js` (or `index.ts`) file.

```javascript
// src/stores/index.js
import { createPinia } from 'pinia'

const pinia = createPinia()

export default pinia
```

**Step 1.2: Register Pinia in your Vue app**

Open `src/main.js` (or `main.ts`) and import the Pinia instance.

```javascript
// src/main.js
import { createApp } from 'vue'
import './style.css'
import App from './App.vue'

import pinia from './stores' // <-- Import

const app = createApp(App)

app.use(pinia) // <-- Use the plugin

app.mount('#app')
```

**Step 1.3: Create a sample Store (optional)**

Create `src/stores/counter.js` to test if everything works.

```javascript
// src/stores/counter.js
import { defineStore } from 'pinia'

export const useCounterStore = defineStore('counter', {
  state: () => ({
    count: 0
  }),
  getters: {
    doubleCount: (state) => state.count * 2,
  },
  actions: {
    increment() {
      this.count++
    },
  },
})
```

---

### 2. 🧭 Configuring Vue Router (Routing)

Vue Router is the official router for building Single Page Applications (SPAs).

**Step 2.1: Create the router configuration**

Create a `router` folder inside `src`, and add an `index.js` file.

```javascript
// src/router/index.js
import { createRouter, createWebHistory } from 'vue-router'

// Define your routes
const routes = [
  {
    path: '/',
    name: 'home',
    // Lazy-loading (code splitting) for better performance
    component: () => import('../views/HomeView.vue')
  },
  {
    path: '/about',
    name: 'about',
    component: () => import('../views/AboutView.vue')
  }
]

// Create the router instance
const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL), // Uses Vite's base URL
  routes
})

export default router
```

**Step 2.2: Register the Router in your app**

Update `src/main.js` again.

```javascript
// src/main.js
import { createApp } from 'vue'
import './style.css'
import App from './App.vue'

import pinia from './stores'
import router from './router' // <-- Import router

const app = createApp(App)

app.use(pinia)
app.use(router) // <-- Use the router plugin

app.mount('#app')
```

**Step 2.3: Place the Router View in your root component**

Open `src/App.vue` and add `<RouterView />` where you want your pages to render. Also add `<RouterLink>` for navigation.

```vue
<!-- src/App.vue -->
<template>
  <div>
    <nav>
      <RouterLink to="/">Home</RouterLink> |
      <RouterLink to="/about">About</RouterLink>
    </nav>
    <!-- This is where routed components render -->
    <RouterView />
  </div>
</template>
```

> **Note**: Don't forget to create the actual `views/HomeView.vue` and `views/AboutView.vue` files, otherwise the lazy imports will fail.

---

### 3. 🌐 Configuring Axios (HTTP Client)

Axios is a promise-based HTTP client. It's best practice to **encapsulate** it with interceptors for centralized configuration.

**Step 3.1: Create an Axios instance**

Create a `utils` (or `api`) folder inside `src`, and add a `request.js` file.

```javascript
// src/utils/request.js
import axios from 'axios'

// 1. Create an Axios instance with default configs
const instance = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '/api', // Read from .env files
  timeout: 10000, // 10 seconds timeout
  headers: {
    'Content-Type': 'application/json',
  },
})
```

**Step 3.2: Add a Request Interceptor**

Use this to add authentication tokens (e.g., JWT) to every outgoing request.

```javascript
// src/utils/request.js
// ...

// Request interceptor
instance.interceptors.request.use(
  (config) => {
    // Retrieve token from localStorage
    const token = localStorage.getItem('token')
    if (token) {
      // Attach token to the Authorization header
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    // Handle request setup errors
    return Promise.reject(error)
  }
)
```

**Step 3.3: Add a Response Interceptor**

Handle server responses, extract actual data, and manage global errors (like 401 Unauthorized).

```javascript
// src/utils/request.js
// ...

// Response interceptor
instance.interceptors.response.use(
  (response) => {
    // Assumption: Backend returns { code: 0, data: {...}, message: '' }
    if (response.data.code === 0) {
      // Return only the business data directly
      return response.data.data
    } else {
      // Handle business logic errors (e.g., show a toast notification)
      console.error('Business error:', response.data.message)
      return Promise.reject(response.data)
    }
  },
  (error) => {
    // Handle HTTP errors (network issues, 4xx, 5xx)
    if (error.response) {
      // The request was made and the server responded with a status code
      switch (error.response.status) {
        case 401:
          // Unauthorized - redirect to login
          // router.push('/login') 
          console.warn('Session expired, redirecting to login...')
          break
        case 404:
          console.error('Resource not found')
          break
        default:
          console.error('Request failed:', error.message)
      }
    } else {
      // The request was made but no response was received
      console.error('Network error or timeout:', error.message)
    }
    return Promise.reject(error)
  }
)
```

**Step 3.4: Export the configured Axios instance**

```javascript
// src/utils/request.js
// ...

export default instance
```

---

<a id="note-section-5"></a>

## 🚀 Part 5: Using Them in Your Project

### 1. Using Pinia in a Component

```vue
<template>
  <div>
    <p>Count: {{ counterStore.count }}</p>
    <p>Double: {{ counterStore.doubleCount }}</p>
    <button @click="counterStore.increment">+1</button>
  </div>
</template>

<script setup>
import { useCounterStore } from '@/stores/counter'

const counterStore = useCounterStore()
</script>
```

### 2. Using Axios to Call APIs

First, organize your API calls. Create a folder `src/api` and a file `user.js`.

```javascript
// src/api/user.js
import request from '@/utils/request'

export const login = (data) => {
  return request({
    url: '/auth/login',
    method: 'post',
    data
  })
}

export const getUserInfo = () => {
  return request({
    url: '/user/info',
    method: 'get'
  })
}
```

Now use it in a Vue component:

```vue
<template>
  <button @click="handleLogin" :disabled="loading">
    {{ loading ? 'Logging in...' : 'Login' }}
  </button>
</template>

<script setup>
import { ref } from 'vue'
import { login } from '@/api/user'

const loading = ref(false)

const handleLogin = async () => {
  loading.value = true
  try {
    const userData = await login({ username: 'admin', password: '123456' })
    console.log('Login success:', userData)
    // localStorage.setItem('token', userData.token)
  } catch (error) {
    console.error('Login failed:', error)
  } finally {
    loading.value = false
  }
}
</script>
```

---

<a id="note-section-6"></a>

## 💎 Part 6: Best Practices & Additional Important Details

*   **Environment Variables**:
    - Create `.env.development` and `.env.production` in your project root.
    - Define `VITE_API_BASE_URL=http://localhost:3000/api` (development) and `VITE_API_BASE_URL=https://api.prod.com` (production).
    - Access them in `request.js` via `import.meta.env.VITE_API_BASE_URL` (Vite uses `VITE_` prefix).

*   **Path Aliases** (to avoid `../../../` hell):
    - Configure `vite.config.js`:
    ```javascript
    import { defineConfig } from 'vite'
    import vue from '@vitejs/plugin-vue'
    import path from 'path'

    export default defineConfig({
      plugins: [vue()],
      resolve: {
        alias: {
          '@': path.resolve(__dirname, './src'),
        },
      },
    })
    ```
    - Now you can import like `import request from '@/utils/request'`.

*   **Pinia Persistence** (State persists after page refresh):
    - Install `pnpm add pinia-plugin-persistedstate`.
    - Add it to your Pinia instance in `src/stores/index.js`.
    - Add `persist: true` to your store definition.

*   **Axios Request Cancellation**:
    - For search boxes or autocomplete, use `AbortController` to cancel previous pending requests to avoid race conditions.
    ```javascript
    const controller = new AbortController();
    request.get('/search', { signal: controller.signal });
    // controller.abort(); // Cancel when needed
    ```

*   **Unified Error Handling with UI Libraries**:
    - In the Axios response interceptor, you can import a UI library like Element Plus or Vuetify to show global toast notifications (`ElMessage.error(error.message)`), so you don't have to write `try-catch` in every component.

*   **TypeScript Support**:
    - If using TypeScript (`.ts`), ensure you type the Axios responses.
    - Extend the `Axios` module or use generics when calling `request.get<T>()`.

*   **Composition API over Options API**:
    - This guide uses `<script setup>` (Composition API) as it is the modern standard. Pinia fully supports it with `useStore()` functions.

*   **Security**: Never hardcode secrets (like API keys) in the frontend. Use environment variables for public configuration only.

---

<a id="note-section-7"></a>

## 🎯 Final Summary

By following this exhaustive guide, you have:

1.  Created a Vite-powered Vue 3 project from scratch.
2.  Installed **Pinia** for state management, **Vue Router** for navigation, and **Axios** for HTTP requests.
3.  Manually configured each library with interceptors, lazy-loading, and proper encapsulation.
4.  Established a clean **directory structure** (`stores`, `router`, `utils`, `api`).
5.  Learned critical production-ready practices like environment variables, path aliases, and global error handling.

You now possess a rock-solid, enterprise-grade foundation for any Vue 3 application. Happy coding! 🚀
