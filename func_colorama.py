 from colorama import Fore, Style, init


def colorama_demo():
    init()
    print(Fore.GREEN + "[colorama] зелений текст" + Style.RESET_ALL)