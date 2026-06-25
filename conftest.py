import sys
import os
from datetime import datetime

sys.path.insert(0, os.path.dirname(__file__))

import pytest
from appium import webdriver
from appium.options.ios.xcuitest.base import XCUITestOptions
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from config import APPIUM_SERVER, DESIRED_CAPS, BUNDLE_ID, SCREENSHOTS_DIR, REPORT_DIR
from helpers.pdf_report_helper import PDFReportHelper
from locators.home_locators import HomeLocators
from locators.login_locators import LoginLocators


# ── CLI option ─────────────────────────────────────────────────────────────────

def pytest_addoption(parser):
    parser.addoption(
        "--keep-app",
        action="store_true",
        default=False,
        help=(
            "Debug mode: launch app without waiting for home page "
            "and skip force-close after test so you can inspect the app."
        ),
    )


@pytest.fixture(scope="session")
def debug_mode(request) -> bool:
    return request.config.getoption("--keep-app")


# ── Driver ─────────────────────────────────────────────────────────────────────

@pytest.fixture(scope="session")
def driver():
    os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
    options = XCUITestOptions()
    for key, value in DESIRED_CAPS.items():
        options.set_capability(key, value)
    d = webdriver.Remote(APPIUM_SERVER, options=options)
    yield d
    d.quit()


# ── Report hook (must run first to capture pass/fail) ─────────────────────────

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


# ── PDF lifecycle (autouse — runs for every test) ─────────────────────────────

@pytest.fixture(autouse=True)
def pdf_lifecycle(request):
    PDFReportHelper.reset()
    yield
    rep_call  = getattr(request.node, "rep_call",  None)
    rep_setup = getattr(request.node, "rep_setup", None)
    helper    = PDFReportHelper.get_instance()
    pytest_failed   = (rep_call and rep_call.failed) or (rep_setup and rep_setup.failed)
    steps_failed    = any(
        step["status"] == "FAIL"
        for section in helper._sections
        for step in section["steps"]
    )
    status = "FAIL" if (pytest_failed or steps_failed) else "PASS"

    os.makedirs(REPORT_DIR, exist_ok=True)
    tc_id   = helper._tc_id
    tc_name = helper._tc_name
    raw     = f"{tc_id} - {tc_name}" if (tc_id and tc_name) else (tc_id or tc_name or request.node.name)
    safe    = "".join(c if c.isalnum() or c in "-_ " else "_" for c in raw).strip()
    ts      = datetime.now().strftime("%Y%m%d_%H%M%S")
    output  = os.path.join(REPORT_DIR, f"{safe}_{ts}.pdf")
    try:
        helper.generate(output, overall_status=status)
    except Exception as exc:
        print(f"\n[pdf_lifecycle] PDF generation failed: {exc}")

    try:
        for f in os.listdir(SCREENSHOTS_DIR):
            if f.endswith(".png"):
                os.remove(os.path.join(SCREENSHOTS_DIR, f))
    except Exception:
        pass


# ── App lifecycle ──────────────────────────────────────────────────────────────
#
#   Normal mode (default):
#     - activate app  →  wait for home page  →  run test  →  force close
#
#   Debug mode (--debug flag):
#     - activate app  →  run test  →  app stays open (inspect freely)

def _wait_for_app_ready(driver, timeout=20) -> str:
    """Wait for home or login screen. Returns 'home' or 'login'."""
    home_loc  = (AppiumBy.XPATH, HomeLocators.label_how_would_you_like)
    login_loc = (AppiumBy.XPATH, LoginLocators.button_continue)
    try:
        WebDriverWait(driver, timeout).until(
            EC.any_of(
                EC.visibility_of_element_located(home_loc),
                EC.visibility_of_element_located(login_loc),
            )
        )
    except TimeoutException:
        pytest.fail(
            "App did not reach home page or login screen within "
            f"{timeout}s after activation. Check the device/app state."
        )
    try:
        WebDriverWait(driver, 2).until(EC.visibility_of_element_located(login_loc))
        return "login"
    except TimeoutException:
        return "home"


@pytest.fixture(autouse=True)
def app_lifecycle(driver, debug_mode, request):
    driver.activate_app(BUNDLE_ID)
    if not debug_mode:
        screen = _wait_for_app_ready(driver)
        fspath = str(request.node.fspath).lower()
        is_login_test = "login" in fspath or "onboard" in fspath
        if screen == "login" and not is_login_test:
            pytest.fail(
                "App opened to the login screen. "
                "Please log in manually first, then re-run the tests."
            )
    yield
    if not debug_mode:
        driver.terminate_app(BUNDLE_ID)


# ── Auto-screenshot on failure ─────────────────────────────────────────────────

@pytest.fixture(autouse=True)
def screenshot_on_failure(request, driver):
    yield
    rep = getattr(request.node, "rep_call", None)
    if rep and rep.failed:
        safe = "".join(c if c.isalnum() or c in "-_" else "_" for c in request.node.name)
        path = os.path.join(SCREENSHOTS_DIR, f"FAIL_{safe}.png")
        driver.save_screenshot(path)


@pytest.fixture(autouse=True)
def pdf_step_on_failure(request, driver):
    yield
    rep = getattr(request.node, "rep_call", None)
    if rep and rep.failed:
        try:
            safe = "".join(c if c.isalnum() or c in "-_" else "_" for c in request.node.name)
            path = os.path.join(SCREENSHOTS_DIR, f"FAIL_pdf_{safe}.png")
            driver.save_screenshot(path)
            helper = PDFReportHelper.get_instance()
            for section in reversed(helper._sections):
                if section["steps"]:
                    section["steps"][-1]["status"] = "FAIL"
                    section["steps"][-1]["screenshot"] = path
                    break
        except Exception:
            pass
