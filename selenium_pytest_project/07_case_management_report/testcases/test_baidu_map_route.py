import os
import time

import pytest

from config.settings import ROUTE_CASE_FILE
from config.settings import SCREENSHOT_DIR
from keywords.baidu_map_keywords import BaiduMapKeywords
from utils.data_loader import load_json


route_cases = load_json(ROUTE_CASE_FILE)


@pytest.mark.route
@pytest.mark.smoke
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

    map_page = BaiduMapKeywords(driver, logger)

    try:
        map_page.open_baidu_map()
        map_page.click_route_button()
        map_page.select_route_mode(mode)
        map_page.input_start_place(start)
        map_page.input_end_place(end)
        map_page.click_search_button()

        result = map_page.wait_route_result(expected_keywords)

        screenshot_path = os.path.join(
            SCREENSHOT_DIR,
            f"{case_id}_{time.strftime('%Y%m%d_%H%M%S')}.png"
        )
        map_page.save_screenshot(screenshot_path)

        assert result is True, f"测试失败：{case_name} 未成功显示路线规划结果"

    except Exception as e:
        error_path = os.path.join(
            SCREENSHOT_DIR,
            f"{case_id}_error_{time.strftime('%Y%m%d_%H%M%S')}.png"
        )
        driver.save_screenshot(error_path)

        pytest.fail(f"测试用例执行异常：{case_id}，错误信息：{e}")
