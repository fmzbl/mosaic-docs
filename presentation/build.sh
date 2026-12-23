#!/usr/bin/env bash
set -euo pipefail

presentation_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
input="$presentation_dir/presentation.html"
output="${1:-$presentation_dir/mosaic-philosophy.pdf}"

browser="${CHROMIUM:-}"
if [[ -z "$browser" ]]; then
  browser="$(find "$HOME/.fresco/browser" -type f \( -name chromium -o -name chrome -o -name chrome-headless-shell \) -perm -111 2>/dev/null | head -1 || true)"
fi
if [[ -z "$browser" ]]; then
  browser="$(command -v chromium 2>/dev/null || true)"
fi
mkdir -p "$(dirname "$output")"
if [[ -n "$browser" ]]; then
  "$browser" --headless --disable-gpu --no-sandbox --allow-file-access-from-files \
    --print-to-pdf-no-header --print-to-pdf="$output" "file://$input"
else
  renderer="${WEASYPRINT:-$(command -v weasyprint 2>/dev/null || true)}"
  if [[ -z "$renderer" ]]; then
    echo "mosaic presentation: install Chromium or WeasyPrint" >&2
    exit 1
  fi
  "$renderer" --base-url "$presentation_dir" "$input" "$output"
fi

if [[ ! -s "$output" ]]; then
  echo "mosaic presentation: renderer created no PDF" >&2
  exit 1
fi
echo "mosaic presentation: wrote $output"
