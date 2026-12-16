"""Демонстрація вбудованої бібліотеки time: поточний час та замір виконання."""

import time


def demo_time() -> None:
    """Виводить поточний локальний час і вимірює час виконання циклу."""
    formatted_now = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    start = time.perf_counter()
    total = sum(range(100_000))
    elapsed_ms = (time.perf_counter() - start) * 1000

    print(f"Локальний час: {formatted_now}")
    print(f"Сума 0..99999 = {total}, час обчислення: {elapsed_ms:.3f} мс")
