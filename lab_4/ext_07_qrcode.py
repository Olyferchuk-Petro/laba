"""Демонстрація сторонньої бібліотеки qrcode: генерація QR-кодів у консолі."""

import qrcode


def demo_qrcode() -> None:
    """Будує QR-код для посилання та виводить його в консоль у форматі ASCII."""
    qr = qrcode.QRCode(border=1)
    qr.add_data("https://github.com")
    qr.make(fit=True)
    print("QR-код для https://github.com:")
    qr.print_ascii(invert=True)
