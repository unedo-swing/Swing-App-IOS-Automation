import pytest
from helpers.excel_helper import ExcelHelper
from helpers.pdf_report_helper import PDFReportHelper
from config import EXCEL_FILE
from pages.login_page import LoginPage
from pages.onboarding_page import OnboardingPage
from pages.home_page import HomePage

SHEET = "ONBOARDING"


class TestOnboardingScenarios:

    # ── Shared helpers ─────────────────────────────────────────────────────────

    def _login_with_otp(self, login_page: LoginPage, data: dict):
        login_page.wait_until_loaded()
        login_page.tap_country_code()
        login_page.search_country_code(data.get("COUNTRY_CODE"))
        login_page.select_country_code(data.get("COUNTRY_CODE"))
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

    def _complete_onboarding(
        self, onboarding_page: OnboardingPage, home_page: HomePage, data: dict
    ):
        onboarding_page.verify_page_loaded()
        onboarding_page.enter_first_name(data.get("FIRST_NAME"))
        onboarding_page.enter_last_name(data.get("LAST_NAME"))
        onboarding_page.select_birthday(data.get("BIRTHDAY"))
        onboarding_page.set_nationality(data.get("NATIONALITY"))
        onboarding_page.set_gender(data.get("GENDER"))
        onboarding_page.enter_username(data.get("USERNAME"))
        onboarding_page.enter_email(data.get("EMAIL"))
        onboarding_page.tap_next()

        onboarding_page.select_heard_about_us(data.get("HEARD_ABOUT_US"))
        onboarding_page.tap_finish()

        home_page.verify_page_turn_on_notification()
        home_page.tap_yes_notify_me()
        home_page.tap_home()
        home_page.wait_until_loaded()

    # ── TC_OB001: WhatsApp – Web search ───────────────────────────────────────
    @pytest.mark.skip
    def test_ob001_new_user_via_whatsapp_web_search(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        onboarding_page: OnboardingPage,
        home_page: HomePage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_OB001")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._login_with_otp(login_page, data)
        self._complete_onboarding(onboarding_page, home_page, data)

    # ── TC_OB002: SMS – Social media ──────────────────────────────────────────

    @pytest.mark.skip
    def test_ob002_new_user_via_sms_social_media(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        onboarding_page: OnboardingPage,
        home_page: HomePage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_OB002")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._login_with_otp(login_page, data)
        self._complete_onboarding(onboarding_page, home_page, data)

    # ── TC_OB003: WhatsApp – A Swing event ────────────────────────────────────

    @pytest.mark.skip
    def test_ob003_new_user_via_whatsapp_swing_event(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        onboarding_page: OnboardingPage,
        home_page: HomePage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_OB003")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._login_with_otp(login_page, data)
        self._complete_onboarding(onboarding_page, home_page, data)

    # ── TC_OB004: WhatsApp – Article or blogs ─────────────────────────────────

    @pytest.mark.skip
    def test_ob004_new_user_via_whatsapp_article_blogs(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        onboarding_page: OnboardingPage,
        home_page: HomePage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_OB004")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._login_with_otp(login_page, data)
        self._complete_onboarding(onboarding_page, home_page, data)

    # ── TC_OB005: SMS – Recommended by friends or family ──────────────────────

    @pytest.mark.skip
    def test_ob005_new_user_via_sms_recommended_by_friends(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        onboarding_page: OnboardingPage,
        home_page: HomePage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_OB005")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._login_with_otp(login_page, data)
        self._complete_onboarding(onboarding_page, home_page, data)

    # ── TC_OB006: WhatsApp – Offline advertisement ────────────────────────────

    # @pytest.mark.skip
    def test_ob006_new_user_via_whatsapp_offline_advertisement(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        onboarding_page: OnboardingPage,
        home_page: HomePage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_OB006")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._login_with_otp(login_page, data)
        self._complete_onboarding(onboarding_page, home_page, data)

    # ── TC_OB007: SMS – Others ────────────────────────────────────────────────

    @pytest.mark.skip
    def test_ob007_new_user_via_sms_others(
        self,
        pdf_report: PDFReportHelper,
        login_page: LoginPage,
        onboarding_page: OnboardingPage,
        home_page: HomePage,
    ):
        data = ExcelHelper(EXCEL_FILE).get_rows_by_tc_id(SHEET, "TC_OB007")[0]
        pdf_report.set_metadata(data.get("TC_ID"), data.get("TC_NAME"))

        self._login_with_otp(login_page, data)
        self._complete_onboarding(onboarding_page, home_page, data)
