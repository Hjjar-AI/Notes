# Calculations and Calculated Fields

## Two ways to calculate

### Method 1: `calculate` type (hidden field)

```
type:        calculate
name:        full_name
calculation: concat(${first_name}, ' ', ${middle_name}, ' ', ${last_name})
```

The field is hidden from the user. Value stored in data.

### Method 2: `calculation` column on a visible field

```
type:  text
name:  display_name
label: Full Name
calculation: concat(${first_name}, ' ', ${last_name})
```

The field shows the calculated value but user can't edit it.

## Common functions

| Function | Example | Result |
|----------|---------|--------|
| `concat()` | `concat(${a}, ' ', ${b})` | Joins strings with separator |
| `string()` | `string(${count})` | Converts number to text |
| `int()` | `int(${decimal_field})` | Truncates to integer |
| `number()` | `number('42')` | Converts string to number |
| `string-length()` | `string-length(.)` | Length of current value |
| `selected()` | `selected(${list}, 'value')` | Checks if choice is selected |
| `count-selected()` | `count-selected(${list})` | Count of selected choices |
| `today()` | `today()` | Current date |
| `now()` | `now()` | Current datetime |
| `format-date()` | `format-date(today(), '%Y')` | Extract year |
| `uuid()` | `uuid()` | Generate unique ID (use in `calculate`) |
| `instance()` | `instance('external.csv')` | Reference external data |

## Auto-generated fields

| Field | Calculation | Purpose |
|-------|-------------|---------|
| `census_date` | `today()` | Stamp collection date |
| `submission_time` | `now()` | Stamp submission time |
| `full_name` | `concat(${first}, ' ', ${middle}, ' ', ${last})` | Combined name |
| `age` | `int((today() - ${birth_date}) div 365.25)` | Age in years |
| `year` | `format-date(today(), '%Y')` | Current year |
| `unique_id` | `uuid()` | Unique record ID |

## Age calculation (approximate)

```
type: calculate
name: age_years
calculation: int((today() - ${birth_date}) div 365.25)
```

Note: This is approximate. For exact age, use `format-date` to compare year, month, day.

## String manipulation

```
concat(${a}, '-', ${b})           → "12-345"
concat('ID: ', ${national_id})    → "ID: 12345678901"
```

## Displaying calculated values

To show a calculated value to the user:

```
type: note
label: Your ID is: ${unique_id}
```

Or use a `text` field with `calculation` column (read-only display).
