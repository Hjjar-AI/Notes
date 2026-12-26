# Choice Lists and Cascading Selects

## Basic choice list

In `choices` sheet:

| list_name | name | label |
|-----------|------|-------|
| yes_no | yes | Yes |
| yes_no | no | No |

In `survey` sheet:

```
select_one  yes_no  consent  Do you consent?  yes
```

## Cascading select (linked choices)

When a child list depends on a parent answer.

### Step 1: Add a filter column to choices

In `choices` sheet, add a column named after the parent filter.
For `area` filtered by `governorate`:

| list_name | name | label | governorate |
|-----------|------|-------|-------------|
| governorate | dam | Damascus | (blank) |
| governorate | alp | Aleppo | (blank) |
| area | d01 | Old City | dam |
| area | d02 | Almazeh | dam |
| area | a01 | Aleppo City | alp |

### Step 2: Use choice_filter in survey

```
select_one governorate  home_gov  Home Governorate  yes
select_one area         home_area  Home Area  yes       governorate=${home_gov}
```

The `choice_filter` column value is: `governorate=${home_gov}`
This means: only show areas whose `governorate` column matches the selected governorate.

### Step 3: Show the child after the parent is selected

Set the child row's `relevant` expression to `${home_gov} != ''`. Put instructions in a hint. Test changing the parent after choosing a child.

When manual entry is approved, append an `other` row to the child list and include it deliberately in the filter, for example `governorate = ${home_gov} or name = 'other'`. Use a separate text field relevant when `${home_area} = 'other'`, and tell users that this option appears last. Keep this value distinct from approved codes.

## Three-level cascade

Province → District → Sub-district

```
survey:
  select_one province   prov     Province  yes
  select_one district   dist     District  yes              province=${prov}
  select_one subdist    subdist  Sub-district  yes          district=${dist}

choices:
  province: prov1, prov2, prov3
  district: dist1 (prov1), dist2 (prov1), dist3 (prov2)
  subdist:  sub1 (dist1), sub2 (dist1), sub3 (dist2)
```

## Multiple choice filter

Multiple conditions with `and`:

```
choice_filter: province=${prov} and type=${typ}
```

## Tips

- `choice_filter` expressions use `=` not `==`
- Parent field must come BEFORE child field in the survey sheet
- Parent must be `select_one`, not `select_multiple`
- Large lists (1000+ choices): use `select_one_from_file` with an external CSV
