import time

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.expected_conditions import element_to_be_clickable
from selenium.webdriver.support.expected_conditions import presence_of_element_located
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import BAIDU_MAP_URL
from config.settings import EXPLICIT_WAIT
from config.settings import ROUTE_RESULT_POLL_INTERVAL
from config.settings import ROUTE_RESULT_TIMEOUT


class BaiduMapKeywords:
    """
    百度地图页面操作关键字。
    """

    def __init__(self, driver, logger):
        self.driver = driver
        self.logger = logger
        self.wait = WebDriverWait(driver, EXPLICIT_WAIT)
        self.last_end_input = None

    def open_baidu_map(self):
        self.logger.info("打开百度地图首页")
        self.driver.get(BAIDU_MAP_URL)
        self.wait.until(presence_of_element_located((By.TAG_NAME, "body")))
        time.sleep(3)

    def find_first_visible(self, locators, timeout=10):
        wait = WebDriverWait(self.driver, timeout)
        last_exception = None

        for by, value in locators:
            try:
                element = wait.until(presence_of_element_located((by, value)))
                if element.is_displayed():
                    return element
            except Exception as e:
                last_exception = e

        raise last_exception

    def click_first_clickable(self, locators, timeout=10):
        wait = WebDriverWait(self.driver, timeout)
        last_exception = None

        for by, value in locators:
            try:
                element = wait.until(element_to_be_clickable((by, value)))
                element.click()
                return element
            except Exception as e:
                last_exception = e

        raise last_exception

    def click_route_button(self):
        self.logger.info("点击路线按钮")

        locators = [
            (By.CSS_SELECTOR, "#sole-searchbox-content .route-button"),
            (By.CSS_SELECTOR, ".route-button"),
            (By.XPATH, "//*[contains(text(),'路线')]"),
        ]

        self.click_first_clickable(locators, timeout=15)
        time.sleep(2)

    def select_route_mode(self, mode):
        self.logger.info(f"选择出行方式：{mode}")

        locators = [
            (By.XPATH, f"//*[contains(text(),'{mode}')]"),
            (By.CSS_SELECTOR, f"[data-title='{mode}']"),
            (By.CSS_SELECTOR, f"[title='{mode}']"),
        ]

        try:
            self.click_first_clickable(locators, timeout=5)
        except Exception:
            self.logger.warning(f"未找到出行方式按钮：{mode}，可能默认已选中")

    def input_start_place(self, start_place):
        self.logger.info(f"输入起点：{start_place}")

        locators = [
            (By.CSS_SELECTOR, "input[placeholder*='起点']"),
            (By.CSS_SELECTOR, ".route-start input"),
            (By.CSS_SELECTOR, "#route-searchbox-content .route-start input"),
            (By.XPATH, "//input[contains(@placeholder,'起点')]"),
            (By.XPATH, "(//*[contains(@class,'route-start')]//input)[1]"),
        ]

        element = self.find_first_visible(locators, timeout=10)
        element.click()
        element.send_keys(Keys.CONTROL, "a")
        element.send_keys(Keys.BACK_SPACE)
        element.send_keys(start_place)

    def input_end_place(self, end_place):
        self.logger.info(f"输入终点：{end_place}")

        locators = [
            (By.CSS_SELECTOR, "input[placeholder*='终点']"),
            (By.CSS_SELECTOR, ".route-end input"),
            (By.CSS_SELECTOR, "#route-searchbox-content .route-end input"),
            (By.XPATH, "//input[contains(@placeholder,'终点')]"),
            (By.XPATH, "(//*[contains(@class,'route-end')]//input)[1]"),
        ]

        element = self.find_first_visible(locators, timeout=10)
        element.click()
        element.send_keys(Keys.CONTROL, "a")
        element.send_keys(Keys.BACK_SPACE)
        element.send_keys(end_place)

        self.last_end_input = element

    def click_search_button(self):
        self.logger.info("点击搜索按钮")

        locators = [
            (By.CSS_SELECTOR, "#search-button"),
            (By.CSS_SELECTOR, ".search-button"),
            (By.CSS_SELECTOR, ".route-search-button"),
            (By.XPATH, "//*[contains(text(),'搜索')]"),
        ]

        try:
            self.click_first_clickable(locators, timeout=10)
        except Exception:
            self.logger.warning("未找到搜索按钮，尝试使用回车键搜索")
            self.last_end_input.send_keys(Keys.ENTER)

    def wait_route_result(self, expected_keywords):
        self.logger.info("等待路线规划结果加载")

        start_time = time.time()

        while time.time() - start_time <= ROUTE_RESULT_TIMEOUT:
            try:
                page_text = self.driver.find_element(By.TAG_NAME, "body").text
                if any(keyword in page_text for keyword in expected_keywords):
                    self.logger.info("路线规划结果已显示")
                    return True
            except Exception as e:
                self.logger.warning(f"读取页面文本失败，继续等待：{e}")

            time.sleep(ROUTE_RESULT_POLL_INTERVAL)

        self.logger.error(f"超时未发现路线结果关键字：{expected_keywords}")
        return False

    def save_screenshot(self, file_path):
        self.driver.save_screenshot(file_path)
        self.logger.info(f"保存截图：{file_path}")
