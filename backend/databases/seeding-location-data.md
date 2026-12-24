# Seed countries and cities from GeoNames

[GeoNames country dumps](https://download.geonames.org/export/dump/) and [alternate names](https://download.geonames.org/export/dump/alternatenames/) are licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Keep the attribution with any redistributed seed and show it in location pickers.

## Preparing the seed

- Select populated places and exclude historical, abandoned, destroyed and section-of-place records.
- Prefer language-labelled, non-historic names, with a fallback when a language is missing.
- Identify places by GeoNames ID. A country-plus-name uniqueness rule fails on real data (the Syria extract had 1,357 duplicate ASCII names).
- Add region or district labels to tell same-named places apart.
- Convert offline, and save source hashes, counts and retrieval date beside the output.

## Loading and using it

- Make reloading safe: keep existing IDs, names, active flags and manual corrections.
- Search on the server with normalized Arabic and English names and paginate results. Select by ID, not free text.
- Seed coordinates are place centroids. Have users pick a service's real position on the map.

Scope of the source example: the Syria extract held 10,816 places, of which 756 had no Arabic-labelled name. It is not a claim that every settlement is present or current.

*From project documents supplied on 23 December 2026; not re-tested here.*

[Databases index](README.md)
