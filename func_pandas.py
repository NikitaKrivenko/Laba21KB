import pandas as pd


def pandas_demo():
    df = pd.DataFrame({"name": ["Оля", "Іван", "Марія"], "grade": [90, 75, 85]})
    print(f"[pandas] середня оцінка = {df['grade'].mean():.1f}")