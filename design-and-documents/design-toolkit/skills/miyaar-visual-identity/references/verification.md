# Verification and limits

Use this reference after building or reviewing a MIYAAR interface. It separates reproducible static checks from checks that require a browser, device, font, or assistive technology.

## Static checks

From the skill folder, run:

```bash
python3 scripts/build_tokens.py --check
```

The builder validates the raw schema, variable and collection IDs, CSS-name collisions, missing modes, missing aliases, cyclic aliases, and resolved values across six theme/device combinations. It uses only the Python standard library and does not access the network. To inspect generated files without replacing package outputs, use temporary `--css-output` and `--json-output` paths.

Review the generated CSS for unquoted colors, expected dark and responsive overrides, and the font fallback rule. Compare changed values with `references/tokens-resolved.json`. A successful build does not prove that a component renders correctly or that a color combination meets contrast requirements.

## Visual and interaction checks

- Inspect mobile, tablet, and desktop layouts using the actual fonts and content lengths.
- Check light and dark themes, focus visibility, contrast, and non-color status cues.
- Exercise buttons, tabs, inputs, errors, and notices with keyboard-only navigation.
- Check Arabic shaping, wrapping, mixed-direction identifiers, and reading order.
- Test with a screen reader when available; otherwise state that it was not tested.

Record the browser, device, font, theme, viewport, and content used. Do not claim a device, browser, font, or assistive-technology verification that was not performed.

## Source and license review

Read [source.md](source.md) before redistributing or adapting the extract. Credit MIYAAR and obeida amin and link the original resource in project source notes. The source record preserves a discrepancy between the page footer's CC BY 4.0 label and the author's description of permitted use. This integration does not treat that discrepancy as resolved or as government endorsement.

The accessible extract is not the complete advertised library. No font binaries, logos, icons, illustrations, or original Figma file are bundled. Retrieve specific nodes through authorized tools when needed, and label compatible adaptations rather than presenting them as original assets.

For a project-neutral design-system review, use the sibling [design-system skill](../../design-system/SKILL.md). For accessibility criteria, use [accessibility-review](../../accessibility-review/SKILL.md).
