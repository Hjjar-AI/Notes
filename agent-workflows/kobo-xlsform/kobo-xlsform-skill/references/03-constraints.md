# Constraints and Validation

The `constraint` column rejects data that doesn't pass. `constraint_message` shows the error.

## Regex patterns (most common)

| Pattern | Matches | Use for |
|---------|---------|---------|
| `^[0-9]{11}$` | Exactly 11 digits | National ID (Syria) |
| `^09[0-9]{8}$` | 09 + 8 digits = 10 total | Mobile number (Syria) |
| `^[0-9]{16}$` | Exactly 16 digits | Card/serial number with leading zeros |
| `^[0-9]+$` | Any digits only | General numeric string |
| `^[A-Za-z ]+$` | Letters and spaces only | Name field |
| `^[A-Z]{1,3}[0-9]{4,}$` | 1-3 letters + digits | Reference code |

### Critical: use `text` type for all IDs

Use text for identifiers that may contain leading zeros or more than 15 digits. Verify that the spreadsheet import keeps the column as text. Numeric conversion can strip leading zeros and lose significant digits.

## Range constraints

```
. >= 0 and . <= 120        → age between 0 and 120
. >= 1 and . <= 40         → count between 1 and 40
. >= 1950                  → year after 1950
```

## Comparison constraints

```
. < today()                → date is in the past
. <= today()               → date is not in the future
. > ${another_field}       → greater than another field
. < ${another_field}       → less than another field
```

## Date order validation

Apply the ordering required by the process. For example, if an inspection must follow delivery when both dates are known, a constraint on `inspection_date` can accept a blank delivery date:

```
. <= today() and (${delivery_date} = '' or . >= ${delivery_date})
```

## Conditional required

To make a field required only when another condition is met:
```
required: yes, relevant: ${has_disability}='yes'
```

## Choice-based constraints

```
selected(${disability_list}, 'visual')    → selected if visual is checked
!selected(${disability_list}, 'none')     → not selected if none is checked
count-selected(${disability_list}) >= 2  → at least 2 selected
```

## String constraints

```
string-length(.) >= 3          → at least 3 characters
string-length(.) <= 50         → at most 50 characters
```

## Logical operators

| Operator | Meaning |
|----------|---------|
| `and` | Both must be true |
| `or` | At least one must be true |
| `not` | Negation |
| `=` | Equal |
| `!=` | Not equal |
| `>` `<` `>=` `<=` | Comparisons |

## Full constraint_message examples

```
constraint: regex(., '^[0-9]{11}$')
constraint_message: الرقم الوطني يجب أن يكون 11 رقماً بالضبط

constraint: regex(., '^09[0-9]{8}$')
constraint_message: الرقم يجب أن يبدأ بـ 09 ويتكون من 10 أرقام

constraint: regex(., '^[0-9]{16}$')
constraint_message: الرقم يجب أن يكون 16 رقماً بالضبط بدون مسافات

constraint: . <= today()
constraint_message: لا يمكن أن يكون التاريخ في المستقبل

constraint: . >= 0 and . <= 40
constraint_message: أدخل رقماً بين 0 و40
```
