from pages.base_page import BasePage, TIMEOUT
from locators.login_locators import LoginLocators
from locators.home_locators import HomeLocators


class LoginPage(BasePage):
    
    def verify_title_log_in(self):
        self.assert_copy("TITLE_LOG_IN_SIGN_UP")
    
    def verify_dropdown_country_code(self):
        self.expect_visible(LoginLocators.button_country_code)
        self.step("Verify Dropdonw Country Code")
    
    def verify_input_phone_number(self):
        self.expect_visible(LoginLocators.input_phone_number)
        self.step("Verify Input Phone number")
    
    def verify_disable_button_continue(self):
        self.expect_not_tappable(LoginLocators.button_continue)
        self.step("Verify Button Continue is disable")

    def wait_until_loaded(self, timeout=15):
        self.wait_visible(LoginLocators.button_continue, timeout)
        self.step("Verify Login Page Loaded")

    def tap_country_code(self):
        self.tap(LoginLocators.button_country_code)
        self.step("Tap Country Code")

    def search_country_code(self, code):
        self.type(LoginLocators.input_country_code, code)
        self.step(f"Search Country Code: {code}")

    def select_country_code(self, label):
        self.tap(LoginLocators.label_country_code % label)
        self.step(f"Select Country Code: {label}")

    def enter_phone_number(self, number):
        self.type(LoginLocators.input_phone_number, number)
        self.step(f"Enter Phone Number: {number}")

    def tap_continue(self):
        self.tap(LoginLocators.button_continue)
        self.step("Tap Continue")

    def tap_verify_via_whatsapp(self):
        self.tap(LoginLocators.button_verification_whatsapp)
        self.step("Tap Verify via WhatsApp")

    def tap_verify_via_sms(self):
        self.tap(LoginLocators.button_verification_sms)
        self.step("Tap Verify via SMS")

    def enter_verification_code(self, code):
        self.type(LoginLocators.input_verification_code, code)
        self.step("Enter Verification Code")

    def wait_until_home_loaded(self, timeout=30):
        self.wait_visible(HomeLocators.label_how_would_you_like, timeout)
        self.step("Verify Home Page Loaded After Login")
