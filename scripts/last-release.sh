#!/usr/bin/env bash
# Get the books of the last release, so that the build can take each book that did not change.
# Nothing is wrong if there is no such release or if it has no file books.json. Then the build makes all books.
#
# Usage: scripts/last-release.sh <folder>
set -euo pipefail

mkdir -p "$1"
if ! assets=$(gh release view --json assets --jq '.assets[].name') || ! grep -qx books.json <<< "$assets"; then
  echo "The last release has no books.json. The build makes all books."
  exit 0
fi
gh release download --dir "$1" --pattern books.json --pattern '*.pdf' --pattern '*.epub'
# books.json has the checksums of the books, so its own signature is enough.
gh attestation verify "$1/books.json" --repo "$GH_REPO" --signer-workflow "$GH_REPO/.github/workflows/release.yml"
