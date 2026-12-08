import qrcode


def qrcode_demo():
    img = qrcode.make("https://github.com")
    img.save("qr.png")
    print("[qrcode] QR-код збережено в qr.png")