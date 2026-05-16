import os

import pytest

from config.settings import LOG_DIR
from config.settings import SCREENSHOT_DIR
from utils.browser import create_driver
from utils.logger import get_logger


@pytest.fixture(scope="session", autouse=True)
def prepare_dirs():
    """
    测试会话开始时，自动创建必要目录。
    """
    for directory in [SCREENSHOT_DIR, LOG_DIR]:
        if not os.path.exists(directory):
            os.makedirs(directory)


@pytest.fixture(scope="session")
def logger():
    """
    整个测试会话共用一个日志对象。
    """
    return get_logger()


@pytest.fixture(scope="function")
def driver(logger):
    """
    每条测试用例启动一个浏览器，用例结束后关闭浏览器。
    """
    logger.info("启动浏览器")
    browser = create_driver()

    yield browser

    logger.info("关闭浏览器")
    browser.quit()
