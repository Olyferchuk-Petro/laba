"""Демонстрація сторонньої бібліотеки colorama: кольоровий вивід у консоль."""

from colorama import Back, Fore, Style, init


def demo_colorama() -> None:
    """Виводить приклади кольорового форматування тексту за допомогою colorama."""
    init(autoreset=True)
    print(Fore.GREEN + "[OK] colorama успішно підключено!")
    print(Fore.CYAN + Style.BRIGHT + "Інформаційне повідомлення з яскравим стилем.")
    print(Back.YELLOW + Fore.BLACK + " Попередження з кольоровим фоном ")
