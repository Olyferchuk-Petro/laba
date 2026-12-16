"""Точка входу для Лабораторної роботи 4: запуск усіх 15 модулів демонстрації бібліотек."""

from builtin_01_math import demo_math
from builtin_02_time import demo_time
from builtin_03_itertools import demo_itertools
from builtin_04_sys import demo_sys
from builtin_05_zlib import demo_zlib
from ext_01_colorama import demo_colorama
from ext_02_pyfiglet import demo_pyfiglet
from ext_03_tabulate import demo_tabulate
from ext_04_faker import demo_faker
from ext_05_humanize import demo_humanize
from ext_06_emoji import demo_emoji
from ext_07_qrcode import demo_qrcode
from ext_08_bs4 import demo_beautifulsoup
from ext_09_yaml import demo_pyyaml
from ext_10_rich import demo_rich


def main() -> None:
    """Послідовно запускає функції демонстрації 10 сторонніх та 5 вбудованих бібліотек."""
    tasks = [
        ("1. [Зовнішня] colorama", demo_colorama),
        ("2. [Зовнішня] pyfiglet", demo_pyfiglet),
        ("3. [Зовнішня] tabulate", demo_tabulate),
        ("4. [Зовнішня] faker", demo_faker),
        ("5. [Зовнішня] humanize", demo_humanize),
        ("6. [Зовнішня] emoji", demo_emoji),
        ("7. [Зовнішня] qrcode", demo_qrcode),
        ("8. [Зовнішня] beautifulsoup4", demo_beautifulsoup),
        ("9. [Зовнішня] pyyaml", demo_pyyaml),
        ("10. [Зовнішня] rich", demo_rich),
        ("11. [Вбудована] math", demo_math),
        ("12. [Вбудована] time", demo_time),
        ("13. [Вбудована] itertools", demo_itertools),
        ("14. [Вбудована] sys", demo_sys),
        ("15. [Вбудована] zlib", demo_zlib),
    ]

    for title, func in tasks:
        print(f"\n=== {title} ===")
        func()


if __name__ == "__main__":
    main()
