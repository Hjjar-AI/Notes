# Multi-language Forms

## Column naming

Language-specific columns use the pattern:
```
label::Arabic (ar)
label::English (en)
hint::Arabic (ar)
constraint_message::Arabic (ar)
```

The language code in parentheses must match the KoboToolbox language code.

## How it works

1. Create language-specific label columns in the survey sheet
2. Set `default_language` in the settings sheet
3. KoboToolbox shows the label for the selected language
4. If a label is missing for the current language, it falls back to the default

## settings sheet

```
form_title: Staff Census
default_language: ar
```

## Example: Arabic + English

survey sheet:

| type | name | label::Arabic (ar) | label::English (en) | required |
|------|------|-------------------|-------------------|----------|
| text | first_name | الاسم الأول | First Name | yes |
| text | last_name | النسبة | Last Name | yes |

choices sheet:

| list_name | name | label::Arabic (ar) | label::English (en) |
|-----------|------|-------------------|-------------------|
| yes_no | yes | نعم | Yes |
| no | no | لا | No |

## Rules

- Every visible field needs a label in at least one language
- If `default_language` is `ar`, missing English labels fall back to Arabic
- `constraint_message` should also be multi-language if possible
- Choice labels should be multi-language if the form is multi-language
- `note` fields can be multi-language too

## Language codes commonly used

| Language | Code |
|----------|------|
| Arabic | ar |
| English | en |
| French | fr |
| Spanish | es |
| Turkish | tr |
| Persian | fa |
| Kurdish | ku |

## Full multi-language example

settings:
```
form_title: Form Title
form_id: my_form
version: 1
default_language: ar
```

survey:
```
type        name          label::Arabic (ar)      label::English (en)     required
text        full_name     الاسم الثلاثي           Full Name              yes
select_one  gender        الجنس                   Gender                 yes
date        birth_date    تاريخ الولادة          Date of Birth          yes
```

choices:
```
list_name   name      label::Arabic (ar)   label::English (en)
gender      male      ذكر                  Male
gender      female    أنثى                  Female
```

## Fallback behavior

If `default_language: ar` and a field has only `label::English (en)`:
- User sees English label (no Arabic fallback for that specific field)
- Better to always provide the default language label as fallback
