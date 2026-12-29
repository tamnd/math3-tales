#!/usr/bin/env bash
# Print the codes of the volumes that changed since a commit, for example "A1 F1".
# Print nothing if all volumes must be built: when a file outside the volumes changed, or when no volume changed.
#
# Usage: scripts/changed-volumes.sh <commit>
set -euo pipefail
cd "$(dirname "$0")/.."

codes=()
files=$(git diff --name-only --no-renames "$1" HEAD)
while IFS= read -r file; do
  if [[ $file =~ ^content/([A-Z][0-9]+)-[^/]+/ ]] && [ -d "${BASH_REMATCH[0]}" ]; then
    codes+=("${BASH_REMATCH[1]}")
  else
    exit 0
  fi
done <<< "$files"
printf '%s\n' "${codes[@]}" | sort -u | paste -sd ' ' -
