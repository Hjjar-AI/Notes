#!/usr/bin/env bash
# Usage: subset_font.sh input.ttf output.woff2
# Keeps Basic Latin, Latin-1, Arabic blocks, presentation forms, common punctuation. Needs fonttools + brotli.
set -e
pip install fonttools brotli --break-system-packages -q 2>/dev/null || true
pyftsubset "$1" --unicodes="U+0020-007E,U+00A0-00FF,U+0600-06FF,U+0750-077F,U+200C-200F,U+2013-2014,U+2018-201D,U+2022,U+2026,U+FB50-FDFF,U+FE70-FEFF" \
  --layout-features='*' --flavor=woff2 --output-file="$2"
ls -la "$2"
