#!/usr/bin/env bash
# The checks of math3-tales. Each author runs this script before a pull request, and CI runs it again after the merge.
#
# Usage: scripts/ci.sh [--build]
#   --build   also make the web edition and open each play in Chrome (needs pandoc and Chrome)
#
# The PDF and the EPUB are made by the workflow .github/workflows/build.yml.
set -euo pipefail
cd "$(dirname "$0")/.."

step() { printf '\n== %s\n' "$*"; }

step "programs: style"
uvx ruff@0.17.8 check --quiet tools figs content

# These two do not depend on each other, so they run at the same time.
step "pictures and sums, tales and documents"
uv run tools/tales.py figs --check &
figs=$!
uv run tools/tales.py check || fault=1
wait "$figs" || fault=1
[ -z "${fault:-}" ] || exit 1

if [ "${1:-}" = "--build" ]; then
  step "web edition"
  uv run tools/tales.py build --only web
  step "plays"
  uv run tools/tales.py plays
fi

printf '\nci: all checks passed\n'
