#!/usr/bin/env python3
"""Implement shared memory using multiprocessing.Array and Value."""

from multiprocessing import Array, Process, Value


def worker(numbers: Array, total: Value) -> None:
    for index in range(len(numbers)):
        numbers[index] += 1
    with total.get_lock():
        total.value = sum(numbers)


def main() -> None:
    numbers = Array("i", [1, 2, 3, 4])
    total = Value("i", 0)
    process = Process(target=worker, args=(numbers, total))
    process.start()
    process.join()
    print(f"Shared array: {list(numbers)}")
    print(f"Shared total: {total.value}")


if __name__ == "__main__":
    main()
