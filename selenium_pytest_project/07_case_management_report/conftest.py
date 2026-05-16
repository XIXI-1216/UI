import os

import pytest

from config.settings import LOG_DIR
from config.settings import REPORT_DIR
from config.settings import SCREENSHOT_DIR
from utils.browser import create_driver
from utils.logger import get_logger


@pytest.fixture(scope="session", autouse=True)
def prepare_dirs():
    for directory in [SCREENSHOT_DIR, LOG_DIR, REPORT_DIR]:
        if not os.path.exists(directory):
            os.makedirs(directory)


@pytest.fixture(scope="session")
def logger():
    return get_logger()


@pytest.fixture(scope="function")
def driver(logger):
    logger.info("启动浏览器")
    browser = create_driver()

    yield browser

    logger.info("关闭浏览器")
    browser.quit()
