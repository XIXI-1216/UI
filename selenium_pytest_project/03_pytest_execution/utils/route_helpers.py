import time

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.expected_conditions import element_to_be_clickable
from selenium.webdriver.support.expected_conditions import presence_of_element_located
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import ROUTE_RESULT_POLL_INTERVAL
from config.settings import ROUTE_RESULT_TIMEOUT


def find_first_visible(driver, locators, timeout=10):
    """
    从多个定位器中找到第一个存在且显示的元素。
    """
    wait = WebDriverWait(driver, timeout)
    last_exception = None

    for by, value in locators:
        try:
            element = wait.until(presence_of_element_located((by, value)))
            if element.is_displayed():
                return element
        except Exception as e:
            last_exception = e

    raise last_exception


def click_first_clickable(driver, locators, timeout=10):
    """
    从多个定位器中找到第一个可点击元素并点击。
    """
    wait = WebDriverWait(driver, timeout)
    last_exception = None

    for by, value in locators:
        try:
            element = wait.until(element_to_be_clickable((by, value)))
            element.click()
            return element
        except Exception as e:
            last_exception = e

    raise last_exception


def click_route_button(driver):
    locators = [
        (By.CSS_SELECTOR, "#sole-searchbox-content .route-button"),
        (By.CSS_SELECTOR, ".route-button"),
        (By.XPATH, "//*[contains(text(),'路线')]"),
    ]

    click_first_clickable(driver, locators, timeout=15)


def select_route_mode(driver, mode):
    locators = [
        (By.XPATH, f"//*[contains(text(),'{mode}')]"),
        (By.CSS_SELECTOR, f"[data-title='{mode}']"),
        (By.CSS_SELECTOR, f"[title='{mode}']"),
    ]

    try:
        click_first_clickable(driver, locators, timeout=5)
    except Exception:
        pass


def input_start_place(driver, start_place):
    locators = [
        (By.CSS_SELECTOR, "input[placeholder*='起点']"),
        (By.CSS_SELECTOR, ".route-start input"),
        (By.CSS_SELECTOR, "#route-searchbox-content .route-start input"),
        (By.XPATH, "//input[contains(@placeholder,'起点')]"),
        (By.XPATH, "(//*[contains(@class,'route-start')]//input)[1]"),
    ]

    element = find_first_visible(driver, locators, timeout=10)
    element.click()
    element.send_keys(Keys.CONTROL, "a")
    element.send_keys(Keys.BACK_SPACE)
    element.send_keys(start_place)


def input_end_place(driver, end_place):
    locators = [
        (By.CSS_SELECTOR, "input[placeholder*='终点']"),
        (By.CSS_SELECTOR, ".route-end input"),
        (By.CSS_SELECTOR, "#route-searchbox-content .route-end input"),
        (By.XPATH, "//input[contains(@placeholder,'终点')]"),
        (By.XPATH, "(//*[contains(@class,'route-end')]//input)[1]"),
    ]

    element = find_first_visible(driver, locators, timeout=10)
    element.click()
    element.send_keys(Keys.CONTROL, "a")
    element.send_keys(Keys.BACK_SPACE)
    element.send_keys(end_place)

    return element


def click_search_button(driver, end_input):
    locators = [
        (By.CSS_SELECTOR, "#search-button"),
        (By.CSS_SELECTOR, ".search-button"),
        (By.CSS_SELECTOR, ".route-search-button"),
        (By.XPATH, "//*[contains(text(),'搜索')]"),
    ]

    try:
        click_first_clickable(driver, locators, timeout=10)
    except Exception:
        end_input.send_keys(Keys.ENTER)


def wait_for_route_result(driver, expected_keywords):
    """
    轮询等待路线规划结果出现。
    相比原始 standalone 脚本，增加最大等待时间，避免无限等待。
    """
    start_time = time.time()

    while time.time() - start_time <= ROUTE_RESULT_TIMEOUT:
        try:
            page_text = driver.find_element(By.TAG_NAME, "body").text
            if any(keyword in page_text for keyword in expected_keywords):
                return True
        except Exception:
            pass

        time.sleep(ROUTE_RESULT_POLL_INTERVAL)

    return False
