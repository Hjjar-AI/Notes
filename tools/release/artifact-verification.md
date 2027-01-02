# Verify a downloaded artifact offline

Use [check-artifact.py](check-artifact.py) with a [format 1 release record](artifact-manifest.example.json) supplied independently via a trusted release channel. The producer records the filename, byte count, SHA-256 and full Git object ID for each source checkout after the artifact is finalized.

This example uses an empty synthetic artifact and two illustrative source IDs. Run it from the Notes root in a disposable directory:

```sh
demo_dir=$(mktemp -d)
touch "$demo_dir/artifact-sample.txt"
python3 tools/release/check-artifact.py "$demo_dir/artifact-sample.txt" \
  --manifest tools/release/artifact-manifest.example.json \
  --expect-source backend=0123456789abcdef0123456789abcdef01234567 \
  --expect-source frontend=abcdef0123456789abcdef0123456789abcdef01
```

Pass a source expectation for every checkout that matters to your release. The script compares the filename, size, SHA-256 and selected source IDs, leaving the artifact closed to extraction and execution. Exit 0 means the supplied checks matched. A later packaging or startup gate can run the downloaded bundle in an isolated runtime and check the API and frontend assets actually shipped. APK signer continuity and signed release provenance need the platform's separate signature checks. A checksum obtained from the same untrusted download source offers only a comparison against that source's claim.

Source metadata — distilled from a source-only review of the Clinic archive verifier, synthetic runtime smoke procedure, and Munassiq release receipts. The extracted CLI was exercised with a synthetic artifact.
