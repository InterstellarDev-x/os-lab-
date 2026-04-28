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
  printf '%s\n' 'usage() {'
  printf '%s\n' '  echo "Usage: bash os_lab_all_in_one.sh <experiment-number>"'
  printf '%s\n' '  echo "Pass a number from 1 to 10. Example: bash os_lab_all_in_one.sh 4"'
  printf '%s\n' '}'
  printf '%s\n' ''
  printf '%s\n' 'if [ "$#" -ne 1 ]; then'
  printf '%s\n' '  usage'
  printf '%s\n' '  exit 1'
  printf '%s\n' 'fi'
  printf '%s\n' ''
  printf '%s\n' 'TARGET_DIR="os_lab_assignments"'
  printf '%s\n' 'case "$1" in'
  printf '%s\n' '  1|01) EXPERIMENT_NUMBER=1; SELECTED_DIR="experiments/exp01_shell_utilities" ;;'
  printf '%s\n' '  2|02) EXPERIMENT_NUMBER=2; SELECTED_DIR="experiments/exp02_shell_scripting" ;;'
  printf '%s\n' '  3|03) EXPERIMENT_NUMBER=3; SELECTED_DIR="experiments/exp03_process_management" ;;'
  printf '%s\n' '  4|04) EXPERIMENT_NUMBER=4; SELECTED_DIR="experiments/exp04_cpu_scheduling" ;;'
  printf '%s\n' '  5|05) EXPERIMENT_NUMBER=5; SELECTED_DIR="experiments/exp05_multi_level_queue" ;;'
  printf '%s\n' '  6|06) EXPERIMENT_NUMBER=6; SELECTED_DIR="experiments/exp06_ipc" ;;'
  printf '%s\n' '  7|07) EXPERIMENT_NUMBER=7; SELECTED_DIR="experiments/exp07_deadlock_handling" ;;'
  printf '%s\n' '  8|08) EXPERIMENT_NUMBER=8; SELECTED_DIR="experiments/exp08_file_allocation" ;;'
  printf '%s\n' '  9|09) EXPERIMENT_NUMBER=9; SELECTED_DIR="experiments/exp09_thread_synchronization" ;;'
  printf '%s\n' '  10) EXPERIMENT_NUMBER=10; SELECTED_DIR="experiments/exp10_memory_management" ;;'
  printf '%s\n' '  *)'
  printf '%s\n' '    usage'
  printf '%s\n' '    exit 1'
  printf '%s\n' '    ;;'
  printf '%s\n' 'esac'
  printf '%s\n' 'ASSIGNMENT_DIR="${SELECTED_DIR#experiments/}"'
  printf '%s\n' ''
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
  printf '%s\n' 'rm -rf "$TARGET_DIR"'
  printf '%s\n' 'mkdir -p "$TARGET_DIR"'
  printf '%s\n' 'tar -xzf "$ARCHIVE_FILE" -C "$TARGET_DIR" "$SELECTED_DIR"'
  printf '%s\n' 'mv "$TARGET_DIR/$SELECTED_DIR" "$TARGET_DIR/$ASSIGNMENT_DIR"'
  printf '%s\n' 'rmdir "$TARGET_DIR/experiments"'
  printf '%s\n' 'echo "Experiment $EXPERIMENT_NUMBER extracted to: $TARGET_DIR/$ASSIGNMENT_DIR"'
} > "$OUTPUT"

chmod +x "$OUTPUT"
echo "Generated $OUTPUT"
