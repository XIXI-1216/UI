# 导入系统相关模块
import os
import time

# 导入Selenium核心库
from selenium import webdriver
# 元素定位方式
from selenium.webdriver.common.by import By
# 键盘按键（如回车、删除）
from selenium.webdriver.common.keys import Keys
# 等待条件：元素可点击
from selenium.webdriver.support.expected_conditions import element_to_be_clickable
# 等待条件：元素存在
from selenium.webdriver.support.expected_conditions import presence_of_element_located
# 显式等待工具
from selenium.webdriver.support.ui import WebDriverWait


def find_first_visible(driver, locators, timeout=10):
    """
    从多个定位器中，找到【第一个存在且显示在页面上】的元素
    :param driver: 浏览器驱动
    :param locators: 定位器列表，多个备选定位方式
    :param timeout: 每个元素的最大等待时间
    :return: 第一个可见的元素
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
    从多个定位器中，找到【第一个可点击】的元素并点击
    :param driver: 浏览器驱动
    :param locators: 定位器列表
    :param timeout: 等待超时时间
    :return: 被点击的元素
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


def wait_for_route_result(driver, poll_interval=6):
    """
    循环轮询页面，直到出现路线结果（公里/小时/分钟/方案）
    :param driver: 浏览器驱动
    :param poll_interval: 每次轮询间隔秒数
    """
    result_keywords = ["公里", "小时", "分钟", "方案"]
    print("等待路线规划结果加载...")

    while True:
        try:
            page_text = driver.find_element(By.TAG_NAME, "body").text
            if any(kw in page_text for kw in result_keywords):
                return True
        except Exception:
            pass

        time.sleep(poll_interval)


def main():
    """主函数：百度地图路线规划自动化测试"""
    if not os.path.exists("screenshots"):
        os.makedirs("screenshots")

    start_place = "丽江"
    end_place = "大理"

    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(5)

    try:
        driver.get("https://map.baidu.com/")
        print("已打开百度地图首页")
        time.sleep(3)

        route_button_locators = [
            (By.CSS_SELECTOR, "#sole-searchbox-content .route-button"),
            (By.CSS_SELECTOR, ".route-button"),
            (By.XPATH, "//*[contains(text(),'路线')]"),
        ]
        click_first_clickable(driver, route_button_locators, timeout=15)
        print("已点击路线按钮")
        time.sleep(2)

        driving_locators = [
            (By.XPATH, "//*[contains(text(),'驾车')]"),
            (By.CSS_SELECTOR, "[data-title='驾车']"),
            (By.CSS_SELECTOR, "[title='驾车']"),
        ]
        try:
            click_first_clickable(driver, driving_locators, timeout=5)
            print("已选择驾车方式")
        except Exception:
            print("未找到驾车按钮，可能默认已经是驾车模式")

        start_input_locators = [
            (By.CSS_SELECTOR, "input[placeholder*='起点']"),
            (By.CSS_SELECTOR, ".route-start input"),
            (By.CSS_SELECTOR, "#route-searchbox-content .route-start input"),
            (By.XPATH, "//input[contains(@placeholder,'起点')]"),
            (By.XPATH, "(//*[contains(@class,'route-start')]//input)[1]"),
        ]
        start_input = find_first_visible(driver, start_input_locators, timeout=10)
        start_input.click()
        start_input.send_keys(Keys.CONTROL, "a")
        start_input.send_keys(Keys.BACK_SPACE)
        start_input.send_keys(start_place)
        print(f"已输入起点：{start_place}")
        time.sleep(1)

        end_input_locators = [
            (By.CSS_SELECTOR, "input[placeholder*='终点']"),
            (By.CSS_SELECTOR, ".route-end input"),
            (By.CSS_SELECTOR, "#route-searchbox-content .route-end input"),
            (By.XPATH, "//input[contains(@placeholder,'终点')]"),
            (By.XPATH, "(//*[contains(@class,'route-end')]//input)[1]"),
        ]
        end_input = find_first_visible(driver, end_input_locators, timeout=10)
        end_input.click()
        end_input.send_keys(Keys.CONTROL, "a")
        end_input.send_keys(Keys.BACK_SPACE)
        end_input.send_keys(end_place)
        print(f"已输入终点：{end_place}")
        time.sleep(1)

        search_button_locators = [
            (By.CSS_SELECTOR, "#search-button"),
            (By.CSS_SELECTOR, ".search-button"),
            (By.CSS_SELECTOR, ".route-search-button"),
            (By.XPATH, "//*[contains(text(),'搜索')]"),
        ]
        try:
            click_first_clickable(driver, search_button_locators, timeout=10)
            print("已点击搜索按钮")
        except Exception:
            print("未找到搜索按钮，尝试使用回车键搜索")
            end_input.send_keys(Keys.ENTER)

        wait_for_route_result(driver)

        print("测试通过：成功显示路线规划结果")
        driver.save_screenshot("screenshots/baidu_map_route_success.png")
        time.sleep(3)

    except Exception as e:
        print(f"测试执行异常：{e}")
        driver.save_screenshot("screenshots/baidu_map_route_error.png")

    finally:
        driver.quit()
        print("浏览器已关闭")


if __name__ == "__main__":
    main()
