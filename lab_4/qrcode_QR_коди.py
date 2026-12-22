import qrcode


def run():
    qr = qrcode.QRCode()
    qr.add_data("Python")
    qr.make()
    size = qr.modules_count
    return f"{size} x {size}"
