import os
import time

import pytest

from appium_driver import android_driver


@pytest.fixture(scope="module")
def driver():
    d = android_driver()
    time.sleep(3)
    yield d
    d.quit()


def test_app_launches(driver):
    size = driver.get_window_size()
    assert size["width"] > 0 and size["height"] > 0

    page = driver.page_source
    assert isinstance(page, str) and "<" in page


def test_screenshot(driver):
    os.makedirs("screenshots", exist_ok=True)
    path = os.path.join("screenshots", "android.png")
    driver.save_screenshot(path)
    assert os.path.getsize(path) > 0
