"""Демонстрація вбудованої бібліотеки zlib: стиснення даних та контрольна сума."""

import zlib


def demo_zlib() -> None:
    """Стискає рядок за допомогою zlib, перевіряє розпакування та CRC32."""
    raw_bytes = ("Лабораторна робота 4 — тестування стиснення zlib. " * 5).encode("utf-8")
    compressed = zlib.compress(raw_bytes, level=9)
    restored = zlib.decompress(compressed)
    checksum = zlib.crc32(raw_bytes)

    ratio = (1 - len(compressed) / len(raw_bytes)) * 100
    print(f"Початковий розмір: {len(raw_bytes)} байт -> стиснутий: {len(compressed)} байт ({ratio:.1f}% економії)")
    print(f"CRC32: {checksum:#010x}")
    print(f"Розпакування збігається з оригіналом: {restored == raw_bytes}")
