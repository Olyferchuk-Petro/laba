import math_математика
import random_випадкові_числа
import statistics_статистика
import calendar_календар
import datetime_дата_і_час
import emoji_смайлики
import qrcode_QR_коди
import colorama_кольори
import tabulate_таблиці
import faker_вигадані_дані
import humanize_зручні_числа
import fontTools_шрифти
import docx_документи_Word
import requests_запити_до_сайтів
import pygame_ігри


def main():
    demos = [
        # 5 стандартних модулів Python
        ("math — Математика. Корінь із 81", math_математика.run),
        ("random — Випадкові числа. Кидок кубика", random_випадкові_числа.run),
        ("statistics — Статистика. Середня оцінка з 8, 10 і 12", statistics_статистика.run),
        ("calendar — Календар. Днів у лютому 2024 року", calendar_календар.run),
        ("datetime — Дата й час. Дата у форматі день.місяць.рік", datetime_дата_і_час.run),
        # 10 сторонніх бібліотек
        ("emoji — Рахує смайлики в тексті", emoji_смайлики.run),
        ("qrcode — Створення QR-кодів. Розмір коду для слова Python", qrcode_QR_коди.run),
        ("colorama — Кольоровий текст у консолі", colorama_кольори.run),
        ("tabulate — Виведення даних у таблиці", tabulate_таблиці.run),
        ("faker — Вигадані дані для тестів. Приклад імені", faker_вигадані_дані.run),
        ("humanize — Числа у зручному для людей вигляді. 1500000 байтів", humanize_зручні_числа.run),
        ("fontTools — Робота зі шрифтами. Символ із назвою question", fontTools_шрифти.run),
        ("python-docx — Документи Word. Текст першого абзацу", docx_документи_Word.run),
        ("requests — Запити до сайтів. Підготовлена адреса пошуку", requests_запити_до_сайтів.run),
        ("pygame-ce — Ігри. Чи перетинаються гравець і монета", pygame_ігри.run),
    ]

    for i, (title, run) in enumerate(demos, 1):
        if i == 1:
            print("\n5 стандартних модулів Python")
        if i == 6:
            print("\n10 сторонніх бібліотек")
        print(title, run(), sep=": ")


if __name__ == "__main__":
    main()
