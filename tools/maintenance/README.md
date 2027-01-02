# Library maintenance tools

Two small, read-only scripts that re-verify the guides after an edit, plus a [review schedule](review-schedule.md) for the guides that go stale fastest. They need Python 3; `check_snippets.py` also uses `bash` and, for YAML blocks, PyYAML (`python3 -m pip install pyyaml`). Neither script modifies a file.

Run both from the library root, and start them with `python3` as shown. Running `tools/maintenance/check_links.py` directly gives "Permission denied" because the files have no executable bit, and `chmod +x` may not work on NTFS or exFAT mounts.

```bash
python3 tools/maintenance/check_links.py --root . \
  --exclude "Private Credentials" \
  --exclude "_resources"

python3 tools/maintenance/check_snippets.py --root . \
  --exclude "Private Credentials" \
  --exclude "_resources"
```

The excluded folders hold owner-only files and non-guide resources.

## check_links.py

Checks inline links, reference-style links, images and heading anchors in every Markdown file.

| Option | Effect |
| --- | --- |
| `--root DIR` | Library root. Default: the current directory. |
| `--exclude PATH` | Skip a folder or file, relative to the root. Repeatable. |
| `--whitespace` | Also report trailing whitespace, tab characters and a missing final newline. |
| `--quiet` | Print only problems. |

It reports a missing target file, a missing heading anchor in a Markdown target, an undefined reference-style link and an absolute path link. Links inside fenced code and inline code, and external links (`http`, `https`, `mailto` and other schemes), are ignored. The exit status is `1` when anything is reported, so it can run as a CI check.

Anchors follow GitHub's heading rules, with repeated headings numbered `-1`, `-2`. The rules are approximated for unusual punctuation, emoji and custom heading IDs, so treat an anchor report on an unusual heading as a lead to check by eye.

## check_snippets.py

Syntax-checks fenced code blocks. It does **not** run the commands, so a clean result means the text parses, not that the example works.

| Fence language | Check |
| --- | --- |
| `bash`, `sh`, `shell` | `bash -n` |
| `json` | strict JSON |
| `jsonc` | JSON after removing comments and trailing commas |
| `yaml`, `yml` | PyYAML `safe_load_all` |
| `toml` | `tomllib` (Python 3.11+) |
| `python`, `py` | `ast.parse` |
| `ini` | `configparser` |

Options: `--root`, `--exclude`, `--lang LANG` (repeatable, limit to some languages) and `--list` (print every checked block).

Fences indented inside list items are dedented before checking. Headerless `ini` fragments get a dummy `[snippet]` header, and `<placeholder>` text in bash blocks is replaced before `bash -n`. Other placeholders such as `...`, pseudo-code or a deliberately incomplete command can still fail a check. Put `<!-- snippet-check: skip -->` on the line before the fence to skip a block, and keep a nearby sentence that says why the block is incomplete.

## What was tested

Both scripts were run against a synthetic folder with seeded mistakes, not against this library. The link checker reported each seeded broken file, anchor, reference, absolute path and whitespace problem, and accepted percent-encoded paths, angle-bracket paths, link titles, duplicate-heading anchors, Arabic heading anchors, `<a id>` anchors, directory links, reference links, and links inside code. The snippet checker reported all five seeded syntax errors (bash, JSON, YAML, TOML, Python), accepted valid blocks including JSONC with `//` inside a string, and honored the skip marker. The first run on the real library flagged 71 blocks, most of them caused by list-indented fences, headerless ini fragments and `<placeholder>` text. Those three causes are fixed in the checker; the remaining findings need a read by eye. Record the first clean result in the [verification record](../../library/guide-sources-and-checks.md).

[Tools index](../README.md)

## Review a library reorganization

1. Check links and fenced code syntax with the two commands above. Record unchecked languages and syntax failures separately.
2. Review inbound links for each new or moved guide. A name in a code block describes a file but gives readers no clickable path. For a skill package, check its index or `SKILL.md` entry point before adding another index.
3. Review duplicate titles, apparent topical misfiling and large files. Split a guide where readers can navigate independent topics. Keep a linked index and update existing anchors. Keep an example catalog together if its index already makes the examples easy to find.
4. For duplicate guides, move their unique examples and procedures into the maintained version, update all incoming links, and confirm the old version is available in Git before removing the redundant copy.
5. Check Arabic and wide tables in the viewer when rendering matters. Run command examples or check external links separately when those results are required.

The [source and verification record](../../library/guide-sources-and-checks.md) preserves the January 2027 audit results. Its remaining candidates for navigation review include the [Bash reference](../../software-design/references/bash-scripting-guide.md), [Flask packaging guide](../../operations/deployment/flask-windows-executable-and-auto-start.md), and [Vue guide](../../frontend/vue/the-complete-vue.js-spa-development-guide.md). The [two Kobo distributions](../../agent-workflows/kobo-xlsform/README.md) serve different installation shapes. Compare their overlapping guidance before editing either.
