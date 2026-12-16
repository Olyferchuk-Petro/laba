"""Демонстрація вбудованої бібліотеки itertools: комбінаторика та накопичення."""

import itertools


def demo_itertools() -> None:
    """Генерує комбінації елементів та накопичені суми за допомогою itertools."""
    items = ["A", "B", "C", "D"]
    combos = ["".join(pair) for pair in itertools.combinations(items, 2)]
    prefix_sums = list(itertools.accumulate([10, 20, 30, 40]))

    print(f"Комбінації по 2 з {items}: {combos}")
    print(f"Накопичені суми [10, 20, 30, 40]: {prefix_sums}")
