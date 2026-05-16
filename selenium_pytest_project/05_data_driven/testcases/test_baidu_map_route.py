import os
import time

import pytest

from config.settings import BAIDU_MAP_URL
from config.settings import ROUTE_CASE_FILE
from config.settings import SCREENSHOT_DIR
from utils.data_loader import load_json
from utils.route_helpers import click_route_button
from utils.route_helpers import click_search_button
from utils.route_helpers import input_end_place
from utils.route_helpers import input_start_place
from utils.route_helpers import select_route_mode
from utils.route_helpers import wait_for_route_result


route_cases = load_json(ROUTE_CASE_FILE)


@pytest.mark.route
@pytest.mark.parametrize("case_data", route_cases)
def test_baidu_map_route_planning(driver, logger, case_data):
    case_id = case_data["case_id"]
    case_name = case_data["case_name"]
    mode = case_data["mode"]
    start = case_data["start"]
    end = case_data["end"]
    expected_keywords = case_data["expected_keywords"]

    logger.info("=" * 80)
    logger.info(f"开始执行测试用例：{case_id} - {case_name}")

    try:
        driver.get(BAIDU_MAP_URL)
        time.sleep(3)

        click_route_button(driver)
        time.sleep(2)

        select_route_mode(driver, mode)

        input_start_place(driver, start)
        time.sleep(1)

        end_input = input_end_place(driver, end)
        time.sleep(1)

        click_search_button(driver, end_input)

        result = wait_for_route_result(driver, expected_keywords)

        screenshot_path = os.path.join(
            SCREENSHOT_DIR,
            f"{case_id}_{time.strftime('%Y%m%d_%H%M%S')}.png"
        )
        driver.save_screenshot(screenshot_path)

        assert result is True, f"测试失败：{case_name} 未成功显示路线规划结果"

    except Exception as e:
        error_path = os.path.join(
            SCREENSHOT_DIR,
            f"{case_id}_error_{time.strftime('%Y%m%d_%H%M%S')}.png"
        )
        driver.save_screenshot(error_path)

        pytest.fail(f"测试用例执行异常：{case_id}，错误信息：{e}")
