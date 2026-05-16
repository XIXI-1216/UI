import os


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BAIDU_MAP_URL = "https://map.baidu.com/"

ROUTE_MODE = "驾车"
START_PLACE = "丽江"
END_PLACE = "大理"
EXPECTED_KEYWORDS = ["公里", "小时", "分钟", "方案", "票价"]

IMPLICIT_WAIT = 5
EXPLICIT_WAIT = 20
PAGE_LOAD_TIMEOUT = 30

ROUTE_RESULT_POLL_INTERVAL = 6
ROUTE_RESULT_TIMEOUT = 90

SCREENSHOT_DIR = os.path.join(BASE_DIR, "screenshots")
LOG_DIR = os.path.join(BASE_DIR, "logs")
