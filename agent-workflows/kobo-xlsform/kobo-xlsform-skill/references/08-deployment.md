# Deployment and Testing

## Pre-deployment checklist

1. **Preview** the form in KoboToolbox web interface
2. Check for any red error messages
3. Test every field type
4. Test every skip logic path
5. Test every constraint (enter bad data, check error message)
6. Test cascading selects (select parent, check child filters)
7. Test repeat groups (add, remove, check data)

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
| XLSX | Primary analysis, preserves all data types |
| CSV | Import into R/Python/Stata |
| GeoJSON | GPS data for mapping |
| KML | GPS data for Google Earth |
| SPSS | Statistical analysis |
| XML | Raw data, includes repeat structure |

### CSV pitfall

CSV does not preserve:
- Leading zeros in numeric fields
- Multi-select data (shows as comma-separated)
- GPS coordinates (shows as lat,lon,alt,accuracy string)

**Always export as XLSX for primary analysis.**

## Updating a form

1. Edit the XLSForm file
2. Upload as new version (KoboToolbox auto-versions)
3. Old data remains intact
4. New data uses new version
5. Field names must stay the same for data merging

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
| Wrong data type | Export as XLSX instead of CSV |
| Duplicate entries | Use unique ID field, deduplicate after export |
| GPS not working | Check device location services enabled |
| Photos not saving | Check device storage space |
