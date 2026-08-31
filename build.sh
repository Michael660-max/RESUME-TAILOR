#!/usr/bin/env bash
# Compile a tailored resume and enforce the one-page constraint.
# Usage: ./build.sh generated/<application_dir>
set -euo pipefail

if [ $# -ne 1 ]; then
  echo "usage: $0 <application_dir>" >&2
  exit 2
fi

DIR="$1"
TEX="$DIR/resume.tex"

if [ ! -f "$TEX" ]; then
  echo "error: $TEX not found" >&2
  exit 2
fi

# MacTeX/BasicTeX installs here but does not always land on a non-login PATH.
if ! command -v latexmk >/dev/null 2>&1 && [ -x /Library/TeX/texbin/latexmk ]; then
  PATH="/Library/TeX/texbin:$PATH"
fi

if ! command -v latexmk >/dev/null 2>&1; then
  echo "error: latexmk not found. Install a TeX distribution first." >&2
  exit 127
fi

latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir="$DIR" "$TEX" >/dev/null

LOG="$DIR/resume.log"
# The log wraps long lines, so strip newlines before matching.
PAGES=$(tr -d '\n' < "$LOG" \
  | grep -o 'Output written on[^(]*([0-9]* page' \
  | tail -1 \
  | grep -oE '[0-9]+ page' \
  | grep -oE '[0-9]+')

if [ -z "$PAGES" ]; then
  echo "error: could not determine page count from $LOG" >&2
  exit 1
fi

echo "compiled $DIR/resume.pdf (${PAGES} page(s))"

if [ "$PAGES" -ne 1 ]; then
  echo "FAIL: resume must be exactly one page (got ${PAGES}). Fix content, not formatting." >&2
  exit 1
fi

# Keep only the PDF; the ~45KB of latexmk scratch files have no review value.
rm -f "$DIR"/resume.aux "$DIR"/resume.fdb_latexmk "$DIR"/resume.fls \
      "$DIR"/resume.log "$DIR"/resume.out "$DIR"/resume.synctex.gz

echo "PASS: exactly one page"
