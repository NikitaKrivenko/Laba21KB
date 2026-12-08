from tqdm import tqdm


def tqdm_demo():
    total = 0
    for i in tqdm(range(200000), desc="[tqdm]"):
        total += i
    print(f"[tqdm] сума = {total}")