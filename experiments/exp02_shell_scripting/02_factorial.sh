#!/usr/bin/env bash
set -u

number="${1:-}"
if [[ -z "$number" ]]; then
  read -r -p "Enter a non-negative integer: " number
fi

if ! [[ "$number" =~ ^[0-9]+$ ]]; then
  echo "Please enter a non-negative integer."
  exit 1
fi

factorial=1
for (( i = 2; i <= number; i++ )); do
  factorial=$(( factorial * i ))
done

echo "Factorial of $number is $factorial"
