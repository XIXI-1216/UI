import json


def load_json(file_path):
    """
    读取 JSON 测试数据文件。
    """
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)
