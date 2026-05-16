import os


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# TODO：填写被测地址
BAIDU_MAP_URL = ""

# TODO：填写等待时间配置
IMPLICIT_WAIT = 5
EXPLICIT_WAIT = 20
PAGE_LOAD_TIMEOUT = 30

# TODO：填写路线结果轮询配置
ROUTE_RESULT_POLL_INTERVAL = 6
ROUTE_RESULT_TIMEOUT = 90

# TODO：填写目录配置
SCREENSHOT_DIR = os.path.join(BASE_DIR, "screenshots")
LOG_DIR = os.path.join(BASE_DIR, "logs")
REPORT_DIR = os.path.join(BASE_DIR, "reports")
DATA_DIR = os.path.join(BASE_DIR, "data")

# TODO：填写测试数据文件路径
ROUTE_CASE_FILE = os.path.join(DATA_DIR, "route_cases.json")
