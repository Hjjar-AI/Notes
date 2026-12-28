# Lossless editing

Compare an edited document set with untouched originals and inspect structural checks. The scripts are read-only and use only the Python standard library.

- [Skill entrypoint](SKILL.md)
- [Reading results](references/reading-results.md)
- [Limits and joins](references/limits-and-joins.md)
- [Fidelity helper](scripts/fidelity.py)
- [Structure helper](scripts/structure.py)
- [Fidelity verifier role](../roles/fidelity-verifier.md)

[Agent workflows index](../README.md)

## Usage

```sh
python3 scripts/fidelity.py ORIGINAL_DIR NEW_DIR
python3 scripts/structure.py NEW_DIR --require HEADINGS.txt
```

Run the commands from this skill folder, or replace `scripts/` with the helpers' full relative paths. Pass the actual document folder paths. A reported difference is a review item, not automatically a loss.
