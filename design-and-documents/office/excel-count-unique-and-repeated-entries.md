---
title: Excel - Count Unique and Repeated Entries
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Excel - Count Unique and Repeated Entries

## Unique entries in one column

```excel
=COUNTA(UNIQUE(D3:D12))
```

## Distinct entries that occur more than once

```excel
=SUM(--(COUNTIF(D3:D12,UNIQUE(D3:D12))>1))
```

## Unique entries in a two-dimensional range

Convert the range to one column first. The second argument `1` in `TOCOL` ignores blank cells.

```excel
=COUNTA(UNIQUE(TOCOL(A1:Q27,1)))
```
