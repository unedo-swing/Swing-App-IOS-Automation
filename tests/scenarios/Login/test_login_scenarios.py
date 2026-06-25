import pytest
from helpers.excel_helper import ExcelHelper
from helpers.pdf_report_helper import PDFReportHelper
from config import EXCEL_FILE
from pages.login_page import LoginPage
from pages.home_page import HomePage

SHEET = "LOGIN"


class TestLoginScenarios:

    # ── Shared helpers ─────────────────────────────────────────────────────────

    def _login_with_otp(self, login_page: LoginPage, home_page: HomePage, data: dict):
        login_page.wait_until_loaded()
        login_page.tap_country_code()
        login_page.search_country_code(data.get("COUNTRY_NAME"))
        login_page.select_country_code(data.get("COUNTRY_NAME"))
        login_page.enter_phone_number(data.get("PHONE_NUMBER"))
        login_page.tap_continue()

        otp_method = data.get("OTP_METHOD", "whatsapp").lower()
        if otp_method == "sms":
            login_page.tap_verify_via_sms()
            otp = input(f"\n[INPUT REQUIRED] [{data.get('TC_ID')}] Enter SMS code: ")
        else:
            login_page.tap_verify_via_whatsapp()
            otp = input(f"\n[INPUT REQUIRED] [{data.get('TC_ID')}] Enter WhatsApp code: ")

        login_page.enter_verification_code(otp)

        home_page.verify_page_turn_on_notification()
        home_page.tap_yes_notify_me()
        home_page.tap_home()
        login_page.wait_until_home_loaded()

    # ── TC_LI001: Verify login page elements ──────────────────────────────────

    # @pytest.mark.skip
    def test_li001_verify_login_page_elements(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_LI001")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        login_page.wait_until_loaded()
        login_page.verify_title_log_in()
        login_page.verify_dropdown_country_code()
        login_page.verify_input_phone_number()
        login_page.verify_disable_button_continue()

    # ── TC_LI002: Login via WhatsApp ──────────────────────────────────────────

    # @pytest.mark.skip
    def test_li002_login_via_whatsapp(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        home_page: HomePage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_LI002")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._login_with_otp(login_page, home_page, data)

    # ── TC_LI003: Login via SMS ────────────────────────────────────────────────

    @pytest.mark.skip
    def test_li003_login_via_sms(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        home_page: HomePage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_LI003")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._login_with_otp(login_page, home_page, data)
