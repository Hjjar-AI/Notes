# Document research toolkit

A folder-agnostic collection of skills and focused role prompts for mapping, researching, restructuring, verifying, balancing, and delivering a set of documents. It applies to personal, academic, professional, or mixed collections without assuming a particular project or folder layout.

## Choose the workflow

| Need | Skill | Focused role |
| --- | --- | --- |
| Map a document set before editing | [Document restructure](document-restructure/SKILL.md) | [Corpus mapper](roles/corpus-mapper.md) |
| Find and check evidence | [Sourced claims](sourced-claims/SKILL.md) | [Source researcher](roles/source-researcher.md) |
| Add a section without changing existing text | [Document restructure](document-restructure/SKILL.md) | [Section writer](roles/section-writer.md) |
| Check that an edit lost nothing | [Lossless editing](lossless-editing/SKILL.md) | [Fidelity verifier](roles/fidelity-verifier.md) |
| Review contested framing | [Balanced treatment](balanced-treatment/SKILL.md) | [Balance reviewer](roles/balance-reviewer.md) |
| File a document collection | [Document archiving](document-archiving/SKILL.md) | [Document archivist](roles/document-archivist.md) |
| Deliver changes back to a folder | [Safe file delivery](safe-file-delivery/SKILL.md) | No separate role required |

## Typical research pipeline

For a large document set, the usual order is:

1. [Corpus mapper](roles/corpus-mapper.md) inventories the material and records open items, duplication, and contradictions.
2. [Source researcher](roles/source-researcher.md) checks the claims that need evidence.
3. [Section writer](roles/section-writer.md) adds approved material to one file at a time.
4. [Fidelity verifier](roles/fidelity-verifier.md) independently checks content and structure.
5. [Balance reviewer](roles/balance-reviewer.md) reviews contested framing when needed.

The stages are optional and can be performed by one agent or separate role prompts. Give each file only one writer. Always preserve an untouched baseline and use the [document restructure](document-restructure/SKILL.md) workflow for the overall scope.

## Adopt without copying a local layout

- Copy only the skill folders needed by the target workspace, including their referenced files and helpers. Preserve each `SKILL.md` frontmatter block.
- Adapt supported formats, source roots, naming language, retention rules, and available tools to the target workspace. Do not treat an example root or command as universal.
- Do not overwrite existing files of the same name. Resolve collisions explicitly.
- Role files are Markdown instructions, not executable agents. Use them only in a system that supports separate role prompts, and do not assume tools or access the target environment does not provide.
- The Python helpers use only the standard library. Run their `--help` output and test them on synthetic fixtures before using them on real documents.

## Verification and limits

The fidelity helper reports possible lost lines and facts; the structure helper reports links, anchors, and missing required headings. Neither can judge whether moved text still makes sense, whether references still point correctly, or whether merged passages contradict. Read the joins as described in [lossless editing](lossless-editing/SKILL.md).

The skill and role prompts are reusable guidance, not a record of a live document task. Keep private content local unless the user explicitly authorizes a suitable external service.

Source: source-only generalization of the supplied reusable kit; no live document task was used for validation during integration. Examples use synthetic values and no project-specific paths.
