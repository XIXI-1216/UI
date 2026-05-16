import os
import time

import pytest

from config.settings import BAIDU_MAP_URL
from config.settings import END_PLACE
from config.settings import EXPECTED_KEYWORDS
from config.settings import LOG_DIR
from config.settings import ROUTE_MODE
from config.settings import SCREENSHOT_DIR
from config.settings import START_PLACE
from utils.browser import create_driver
from utils.logger import get_logger
from utils.route_helpers import click_route_button
from utils.route_helpers import click_search_button
from utils.route_helpers import input_end_place
from utils.route_helpers import input_start_place
from utils.route_helpers import select_route_mode
from utils.route_helpers import wait_for_route_result


def prepare_dirs():
    """
    创建日志目录和截图目录。

    本阶段还没有使用 Fixture，因此目录准备工作仍然在测试函数中手动完成。
    到 04_fixture_resource_management 阶段后，该逻辑会交给 Fixture 管理。
    """
    for directory in [SCREENSHOT_DIR, LOG_DIR]:
        if not os.path.exists(directory):
            os.makedirs(directory)


def get_screenshot_path(file_name_prefix):
    """
    生成带时间戳的截图路径，避免多次运行时截图文件被覆盖。
    """
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    file_name = f"{file_name_prefix}_{timestamp}.png"
    return os.path.join(SCREENSHOT_DIR, file_name)


@pytest.mark.route
def test_baidu_map_route_planning():
    """
    Pytest 版本的百度地图路线规划测试。

    本阶段学习重点：
    1. 使用 Pytest 接管测试执行；
    2. 使用 test_ 命名规则让 Pytest 自动发现测试函数；
    3. 使用 assert 判断测试结果；
    """
    prepare_dirs()

    logger = get_logger()
    driver = create_driver()

    result = False

    try:
        logger.info("=" * 80)
        logger.info("开始执行测试用例：百度地图路线规划测试")
        logger.info("当前阶段：03_pytest_execution，Pytest 接管测试执行")

        logger.info("打开百度地图首页")
        driver.get(BAIDU_MAP_URL)
        time.sleep(3)

        logger.info("点击路线按钮")
        click_route_button(driver)
        time.sleep(2)

        logger.info(f"选择出行方式：{ROUTE_MODE}")
        select_route_mode(driver, ROUTE_MODE)

        logger.info(f"输入起点：{START_PLACE}")
        input_start_place(driver, START_PLACE)
        time.sleep(1)

        logger.info(f"输入终点：{END_PLACE}")
        end_input = input_end_place(driver, END_PLACE)
        time.sleep(1)

        logger.info("点击搜索按钮")
        click_search_button(driver, end_input)

        logger.info(f"等待路线规划结果，预期关键字：{EXPECTED_KEYWORDS}")
        result = wait_for_route_result(driver, EXPECTED_KEYWORDS)

        if result:
            success_screenshot = get_screenshot_path("baidu_map_route_pytest_success")
            driver.save_screenshot(success_screenshot)

            logger.info("测试步骤执行完成：页面已出现路线规划结果")
            logger.info(f"成功截图已保存：{success_screenshot}")
        else:
            fail_screenshot = get_screenshot_path("baidu_map_route_pytest_fail")
            driver.save_screenshot(fail_screenshot)

            logger.error("测试步骤执行完成，但未发现路线规划结果")
            logger.error(f"失败截图已保存：{fail_screenshot}")

    except Exception as e:
        error_screenshot = get_screenshot_path("baidu_map_route_pytest_error")
        driver.save_screenshot(error_screenshot)

        logger.error("测试执行过程中发生异常")
        logger.error(f"异常信息：{e}")
        logger.error(f"异常截图已保存：{error_screenshot}")

        pytest.fail(f"测试执行异常：{e}")

    finally:
        driver.quit()
        logger.info("浏览器已关闭")
        logger.info("=" * 80)

    assert result is True, "测试失败：未成功显示路线规划结果"
