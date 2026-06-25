from pages.base_page import BasePage
from locators.virtual_golf_details_locators import VirtualGolfDetailsLocators


class VirtualGolfDetailsPage(BasePage):

    def verify_page_loaded(self, timeout=15):
        self.expect_visible(VirtualGolfDetailsLocators.title_virtual_golf_details, timeout)
        self.step("Verify Virtual Golf Details Page Loaded")

    def verify_virtual_golf_name(self, name):
        self.expect_visible(VirtualGolfDetailsLocators.label_virtual_golf_name % name)
        self.step(f"Verify Virtual Golf Name: {name}")

    def tap_back(self):
        self.tap(VirtualGolfDetailsLocators.button_arrow_back)
        self.step("Tap Back")

    def tap_share(self):
        self.tap(VirtualGolfDetailsLocators.button_share)
        self.step("Tap Share")
