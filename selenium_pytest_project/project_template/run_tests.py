import os
import time

import pytest

from config.settings import REPORT_DIR


if __name__ == "__main__":
    if not os.path.exists(REPORT_DIR):
        os.makedirs(REPORT_DIR)

    report_file = os.path.join(
        REPORT_DIR,
        f"report_{time.strftime('%Y%m%d_%H%M%S')}.html"
    )

    pytest.main([
        "-s",
        "-v",
        "testcases",
        f"--html={report_file}",
        "--self-contained-html"
    ])
