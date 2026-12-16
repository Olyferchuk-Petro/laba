"""Демонстрація сторонньої бібліотеки pyfiglet: генерація ASCII-арт заголовків."""

import pyfiglet


def demo_pyfiglet() -> None:
    """Створює та виводить ASCII-банер за допомогою pyfiglet."""
    banner = pyfiglet.figlet_format("LAB 4", font="slant")
    print(banner.rstrip())
