# Extraction and classification

Use this reference when filename and path clues are not enough to classify a file. The goal is the smallest local extraction that resolves the ambiguity, not a full read of every document.

## Per-format extraction

Prefer local parsers already available in the environment. If a parser is unavailable, record the format as unsupported rather than sending private content to an external service without authorization.

| Format | Bounded local extraction |
| --- | --- |
| Plain text, Markdown, CSV | First lines, headings, and a small number of representative rows |
| PDF (text-based) | First page text, headings, and document metadata |
| PDF (scanned) or image | OCR on the first page or the relevant region only |
| Office documents (`.docx`, `.xlsx`, `.pptx`) | Headings, first sheet or slide, and a small number of representative cells |
| Email files | Headers, subject, sender, and the first lines of the body |
| Archives (`.zip` and similar) | Member listing first; extract members only when the user includes archive contents in scope |
| Unknown or unreadable | No extraction; route to the review area with the reason recorded |

Do not extract entire archives or entire workbooks merely because a parser can. Bounded extraction keeps private data exposure small and keeps classification fast.

## Classification confidence

Classify conservatively and record the basis in the plan:

- **High confidence:** path, filename, and metadata agree, or an excerpt states the function explicitly. File directly.
- **Medium confidence:** one strong clue with no contradiction. File, but include the excerpt basis in the plan so a reviewer can spot-check.
- **Low confidence:** clues conflict or the excerpt is ambiguous. Route to the review area; do not invent a subject, date, client, or document type.

Prefer the path and filename when they are already descriptive. Pass both the original relative path and a short text excerpt when content is needed, so the decision can be audited without reopening the file.

## Review queue

- Keep a separate review area only for material that truly cannot be read or classified.
- For each review entry, record the reason: unreadable format, broken file, missing parser, ambiguous subject, or conflicting dates.
- List unsupported formats clearly in the close-out report so the user can decide whether to install a parser, convert the files, or leave them in place.
- Never send private snippets or original paths to an external model without explicit authorization. If an external service is authorized, send only the minimum excerpt needed and record that it was used.
