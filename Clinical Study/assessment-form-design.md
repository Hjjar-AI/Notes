# Design and version assessment forms

Build around the workflow the assessment needs to support. The same schema can drive form entry, validation, localization and export when it describes how fields are stored as well as how they appear.

## Record the contract

| Element | What to preserve |
| --- | --- |
| Template and version | Stable identifier, revision, intended assessor and assessment context |
| Field | Stable ID, type, choice IDs, display labels and help text in the needed languages |
| Rating or selection | Allowed scale and the meaning of each label, explicit missing and inapplicable values, single or multiple choice |
| Conditions | Requiredness by state, dependencies between fields, mutually exclusive options and nested validation |
| Submitted record | Template version, permitted authors and reviewers, timestamps, meaningful attestations and the selection actually saved |
| Export | Stable field mapping, original rating meanings, supported format version and behavior for unknown values |

Form markup can identify the intended input, such as a radio group for an anchored rating or a clearly labelled checklist for multiple values. Verify keyboard and screen reader behavior and translated rendering independently. Validate required fields and cross-field combinations at the persistence boundary. Preserve earlier form meaning when labels or scales change. Use synthetic submissions for round-trip and failure checks.

Earlier Clinic references retain worked examples of shared and form-specific data, CSV scales, and interoperability fields. Treat their clinical thresholds and assessment criteria as project proposals requiring their own authoritative review. [Clinic schema collection](../Project%20References/Vue%20Clinic/%D8%A8%D9%8A%D8%A7%D9%86%D8%A7%D8%AA%20%D9%88%D9%85%D8%AE%D8%B7%D8%B7%D8%A7%D8%AA/README.md) · [Visual and accessibility review](../Design%20and%20Documents/visual-review.md)
