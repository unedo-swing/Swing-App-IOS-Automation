from pages.base_page import BasePage
from locators.available_promo_locators import AvailablePromoLocators


class AvailablePromosPage(BasePage):

    def search_promo(self, text):
        self.type_by_aid(AvailablePromoLocators.input_search_promos, text)
        self.step(f"Search Promo: {text}")

    def apply_promo(self, promo_name):
        self.tap(AvailablePromoLocators.button_apply_promo % promo_name)
        self.step(f"Apply Promo: {promo_name}")

    def tap_add_promo_code(self):
        self.tap_by_aid(AvailablePromoLocators.button_add_a_promo_code)
        self.step("Tap Add Promo Code")

    def enter_promo_code(self, code):
        self.type(AvailablePromoLocators.input_promo_code, code)
        self.step(f"Enter Promo Code: {code}")

    def tap_submit_promo(self):
        self.tap_by_aid(AvailablePromoLocators.button_add_promo_code)
        self.step("Submit Promo Code")

    def tap_remove_promo(self):
        self.tap(AvailablePromoLocators.button_remove_promo)
        self.step("Remove Promo (Host)")

    def search_and_apply_promo(self, promo_name):
        self.search_promo(promo_name)
        self.apply_promo(promo_name)

    def apply_promo_by_code(self, code):
        self.tap_add_promo_code()
        self.enter_promo_code(code)
        self.tap_submit_promo()

    def tap_back(self):
        self.tap(AvailablePromoLocators.button_arrow_back)
        self.step("Tap Back")
    
