# Check Android string resources offline

Run [check-string-locales.py](check-string-locales.py) when each source set owns its base strings and translations. Give it each `res` directory and the Android locale qualifiers you expect.

```sh
python3 tools/android/check-string-locales.py \
  --res app/src/main/res --res app/src/demo/res --locale en --locale b+sr+Latn
```

The check compares the unqualified `values` keys against each exact `values-LOCALE` directory. It checks strings, string arrays and plurals, including typed string and plurals aliases. An explicit `translatable="false"` on a base entry excludes it. Duplicate declarations in the same directory, invalid XML, missing translations and locale-only declarations fail. Pass each source set separately so that one variant cannot hide a missing translation in another. This policy works when each directory is self-contained. Projects that rely on cross-source-set overlays or Android fallback need checks against their selected merged resources.

Exit 0 means the configured pairs matched, 1 means parity errors, and 2 means invalid input. The check compares names. Validate placeholder types, escapes, plural forms, child variants, library resources and runtime fallback through Android lint, resource merging and representative rendering.

Source metadata — distilled from a source-only review of the Munassiq Android source checker and the Aqaqeer resource rules. The extracted checker was exercised with synthetic resources, with no Android build or device run.
