---
title: Regex Reference
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Regex Reference

Patterns are retained as saved; their matching behavior has not been verified.

## Line by word — saved pattern

```regex
^.*?\Whole line by word\b.*$
```

## Literal bold [CRITICAL] marker

```regex
\*\*\[CRITICAL\]\*\*
```

## Whole line containing the marker

```regex
^.*\*\*\[CRITICAL\]\*\*.*$
```

## Comment lines excluding backend or empty

```regex
^[ \t]*#(?!.*(?:backend|empty)).*\r?\n
```

Matches indented or unindented `#` comment lines that contain neither `backend` nor `empty`. Include the newline in the match to delete the whole line rather than leave a blank one.

## Multiline HTML comments — saved VS Code pattern

```regex
<!--([^-->]*\n[\s\S]*?)-->
```

## Multiline documentation comments — saved VS Code pattern

```regex
/\*\*([^*/]*\n[\s\S]*?)\*/\r?\n?
```
