from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from config.settings import IMPLICIT_WAIT
from config.settings import PAGE_LOAD_TIMEOUT


def create_driver():
    """
    创建 Chrome 浏览器对象。
    """
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-infobars")
    chrome_options.add_argument("--disable-notifications")
    chrome_options.add_argument("--lang=zh-CN")

    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    driver.implicitly_wait(IMPLICIT_WAIT)
    driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)

    return driver
