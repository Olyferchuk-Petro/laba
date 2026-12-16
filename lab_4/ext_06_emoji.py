"""Демонстрація сторонньої бібліотеки emoji: робота з емодзі-кодами."""

import emoji


def demo_emoji() -> None:
    """Перетворює текстові коди на емодзі, підраховує їх та виконує зворотну конвертацію."""
    text_with_codes = "Запуск проєкту :rocket: успішно виконано :check_mark_button:"
    rendered = emoji.emojize(text_with_codes)
    count = emoji.emoji_count(rendered)
    reverted = emoji.demojize(rendered)

    print(f"З емодзі: {rendered}")
    print(f"Кількість емодзі: {count}")
    print(f"Назад у коди: {reverted}")
