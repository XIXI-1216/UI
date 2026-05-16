import os


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BAIDU_MAP_URL = "https://map.baidu.com/"

IMPLICIT_WAIT = 5
EXPLICIT_WAIT = 20
PAGE_LOAD_TIMEOUT = 30

ROUTE_RESULT_POLL_INTERVAL = 6
ROUTE_RESULT_TIMEOUT = 90

SCREENSHOT_DIR = os.path.join(BASE_DIR, "screenshots")
LOG_DIR = os.path.join(BASE_DIR, "logs")
REPORT_DIR = os.path.join(BASE_DIR, "reports")
DATA_DIR = os.path.join(BASE_DIR, "data")

ROUTE_CASE_FILE = os.path.join(DATA_DIR, "route_cases.json")
