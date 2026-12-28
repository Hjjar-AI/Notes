# Token model

Use this reference when changing, resolving, or consuming MIYAAR tokens. The raw extract uses Figma variable IDs and aliases; the generated CSS uses stable custom-property names.

## Collections and modes

| Collection | Variables | Modes | Use |
| --- | ---: | --- | --- |
| Primitives | 219 | Qomra, IBM Arabic | Foundations such as color, spacing, radius, and raw typography |
| Typography | 24 | Desktop, Tablet, Mobile | Device-aware font sizes and line heights |
| Component Colors | 465 | Value | Component-specific color roles |
| Component Radius | 7 | Value | Component corner radii |
| Semantic | 35 | Light, Dark | Page surfaces, text, borders, and semantic statuses |

The extract contains 750 variables in total. These counts describe the accessible source copy, not the full advertised component library.

## Naming and resolution

Generated names have the shape `--miyaar-<collection>-<token>`, with collection and token names slugified to lowercase hyphenated text. The builder checks for duplicate variable IDs, duplicate CSS names, missing modes, missing alias targets, and cyclic aliases.

Resolution covers `light-desktop`, `light-tablet`, `light-mobile`, `dark-desktop`, `dark-tablet`, and `dark-mobile`. `tokens-resolved.json` contains all 750 resolved values for each combination. The CSS root contains the light desktop baseline; dark and responsive blocks contain changed values so they can override the baseline.

- Primitive values are normally static for a selected font mode.
- Semantic values select Light or Dark with the theme.
- Typography values select Desktop, Tablet, or Mobile with the device.
- Component colors and radii use their Value mode; aliases can still point into semantic or primitive collections.

## CSS value rules

Colors are emitted as unquoted hex or `rgba()` values so they can be used directly in CSS color properties. Strings such as font families are quoted. Numeric FLOAT tokens are emitted in `px`, matching the extracted sizing tokens; inspect semantic intent before using any numeric token in a unitless CSS property. Font weights map Regular, Medium, and Bold to 400, 500, and 700.

The default primitive mode is Qomra. The IBM Arabic primitive mode contains different color values, including white values, so it is not a silent font-only switch. The generated `[data-font="ibm"]` rule changes only the font-family variable. This mitigation is an implementation choice, not an official source correction.

## Breakpoints and regeneration

The 1023px and 639px thresholds are implementation defaults, not extracted Figma breakpoints. Pass `--tablet-width` and `--mobile-width` to adapt them. Run `python3 scripts/build_tokens.py --check` for read-only validation. Use temporary `--css-output` and `--json-output` paths for review; the default output paths regenerate the package's CSS and resolved JSON.

See [source.md](source.md) for the complete anomaly record and [verification.md](verification.md) for validation limits.
