#!/usr/bin/env python3
"""Implement producer-consumer using Queue and Lock."""

from multiprocessing import Lock, Process, Queue
import time


def producer(queue: Queue, lock: Lock) -> None:
    for item in range(5):
        with lock:
            print(f"Produced {item}", flush=True)
        queue.put(item)
        time.sleep(0.1)
    queue.put(None)


def consumer(queue: Queue, lock: Lock) -> None:
    while True:
        item = queue.get()
        if item is None:
            break
        with lock:
            print(f"Consumed {item}", flush=True)


def main() -> None:
    queue = Queue()
    lock = Lock()
    p1 = Process(target=producer, args=(queue, lock))
    p2 = Process(target=consumer, args=(queue, lock))
    p1.start()
    p2.start()
    p1.join()
    p2.join()


if __name__ == "__main__":
    main()
