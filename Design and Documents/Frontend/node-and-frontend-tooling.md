# Node and frontend tooling

- [Install and manage Node](#install-and-manage-node)
- [package.json and lock files](#packagejson-and-lock-files)
- [npm, pnpm and yarn](#npm-pnpm-and-yarn)
- [Scaffold a Vue project with Vite](#scaffold-a-vue-project-with-vite)
- [Lint and format](#lint-and-format)
- [Test with Vitest](#test-with-vitest)
- [Build, preview and environment variables](#build-preview-and-environment-variables)
- [Keep dependencies healthy](#keep-dependencies-healthy)
- [Troubleshooting](#troubleshooting)

For Vue application design see the [Vue guides](Vue/README.md). For Node installation steps on Linux see [Node.js installation](../../Systems/Linux/Node.js%20Installation.md). A comparison of Vitest features is in [Vitest feature comparison](../../Software%20Design/References/Vitest%20-%20Feature%20Comparison.md).

## Install and manage Node

Use a current **LTS** release for applications. Odd-numbered releases are short-lived.

```bash
node --version
npm --version
```

Install with the distribution's package source documented in the Linux guide, or with a version manager such as `nvm` or `fnm` when you need several versions. Record the version your project needs so teammates and CI match:

- `"engines": { "node": ">=20" }` in `package.json`, and optionally a `.nvmrc` file containing the version.
- `actions/setup-node` in CI with the same version.

## package.json and lock files

```json
{
  "name": "my-app",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview",
    "test": "vitest run",
    "lint": "eslint ."
  },
  "engines": { "node": ">=20" }
}
```

| File | Commit it? | Notes |
| --- | --- | --- |
| `package.json` | Yes | Declares dependencies and scripts |
| `package-lock.json` / `pnpm-lock.yaml` / `yarn.lock` | Yes | Exact versions for reproducible installs |
| `node_modules/` | No | Regenerated from the lock file. Add it to `.gitignore`. |
| `.env` | No | Secrets. Commit a synthetic `.env.example`. |

Use **one** package manager per project. Mixing lock files causes version drift.

## npm, pnpm and yarn

| Goal | npm | pnpm |
| --- | --- | --- |
| Install from the lock file (use in CI) | `npm ci` | `pnpm install --frozen-lockfile` |
| Add a dependency | `npm install axios` | `pnpm add axios` |
| Add a development dependency | `npm install -D vitest` | `pnpm add -D vitest` |
| Remove | `npm uninstall axios` | `pnpm remove axios` |
| Run a script | `npm run build` | `pnpm run build` |
| Run a package binary | `npx vitest run` | `pnpm exec vitest run` |
| List direct dependencies | `npm ls --depth=0` | `pnpm list --depth 0` |
| Find outdated packages | `npm outdated` | `pnpm outdated` |
| Audit for known vulnerabilities | `npm audit` | `pnpm audit` |

`npm ci` deletes `node_modules` and installs exactly what the lock file says, which is what you want in CI and for deployment builds. `npm install` may update the lock file. pnpm stores packages once on disk and links them, which saves space and time across many projects.

## Scaffold a Vue project with Vite

```bash
npm create vite@latest my-app -- --template vue
cd my-app
npm install
npm run dev
```

The dev server prints a local address (Vite's default is port 5173). For a full Vue project with router and state management, `npm create vue@latest` offers an interactive setup. Check the generator's current prompts, since they change between releases. The template output is a starting point; review what it adds before you commit it.

## Lint and format

ESLint finds problems; Prettier formats. Keep them from fighting by letting Prettier own formatting.

```bash
npm install -D eslint prettier
npx eslint .
npx prettier --check .
npx prettier --write .
```

ESLint's configuration format has changed across major versions, so follow the documentation for the version you install. Add `lint` and `format` scripts to `package.json`, run them in CI, and configure format-on-save in the editor as described in [VS Code settings, tasks and launch](../../IDE/vscode-settings-tasks-and-launch.md).

## Test with Vitest

```bash
npm install -D vitest
```

```js
// src/add.js
export const add = (a, b) => a + b;

// src/add.test.js
import { test, expect } from "vitest";
import { add } from "./add.js";

test("add", () => {
  expect(add(2, 3)).toBe(5);
});
```

```bash
npx vitest run        # run once, as CI does
npx vitest            # watch mode during development
```

For components, add `@vue/test-utils` and `jsdom` (set `environment: "jsdom"` in the Vitest configuration). Test what users see and do, such as text rendered and events emitted, rather than internal component state.

## Build, preview and environment variables

```bash
npm run build         # writes static files to dist/
npm run preview       # serves dist/ locally to check the production build
```

- Vite exposes only variables prefixed `VITE_` to browser code, through `import.meta.env.VITE_API_URL`. **Anything exposed this way is visible to every visitor.** Never put a secret in a front-end variable; keep secrets on the server.
- Variables are read at **build** time, so a different API address means a different build, unless you load configuration at run time.
- Serve `dist/` from a web server and send unknown paths to `index.html` for client-side routing. See [Vue 3 - Building and Deploying a Site](Vue/Vue%203%20-%20Building%20and%20Deploying%20a%20Site.md) and [Nginx reverse proxy](../../Operations/Nginx/Nginx%20Reverse%20Proxy%20-%20Practical%20Guide.md).
- Right-to-left layouts, themes and accessibility are covered in [UI ownership, themes and RTL](UI%20Ownership%20Themes%20and%20RTL.md).

## Keep dependencies healthy

- Review `npm outdated` regularly and update in small batches, running the tests after each.
- Treat `npm audit` as a lead, not a verdict: check whether the vulnerable code path is used and whether it affects build tools only.
- Prefer fewer, well-maintained dependencies. Each one is code you run.
- Be cautious with install scripts from unknown packages and check names for typos, since look-alike package names are a known attack. `npm ci --ignore-scripts` disables lifecycle scripts when you do not need them, though a few packages require them to work.
- Automate update pull requests with Dependabot; see the example in the Android workflow kit's [snippets](../../Git/Workflows/Android/snippets/dependabot.example.yml).

## Troubleshooting

| Symptom | Cause and fix |
| --- | --- |
| `EACCES` writing global packages | Avoid `sudo npm install -g`. Use a version manager or set a user-level prefix. |
| `Unsupported engine` or syntax errors in a dependency | Node is too old for the package. Check `node --version` against `engines`. |
| Works locally, fails in CI | CI used `npm install` instead of `npm ci`, a different Node version, or a case-sensitive file system where your machine is not |
| `ERESOLVE` peer dependency errors | Two packages need incompatible versions. Upgrade or replace one before reaching for `--force` or `--legacy-peer-deps`. |
| Blank page after deployment | Wrong `base` path, or the server does not return `index.html` for client routes. Check the browser console and network tab. |
| `process is not defined` in browser code | Use `import.meta.env`, not `process.env`, in Vite projects |
| Stale behavior after changing configuration | Delete `node_modules/.vite` or restart the dev server |

[Frontend index](README.md)
