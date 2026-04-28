#!/usr/bin/env bash
set -u

choice="${1:-}"
if [[ -z "$choice" ]]; then
  echo "1. Show date"
  echo "2. Show current directory"
  echo "3. List files"
  echo "4. Show current user"
  read -r -p "Enter choice: " choice
fi

case "$choice" in
  1) date ;;
  2) pwd ;;
  3) ls -la ;;
  4) whoami ;;
  *) echo "Invalid choice" ;;
esac
