"""Демонстрація вбудованої бібліотеки sys: параметри інтерпретатора та пам'ять."""

import sys


def demo_sys() -> None:
    """Виводить версію Python, платформу, кількість вбудованих модулів та розмір об'єкта."""
    sample_list = list(range(100))
    print(f"Версія Python: {sys.version.split()[0]}")
    print(f"Платформа: {sys.platform}")
    print(f"Кількість C-вбудованих модулів: {len(sys.builtin_module_names)}")
    print(f"Розмір списку з 100 чисел у пам'яті: {sys.getsizeof(sample_list)} байт")
