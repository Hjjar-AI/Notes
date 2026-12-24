---
name: 03-logic-validation
description: XLSForm logic — relevant (skip logic), constraints, cross-field validation, regex patterns for IDs and phones, calculations, auto-generated codes, and blank-safe date comparisons.
---

# Logic and validation

## Expression essentials

- Reference answers as `${field_name}`; the current question is `.`.
- Operators: `= != < <= > >= and or`, arithmetic `+ - * div mod`.
- Functions: `if(c,a,b)`, `concat(a,b)`, `regex(., '…')`, `not()`,
  `contains()`, `starts-with()`, `string-length()`, `selected(${x},'y')`,
  `count-selected(${x})`, `today()`, `now()`, `format-date(date,'%Y')`,
  `int()`, `round()`, `once()`.
- Dates subtract to days: `today() - ${dob}` → age in days.

## Pattern 1 — conditional questions

```tsv
type	name	label::Arabic (ar)	relevant
select_one yes_no	has_loan	هل لديك قرض؟
text	loan_amount	مبلغ القرض	${has_loan}='yes'
```

## Pattern 2 — blank-safe date order (never assume the other field is filled)

```tsv
type	name	label::Arabic (ar)	constraint	constraint_message::Arabic (ar)
date	leave_start	بداية الإجازة	. <= today()	لا يمكن أن يكون التاريخ في المستقبل
date	leave_end	نهاية الإجازة	${leave_start} = '' or . >= ${leave_start}	النهاية لا يمكن أن تسبق البداية
```

## Pattern 3 — regex bank (adapt lengths/codes to the country)

| Purpose            | Constraint                        | Message idea                    |
|--------------------|-----------------------------------|---------------------------------|
| Fixed digits       | `regex(., '^[0-9]{11}$')`         | أدخل 11 رقماً بالضبط            |
| Digits only        | `regex(., '^[0-9]+$')`            | أرقام فقط، بدون أحرف            |
| Local mobile       | `regex(., '^0[0-9]{9}$')`         | يجب أن يبدأ بـ 0 ويتكون من 10   |
| International-ish  | `regex(., '^\+?[0-9]{8,15}$')`    | رقم هاتف غير صحيح               |
| Email              | `regex(., '^[^@]+@[^@]+\.[^@]+$')`| بريد إلكتروني غير صحيح          |
| 16-digit account   | `regex(., '^[0-9]{16}$')`         | 16 رقماً بالضبط                 |

Note: `[0-9]` rejects Arabic-Indic digits (٠١٢٣); say so in the message if users
might type them.

## Pattern 4 — required with a friendly message

```tsv
type	name	label::Arabic (ar)	required	required_message::Arabic (ar)
text	full_name	الاسم الثلاثي	yes	هذا الحقل إلزامي
```

## Pattern 5 — auto-generated full name / code

```tsv
type	name	calculation
calculate	full_name	concat(${first}, ' ', ${father}, ' ', ${last})
note	show_full	الاسم: ${full_name}
calculate	record_code	once(concat('REC-', format-date(today(),'%Y%m%d'), '-', ${device_id}))
```

`once(…)` prevents the value changing on every re-edit.

## Pattern 6 — age computed from birth date

```tsv
type	name	calculation
calculate	age	int((today() - ${birth_date}) div 365.25)
note	show_age	العمر: ${age}
```

## Rules

- Every constraint → Arabic `constraint_message` (or form language).
- Compare dates only with blank guards, or optional fields will block saves.
- Put calculations before the notes that display them.
- Test regex on paper first: Excel export of numeric-looking text can corrupt
  values — keep such columns as `text` with `numbers` appearance.
