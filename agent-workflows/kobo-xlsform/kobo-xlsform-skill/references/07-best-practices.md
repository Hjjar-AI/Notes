# Form Design Best Practices

## Naming

- Names: lowercase, underscores, no spaces. Example: `first_name`, `home_gov`
- Keep names short but meaningful. Max ~30 characters.
- Names are internal. Labels are what users see.
- Prefix group names with `g_` and repeats with `r_` for clarity.

## Labels

- Labels are user-facing. Can be in any language.
- Keep labels short. Use `hint` for longer explanations.
- Don't put instructions in the label. Use `hint` or `note`.
- For multi-language: use `label::Arabic (ar)`, `label::English (en)`.

## Field order

- Put the most important/always-needed questions first
- Put sensitive questions (age, disability, income) after consent
- Put GPS/photo fields at the end (slowest to complete)
- Put `calculate` and hidden fields at the end of their group

## Required fields

- Only mark as `required` what is truly needed
- Too many required fields → respondent frustration → data quality drops
- Use `relevant` + `required` together for conditionally-required fields

## Validation

- Validate every ID: national ID, phone, serial numbers
- Validate every date: must be in the past, must follow logical order
- Validate every count: range constraints
- Validate every number: range constraints
- Always provide `constraint_message` in the respondent's language

## Skip logic

- Use `relevant` to hide irrelevant questions
- Test every skip path before deploying
- Use group-level `relevant` to skip entire sections
- Make sure `calculation` fields that depend on skipped fields have defaults

## Data quality

- Avoid free-text fields when a choice list works
- Use `select_one` instead of `text` for categories
- Add "Other" choice to open-ended lists
- Use cascading selects to reduce errors
- Keep forms as short as possible for better completion rates

## Offline

- Design for offline: avoid `select_one_from_file` if possible
- Images take space: limit to 1-2 photos per record
- Test on the actual device before deploying
- Use KoboCollect (ODK Collect) for Android offline mode

## Testing checklist

- [ ] All sheets present (survey, choices, settings)
- [ ] All begin_group matched with end_group
- [ ] All begin_repeat matched with end_repeat
- [ ] All select_one/select_multiple reference existing choice lists
- [ ] All names unique
- [ ] All labels present (or in correct language column)
- [ ] All constraints have constraint_message
- [ ] All relevant expressions tested
- [ ] All calculations tested
- [ ] Form previews without errors
- [ ] Tested on actual device
- [ ] Tested offline mode
