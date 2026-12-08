import os


def os_demo():
    print(f"[os] поточна папка: {os.getcwd()}, файлів: {len(os.listdir('.'))}")