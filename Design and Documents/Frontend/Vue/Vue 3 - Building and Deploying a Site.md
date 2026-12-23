---
title: Vue 3 - Building and Deploying a Site
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# Vue 3 - Building and Deploying a Site

This guide covers everything you need to build, optimize, and deploy a Vue 3 site. Follow it step by step, and you'll have a production-ready application with modern best practices.

---

## Table of Contents

1. [Prerequisites](#1-prerequisites)
2. [Project Setup](#2-project-setup)
3. [Project Structure Explained](#3-project-structure-explained)
4. [Installing Core Dependencies](#4-installing-core-dependencies)
5. [Vue Router Setup](#5-vue-router-setup)
6. [State Management with Pinia](#6-state-management-with-pinia)
7. [Styling Your Application](#7-styling-your-application)
8. [API Calls with Axios](#8-api-calls-with-axios)
9. [Building Your Components](#9-building-your-components)
10. [The Production Bundle Explained](#10-the-production-bundle-explained)
11. [Build Optimization](#11-build-optimization)
12. [Deployment](#12-deployment)
13. [Post-Deployment Checklist](#13-post-deployment-checklist)

---

## 1. Prerequisites

Before you begin, ensure you have:

- **Node.js** (version 18 or higher) — [Download here](https://nodejs.org/)
- **npm** (comes with Node.js) or **yarn** or **pnpm**
- A code editor — **VS Code** with the **Vue - Official** extension (disable Vetur if you have it)
- Basic knowledge of JavaScript, HTML, and CSS

To check your Node.js version:
```bash
node -v
```

---

## 2. Project Setup

Vue 3's official recommendation is to use **Vite** — a fast, modern build tool.

### Step 2.1: Create the project using the official scaffold

Run this command in your terminal:

```bash
npm create vue@latest
```

You'll be prompted with several questions:

| Prompt | Recommended Answer |
|--------|-------------------|
| Project name | `my-vue-app` (or your preferred name) |
| Select a framework | `Vue` |
| Select a variant | `JavaScript` or `TypeScript` (TypeScript recommended for larger projects) |
| Use rolldown-vite? | `No` (stick with the stable Rollup-based Vite) |

> **💡 Pro tip:** Choose **TypeScript** if you want better type safety and IDE support. Choose **JavaScript** if you're a beginner.

### Step 2.2: Navigate and install dependencies

```bash
cd my-vue-app
npm install
```

### Step 2.3: Start the development server

```bash
npm run dev
```

Your app will be available at **http://localhost:5173**. The development server features:
- **Hot Module Replacement (HMR)** — changes reflect instantly without page refresh
- **Fast startup** — Vite serves files natively via ES modules

### Step 2.4: Alternative — using a starter template

If you want a pre-configured setup with Pinia, Vue Router, and Tailwind, you can use a starter template like [vue3-ts-vite-starter-template](https://github.com/kouts/vue3-ts-vite-starter-template):

```bash
git clone https://github.com/kouts/vue3-ts-vite-starter-template.git
cd vue3-ts-vite-starter-template
pnpm install
pnpm run dev
```

---

## 3. Project Structure Explained

After creation, your project will look like this:

```
my-vue-app/
├── index.html
├── package.json
├── vite.config.js
├── public/
│   └── favicon.ico
└── src/
    ├── main.js
    ├── App.vue
    ├── components/
    │   └── HelloWorld.vue
    └── assets/
        ├── base.css
        ├── main.css
        └── logo.svg
```

| File/Folder | Purpose |
|-------------|---------|
| `index.html` | The entry point — Vite injects the built JavaScript and CSS here |
| `package.json` | Lists all dependencies and scripts |
| `vite.config.js` | Vite configuration file — where you customize builds, plugins, aliases, etc. |
| `public/` | Static assets that are copied as-is to the build output |
| `src/main.js` | The application entry point — where Vue is mounted |
| `src/App.vue` | The root component |
| `src/components/` | Reusable Vue components |
| `src/assets/` | Assets processed by Vite (CSS, images, fonts) |

---

## 4. Installing Core Dependencies

For a real-world application, you'll need these essential packages:

```bash
npm install vue-router@4 pinia axios
```

| Package | Purpose |
|---------|---------|
| `vue-router@4` | Client-side routing — multiple pages/views |
| `pinia` | State management — the official Vue 3 store |
| `axios` | HTTP client — making API calls |

### Development dependencies (optional but recommended):

```bash
npm install -D @types/node
```

This helps with TypeScript type definitions for Node.js in your `vite.config.js`.

---

## 5. Vue Router Setup

Vue Router enables navigation between different pages in your single-page application.

### Step 5.1: Create the router file

Create `src/router/index.js`:

```javascript
import { createRouter, createWebHistory } from 'vue-router'

// Define your routes
const routes = [
  {
    path: '/',
    name: 'home',
    component: () => import('@/views/HomeView.vue')  // Lazy loading!
  },
  {
    path: '/about',
    name: 'about',
    component: () => import('@/views/AboutView.vue')
  },
  // Catch-all 404 route
  {
    path: '/:pathMatch(.*)*',
    name: 'notfound',
    component: () => import('@/views/NotFoundView.vue')
  }
]

const router = createRouter({
  history: createWebHistory(),  // HTML5 History mode — clean URLs
  routes
})

export default router
```

> **⚠️ Important:** `createWebHistory()` uses HTML5 History mode. This gives clean URLs (no `#`), but **requires server configuration** for production. We'll cover this in the Deployment section.

### Step 5.2: Create your views

Create a `src/views/` folder with your page components:

**`src/views/HomeView.vue`:**
```vue
<template>
  <div class="home">
    <h1>Welcome Home</h1>
  </div>
</template>

<script setup>
// Component logic here
</script>
```

### Step 5.3: Register the router in `main.js`

```javascript
import { createApp } from 'vue'
import App from './App.vue'
import router from './router'

const app = createApp(App)
app.use(router)
app.mount('#app')
```

### Step 5.4: Add router view to `App.vue`

```vue
<template>
  <header>
    <nav>
      <router-link to="/">Home</router-link>
      <router-link to="/about">About</router-link>
    </nav>
  </header>
  <main>
    <router-view />
  </main>
</template>
```

---

## 6. State Management with Pinia

Pinia is Vue's official state management library — lightweight, intuitive, and TypeScript-friendly.

### Step 6.1: Create a store

Create `src/stores/counter.js` (or `counter.ts` for TypeScript):

```javascript
import { defineStore } from 'pinia'

export const useCounterStore = defineStore('counter', {
  state: () => ({
    count: 0,
    user: null
  }),
  getters: {
    doubleCount: (state) => state.count * 2
  },
  actions: {
    increment() {
      this.count++
    },
    async fetchUser(id) {
      const response = await fetch(`/api/users/${id}`)
      this.user = await response.json()
    }
  }
})
```

Pinia offers two patterns:
- **Option Store** (above) — uses `state`, `getters`, `actions`
- **Setup Store** — uses `ref`, `computed`, `function` (more like Composition API)

### Step 6.2: Register Pinia in `main.js`

```javascript
import { createApp } from 'vue'
import { createPinia } from 'pinia'
import App from './App.vue'
import router from './router'

const app = createApp(App)
app.use(createPinia())
app.use(router)
app.mount('#app')
```

### Step 6.3: Use the store in a component

```vue
<template>
  <div>
    <p>Count: {{ counter.count }}</p>
    <p>Double: {{ counter.doubleCount }}</p>
    <button @click="counter.increment()">+1</button>
  </div>
</template>

<script setup>
import { useCounterStore } from '@/stores/counter'

const counter = useCounterStore()
</script>
```

---

## 7. Styling Your Application

### Option 1: Plain CSS / SCSS

Vite supports CSS and SCSS out of the box. For SCSS:

```bash
npm install -D sass
```

Then use `<style lang="scss">` in your components.

### Option 2: Tailwind CSS (Recommended)

Tailwind CSS v4 integrates seamlessly with Vite.

**Step 1:** Install Tailwind and the Vite plugin:

```bash
npm install -D tailwindcss @tailwindcss/vite
```

**Step 2:** Add the plugin to `vite.config.js`:

```javascript
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import tailwindcss from '@tailwindcss/vite'

export default defineConfig({
  plugins: [
    vue(),
    tailwindcss(),
  ],
})
```

**Step 3:** Import Tailwind in your main CSS file (`src/assets/main.css`):

```css
@import "tailwindcss";
```

**Step 4:** Import the CSS in `main.js`:

```javascript
import './assets/main.css'
```

### Option 3: UI Frameworks

Popular choices:
- **Vuetify** — Material Design components
- **PrimeVue** — Rich component library
- **Element Plus** — Enterprise UI components
- **DaisyUI** — Tailwind CSS component library

---

## 8. API Calls with Axios

Vue doesn't include an HTTP client — Axios is the recommended choice.

### Step 8.1: Create an Axios instance

Create `src/utils/axios.js`:

```javascript
import axios from 'axios'

const apiClient = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'https://api.example.com',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// Request interceptor — add auth tokens
apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('authToken')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => Promise.reject(error)
)

// Response interceptor — handle errors globally
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Redirect to login
    }
    return Promise.reject(error)
  }
)

export default apiClient
```

### Step 8.2: Create a composable for data fetching

Create `src/composables/useFetch.js`:

```javascript
import { ref } from 'vue'
import apiClient from '@/utils/axios'

export function useFetch(url, options = {}) {
  const data = ref(null)
  const loading = ref(false)
  const error = ref(null)

  const fetchData = async () => {
    loading.value = true
    error.value = null
    try {
      const response = await apiClient(url, options)
      data.value = response.data
    } catch (err) {
      error.value = err.message
    } finally {
      loading.value = false
    }
  }

  return { data, loading, error, fetchData }
}
```

### Step 8.3: Use the composable in a component

```vue
<template>
  <div>
    <div v-if="loading">Loading...</div>
    <div v-else-if="error">Error: {{ error }}</div>
    <div v-else>
      <pre>{{ data }}</pre>
    </div>
  </div>
</template>

<script setup>
import { useFetch } from '@/composables/useFetch'
import { onMounted } from 'vue'

const { data, loading, error, fetchData } = useFetch('/users')

onMounted(() => {
  fetchData()
})
</script>
```

---

## 9. Building Your Components

### The Composition API (Recommended)

Vue 3's Composition API with `<script setup>` is the modern way to write components:

```vue
<template>
  <div class="product-card">
    <h2>{{ product.name }}</h2>
    <p>{{ product.price }}</p>
    <button @click="addToCart">Add to Cart</button>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useCartStore } from '@/stores/cart'

// Props
const props = defineProps({
  product: {
    type: Object,
    required: true
  }
})

// Emits
const emit = defineEmits(['purchased'])

// Reactive state
const quantity = ref(1)

// Computed
const totalPrice = computed(() => props.product.price * quantity.value)

// Store
const cartStore = useCartStore()

// Methods
const addToCart = () => {
  cartStore.addItem(props.product, quantity.value)
  emit('purchased', props.product.id)
}

// Lifecycle
onMounted(() => {
  console.log('Product mounted:', props.product.name)
})
</script>

<style scoped>
.product-card {
  border: 1px solid #ddd;
  padding: 1rem;
  border-radius: 8px;
}
</style>
```

### Component Naming Conventions

- **Components** — PascalCase (e.g., `ProductCard.vue`, `UserProfile.vue`)
- **Composables** — camelCase starting with `use` (e.g., `useFetch.js`, `useAuth.js`)
- **Stores** — camelCase (e.g., `cart.js`, `user.js`)

---

## 10. The Production Bundle Explained

When you run `npm run build`, Vite creates a `dist/` folder with optimized production files. Here's what's inside:

```
dist/
├── index.html
├── favicon.ico
└── assets/
    ├── index-D7j8k9l0.css
    ├── index-B3mN6xYz.js
    ├── vendor-D9fG2hJk.js
    ├── about-C4eF5gHi.js
    └── logo-A1b2Cd3E.svg
```

### What each file does:

| File | Description |
|------|-------------|
| `index.html` | Entry point — minimal HTML that loads the CSS and JS |
| `index-XXXXX.css` | All styles — minified and combined |
| `index-XXXXX.js` | Your main application code (App.vue, pages, logic) |
| `vendor-XXXXX.js` | Third-party libraries (Vue, Pinia, Router, Axios) — cached separately |
| `about-XXXXX.js` | Lazy-loaded page component (only loaded when visiting /about) |
| `logo-XXXXX.svg` | Optimized static assets with cache-busting hashes |

### Key transformations:

1. **Minification** — All whitespace, comments, and long variable names are removed
2. **Tree Shaking** — Unused code is eliminated
3. **Code Splitting** — Code is split into chunks; users only download what they need
4. **Asset Optimization** — Images and fonts are compressed
5. **Cache Busting** — Hashes in filenames (e.g., `D7j8k9l0`) ensure browsers load new versions when you deploy

> **No `.vue` files remain** — they're all compiled to plain JavaScript. **No `node_modules`** — only the code you actually use is included.

---

## 11. Build Optimization

### 11.1 Route Lazy Loading

**Always** use dynamic imports for routes:

```javascript
// ❌ Bad — loads everything upfront
import Home from '@/views/Home.vue'
import About from '@/views/About.vue'

// ✅ Good — loads only when needed
const routes = [
  { path: '/', component: () => import('@/views/Home.vue') },
  { path: '/about', component: () => import('@/views/About.vue') }
]
```

### 11.2 Manual Chunk Splitting

Configure `vite.config.js` to split third-party libraries into separate chunks for better caching:

```javascript
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  build: {
    rollupOptions: {
      output: {
        manualChunks: (id) => {
          if (id.includes('node_modules')) {
            if (id.includes('vue') || id.includes('@vue')) {
              return 'vue-vendor'
            }
            if (id.includes('element-plus')) {
              return 'ui-vendor'
            }
            if (id.includes('echarts')) {
              return 'charts-vendor'
            }
            return 'vendor'
          }
        }
      }
    }
  }
})
```

### 11.3 Visualize Your Bundle

Install the visualizer plugin to see what's taking up space:

```bash
npm install -D rollup-plugin-visualizer
```

Add to `vite.config.js`:

```javascript
import { visualizer } from 'rollup-plugin-visualizer'

export default defineConfig({
  plugins: [
    vue(),
    visualizer({
      open: true,
      gzipSize: true,
      brotliSize: true,
      filename: 'stats.html'
    })
  ]
})
```

Run `npm run build` — it will open an interactive treemap showing your bundle composition.

### 11.4 Compression

Use `vite-plugin-compression` to generate gzip or Brotli versions:

```bash
npm install -D vite-plugin-compression
```

```javascript
import compression from 'vite-plugin-compression'

export default defineConfig({
  plugins: [
    vue(),
    compression({
      algorithm: 'gzip',
      ext: '.gz'
    })
  ]
})
```

### 11.5 Additional Optimization Tips

- **Component lazy loading** — use `defineAsyncComponent()` for heavy components
- **Image optimization** — use `vite-plugin-imagemin`
- **PWA support** — use `vite-plugin-pwa` for offline caching
- **Prioritize large dependencies** — focus on Vue, UI libraries, and large images first

---

## 12. Deployment

### 12.1 Before You Build

**Step 1:** Configure the `base` path in `vite.config.js`:

```javascript
export default defineConfig({
  base: '/',  // For root domain deployment
  // base: '/my-app/',  // For subdirectory deployment
})
```

**Step 2:** Set up environment variables:

Create `.env.production`:
```
VITE_API_BASE_URL=https://api.yourdomain.com
```

> ⚠️ Only variables prefixed with `VITE_` are exposed to the browser.

**Step 3:** Build your application:

```bash
npm run build
```

This creates the `dist/` folder — the only thing you need to deploy.

---

### 12.2 Option 1: Vercel (Simplest)

[Vercel](https://vercel.com) auto-detects Vue/Vite projects.

1. Sign up with GitHub
2. Click **New Project** → Import your repository
3. Vercel auto-detects:
   - Framework Preset: `Vue`
   - Build Command: `npm run build`
   - Output Directory: `dist`
4. Click **Deploy** — done in seconds!

**For Vue Router history mode**, create `vercel.json` in your project root:

```json
{
  "rewrites": [
    { "source": "/(.*)", "destination": "/index.html" }
  ]
}
```

**Features:**
- Auto-deploys on every `git push`
- Preview URLs for every PR
- Free HTTPS and global CDN
- Custom domains supported

---

### 12.3 Option 2: Netlify

[Netlify](https://netlify.com) is equally simple.

1. Sign up and click **New site from Git**
2. Connect your repository
3. Build settings:
   - Build command: `npm run build`
   - Publish directory: `dist`
4. Click **Deploy site**

**For Vue Router history mode**, create a `_redirects` file in your `public/` folder:

```
/* /index.html 200
```

---

### 12.4 Option 3: Static Hosting (Any provider)

Upload the entire `dist/` folder to any static hosting service:
- **Cloudflare Pages** — excellent CDN
- **GitHub Pages** — free for public repos
- **AWS S3 + CloudFront** — enterprise-grade
- **Any traditional web host** — just upload via FTP

**⚠️ Critical for history mode:** Your server must be configured to serve `index.html` for all routes.

**Nginx configuration**:
```nginx
location / {
  try_files $uri $uri/ /index.html;
}
```

---

### 12.5 Environment Variables on Hosting Platforms

Both Vercel and Netlify let you set environment variables in their dashboards:

- **Netlify:** Site Settings → Environment Variables
- **Vercel:** Project Settings → Environment Variables

Add your `VITE_*` variables there. **Do not** commit `.env.local` — it's ignored during CI builds.

---

## 13. Post-Deployment Checklist

After deploying, verify these items:

- [ ] **Initial page loads** — no 404 errors for CSS/JS
- [ ] **Navigation works** — clicking links changes the URL and view
- [ ] **Page refreshes work** — refreshing `/about` doesn't 404 (history mode check)
- [ ] **API calls work** — check the Network tab for successful requests
- [ ] **Environment variables** are correctly injected (`import.meta.env.VITE_*`)
- [ ] **Mobile responsive** — test on different screen sizes
- [ ] **Performance** — run Lighthouse in Chrome DevTools

### Common Deployment Issues

| Issue | Solution |
|-------|----------|
| 404 on page refresh | Configure server rewrite rules for history mode |
| Broken CSS/JS paths | Check `base` in `vite.config.js` |
| API calls failing | Verify `VITE_API_BASE_URL` is set on the hosting platform |
| Environment variables undefined | Ensure they're prefixed with `VITE_` and set in the hosting dashboard |

---

## Quick Reference: All Commands

| Command | Purpose |
|---------|---------|
| `npm create vue@latest` | Create a new Vue 3 project |
| `npm install` | Install dependencies |
| `npm run dev` | Start development server (http://localhost:5173) |
| `npm run build` | Build for production — creates `dist/` folder |
| `npm run preview` | Preview the production build locally |

---

## Recommended Learning Resources

- [Official Vue 3 Guide](https://vuejs.org/guide/introduction.html) — start here
- [Vue Router Docs](https://router.vuejs.org/)
- [Pinia Docs](https://pinia.vuejs.org/)
- [Vite Guide](https://vitejs.dev/guide/)
- [Vue - Official VS Code extension](https://marketplace.visualstudio.com/items?itemName=Vue.volar)

---

You now have everything you need to build, optimize, and deploy a Vue 3 site from scratch. Start with `npm create vue@latest` and work through each section. Good luck, and happy coding! 🚀
