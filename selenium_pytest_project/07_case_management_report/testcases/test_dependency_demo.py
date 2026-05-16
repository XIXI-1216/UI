import pytest


@pytest.mark.dependency()
def test_open_page_step():
    print("步骤一：打开页面")
    assert True


@pytest.mark.dependency(depends=["test_open_page_step"])
def test_input_data_step():
    print("步骤二：输入测试数据")
    assert True


@pytest.mark.dependency(depends=["test_input_data_step"])
def test_check_result_step():
    print("步骤三：检查测试结果")
    assert True
