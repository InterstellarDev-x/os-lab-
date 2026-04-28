#!/usr/bin/env bash
set -u

number="${1:-}"
if [[ -z "$number" ]]; then
  read -r -p "Enter a number: " number
fi

if ! [[ "$number" =~ ^-?[0-9]+$ ]]; then
  echo "Please enter an integer."
  exit 1
fi

if (( number % 2 == 0 )); then
  echo "$number is even"
else
  echo "$number is odd"
fi
