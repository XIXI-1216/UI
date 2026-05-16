import os
import time

from config.settings import BAIDU_MAP_URL
from config.settings import END_PLACE
from config.settings import EXPECTED_KEYWORDS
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
    if not os.path.exists(SCREENSHOT_DIR):
        os.makedirs(SCREENSHOT_DIR)


def main():
    prepare_dirs()

    logger = get_logger()
    driver = create_driver()

    try:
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

        logger.info("等待路线规划结果加载")
        result = wait_for_route_result(driver, EXPECTED_KEYWORDS)

        screenshot_path = os.path.join(
            SCREENSHOT_DIR,
            "baidu_map_route_refactor.png"
        )
        driver.save_screenshot(screenshot_path)

        if result:
            logger.info("测试通过：成功显示路线规划结果")
        else:
            logger.error("测试失败：未在指定时间内发现路线规划结果")

    except Exception as e:
        logger.error(f"测试执行异常：{e}")
        error_path = os.path.join(SCREENSHOT_DIR, "baidu_map_route_error.png")
        driver.save_screenshot(error_path)

    finally:
        driver.quit()
        logger.info("浏览器已关闭")


if __name__ == "__main__":
    main()
