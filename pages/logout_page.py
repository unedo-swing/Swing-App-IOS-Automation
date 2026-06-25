from pages.base_page import BasePage
from locators.logout_locators import LogoutLocators


class LogoutPage(BasePage):

    def verify_confirmation_visible(self, timeout=10):
        self.expect_visible(LogoutLocators.title_logout_confirmation, timeout)
        self.step("Verify Logout Confirmation Dialog Visible")

    def tap_confirm_logout(self):
        self.tap(LogoutLocators.button_log_out)
        self.step("Tap Confirm Log Out")

    def tap_cancel_logout(self):
        self.tap(LogoutLocators.button_cancel_log_out)
        self.step("Tap Cancel Log Out")

    def tap_close_sheet(self):
        self.tap(LogoutLocators.button_x_sheet_log_out)
        self.step("Tap Close Logout Sheet")
