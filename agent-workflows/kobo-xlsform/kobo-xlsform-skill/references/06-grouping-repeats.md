# Grouping and Repeat Groups

## begin_group / end_group

Use groups to:
1. Visually organize sections
2. Apply skip logic to an entire section
3. Use `field-list` appearance for compact layout

```
begin_group  g_personal  Personal Information        (blank)  (blank)  (blank)  field-list
text         first_name  First Name                  yes
text         last_name   Last Name                   yes
end_group
```

Columns for group row:
- `type`: `begin_group`
- `name`: group name (required, must be unique)
- `label`: section heading
- `relevant`: skip logic for the whole group
- `appearance`: `field-list` for compact layout (one screen)

### Nested groups

```
begin_group  g_outer  Outer Section
  begin_group  g_inner  Inner Section
    text  field_a  Field A
  end_group
text  field_b  Field B
end_group
```

### Skip logic on group

Show entire group only when condition met:

```
begin_group  g_health  Health Section  (blank)  ${has_health_issues}='yes'  (blank)  field-list
  ...
end_group
```

## begin_repeat / end_repeat

Use repeats for variable-length lists:
- List of children
- List of job changes
- List of vehicles
- List of symptoms

```
begin_repeat  r_children  Children
  text         child_name    Child's Name  yes
  integer      child_age     Child's Age  yes
  select_one   child_gender  Gender  yes
end_repeat
```

### How repeats work

- User clicks "Add" to add another child
- Kobo's spreadsheet export places each repeat group on its own sheet. Each repeat instance has a row linked to its parent submission.
- If the output needs a wide table, define and test that transformation separately. [Kobo repeat data](https://support.kobotoolbox.org/managing_repeat_groups.html)

### Fixed count repeat

If you know the exact number:

```
begin_repeat  r_vehicles  Vehicles  (blank)  (blank)  repeat_count=${vehicle_count}
  text  plate_number  Plate Number  yes
end_repeat
```

### Repeat with constraints

```
begin_repeat  r_contracts  Contract History
  date     contract_date  Contract Date  yes
  text     contract_no    Contract Number
  select_one contract_type Contract Type  yes
end_repeat
```

## Grouping best practices

- Group related questions together
- Use `field-list` for short groups (4-6 questions)
- Leave `appearance` blank for long groups (paginated)
- Add `relevant` to groups to skip entire sections
- Keep group names short and meaningful
- Don't nest more than 2 levels deep
