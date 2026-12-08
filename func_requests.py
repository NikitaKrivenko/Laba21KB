import requests


def requests_demo():
    try:
        r = requests.get("https://api.github.com", timeout=5)
        print(f"[requests] статус відповіді GitHub API: {r.status_code}")
    except requests.RequestException as e:
        print(f"[requests] помилка запиту: {e}")