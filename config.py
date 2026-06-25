import os

# ── Appium Server ──────────────────────────────────────────────────────────────
APPIUM_SERVER = "http://127.0.0.1:4723"

# ── iOS Device ─────────────────────────────────────────────────────────────────
DEVICE_NAME      = "Ignasss"
UDID             = "00008110-000A4CC80AFBA01E"
PLATFORM_VERSION = "26.3"
BUNDLE_ID        = "app.getswing.dev"

DESIRED_CAPS = {
    "platformName":    "iOS",
    "automationName":  "XCUITest",
    "deviceName":      DEVICE_NAME,
    "udid":            UDID,
    "platformVersion": PLATFORM_VERSION,
    "bundleId":        BUNDLE_ID,
    "noReset":         True,
    "fullReset":       False,
}

# ── Paths ──────────────────────────────────────────────────────────────────────
ROOT            = os.path.dirname(os.path.abspath(__file__))
DATA_DIR        = os.path.join(ROOT, "Data Files")
EXCEL_FILE        = os.path.join(DATA_DIR, "Test_Data_Swing.xlsx")
COPYWRITING_FILE  = os.path.join(DATA_DIR, "Copy_Writing.xlsx")
SCREENSHOTS_DIR   = os.path.join(ROOT, "screenshots")
REPORT_DIR        = os.path.join(ROOT, "reportPDF")
