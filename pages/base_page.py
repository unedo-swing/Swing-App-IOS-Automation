import os
import re
import time

from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

from config import SCREENSHOTS_DIR

TIMEOUT = 10


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    # ── Locator builders ───────────────────────────────────────────────────────

    @staticmethod
    def _xpath(xpath):
        return (AppiumBy.XPATH, xpath)

    @staticmethod
    def _aid(aid):
        return (AppiumBy.ACCESSIBILITY_ID, aid)

    @staticmethod
    def _predicate(pred):
        return (AppiumBy.IOS_PREDICATE, pred)

    @staticmethod
    def _class_chain(chain):
        return (AppiumBy.IOS_CLASS_CHAIN, chain)

    # ── Internal wait helpers ──────────────────────────────────────────────────

    def _wait(self, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout)

    def _scroll_to(self, locator, check_timeout=3, max_scrolls=8):
        for _ in range(max_scrolls):
            try:
                self._wait(check_timeout).until(EC.visibility_of_element_located(locator))
                time.sleep(2)
                return
            except TimeoutException:
                self.swipe_up(60,40)
        self._wait(check_timeout).until(EC.visibility_of_element_located(locator))
        time.sleep(1)

    # ── Tap ────────────────────────────────────────────────────────────────────

    def tap(self, xpath, timeout=TIMEOUT):
        print(xpath)
        loc = self._xpath(xpath)
        self._scroll_to(loc)
        self._wait(timeout).until(EC.element_to_be_clickable(loc)).click()

    def tap_by_aid(self, aid, timeout=TIMEOUT):
        loc = self._aid(aid)
        self._scroll_to(loc)
        self._wait(timeout).until(EC.element_to_be_clickable(loc)).click()

    def tap_by_coordinates(self, x, y):
        self.driver.tap([(x, y)])

    # ── Type ───────────────────────────────────────────────────────────────────

    def type(self, xpath, text, timeout=TIMEOUT):
        loc = self._xpath(xpath)
        self._scroll_to(loc)
        el = self._wait(timeout).until(EC.element_to_be_clickable(loc))
        el.click()
        el.clear()
        el.send_keys(text)

    def type_by_aid(self, aid, text, timeout=TIMEOUT):
        loc = self._aid(aid)
        self._scroll_to(loc)
        el = self._wait(timeout).until(EC.element_to_be_clickable(loc))
        el.click()
        el.clear()
        el.send_keys(text)

    # ── Read ───────────────────────────────────────────────────────────────────

    def get_text(self, xpath, timeout=TIMEOUT):
        return self._wait(timeout).until(
            EC.presence_of_element_located(self._xpath(xpath))
        ).text

    def get_attribute(self, xpath, attribute, timeout=TIMEOUT):
        return self._wait(timeout).until(
            EC.presence_of_element_located(self._xpath(xpath))
        ).get_attribute(attribute)

    def get_amount(self, xpath, timeout=TIMEOUT):
        """Return only the numeric part of a currency text e.g. 'Rp. 200,000' → '200,000'."""
        raw = self.get_text(xpath, timeout)
        return re.sub(r'[^\d,]', '', raw)

    # ── Wait ───────────────────────────────────────────────────────────────────

    def wait_visible(self, xpath, timeout=TIMEOUT):
        self._wait(timeout).until(EC.visibility_of_element_located(self._xpath(xpath)))

    def wait_gone(self, xpath, timeout=TIMEOUT):
        self._wait(timeout).until(EC.invisibility_of_element_located(self._xpath(xpath)))

    def sleep(self, seconds):
        time.sleep(seconds)

    # ── Presence checks ────────────────────────────────────────────────────────

    def is_visible(self, xpath, timeout=5):
        try:
            self._wait(timeout).until(EC.visibility_of_element_located(self._xpath(xpath)))
            return True
        except TimeoutException:
            return False

    def is_present(self, xpath, timeout=5):
        try:
            self._wait(timeout).until(EC.presence_of_element_located(self._xpath(xpath)))
            return True
        except TimeoutException:
            return False

    # ── Assert ─────────────────────────────────────────────────────────────────

    def expect_visible(self, xpath, timeout=TIMEOUT):
        assert self.is_visible(xpath, timeout), f"Expected visible: {xpath}"

    def is_enabled(self, xpath, timeout=TIMEOUT):
        """Return True if the element exists and its 'enabled' attribute is 'true'."""
        try:
            el = self._wait(timeout).until(EC.presence_of_element_located(self._xpath(xpath)))
            return el.get_attribute("enabled") == "true"
        except TimeoutException:
            return False

    def expect_not_tappable(self, xpath, timeout=TIMEOUT):
        """Assert that a button/element is disabled (enabled=false) and record a step."""
        try:
            el = self._wait(timeout).until(EC.presence_of_element_located(self._xpath(xpath)))
            enabled = el.get_attribute("enabled")
        except TimeoutException:
            enabled = "false"
        assert enabled == "false", f"Expected element to be disabled but it was enabled: {xpath}"

    def expect_text(self, xpath, expected, timeout=TIMEOUT):
        actual = self.get_text(xpath, timeout)
        assert actual == expected, f"Expected '{expected}', got '{actual}'"

    def expect_text_contains(self, xpath, partial, timeout=TIMEOUT):
        actual = self.get_text(xpath, timeout)
        assert partial in actual, f"'{partial}' not found in '{actual}'"

    # ── Copywriting ────────────────────────────────────────────────────────────

    def _copy_text(self, key: str) -> str:
        from helpers.excel_helper import ExcelHelper
        from config import COPYWRITING_FILE
        return ExcelHelper(COPYWRITING_FILE).get_copywriting(key)

    def assert_copy(self, key: str, timeout=TIMEOUT):
        """Assert the copywriting text for KEY is visible, then record a step."""
        text  = self._copy_text(key)
        xpath = f"//XCUIElementTypeStaticText[@name='{text}']"
        self.expect_visible(xpath, timeout)
        self.step(f"Verify Copywriting: {key}")

    def is_copy_visible(self, key: str, timeout=5) -> bool:
        """Return True if the copywriting text for KEY is currently visible."""
        text  = self._copy_text(key)
        xpath = f"//XCUIElementTypeStaticText[@name='{text}']"
        return self.is_visible(xpath, timeout)

    # ── Swipe / Scroll ─────────────────────────────────────────────────────────

    def swipe_up(self, start_pct=60, end_pct=30):
        size = self.driver.get_window_size()
        x = size["width"] // 2
        self.driver.swipe(x, int(size["height"] * start_pct / 100),
                          x, int(size["height"] * end_pct / 100))

    def swipe_down(self, start_pct=30, end_pct=70):
        size = self.driver.get_window_size()
        x = size["width"] // 2
        self.driver.swipe(x, int(size["height"] * start_pct / 100),
                          x, int(size["height"] * end_pct / 100))

    def swipe_left(self, start_pct=80, end_pct=20):
        size = self.driver.get_window_size()
        y = size["height"] // 2
        self.driver.swipe(int(size["width"] * start_pct / 100), y,
                          int(size["width"] * end_pct / 100), y)

    def swipe_right(self, start_pct=20, end_pct=80):
        size = self.driver.get_window_size()
        y = size["height"] // 2
        self.driver.swipe(int(size["width"] * start_pct / 100), y,
                          int(size["width"] * end_pct / 100), y)

    def scroll_to(self, xpath, max_scrolls=8, check_timeout=2):
        for _ in range(max_scrolls):
            if self.is_present(xpath, check_timeout):
                return
            self.swipe_up()
        raise AssertionError(f"Element not found after scrolling: {xpath}")

    def scroll_picker_to_value(self, scroll_view_xpath: str, value: str,
                               tap_xpath: str = None, direction: str = "down"):
        """Scroll inside an XCUIElementTypeScrollView picker, wait until the tap
        locator is visible, then tap it.

        Args:
            scroll_view_xpath: XPath of the ScrollView column to scroll within.
            value:             Value used for the mobile:scroll predicateString.
            tap_xpath:         Absolute XPath to tap once visible. Defaults to
                               //XCUIElementTypeStaticText[@name='{value}'].
            direction:         Scroll direction (default 'down').
        """
        scroll_el  = self._wait().until(
            EC.presence_of_element_located(self._xpath(scroll_view_xpath))
        )
        tap_xpath  = tap_xpath or f"//XCUIElementTypeStaticText[@name='{value}']"
        child_xpath = f".//XCUIElementTypeStaticText[@name='{value}']"

        # 1. Check locator first — tap immediately if already visible
        try:
            el = self.driver.find_element(AppiumBy.XPATH, tap_xpath)
            if el.get_attribute("visible") == "true":
                el.click()
                return
        except NoSuchElementException:
            pass

        # Pre-calculate swipe coordinates once
        loc     = scroll_el.location
        size    = scroll_el.size
        cx      = int(loc["x"] + size["width"] / 2)
        start_y = int(loc["y"] + size["height"] * 0.7)
        end_y   = int(loc["y"] + size["height"] * 0.3)

        # 2. Try mobile: scroll to jump to the value quickly
        try:
            self.driver.execute_script("mobile: scroll", {
                "element": scroll_el,
                "predicateString": f"name == '{value}'",
                "direction": direction,
                "toVisible": True,
            })
        except Exception:
            pass

        # 3. Scroll-and-wait loop: swipe within the picker until tap_xpath is visible
        for _ in range(15):
            time.sleep(0.5)
            try:
                el = self.driver.find_element(AppiumBy.XPATH, tap_xpath)
                if el.get_attribute("visible") == "true":
                    el.click()
                    return
            except NoSuchElementException:
                pass
            self.driver.swipe(cx, start_y, cx, end_y, duration=400)

        # 4. Final fallback tap
        self.driver.find_element(AppiumBy.XPATH, tap_xpath).click()

    # ── Keyboard ───────────────────────────────────────────────────────────────

    def press_done(self, timeout=3):
        try:
            self._wait(timeout).until(
                EC.presence_of_element_located(self._xpath("//XCUIElementTypeButton[@name='Done']"))
            ).click()
        except TimeoutException:
            try:
                self.driver.hide_keyboard()
            except Exception:
                pass

    def press_return(self, timeout=3):
        for name in ("Return", "return", "Search", "Go", "Enter", "enter", "Done", "done"):
            try:
                self.driver.find_element(AppiumBy.NAME, name).click()
                return
            except NoSuchElementException:
                continue
        # Fallback: XCUIElementTypeKey covers keys not matched by NAME
        for name in ("Return", "Search", "Go", "Enter", "Done"):
            try:
                self.driver.find_element(
                    AppiumBy.XPATH, f"//XCUIElementTypeKey[@name='{name}']"
                ).click()
                return
            except NoSuchElementException:
                continue
        self.hide_keyboard()

    def hide_keyboard(self):
        try:
            size = self.driver.get_window_size()
            self.driver.tap([(size["width"] // 2, int(size["height"] * 0.15))])
        except Exception:
            pass

    # ── Alerts ─────────────────────────────────────────────────────────────────

    def accept_alert(self, timeout=5):
        try:
            self._wait(timeout).until(
                EC.presence_of_element_located(self._xpath("//XCUIElementTypeAlert"))
            )
            self.driver.find_element(
                AppiumBy.XPATH, "//XCUIElementTypeAlert//XCUIElementTypeButton[last()]"
            ).click()
        except (TimeoutException, NoSuchElementException):
            pass

    def dismiss_alert(self, timeout=5):
        try:
            self._wait(timeout).until(
                EC.presence_of_element_located(self._xpath("//XCUIElementTypeAlert"))
            )
            self.driver.find_element(
                AppiumBy.XPATH, "//XCUIElementTypeAlert//XCUIElementTypeButton[1]"
            ).click()
        except (TimeoutException, NoSuchElementException):
            pass

    # ── App control ────────────────────────────────────────────────────────────

    def restart_app(self):
        """Force-close then relaunch the app and wait for home page."""
        from config import BUNDLE_ID
        from locators.home_locators import HomeLocators
        self.driver.terminate_app(BUNDLE_ID)
        self.driver.activate_app(BUNDLE_ID)
        self._wait(15).until(EC.visibility_of_element_located(self._xpath(HomeLocators.label_how_would_you_like)))

    # ── Screenshot ─────────────────────────────────────────────────────────────

    def screenshot(self, name):
        os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
        ts   = time.strftime("%Y%m%d_%H%M%S")
        safe = "".join(c if c.isalnum() or c in "-_" else "_" for c in name)
        path = os.path.join(SCREENSHOTS_DIR, f"{safe}_{ts}.png")
        self.driver.save_screenshot(path)
        return path

    def step(self, name: str, status: str = "PASS"):
        """Capture screenshot and record as a named test step in the PDF report."""
        from helpers.pdf_report_helper import PDFReportHelper
        print(f"\n[STEP] {name}")
        path = self.screenshot(name)
        PDFReportHelper.get_instance().add_step(name, path, status)
        return path
