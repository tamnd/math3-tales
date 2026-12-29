#!/usr/bin/env bash
# Installs pandoc, Tectonic, epubcheck and the font Libertinus on an x86_64 Linux host, at the versions and checksums of EDITION.
# Usage: scripts/install-tools.sh pandoc [tectonic] [epubcheck] [libertinus]
set -euo pipefail
cd "$(dirname "$0")/.."

pin() { sed -n "s/^$1:[[:space:]]*//p" EDITION | sed 's/[[:space:]]*#.*$//; s/^"\(.*\)"$/\1/'; }

fetch() { # url, checksum, file
  curl -fsSL --retry 3 -o "$3" "$1"
  echo "$2  $3" | sha256sum --check --quiet
}

work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

for name in "$@"; do
  version="$(pin "$name")"
  sum="$(pin "${name}_sha256")"
  case "$name" in
    pandoc)
      fetch "https://github.com/jgm/pandoc/releases/download/${version}/pandoc-${version}-linux-amd64.tar.gz" "$sum" "$work/pandoc.tar.gz"
      sudo tar -xzf "$work/pandoc.tar.gz" -C /usr/local --strip-components 1
      ;;
    tectonic)
      fetch "https://github.com/tectonic-typesetting/tectonic/releases/download/tectonic%40${version}/tectonic-${version}-x86_64-unknown-linux-musl.tar.gz" "$sum" "$work/tectonic.tar.gz"
      sudo tar -xzf "$work/tectonic.tar.gz" -C /usr/local/bin
      ;;
    epubcheck)
      fetch "https://github.com/w3c/epubcheck/releases/download/v${version}/epubcheck-${version}.zip" "$sum" "$work/epubcheck.zip"
      sudo unzip -q -o "$work/epubcheck.zip" -d /opt
      sudo ln -sfn "/opt/epubcheck-${version}" /opt/epubcheck
      ;;
    libertinus)
      fetch "https://github.com/alerque/libertinus/releases/download/v${version}/Libertinus-${version}.zip" "$sum" "$work/libertinus.zip"
      sudo unzip -q -o -j "$work/libertinus.zip" '*.otf' -d /usr/local/share/fonts/libertinus
      fc-cache -f
      ;;
    *)
      echo "install-tools: unknown tool: $name" >&2
      exit 2
      ;;
  esac
  echo "$name $version"
done
