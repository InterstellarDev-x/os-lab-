#!/usr/bin/env bash
set -u

limit="${1:-5}"
if ! [[ "$limit" =~ ^[0-9]+$ ]]; then
  echo "Usage: $0 [positive-limit]"
  exit 1
fi

echo "For loop:"
for (( i = 1; i <= limit; i++ )); do
  printf "%s " "$i"
done
echo

echo "While loop:"
i=1
while (( i <= limit )); do
  printf "%s " "$i"
  i=$(( i + 1 ))
done
echo

echo "Until loop:"
i=1
until (( i > limit )); do
  printf "%s " "$i"
  i=$(( i + 1 ))
done
echo
