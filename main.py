from func_numpy import numpy_demo
from func_pandas import pandas_demo
from func_matplotlib import matplotlib_demo
from func_requests import requests_demo
from func_colorama import colorama_demo
from func_tqdm import tqdm_demo
from func_pyfiglet import pyfiglet_demo
from func_emoji import emoji_demo
from func_dateutil import dateutil_demo
from func_qrcode import qrcode_demo
from func_math import math_demo
from func_random import random_demo
from func_datetime import datetime_demo
from func_json import json_demo
from func_os import os_demo


def main():
    # зовнішні бібліотеки
    numpy_demo()
    pandas_demo()
    matplotlib_demo()
    requests_demo()
    colorama_demo()
    tqdm_demo()
    pyfiglet_demo()
    emoji_demo()
    dateutil_demo()
    qrcode_demo()
    # вбудовані бібліотеки
    math_demo()
    random_demo()
    datetime_demo()
    json_demo()
    os_demo()


if __name__ == "__main__":
    main()