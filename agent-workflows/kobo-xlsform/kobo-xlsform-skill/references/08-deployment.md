# Deployment and Testing

## Pre-deployment checklist

1. **Preview** the form in KoboToolbox web interface
2. Check for any red error messages
3. Test every field type
4. Test every skip logic path
5. Test every constraint (enter bad data, check error message)
6. Test cascading selects (select parent, check child filters)
7. Test repeat groups (add, remove, check data)

Test with synthetic submissions and record the preview client. See [revising existing forms](10-revising-existing-forms.md#verify-collection-and-export-separately) for an export and release checklist.

## Deploying

1. KoboToolbox → My Projects
2. Upload XLSForm → New Project
3. Preview → fix any errors
4. Deploy → form goes live
5. Share link or deploy to mobile

## Mobile deployment (KoboCollect)

1. Install KoboCollect (ODK Collect) on Android device
2. Settings → Server → Enter KoboToolbox URL and credentials
3. Get blank form → download
4. Fill form → save
5. Send data → upload when connected

## Data export

| Format | When to use |
|--------|-------------|
| XLSX | Spreadsheet analysis, including separate repeat sheets |
| CSV | Import into R/Python/Stata |
| GeoJSON | GPS data for mapping |
| KML | GPS data for Google Earth |
| SPSS | Statistical analysis |
| XML | Raw data, includes repeat structure |

### Preserve types on import

Explicitly import identifier columns as text, especially those with leading zeros or long digit strings. Inspect dates, multiple selections, and location values in the actual file before choosing parsing rules. Include the repeat sheets and the join key when the survey uses repeats. [Kobo export options](https://support.kobotoolbox.org/advanced_export.html) · [Kobo repeat data](https://support.kobotoolbox.org/managing_repeat_groups.html)

## Updating a form

1. Preserve the baseline form and export options. Identify active versions and any collection in progress.
2. Edit a copy and preserve question paths and choice codes where downstream data depends on them.
3. Preview the revision and test an export covering the relevant versions. Record any newly introduced columns or values.
4. When authorized, replace and redeploy the form, then verify the target version and test data collection. [Kobo deployment guidance](https://support.kobotoolbox.org/deploy_form_new_project.html)

## Backup

- Export data regularly (XLSX)
- Keep XLSForm file in version control (Git)
- Keep raw exports alongside cleaned data

## Common issues

| Issue | Fix |
|-------|-----|
| Data not syncing | Check internet, check KoboCollect server URL |
| Form won't load | Check for XLSForm errors in preview |
| Missing data | Check if field was `relevant` and skipped |
| Wrong data type | Inspect export options and set explicit column types on import |
| Duplicate entries | Use unique ID field, deduplicate after export |
| GPS not working | Check device location services enabled |
| Photos not saving | Check device storage space |
