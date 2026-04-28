#!/usr/bin/env bash
set -u

count="${1:-}"
if [[ -z "$count" ]]; then
  read -r -p "How many Fibonacci terms? " count
fi

if ! [[ "$count" =~ ^[0-9]+$ ]]; then
  echo "Please enter a non-negative integer."
  exit 1
fi

a=0
b=1
echo "Fibonacci series:"
for (( i = 0; i < count; i++ )); do
  printf "%s " "$a"
  next=$(( a + b ))
  a=$b
  b=$next
done
echo
