# VS Code GitHub Actions: workflow hints and option pickers

Created: 14 November 2026 · Environment: Linux, local VS Code · Extension: `github.vscode-github-actions` **0.32.3**

This guide records the workflow-description and local extension changes made for Aqaqeer, explains how they work, and provides maintenance and recovery instructions. The local editor improvement applies to workflow dispatches handled by this extension, including other repositories opened in the same extension host. Workflow descriptions remain repository-specific.

## Instance selection: main / Zee Code, Ay Code and other installations

On this workstation, desktop launchers identify the default installation as **Zee Code** and the isolated launcher as **Ay Code / S Code Ay**. The inspected `code-codex-ay` launcher explicitly sets `CODEX_HOME` and passes both `--user-data-dir` and `--extensions-dir`; it does not change `$HOME`. Never choose an extension directory from `$HOME` or a window nickname alone.

| Instance / inspection on 15 November 2026 | User-data directory | Extensions directory | GitHub Actions source before this follow-up |
| --- | --- | --- | --- |
| Main / Zee Code | `/home/mhmmd/.config/Code` (default local location; confirm the active launcher/profile) | `/home/mhmmd/.vscode/extensions` | 0.32.3 with the earlier described pickers |
| Ay Code / `ay` | `/home/mhmmd/.local/share/codex-vscode/ay/vscode` | `/home/mhmmd/.local/share/codex-vscode/ay/extensions` | Separate stock 0.32.3 bundles; the main customization was not present |
| Another isolated instance | Its launcher's `--user-data-dir` | Its launcher's `--extensions-dir` | Inspect that exact package and host; do not infer from the main or ay copies |
| Insiders, SSH, WSL, container or web host | Host/profile-specific | Host-specific extension location | Local package inspection does not prove what a remote/browser host loads |

Only `ay` was found beneath the inspected `~/.local/share/codex-vscode` instance root. This is not a claim that no other installation exists elsewhere. Use **Developer: Show Running Extensions** in the intended window and inspect its launcher/extension location to confirm the active host. A named VS Code profile can share extension files; a profile name alone does not prove physical isolation. Inspect extension registry metadata and resolved paths; refuse an accidental symlink/shared destination before changing files.

For any additional instance:

1. Establish the active executable, user-data path, extensions path and extension-host type. Treat `CODEX_HOME` as a clue about the coding-agent instance, not the GitHub Actions extension location.
2. Read that instance's GitHub Actions `package.json` (`version`, `main`, `browser`) and inspect the dispatch-input implementation. Prefer existing native support if it is sufficient.
3. Preserve its own original bytes and create a receipt bound to its resolved target paths/version. Compare the main customization for behavior; do not overwrite another instance with a full bundle copied from main or ay.
4. Prepare the smallest compatible input-UI replacement, syntax-check both applicable entry points, verify the inverse change and preserve the exact dispatch payload/endpoint/ref/credential code.
5. Apply only to the explicitly selected instance, reload that window, and inspect prompts without completing a real dispatch. Record source/hash checks separately from user UI acceptance.
6. After an extension update, rediscover the host/version and prepare a new receipt. Keep the earlier originals; a mismatch is a reason to inspect, not to force an old bundle over new bytes.

## Ay-specific input improvements — 15 November 2026

The ay update adds searchable choice/boolean pickers, exact-token descriptions, default-first markers, complete text/numeric hints, required/optional labels, input progress and an `ay` marker in the prompt title. Escape cancels the entire input sequence; focus loss alone does not dismiss it. Numeric fields reject nonnumeric/nonfinite values; workflow descriptions and server-side checks still own ranges and integer-only semantics. Optional typed pickers without a configured default have an explicit omission row. Dispatch values remain undecorated strings, including `false`; repository/ref selection, credentials and the dispatch API are unchanged. There is no added final confirmation screen.

Version-specific originals, prepared bundles, template, receipt and the guarded installer are retained at `/mnt/Common/IT Projects/Aqaqeer/local/verification/runs/current/vscode-workflow-hints-ay-0.32.3/`. The `install.py` modes are `verify`, `apply` and `restore`, and `--instance ay` is required. It verifies this instance's exact paths/version, refuses symlink targets or unknown installed bytes, and checks original/prepared hashes before any write. It also verifies that the separately recorded main bundles remain unchanged. The guide replacement is independently guarded against concurrent edits.

```bash
python3 '/mnt/Common/IT Projects/Aqaqeer/local/verification/runs/current/vscode-workflow-hints-ay-0.32.3/install.py' --instance ay --mode verify
```

Change the mode to `apply` or `restore` only for an intended installation/restoration of this exact retained ay version. This installer deliberately refuses other instance names; prepare a separately targeted receipt for another instance. A write interruption may leave only one bundle changed; both known original/prepared states remain recoverable from the retained originals. Never treat a partial install as verified.

After installation, run **Developer: Reload Window** in **Ay Code**, inspect the `ay`-marked prompts and cancel with Escape before the final answer unless a workflow dispatch is intended. JavaScript syntax/hash verification is distinct from UI acceptance. No workflow is dispatched to verify the customization. The sections below retain the earlier main-instance record and its separate evidence directory; they do not describe ay's original installation or its additional numeric/progress/omission features.

## Main/Zee parity update — 15 November 2026

The main/Zee 0.32.3 extension now has the same input improvements as Ay: described/searchable choices and booleans, defaults, full text/numeric hints, input progress, finite-number validation, optional no-default omission, focus-loss persistence and whole-sequence Escape cancellation. Its prompt title uses **`main/Zee`**, while Ay retains **`ay`**. The installed extensions remain independent; only the main input-collection block changed in this follow-up. Exact dispatch values, refs, credentials and dispatch endpoints remain unchanged, with no added final confirmation screen.

Main-specific originals, prepared bundles, the input template, receipt, guide copies and guarded installer are retained under `/mnt/Common/IT Projects/Aqaqeer/local/verification/runs/current/vscode-workflow-hints-main-0.32.3/`. These `.original` bundles restore the **previous main picker customization**, not the untouched stock extension; the older 14 November evidence still retains stock originals. The new installer requires `--instance main`, validates resolved main paths/version and known bytes, and checks that Ay's installed bundles are unchanged. Its modes are `verify`, `apply` and `restore`; restore changes only the target bundles and keeps the enhanced guide.

```bash
python3 '/mnt/Common/IT Projects/Aqaqeer/local/verification/runs/current/vscode-workflow-hints-main-0.32.3/install.py' --instance main --mode verify
```

After installation, run **Developer: Reload Window** in **Main/Zee Code**. Ay does not need reloading for this main-only update. Inspect the `main/Zee` marker to confirm which copy is active, and cancel with Escape before completing the input sequence unless dispatch is intended. Syntax/hash checks do not establish live picker or browser-host acceptance.

Ay's earlier receipt recorded the old main hashes as its unchanged-other-instance checkpoint. Preserve that receipt before refreshing its observation hashes after this explicitly authorized main upgrade; this lets its guarded verifier continue to protect the current main files without rewriting them. Each instance must retain its own originals and receipts. The earlier Ay and main records below describe their installation history; feature differences from the older main picker no longer apply to the upgraded main copy.

## What you now get

Choice and boolean inputs use a searchable picker instead of requiring you to remember and type an option. Each option has its own row and explanation. The configured default appears first and carries a `◆ Default` marker. The input title starts with a diamond; options start with a small square.

Illustrative choice picker:

```text
◆ flavor [required]
Select a value  ▪  Default: standard

▪ standard                         ◆ Default
  normal app

▪ demo
  local sample data

▪ both
  build each independently
```

Boolean inputs offer the exact values `true` and `false`, each with its explanation. Text and numeric inputs keep a text-entry box with the complete hint, required/optional marker, and default or format requirements. For example:

```text
◆ older_than_days [optional]  ▪  Integer from 1 to 365
▪ select releases older than this many days.  ▪  Default: 30
```

The line break above is illustrative; the actual text-entry hint wraps according to the available width. Its prompt does not preserve explicit newlines in the inspected VS Code renderer.

Pressing **Escape** at an input now cancels the whole dispatch, including for optional inputs. A picker selection sends the original option value, without the diamond, square, explanation, or default marker. An explicit `false` is sent as the string `"false"`, as expected by the existing dispatch payload.

## How to load and use the change

1. Open the Command Palette with **Ctrl+Shift+P**.
2. Run **Developer: Reload Window**.
3. Open the GitHub Actions view and choose a manually runnable workflow.
4. Start **Run workflow**, select its ref, and answer the input prompts.
5. For choices and booleans, select the appropriate row. You can search by value, description, or explanation.
6. For text and numbers, type the requested value using the displayed format.

Selecting the last required input can dispatch the workflow immediately through the extension’s existing command. There is no new final confirmation screen. Use Escape before completing the inputs if you want to stop.

An extension update or reinstall can overwrite this local repair. The repository’s YAML descriptions survive independently.

## Why descriptions alone did not solve the problem

The initial change expanded every workflow input’s `description`, because GitHub’s web dispatch form uses those descriptions. VS Code still showed only:

```text
Value for input flavor [required]
```

Inspection of the installed extension showed that version 0.32.3 constructed its input box from only the input name, `required`, and `default`. It did not include `description` and used the same text box for choice and boolean inputs.

The relevant original logic was equivalent to:

```javascript
const value = await vscode.window.showInputBox({
  prompt: `Value for input ${name} ${spec.required ? "[required]" : ""}`,
  value: spec.default?.toString() || ""
});
```

Consequently, changing workflow YAML could improve the available metadata but could not make this extension display it. The fix needed two layers: complete workflow descriptions and local extension UI changes.

## Repository changes

All **14 inputs across eight workflows** received self-contained descriptions. Choice descriptions list every exact allowed value with its meaning. Boolean descriptions explain both values. Numeric and text descriptions explain the accepted range or format, required/blank behavior where applicable, and defaults.

| Workflow file | Inputs | Current editor presentation |
| --- | --- | --- |
| `android.yml` | `flavor` | Choice picker |
| `publish-debug.yml` | `flavor`, `publication` | Choice pickers |
| `publish-release.yml` | `version_code`, `publication` | Text box; choice picker |
| `cleanup-debug.yml` | `preview`, `older_than_days`, `keep` | Boolean picker; two numeric text boxes |
| `cleanup-evidence.yml` | `older_than_days`, `scope`, `dry_run` | Numeric text box; choice picker; boolean picker |
| `emulator.yml` | `standard_functional` | Boolean picker |
| `release.yml` | `expected_certificate_sha256` | Optional text box |
| `verification.yml` | `coverage` | Boolean picker |

That is **nine pickers and five text/numeric prompts**. The other seven workflows have no declared manual inputs.

Description edits did not change input identifiers, types, defaults, allowed values, jobs, permissions, or workflow execution behavior. A parsed before/after comparison verified that only descriptions changed during that batch.

The repository policy script, `.github/scripts/check-ci-policy.py`, now checks that descriptions exist, contain every choice or both boolean values, and explicitly state configured defaults. Existing exact cleanup and emulator opt-in safeguards were retained. Free-text format/range quality still needs editorial review; the generic policy does not fully validate that prose.

The durable preference is recorded in `.github/AGENTS.md`. Current usage and evidence are recorded in `docs/build.md` and `docs/validation.md`.

## Recommended workflow-description format

Use exact option tokens and separate their explanations with semicolons:

```yaml
on:
  workflow_dispatch:
    inputs:
      flavor:
        description: "Options: standard = normal app; demo = local sample data; both = build each independently. Default: standard."
        type: choice
        required: true
        default: standard
        options:
          - standard
          - demo
          - both
      coverage:
        description: "Options: false = run without coverage reports; true = also generate coverage reports. Default: false."
        type: boolean
        default: false
      older_than_days:
        description: "Integer from 1 to 365; select items older than this many days. Default: 30."
        type: number
        default: 30
```

For option explanations, use `value = explanation`, including the space before `=`. The picker matches that exact prefix. Keep semicolons between options; avoid semicolons inside a single explanation, because they are delimiters. The exact value must match the value in `options` or the boolean token `true`/`false`.

For optional strings, describe what blank means. For required strings without a default, state the accepted format and that there is no default. Use `Default: blank` to describe an empty-string default.

Descriptions should remain understandable without the editor patch, so they are also useful in GitHub’s web form and other clients.

## Local extension changes

The installed extension directory is:

```text
/home/mhmmd/.vscode/extensions/github.vscode-github-actions-0.32.3/
```

Two installed bundles were changed:

| Bundle | Purpose |
| --- | --- |
| `dist/extension-node.js` | Desktop/local extension entry point |
| `dist/extension-web.js` | Browser extension entry point |

Both were patched for consistency. Only desktop visibility of the earlier hint repair was user-confirmed; the browser entry point was syntax-checked, not exercised in a browser session.

The work progressed through four retained stages:

1. **Descriptions in prompts:** append each workflow input description to its text-entry prompt.
2. **Visual formatting:** add the diamond, brackets, arrows, and separators.
3. **Selected square-marker style:** diamond before the input name, `[required]`/`[optional]`, and `▪` between hints.
4. **Current picker UI:** choices and booleans get separate described rows; other inputs retain the selected text-prompt style.

The final patch also fixes cancellation for optional inputs. Previously, cancelling an optional input could allow the input loop to continue toward dispatch. The patched loop returns before dispatch when a prompt resolves to `undefined`.

No extension package version, application version, workflow input key, or dispatch endpoint was changed. These edits modify installed bundle source directly; they are a local customization rather than an upstream extension release.

## How the picker works

The following is a readable equivalent of the current picker logic. The installed bundles use their existing minified variable names and inline this logic in the dispatch input loop.

```javascript
async function chooseWorkflowInput(name, spec, vscode, showStyledTextInput) {
  const values = spec.type === "boolean"
    ? ["false", "true"]
    : spec.type === "choice" && Array.isArray(spec.options)
      ? spec.options.map(String)
      : null;

  if (!values) return showStyledTextInput(name, spec);

  const hint = String(spec.description || "");
  const defaultValue = spec.default?.toString();
  const meanings = hint
    .replace(/^Options:\s*/, "")
    .replace(/\s*Default:[\s\S]*$/, "")
    .split(/;\s*/);

  const items = values.map(value => {
    const meaning = meanings.find(part => part.startsWith(value + " ="));
    return {
      label: "▪ " + value,
      description: value === defaultValue ? "◆ Default" : "",
      detail: meaning
        ? meaning.slice(meaning.indexOf("=") + 1).trim().replace(/\.$/, "")
        : hint,
      value
    };
  }).sort((a, b) =>
    Number(b.value === defaultValue) - Number(a.value === defaultValue)
  );

  const selected = await vscode.window.showQuickPick(items, {
    title: `◆ ${name} ${spec.required ? "[required]" : "[optional]"}`,
    placeHolder: defaultValue === undefined
      ? "Select a value"
      : `Select a value  ▪  Default: ${defaultValue}`,
    matchOnDescription: true,
    matchOnDetail: true
  });
  return selected?.value;
}

// Inside the existing input loop:
// const value = await chooseWorkflowInput(...);
// if (value === undefined) return;  // Cancel the complete dispatch.
// Keep the existing required/blank handling and payload assignment.
```

If the description does not follow the preferred option format, the complete description becomes the row’s explanation. The picker’s allowed values still come from the typed workflow definition, not from parsing prose.

The text-input fallback formats existing descriptions: it removes the leading `Options:`, uses arrows in place of `=`, separates clauses with squares, and distinguishes the default. It does not introduce numeric validation or alter GitHub’s server-side validation.

An optional picker with no configured default does not have an extra “omit this input” row in the current implementation. The present nine picker inputs all have defaults. Consider omission behavior explicitly before generalizing this UI to different workflow contracts. Inputs such as `environment` that are not choice/boolean use the text fallback.

## Backups, evidence, and recovery

All original bundles, intermediate stages, final bundles, and SHA-256 receipts are retained under:

```text
/mnt/Common/IT Projects/Aqaqeer/local/verification/runs/current/vscode-workflow-hints-0.32.3/
```

| Relative location | Contents |
| --- | --- |
| `extension-node.js.original`, `extension-web.js.original` | Original installed bundles before any hint edits |
| `receipt.json` | Original-to-first-hint-repair hashes |
| `styled/` | First styled prompt bundles, prior versions, and receipt |
| `square-markers/` | Selected square-marker text prompts, prior versions, and receipt |
| `pickers/` | Current picker bundles, preceding square-marker bundles, and receipt |

The archived `pickers/*.before` bundles restore square-marker text prompts. Use the root `.original` files to restore the original installation. The intermediate bundles are indexed by their original paths. Use the local evidence resolver’s `--extract` option to recover one. [Local evidence recovery](../IT%20Projects/Aqaqeer/local/verification/README.md)

The evidence inventory is:

```text
/mnt/Common/IT Projects/Aqaqeer/local/verification/manifest.json
```

These are ignored local files, so a fresh repository clone will not contain them. The temporary patch-preparation scripts under `/tmp` are not a durable recovery dependency. Keep the retained bundles and receipts if you need exact same-version restoration.

### Verify, restore, or reapply the retained version

The example below defaults to **verification only**. It checks the extension version, receipt hashes, backup hashes, and installed bundle identities before any replacement. Change `mode` deliberately to `restore` or `reapply` only when that is the intended action.

Close VS Code before a restore/reapply, then reopen it afterward. The code applies only to the retained 0.32.3 installation. Do not copy old full bundles into a newer extension version.

```python
from pathlib import Path
import hashlib
import json

mode = "verify"  # "verify", "restore", or "reapply"
root = Path("/mnt/Common/IT Projects/Aqaqeer/local/verification/runs/current/vscode-workflow-hints-0.32.3")
original_receipt = json.loads((root / "receipt.json").read_text())
final_receipt = json.loads((root / "pickers/receipt.json").read_text())
extension = Path("/home/mhmmd/.vscode/extensions/github.vscode-github-actions-0.32.3")

if mode not in {"verify", "restore", "reapply"}:
    raise SystemExit("Unknown mode")
if json.loads((extension / "package.json").read_text())["version"] != "0.32.3":
    raise SystemExit("Extension version changed; inspect the new source")

def digest(data):
    return hashlib.sha256(data).hexdigest()

prepared = []
for original, final in zip(original_receipt["changes"], final_receipt["changes"]):
    target = Path(final["path"])
    if target != Path(original["path"]) or target.parent != extension / "dist":
        raise SystemExit("Receipt target mismatch")
    stock = Path(original["backup"]).read_bytes()
    patched = (root / "pickers" / target.name).read_bytes()
    if digest(stock) != original["originalSha256"]:
        raise SystemExit("Original backup hash mismatch")
    if digest(patched) != final["patchedSha256"]:
        raise SystemExit("Picker bundle hash mismatch")
    current = target.read_bytes()
    if digest(current) not in {digest(stock), digest(patched)}:
        raise SystemExit("Installed bundle changed; preserve and inspect it first")
    prepared.append((target, current, stock if mode == "restore" else patched))
    print(target.name, "original" if current == stock else "picker customization")

if len(prepared) != 2:
    raise SystemExit("Expected exactly two bundle records")
if mode != "verify":
    # Recheck all targets before writing either one.
    for target, current, replacement in prepared:
        if target.read_bytes() != current:
            raise SystemExit("Installed bundle changed during preparation")
    for target, current, replacement in prepared:
        target.write_bytes(replacement)
        if target.read_bytes() != replacement:
            raise SystemExit("Replacement verification failed")
    print(mode, "complete; reopen VS Code")
```

This is a recovery example, not an automatically executed installer. A write interruption could leave one bundle replaced before the other; retain both backups and use the recorded hashes to diagnose it.

## Reapplying the idea after an extension update

1. Locate the extension version and host that are actually active. Local desktop, remote SSH, WSL, containers, and web installations can have separate extension locations.
2. Inspect that version’s dispatch-input implementation. Look for `showInputBox`, `workflow_dispatch`, and `createWorkflowDispatch` rather than assuming the old minified variable names still apply.
3. Check whether the new release already supports descriptions or typed pickers. Prefer its native implementation when it satisfies the requirement.
4. Back up the exact bundles and record their hashes before modifying anything.
5. Patch only the input-collection UI. Preserve input identifiers, exact payload values, ref selection, credentials, and dispatch behavior; treat cancellation explicitly.
6. Validate JavaScript syntax and compare the patch against the saved original. A small reversible replacement is easier to review than a broad bundle rewrite.
7. Reload VS Code. Check the UI without completing a real workflow dispatch unless dispatch is intended.
8. Retain a new receipt for the new version. Do not overwrite the old backups or force a 0.32.3 full-bundle copy into the update.

The previous preparation scripts intentionally required exact known source fragments and refused unexpected or conflicting backups. Recreating that safeguard matters more than preserving their temporary filenames.

## Verification already performed and its limits

Completed source checks:

- Parsed all workflow input definitions: 14 inputs, including nine picker inputs and five text/numeric inputs.
- Checked repository CI policy across 15 workflows after the description/policy work.
- Compared workflow structures before/after the description-only batch.
- Checked both prepared extension bundles with Node’s `--check` syntax checker at each UI stage.
- Verified installed bundle bytes against the latest picker receipt hashes.
- Verified original/intermediate backup hashes and that inverse replacement reproduces preceding source exactly.
- Checked changed-document whitespace and the local links used during the repository documentation work.

The user confirmed that the initial hint text became visible. The final picker rendering and interaction had not yet been user-confirmed when this guide was written. Syntax and hashes do not establish UI acceptance or a successful GitHub workflow run. No workflow was dispatched to verify these editor changes; no project tests, Gradle builds, packaging, lint, or device operations accompanied them.

## Troubleshooting

| Symptom | Likely cause and next step |
| --- | --- |
| The original `Value for input …` prompt returns | Reload the window; check whether the extension updated, was reinstalled, or runs in another host. |
| Styled text prompts appear for a choice | Confirm the workflow declares `type: choice` and an `options` array, and that the active bundle includes the picker patch. |
| A boolean still appears as text | Confirm `type: boolean`; check the active extension host and reload. |
| An option shows the entire hint | Its explanation did not match `value = explanation`; use the recommended exact-token format. |
| A description appears on one wrapped line | Normal for the text-entry prompt; use a typed choice/boolean picker for separate option rows. |
| Default is not marked | Check the configured YAML default and exact option spelling; the UI compares their string forms. |
| Choosing inputs starts a real run | This is the extension’s normal Run workflow command; there is no added final confirmation step. |
| A recovery hash check fails | Preserve the current file and inspect the version/change; do not overwrite it to bypass the check. |
| Changes disappear after an update | Inspect the new extension; adapt the small UI change or use native support instead of copying old bundles. |

## Reference locations on this workstation

- [Aqaqeer workflow sources](../IT%20Projects/Aqaqeer/.github/workflows/)
- [Repository CI policy](../IT%20Projects/Aqaqeer/.github/scripts/check-ci-policy.py)
- [Repository working rules](../IT%20Projects/Aqaqeer/.github/AGENTS.md)
- [Build and workflow guide](../IT%20Projects/Aqaqeer/docs/build.md)
- [Validation and limitations](../IT%20Projects/Aqaqeer/docs/validation.md)
- [Retained extension evidence](../IT%20Projects/Aqaqeer/local/verification/runs/current/vscode-workflow-hints-0.32.3/)
- [Local evidence manifest](../IT%20Projects/Aqaqeer/local/verification/manifest.json)
- Installed extension: `/home/mhmmd/.vscode/extensions/github.vscode-github-actions-0.32.3/`
- Inspected VS Code API declarations: `/usr/share/code/resources/app/out/vscode-dts/vscode.d.ts`
- Inspected renderer and styles: `/usr/share/code/resources/app/out/vs/workbench/workbench.desktop.main.js` and `.css`

The workstation-specific paths are a record of this installation. Adapt them when working on another account, machine, or extension host.
