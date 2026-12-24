---
title: The Complete Vue.js SPA Development Guide
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# The Complete Vue.js SPA Development Guide

## Contents

- [Part 1: Understanding the Ecosystem](#note-section-1)
- [Part 2: Vue Router Setup](#note-section-2)
- [Part 3: Installation Methods](#note-section-3)
- [Part 4: Basic Vue Router Configuration](#note-section-4)
- [Part 5: Route Configuration Deep Dive](#note-section-5)
- [Part 6: Lazy Loading (Code Splitting)](#note-section-6)
- [Part 7: Navigation](#note-section-7)
- [Part 8: Route Guards (Authentication & Authorization)](#note-section-8)
- [Part 9: History Modes](#note-section-9)
- [Part 10: Advanced Topics](#note-section-10)
- [Part 11: Offline / No-npm Development](#note-section-11)
- [Part 12: Common Pitfalls and Solutions](#note-section-12)
- [Part 13: Production Best Practices Checklist](#note-section-13)
- [Part 14: Quick Reference — Commands & Snippets](#note-section-14)
- [Final Thoughts](#note-section-15)


This guide consolidates everything we've discussed—from setting up Vue Router to choosing the right build tools—into one comprehensive resource. Whether you're building a simple Single Page Application or a large-scale production app, this covers every detail you need.

---

<a id="note-section-1"></a>

## Part 1: Understanding the Ecosystem

Before diving into code, it's crucial to understand the layers of the Vue ecosystem and how they fit together.

### The Three Layers

| Layer | What It Does | Examples |
| :--- | :--- | :--- |
| **UI Library** | Renders your components and manages reactivity | Vue |
| **Build Tool** | Compiles, bundles, and optimizes your code | Vite, Webpack |
| **Meta-Framework** | Adds SSR, routing, and full-stack capabilities on top | Nuxt |

**Think of it this way:** Vue is the engine, the build tool is the chassis, and Nuxt is the complete luxury car built on top.

### Build Tools: Vite vs. Webpack

Both Vite and Webpack are build tools that transform your source code into browser-ready files. Their fundamental difference is *how* they work during development.

**Vite** uses native ES Modules (ESM) in modern browsers. It starts a development server instantly and only compiles files as the browser requests them—on-demand compilation. This is why cold starts are near-instant (< 1s) and Hot Module Replacement (HMR) is almost instantaneous (< 100ms).

**Webpack** uses a "bundle-first" approach. It must analyze, build, and bundle your entire application before the development server even starts. Startup time increases with project size, often taking 10-60 seconds for large projects.

| Feature | Vite | Webpack |
| :--- | :--- | :--- |
| Development Speed | Extremely fast (instant cold start) | Slower (scales with project size) |
| Configuration | Minimal, often zero-config | Highly complex |
| Satisfaction | 98% | 26% |
| Production Build | Uses Rollup | Mature, highly optimized |
| Default in Nuxt 3 | ✅ Yes | Optional |

**The verdict:** For most new projects, Vite is the clear winner. It's faster, simpler, and has become the industry standard. Frameworks like Nuxt, SvelteKit, and even Create React App (before being discontinued) have migrated to Vite.

### Nuxt: The Meta-Framework

Nuxt is a framework built **on top of Vue** that provides solutions to challenges a basic SPA faces:

- **Server-Side Rendering (SSR):** Renders HTML on the server and sends fully populated pages to the browser—critical for SEO and initial load performance.
- **File-Based Routing:** Create a `.vue` file in `pages/`, and it automatically becomes a route (`pages/about.vue` → `/about`).
- **Auto-imports:** Use components and Vue composables without explicit imports.
- **Nitro Server Engine:** Deploy to various platforms (Node.js, serverless, edge) with zero configuration.

Nuxt 3 uses **Vite as its default build tool**, giving you the best of both worlds.

### When to Choose What

| Project Type | Recommendation |
| :--- | :--- |
| Simple SPA, small/medium project | **Vite** — fast, minimal config |
| Complex SPA with many dependencies | **Vite** (or Webpack if you need legacy plugins) |
| SEO-critical application | **Nuxt** — SSR/SSG is essential |
| Full-stack application with API routes | **Nuxt** — Nitro handles server logic |
| Library/component development | **Vite** |

---

<a id="note-section-2"></a>

## Part 2: Vue Router Setup

Vue Router is the official routing library for Vue applications. **Vue does not include routing by default**—you must install it separately.

### Version Compatibility

This is critical:

| Vue Version | Vue Router Version |
| :--- | :--- |
| Vue 3 | `vue-router@4` |
| Vue 2 | `vue-router@3` |

**⚠️ Never install the wrong version—it will break your app**.

---

<a id="note-section-3"></a>

## Part 3: Installation Methods

### Method A: npm/Yarn/pnpm (Recommended for Production Apps)

```bash
# npm
npm install vue-router@4

# yarn
yarn add vue-router@4

# pnpm
pnpm add vue-router@4
```


### Method B: CDN (No npm Required)

For quick prototyping, learning, or adding Vue to existing pages, you can load Vue Router via CDN with no build tools required.

**Global Script (Simplest):**
```html
<script src="https://unpkg.com/vue@3/dist/vue.global.js"></script>
<script src="https://unpkg.com/vue-router@4/dist/vue-router.global.js"></script>
<script>
  const { createApp } = Vue;
  const { createRouter, createWebHistory } = VueRouter;
  // Your app code here
</script>
```

**ES Modules (Modern):**
```html
<script type="importmap">
{
  "imports": {
    "vue": "https://unpkg.com/vue@3/dist/vue.esm-browser.js",
    "vue-router": "https://unpkg.com/vue-router@4/dist/vue-router.esm-browser.js"
  }
}
</script>
<script type="module">
  import { createApp } from 'vue';
  import { createRouter, createWebHistory } from 'vue-router';
  // Your app code here
</script>
```

**🔒 Always pin your version** in CDN URLs (e.g., `@4.3.0` instead of `@4`) to avoid unexpected breaking changes.

### Method C: Offline / Self-Hosted

To host Vue Router offline, download the files and reference them locally.

**Step 1:** Download the files from unpkg:
- `https://unpkg.com/vue@3/dist/vue.global.prod.js`
- `https://unpkg.com/vue-router@4/dist/vue-router.global.prod.js`

**Step 2:** Place them in your project (e.g., `js/` folder):
```
your-project/
├── index.html
└── js/
    ├── vue.global.prod.js
    └── vue-router.global.prod.js
```

**Step 3:** Reference them locally:
```html
<script src="../../Design%20and%20Documents/Frontend/Vue/js/vue.global.prod.js"></script>
<script src="../../Design%20and%20Documents/Frontend/Vue/js/vue-router.global.prod.js"></script>
```

**⚠️ Order matters:** Load Vue **before** Vue Router.

---

<a id="note-section-4"></a>

## Part 4: Basic Vue Router Configuration

### Step 1: Create the Router Instance

Create `src/router/index.js` (or `src/router.js`):

```javascript
import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'

const routes = [
  {
    path: '/',
    name: 'home',
    component: HomeView
  },
  {
    path: '/about',
    name: 'about',
    // Route-level lazy loading
    component: () => import('../views/AboutView.vue')
  }
]

const router = createRouter({
  history: createWebHistory(), // Clean URLs without #
  routes
})

export default router
```


### Step 2: Register the Router

In `src/main.js`:

```javascript
import { createApp } from 'vue'
import App from './App.vue'
import router from './router'

const app = createApp(App)
app.use(router)
app.mount('#app')
```

### Step 3: Use RouterView and RouterLink

In `App.vue`:

```html
<template>
  <nav>
    <RouterLink to="/">Home</RouterLink>
    <RouterLink to="/about">About</RouterLink>
  </nav>
  <main>
    <RouterView /> <!-- Routes render here -->
  </main>
</template>
```

**🔑 The most common mistake:** Forgetting to include `<RouterView />` in your template. Without it, nothing renders.

---

<a id="note-section-5"></a>

## Part 5: Route Configuration Deep Dive

### Basic Routes

```javascript
const routes = [
  { path: '/', component: Home },
  { path: '/about', component: About }
]
```

### Named Routes

```javascript
const routes = [
  {
    path: '/user/:id',
    name: 'user',
    component: User
  }
]

// Navigation
router.push({ name: 'user', params: { id: 123 } })
```

### Dynamic Routes

```javascript
const routes = [
  // Match /user/1, /user/2, etc.
  { path: '/user/:id', component: User },
  
  // Match /user/1/profile, /user/2/profile
  { path: '/user/:id/profile', component: UserProfile },
  
  // Catch-all route (404)
  { path: '/:pathMatch(.*)*', component: NotFound }
]
```

### Nested Routes

For layouts with sub-navigation:

```javascript
const routes = [
  {
    path: '/settings',
    component: SettingsLayout,
    children: [
      { path: '', component: SettingsOverview },
      { path: 'profile', component: ProfileSettings },
      { path: 'account', component: AccountSettings }
    ]
  }
]
```

In `SettingsLayout.vue`:
```html
<template>
  <div>
    <nav>
      <RouterLink to="/settings">Overview</RouterLink>
      <RouterLink to="/settings/profile">Profile</RouterLink>
    </nav>
    <RouterView /> <!-- Child routes render here -->
  </div>
</template>
```

### Route Props

Pass route params as props to components:

```javascript
const routes = [
  {
    path: '/user/:id',
    component: User,
    props: true // Pass `id` as a prop
  }
]
```

```vue
<!-- User.vue -->
<script setup>
defineProps(['id']) // Access route param as a prop
</script>
```

---

<a id="note-section-6"></a>

## Part 6: Lazy Loading (Code Splitting)

**Always use lazy loading for all routes in production**. This splits your code into separate chunks that load only when the route is visited, significantly improving initial load time.

```javascript
// ✅ GOOD: Lazy loaded
const routes = [
  {
    path: '/about',
    component: () => import('../views/AboutView.vue')
  }
]

// ❌ BAD: Eagerly loaded (increases bundle size)
import AboutView from '../views/AboutView.vue'
const routes = [
  {
    path: '/about',
    component: AboutView
  }
]
```

**⚠️ Important:** Do not use Vue's async components as route components. Route components use dynamic imports, which are a different feature.

---

<a id="note-section-7"></a>

## Part 7: Navigation

### Programmatic Navigation

```javascript
// String path
router.push('/about')

// Object with path
router.push({ path: '/about' })

// Named route with params
router.push({ name: 'user', params: { id: 123 } })

// With query string
router.push({ path: '/search', query: { q: 'vue' } })

// Replace (no history entry)
router.replace('/about')

// Go back/forward
router.go(-1) // Back
router.go(1)  // Forward
```

### RouterLink Component

```html
<!-- Basic -->
<RouterLink to="/about">About</RouterLink>

<!-- Active class -->
<RouterLink to="/about" active-class="active">About</RouterLink>

<!-- Named route -->
<RouterLink :to="{ name: 'user', params: { id: 123 } }">User</RouterLink>

<!-- Replace -->
<RouterLink to="/about" replace>About</RouterLink>
```

---

<a id="note-section-8"></a>

## Part 8: Route Guards (Authentication & Authorization)

Route guards control access to routes. They are essential for authentication, permissions, and navigation flow control.

### Global Guards

**`beforeEach`** — Runs before every navigation:

```javascript
router.beforeEach((to, from, next) => {
  const isAuthenticated = localStorage.getItem('token')
  
  if (to.meta.requiresAuth && !isAuthenticated) {
    next({ name: 'login' })
  } else {
    next()
  }
})
```

**`afterEach`** — Runs after every navigation (no `next`):

```javascript
router.afterEach((to, from) => {
  // Analytics, page title, etc.
  document.title = to.meta.title || 'My App'
})
```

### Per-Route Guards

**`beforeEnter`** — Runs before entering a specific route:

```javascript
const routes = [
  {
    path: '/admin',
    component: Admin,
    beforeEnter: (to, from, next) => {
      if (isAdmin()) {
        next()
      } else {
        next({ name: 'home' })
      }
    }
  }
]
```

### In-Component Guards

```javascript
export default {
  beforeRouteEnter(to, from, next) {
    // Called before the component is created
    // ❌ No access to `this`
    next(vm => {
      // ✅ Access component instance via callback
    })
  },
  beforeRouteUpdate(to, from, next) {
    // Called when the route changes but the component is reused
    // ✅ Access to `this`
    this.fetchData(to.params.id)
    next()
  },
  beforeRouteLeave(to, from, next) {
    // Called before leaving the route
    if (this.hasUnsavedChanges) {
      if (confirm('You have unsaved changes. Leave?')) {
        next()
      } else {
        next(false)
      }
    } else {
      next()
    }
  }
}
```

### Best Practices for Guards

1. **Always `await` async operations** — otherwise navigation proceeds immediately
2. **Return values matter:** Return a route to redirect, `false` to cancel, `true`/`undefined` to proceed
3. **Handle all error cases** — uncaught errors can hang navigation
4. **Add timeouts** — slow APIs shouldn't block navigation indefinitely
5. **Use route `meta` fields** for access requirements
6. **Store sensitive auth checks server-side** — guards are for UI/UX only

### Avoiding Infinite Redirect Loops

```javascript
router.beforeEach((to, from, next) => {
  const isAuthenticated = localStorage.getItem('token')
  
  // ✅ GOOD: Check if already going to login
  if (!isAuthenticated && to.name !== 'login') {
    next({ name: 'login' })
  } 
  // ❌ BAD: This creates a loop
  else if (!isAuthenticated) {
    next({ name: 'login' }) // Infinite loop if login also requires auth
  }
  else {
    next()
  }
})
```

---

<a id="note-section-9"></a>

## Part 9: History Modes

Vue Router offers two history modes.

### Hash Mode (`createWebHashHistory`)

```
https://example.com/#/about
```

- **Pros:** No server configuration needed; works everywhere
- **Cons:** Ugly URLs with `#`; SEO unfriendly

```javascript
import { createRouter, createWebHashHistory } from 'vue-router'

const router = createRouter({
  history: createWebHashHistory(),
  routes
})
```

### HTML5 History Mode (`createWebHistory`)

```
https://example.com/about
```

- **Pros:** Clean, SEO-friendly URLs
- **Cons:** **Requires server configuration** — otherwise, direct访问 or refreshes return 404

```javascript
import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(),
  routes
})
```

**⚠️ CRITICAL:** With `createWebHistory`, you **must** configure your server to return `index.html` for all routes that don't match static files.

### Server Configuration Examples

**Nginx:**
```nginx
location / {
  try_files $uri $uri/ /index.html;
}
```


**Apache (.htaccess):**
```apache
<IfModule mod_rewrite.c>
  RewriteEngine On
  RewriteBase /
  RewriteRule ^index\.html$ - [L]
  RewriteCond %{REQUEST_FILENAME} !-f
  RewriteCond %{REQUEST_FILENAME} !-d
  RewriteRule . /index.html [L]
</IfModule>
```


**Node.js (Express):**
```javascript
const express = require('express')
const path = require('path')
const app = express()

app.use(express.static(path.join(__dirname, 'dist')))

app.get('*', (req, res) => {
  res.sendFile(path.join(__dirname, 'dist', 'index.html'))
})
```

---

<a id="note-section-10"></a>

## Part 10: Advanced Topics

### Route Meta Fields

Add custom data to routes for guards, page titles, etc.:

```javascript
const routes = [
  {
    path: '/admin',
    component: Admin,
    meta: { 
      requiresAuth: true,
      roles: ['admin'],
      title: 'Admin Dashboard'
    }
  }
]

router.beforeEach((to, from, next) => {
  if (to.meta.requiresAuth && !isAuthenticated()) {
    next({ name: 'login' })
  } else {
    next()
  }
})
```

### Scroll Behavior

Control scroll position on navigation:

```javascript
const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) {
      return savedPosition
    } else if (to.hash) {
      return { el: to.hash, behavior: 'smooth' }
    } else {
      return { top: 0 }
    }
  }
})
```

### Navigation Failures

Handle navigation errors:

```javascript
import { isNavigationFailure, NavigationFailureType } from 'vue-router'

router.push('/admin').catch(failure => {
  if (isNavigationFailure(failure, NavigationFailureType.redirected)) {
    // User was redirected
  } else if (isNavigationFailure(failure, NavigationFailureType.cancelled)) {
    // Navigation was cancelled
  } else {
    // Other error
  }
})
```

### Dynamic Route Addition

Add routes at runtime:

```javascript
router.addRoute({
  path: '/new',
  component: NewComponent
})

// Add nested route
router.addRoute('parent', {
  path: 'child',
  component: ChildComponent
})

// Remove route
router.removeRoute('routeName')
```

---

<a id="note-section-11"></a>

## Part 11: Offline / No-npm Development

You can develop Vue applications **without npm, Node.js, or any build tools**.

### Complete Offline HTML Example

Here's a fully working offline SPA using Vue Router:

```html
<!DOCTYPE html>
<html>
<head>
    <title>Offline Vue SPA</title>
</head>
<body>
    <div id="app">
        <nav>
            <RouterLink to="/">Home</RouterLink>
            <RouterLink to="/about">About</RouterLink>
            <RouterLink to="/user/123">User</RouterLink>
        </nav>
        <main>
            <RouterView />
        </main>
    </div>

    <!-- Load Vue (must be first) -->
    <script src="../../Design%20and%20Documents/Frontend/Vue/js/vue.global.prod.js"></script>
    <!-- Load Vue Router -->
    <script src="../../Design%20and%20Documents/Frontend/Vue/js/vue-router.global.prod.js"></script>

    <script>
        const { createApp } = Vue;
        const { createRouter, createWebHashHistory } = VueRouter;

        // Define components (inline templates)
        const Home = { template: '<h1>Home Page</h1>' };
        const About = { template: '<h1>About Us</h1>' };
        const User = {
            template: '<h1>User: {{ $route.params.id }}</h1>'
        };
        const NotFound = { template: '<h1>404 - Page Not Found</h1>' };

        // Define routes
        const routes = [
            { path: '/', component: Home },
            { path: '/about', component: About },
            { path: '/user/:id', component: User },
            { path: '/:pathMatch(.*)*', component: NotFound }
        ];

        // Create router
        const router = createRouter({
            history: createWebHashHistory(), // No server config needed
            routes
        });

        // Create and mount app
        const app = createApp({});
        app.use(router);
        app.mount('#app');
    </script>
</body>
</html>
```

**⚠️ Limitations of offline/CDN approach:**
- No `<script setup>` syntax (requires build step)
- No `.vue` single-file components (use inline templates or `<template>` tags)
- No TypeScript support out of the box
- No hot module replacement

---

<a id="note-section-12"></a>

## Part 12: Common Pitfalls and Solutions

### 1. ❌ "Router is not defined" Error
**Cause:** Vue Router script loaded before Vue, or wrong load order.
**Solution:** Load Vue first, then Vue Router.

### 2. ❌ Nothing Renders on Page
**Cause:** Missing `<RouterView />` in the template.
**Solution:** Add `<RouterView />` where you want route components to render.

### 3. ❌ 404 on Refresh (History Mode)
**Cause:** Server not configured to fallback to `index.html`.
**Solution:** Configure your server (see Part 9) or use Hash mode.

### 4. ❌ Infinite Redirect Loop
**Cause:** Guard logic redirecting to a route that also triggers the guard.
**Solution:** Check the target route name before redirecting.

### 5. ❌ Wrong Version Installed
**Cause:** Vue 2 with `vue-router@4` or Vue 3 with `vue-router@3`.
**Solution:** Match versions: Vue 3 → `vue-router@4`, Vue 2 → `vue-router@3`.

### 6. ❌ Component Not Updating with Params
**Cause:** Reusing the same component instance for `/user/1` and `/user/2`.
**Solution:** Watch `$route` or use `beforeRouteUpdate` guard.

```javascript
// Option 1: Watch $route
watch(() => route.params.id, (newId) => {
  fetchUser(newId)
})

// Option 2: Use beforeRouteUpdate
beforeRouteUpdate(to, from, next) {
  this.fetchUser(to.params.id)
  next()
}
```

### 7. ❌ Lazy Loading Not Working
**Cause:** Using static import instead of dynamic `() => import()`.
**Solution:** Use `() => import('../views/MyView.vue')`.

---

<a id="note-section-13"></a>

## Part 13: Production Best Practices Checklist

- [ ] **Use `createWebHistory`** for clean URLs (and configure server)
- [ ] **Lazy load all routes** with dynamic imports
- [ ] **Use production builds** (`.prod.js` files for CDN)
- [ ] **Pin dependency versions** in `package.json` or CDN URLs
- [ ] **Implement route guards** for authentication
- [ ] **Add a 404 catch-all route**
- [ ] **Set page titles** via route meta or `afterEach` guard
- [ ] **Configure scroll behavior** for better UX
- [ ] **Handle navigation failures** gracefully
- [ ] **Use named routes** for maintainability
- [ ] **Keep route definitions** in a separate file (not `main.js`)
- [ ] **Consider Nuxt** if you need SSR/SEO

---

<a id="note-section-14"></a>

## Part 14: Quick Reference — Commands & Snippets

| Task | Command/Snippet |
| :--- | :--- |
| Install Vue Router (npm) | `npm install vue-router@4` |
| Install Vue Router (yarn) | `yarn add vue-router@4` |
| Create router | `createRouter({ history: createWebHistory(), routes })` |
| Lazy load route | `component: () => import('./View.vue')` |
| Programmatic navigation | `router.push('/about')` |
| Named route navigation | `router.push({ name: 'user', params: { id: 1 } })` |
| Global guard | `router.beforeEach((to, from, next) => { ... })` |
| Route meta | `meta: { requiresAuth: true }` |
| Hash mode | `createWebHashHistory()` |
| History mode | `createWebHistory()` |

---

<a id="note-section-15"></a>

## Final Thoughts

Building a Vue.js SPA is straightforward with the right approach:

1. **Start simple** — Use Vite + Vue Router for most projects
2. **Go offline** — CDN/self-hosted works great for learning and small apps
3. **Scale up** — Nuxt is there when you need SSR, SEO, or full-stack capabilities
4. **Stay current** — Vite is the modern default; Webpack is legacy

The ecosystem is mature, well-documented, and designed to be approachable at every level. Whether you're building a weekend project or an enterprise application, Vue has you covered.

**Official Documentation:** https://router.vuejs.org/
