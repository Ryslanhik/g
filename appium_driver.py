import os

from appium import webdriver

BASE_URL = os.getenv("APPIUM_URL", "http://127.0.0.1:4723/wd/hub")


def android_driver():
    from appium.options.android import UiAutomator2Options

    opts = UiAutomator2Options()
    opts.set_capability("platformName", "Android")
    opts.set_capability("appium:automationName", "UiAutomator2")
    opts.set_capability("appium:app", os.path.abspath(os.environ["ANDROID_APK"]))
    opts.set_capability("appium:autoGrantPermissions", True)
    opts.set_capability("appium:newCommandTimeout", 300)

    package = os.getenv("ANDROID_PACKAGE")
    if package:
        opts.set_capability("appium:appPackage", package)

    return webdriver.Remote(BASE_URL, options=opts)


def ios_driver():
    from appium.options.ios import XCUITestOptions

    opts = XCUITestOptions()
    opts.set_capability("platformName", "iOS")
    opts.set_capability("appium:automationName", "XCUITest")
    opts.set_capability("appium:app", os.environ["IOS_APP"])
    opts.set_capability("appium:deviceName", os.getenv("IOS_DEVICE", "iPhone 15"))
    opts.set_capability("appium:autoAcceptAlerts", True)
    opts.set_capability("appium:newCommandTimeout", 300)
    opts.set_capability("appium:noReset", True)

    return webdriver.Remote(BASE_URL, options=opts)
