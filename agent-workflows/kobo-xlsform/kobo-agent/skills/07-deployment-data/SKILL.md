---
name: 07-deployment-data
description: KoboToolbox deployment and data handling — upload/deploy, versions, KoboCollect vs web forms, offline collection, exports (XLS/CSV/SPSS), REST services, permissions, editing submissions, API basics.
---

# Deployment and data

## Lifecycle

1. **Upload**: New project → Upload an XLSForm (.xlsx). Fix any listed errors.
2. **Preview**: use the built-in preview AND a Collect test before deploying.
3. **Deploy**: creates the live form. `form_id` must never change afterwards.
4. **Collect**: share the Enketo web link, or connect KoboCollect
   (Android) with server URL `https://[your-server].kobotoolbox.org` + account.
5. **Iterate**: edit the XLSForm, bump `version`, re-upload → new version;
   old submissions stay attached to the version they were submitted under.

## Web forms vs KoboCollect

| Need                          | Web (Enketo) | KoboCollect |
|-------------------------------|--------------|-------------|
| No app install                | ✔            | ✖           |
| Fully offline in the field    | limited      | ✔           |
| Attach arbitrary files        | ✔            | ✖ (media only) |
| Long/complex forms            | slower       | better      |
| Anonymous public link         | ✔            | ✖           |

## Exports (Data tab)

- Formats: XLS (recommended — keeps IDs as text if the column was text),
  CSV (risky for long numbers in Excel), SPSS, and GeoJSON for GPS forms.
- Repeats export to separate sheets (see skill 06).
- Export includes system columns (`_id`, `_submission_time`, `_status` …).

## Data management

- **Permissions**: per project, per user — view / add / change submissions.
  Give enumerators "add" only; give supervisors "change".
- **Editing submissions**: enable editing, then edit single submissions in the
  browser via the data table.
- **Deleting**: possible from the table; deleted rows may still be recoverable
  briefly — don't rely on deletion for GDPR-style erasure; avoid collecting
  data you don't need.
- **REST Services / webhooks**: push new submissions to another system's URL
  from project settings (verify payload format in current docs).

## API (automation)

- Token: account settings → API token.
- Common v2 endpoints:
  - `GET /api/v2/assets/` — list projects
  - `GET /api/v2/assets/{uid}/data/` — submissions (JSON, paginated)
  - `GET /api/v2/assets/{uid}/exports/` or POST to create exports (verify)
- Example:

```bash
curl -H "Authorization: Token YOUR_TOKEN" \
  "https://[server].kobotoolbox.org/api/v2/assets/"
```

## Encryption (use deliberately)

Form-level encryption blocks anyone (including server admins) from reading
submissions without the key — but you lose the online data table/editing and
must manage the private key. Enable only if truly required.
