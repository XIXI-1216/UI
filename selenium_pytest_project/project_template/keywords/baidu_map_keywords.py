class BaiduMapKeywords:
    def __init__(self, driver, logger):
        self.driver = driver
        self.logger = logger

    def open_baidu_map(self):
        # TODO：打开百度地图首页
        pass

    def click_route_button(self):
        # TODO：点击路线按钮
        pass

    def select_route_mode(self, mode):
        # TODO：选择出行方式
        pass

    def input_start_place(self, start_place):
        # TODO：输入起点
        pass

    def input_end_place(self, end_place):
        # TODO：输入终点
        pass

    def click_search_button(self):
        # TODO：点击搜索按钮，或使用回车触发搜索
        pass

    def wait_route_result(self, expected_keywords):
        # TODO：轮询等待路线结果出现
        pass

    def save_screenshot(self, file_path):
        # TODO：保存截图
        pass
