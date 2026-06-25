import pytest
from helpers.pdf_report_helper import PDFReportHelper
from pages.home_page import HomePage
from pages.account_page import AccountPage
from pages.logout_page import LogoutPage
from pages.login_page import LoginPage


class TestLogoutScenarios:

    # ── Shared helpers ─────────────────────────────────────────────────────────

    def _navigate_to_logout_sheet(self, home_page: HomePage, account_page: AccountPage, logout_page: LogoutPage):
        home_page.wait_until_loaded()
        home_page.tap_account()
        account_page.verify_page_loaded()
        account_page.tap_log_out()
        logout_page.verify_confirmation_visible()

    # ── TC_LO001: Confirm logout ───────────────────────────────────────────────

    def test_lo001_confirm_logout(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        account_page: AccountPage,
        logout_page: LogoutPage,
        login_page: LoginPage,
    ):
        pdf_report.set_metadata("TC_LO001", "Logout - Confirm Logout")

        self._navigate_to_logout_sheet(home_page, account_page, logout_page)
        logout_page.tap_confirm_logout()
        login_page.wait_until_loaded()

    # ── TC_LO002: Cancel logout ────────────────────────────────────────────────

    @pytest.mark.skip
    def test_lo002_cancel_logout(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        account_page: AccountPage,
        logout_page: LogoutPage,
        login_page: LoginPage,
    ):
        pdf_report.set_metadata("TC_LO002", "Logout - Cancel Logout")

        self._navigate_to_logout_sheet(home_page, account_page, logout_page)
        logout_page.tap_cancel_logout()
        account_page.wait_until_loaded()

    # ── TC_LO003: Close sheet logout ──────────────────────────────────────────

    @pytest.mark.skip
    def test_lo003_close_sheet_logout(
        self,
        pdf_report: PDFReportHelper,
        home_page: HomePage,
        account_page: AccountPage,
        logout_page: LogoutPage,
        login_page: LoginPage,
    ):
        pdf_report.set_metadata("TC_LO003", "Logout - Close Sheet")

        self._navigate_to_logout_sheet(home_page, account_page, logout_page)
        logout_page.tap_close_sheet()
        account_page.wait_until_loaded()
