import pytest

from config.settings import ROUTE_CASE_FILE
from keywords.baidu_map_keywords import BaiduMapKeywords
from utils.data_loader import load_json


# TODO：读取测试数据
route_cases = load_json(ROUTE_CASE_FILE)


@pytest.mark.route
@pytest.mark.parametrize("case_data", route_cases)
def test_baidu_map_route_planning(driver, logger, case_data):
    # TODO：解析测试数据
    case_id = case_data["case_id"]

    logger.info(f"开始执行测试用例：{case_id}")

    # TODO：创建关键字对象
    map_page = BaiduMapKeywords(driver, logger)

    # TODO：调用关键字完成测试流程

    # TODO：使用 assert 完成断言
    assert True
