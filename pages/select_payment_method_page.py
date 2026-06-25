from pages.base_page import BasePage
from locators.select_payment_method_locators import SelectPaymentMethodLocators


class SelectPaymentMethodPage(BasePage):

    def verify_page_loaded(self, timeout=15):
        self.expect_visible(SelectPaymentMethodLocators.title_select_payment_method, timeout)
        self.step("Verify Select Payment Method Page Loaded")

    def tap_back(self):
        self.tap(SelectPaymentMethodLocators.button_arrow_back)
        self.step("Tap Back")

    def select_payment_method(self, method_name):
        self.tap(SelectPaymentMethodLocators.button_payment_method % method_name)
        self.step(f"Select Payment Method: {method_name}")

    def tap_add_credit_card(self):
        self.tap(SelectPaymentMethodLocators.button_add_credit_card)
        self.step("Tap Add Credit Card")

    def enter_cardholder_name(self, name):
        self.type(SelectPaymentMethodLocators.input_cardholder_name, name)
        self.step(f"Enter Cardholder Name: {name}")

    def enter_card_number(self, number):
        self.type(SelectPaymentMethodLocators.input_card_number, number)
        self.step(f"Enter Card Number: {number}")

    def enter_expiry(self, expiry):
        self.type(SelectPaymentMethodLocators.input_expiry_date, expiry)
        self.step(f"Enter Expiry: {expiry}")

    def enter_cvv(self, cvv):
        self.type(SelectPaymentMethodLocators.input_cvv, cvv)
        self.step(f"Enter CVV: {cvv}")

    def tap_save_card(self):
        self.tap(SelectPaymentMethodLocators.button_save_credit_card)
        self.step("Tap Save Credit Card")
