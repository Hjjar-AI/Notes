# Validate GitHub Actions YAML before reviewing policy

Use this [Python YAML loader](tools/ci_yaml.py) (e.g., used in Aqaqeer, Mukhtabir Android and ShiftReport). Its `load_yaml(Path(...))` uses PyYAML and builds a mapping with exact string keys. It keeps `on` a string, resolves `true` and `false` as booleans, and rejects duplicate keys or a non-mapping root. Its purpose is to make subsequent policy checks read the same shape consistently. Use workflow lint and the actual platform to verify workflow expressions or semantics.

```python
from pathlib import Path
from ci_yaml import load_yaml

workflow = load_yaml(Path(".github/workflows/checks.yml"))
assert "on" in workflow
```

Put the shared loader next to an adopter's existing policy script when it needs a standalone checkout. Refresh that copy from this library through a reviewed change and use the adopter's pinned PyYAML dependency and policy tests. Keep workflow paths, expected permissions, project settings and CI pins in the adopting repository. Keep host-specific tools outside the workflow runner's dependencies.

The Android starter has its own [workflow syntax job](android-kit/starter/.github/workflows/00-workflow-syntax.yml) and [repository checks](android-kit/README.md#workflow-catalog). Those already cover the actions and dependency inventory the kit installs. [Reusable workflows reference](https://docs.github.com/en/actions/how-tos/reuse-automations/reuse-workflows)
