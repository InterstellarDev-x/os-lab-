#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUTPUT="$ROOT_DIR/scripts/os_lab_all_in_one.sh"
ARCHIVE="$(mktemp)"

cleanup() {
  rm -f "$ARCHIVE"
}
trap cleanup EXIT

tar -C "$ROOT_DIR" \
  --exclude=".git" \
  --exclude="*/__pycache__" \
  --exclude="*.pyc" \
  --exclude="scripts/os_lab_all_in_one.sh" \
  -czf "$ARCHIVE" \
  .gitignore README.md experiments links scripts/make_bundle.sh

{
  printf '%s\n' '#!/usr/bin/env bash'
  printf '%s\n' 'set -euo pipefail'
  printf '%s\n' ''
  printf '%s\n' 'TARGET_DIR="${1:-os_lab_assignments}"'
  printf '%s\n' 'ARCHIVE_FILE="$(mktemp)"'
  printf '%s\n' 'cleanup() { rm -f "$ARCHIVE_FILE"; }'
  printf '%s\n' 'trap cleanup EXIT'
  printf '%s\n' ''
  printf '%s\n' 'ARCHIVE_BASE64=$(cat <<'"'BUNDLE_EOF'"''
  base64 < "$ARCHIVE"
  printf '%s\n' 'BUNDLE_EOF'
  printf '%s\n' ')'
  printf '%s\n' ''
  printf '%s\n' 'if ! printf "%s" "$ARCHIVE_BASE64" | base64 -d > "$ARCHIVE_FILE" 2>/dev/null; then'
  printf '%s\n' '  printf "%s" "$ARCHIVE_BASE64" | base64 -D > "$ARCHIVE_FILE"'
  printf '%s\n' 'fi'
  printf '%s\n' ''
  printf '%s\n' 'mkdir -p "$TARGET_DIR"'
  printf '%s\n' 'tar -xzf "$ARCHIVE_FILE" -C "$TARGET_DIR"'
  printf '%s\n' 'echo "OS lab assignments extracted to: $TARGET_DIR"'
  printf '%s\n' 'echo "Read: $TARGET_DIR/README.md"'
} > "$OUTPUT"

chmod +x "$OUTPUT"
echo "Generated $OUTPUT"
