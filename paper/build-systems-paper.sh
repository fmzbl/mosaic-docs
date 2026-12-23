#!/usr/bin/env bash
set -euo pipefail
paper_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
output="${1:-$paper_dir/mosaic-systems-paper.pdf}"
python3 "$paper_dir/check-listings.py"
python3 "$paper_dir/build-systems-paper.py" "$paper_dir/systems-paper.html" >/dev/null
browser="${CHROMIUM:-$(find "$HOME/.fresco/browser" -type f \( -name chromium -o -name chrome -o -name chrome-headless-shell \) -perm -111 2>/dev/null | head -1 || true)}"
if [[ -n "$browser" ]]; then
  "$browser" --headless --disable-gpu --no-sandbox --allow-file-access-from-files \
    --no-pdf-header-footer --print-to-pdf="$output" "file://$paper_dir/systems-paper.html"
else
  renderer="${WEASYPRINT:-$(command -v weasyprint 2>/dev/null || true)}"
  if [[ -z "$renderer" ]]; then echo "systems paper: install Chromium or WeasyPrint" >&2; exit 1; fi
  args=(--base-url "$paper_dir")
  if "$renderer" --help 2>&1 | grep -q -- '--srgb'; then args+=(--srgb); fi
  "$renderer" "${args[@]}" "$paper_dir/systems-paper.html" "$output"
fi
test -s "$output"
echo "systems paper: wrote $output"
