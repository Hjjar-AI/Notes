# Prepare a source packet for review

Choose the smallest set of files needed to answer the review question. Start with the repository instructions, the actual entry point, and the source or tests that establish the relevant behavior. Include the revision, what triggered the review, how to reproduce the behavior safely, and which details are synthetic. Keep uncommitted changes explicit in a separate reviewed patch when they matter.

## Collect a narrow snapshot

Use the [source packet helper](tools/source-packet.py) with Git and Python 3. Pass exact file paths relative to the selected repository's root. Without `--output` it prints the resolved commit and selected paths. With `--output` it creates a new local JSON file containing that revision and the requested UTF-8 blobs.

```sh
python3 tools/source-packet.py --repo /path/to/example --ref HEAD -- README.md docs/setup.md
python3 tools/source-packet.py --repo /path/to/example --ref HEAD --output /tmp/example-review.json -- README.md docs/setup.md
```

The helper selects committed regular files and guards common protected paths. It has a 1 MiB input limit. It excludes working-tree changes, symlinks and submodules by construction. On POSIX it gives the output owner read/write permissions. Inspect each file and the completed packet before sharing. A protected filename check cannot detect sensitive text in a tracked source file.

The ProjectsParser experiment and copies in Clinic and Mukhtabir record other extraction modes. Use the narrow shared helper for source review. A whole-tree export can include unrelated configuration and private material. [Git tree reference](https://git-scm.com/docs/git-ls-tree)
