import json


def json_demo():
    data = {"lab": 4, "libs": 15}
    print(f"[json] {json.dumps(data, ensure_ascii=False)}")