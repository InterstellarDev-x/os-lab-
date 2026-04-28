#!/usr/bin/env bash
set -u

if (( $# == 0 )); then
  read -r -p "Enter positions separated by spaces: " -a values
else
  values=("$@")
fi

fib_at() {
  local n="$1"
  local a=0
  local b=1
  local next
  for (( i = 0; i < n; i++ )); do
    next=$(( a + b ))
    a=$b
    b=$next
  done
  echo "$a"
}

for value in "${values[@]}"; do
  if ! [[ "$value" =~ ^[0-9]+$ ]]; then
    echo "$value is not a non-negative integer"
    continue
  fi
  echo "F($value) = $(fib_at "$value")"
done
