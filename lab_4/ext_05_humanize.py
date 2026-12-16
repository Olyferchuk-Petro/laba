"""Демонстрація сторонньої бібліотеки humanize: зрозуміле для людини форматування чисел і часу."""

import humanize


def demo_humanize() -> None:
    """Перетворює числа, розміри файлів та інтервали часу у читабельний вигляд."""
    print(f"Велике число: {humanize.intcomma(1250000)}")
    print(f"Розмір файлу: {humanize.naturalsize(15_728_640, binary=True)}")
    print(f"Тривалість: {humanize.precisedelta(3725)}")
