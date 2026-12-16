"""Демонстрація вбудованої бібліотеки math: математичні обчислення."""

import math


def demo_math() -> None:
    """Обчислює площу кола, гіпотенузу, факторіал та НСД за допомогою math."""
    radius = 5.0
    area = math.pi * radius**2
    hypotenuse = math.hypot(3, 4)
    fact_6 = math.factorial(6)
    divisor = math.gcd(48, 180)

    print(f"Площа кола (r={radius}): {area:.2f}")
    print(f"Гіпотенуза (3, 4): {hypotenuse}")
    print(f"Факторіал 6!: {fact_6}")
    print(f"НСД(48, 180): {divisor}")
