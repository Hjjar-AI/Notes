---
name: 05-appearance-languages
description: Form look and feel — appearance values (minimal, quick, field-list, numbers…), page-per-group style, hints and guidance, choice images, multi-language label columns, Arabic/RTL handling.
---

# Appearance, layout, languages

## Page per group (recommended default)

settings: `style` = `pages`  +  every `begin_group` gets appearance `field-list`:

```tsv
type	name	label::Arabic (ar)	appearance
begin_group	g_demo	قسم تجريبي	field-list
…
end_group
```

## Common appearance values

| appearance          | Applies to        | Effect                                  |
|---------------------|-------------------|-----------------------------------------|
| `field-list`        | begin_group       | Group shown on one page/screen          |
| `minimal`           | selects           | Compact radio row                       |
| `quick`             | select_one        | Tap once → auto-advance (web)           |
| `horizontal`        | selects           | Buttons in a row                        |
| `no-buttons`        | select_one        | Plain text choices                      |
| `numbers`           | text              | Numeric keyboard, still stored as text  |
| `thousands-sep`     | decimal           | Local thousand separators               |
| `multiline`         | text              | Multi-line input box                    |
| `masked`            | text              | Hidden input like a password            |
| `compact-2/3/4`     | selects           | Grid columns (newer Enketo — verify)    |
| `likert`            | select_one        | Row of a matrix (combine in field-list) |
| `placement-map`     | geopoint          | Pick point on map (verify)              |

## Hints and guidance

```tsv
type	name	label::Arabic (ar)	hint::Arabic (ar)	guidance_hint::Arabic (ar)
text	account_no	رقم الحساب	أدخل الأرقام فقط	ابدأ بكتابة الرقم كما هو مطبوع على البطاقة، بما في ذلك الأصفار
```

`hint` = always visible; `guidance_hint` = collapsible "?" icon (web forms).

## Multi-language form

settings
```tsv
form_title	form_id	default_language
Multi-form	multi_v1	Arabic (ar)
```

survey (one column per language; missing translations fall back to default)
```tsv
type	name	label::Arabic (ar)	label::English (en)
text	full_name	الاسم الثلاثي	Full name
note	intro	هذا الاستبيان سري	This survey is confidential
```

Same pattern for `hint::`, `constraint_message::`, `guidance_hint::`.

## Arabic / RTL

- Language codes like `Arabic (ar)` make Enketo render right-to-left in most
  cases; **test one deployed preview** to confirm before large rollouts.
- Keep `name`s English/ASCII; only labels are Arabic.
- In choices, translate labels the same way (`label::Arabic (ar)`).

## Images in choices

choices gets an `image` column with a filename you attach to the form
(attachments/media). Useful for icon-based or low-literacy selections.
