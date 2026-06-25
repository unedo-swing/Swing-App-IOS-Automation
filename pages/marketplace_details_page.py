from pages.base_page import BasePage
from locators.marketplace_details_locators import MarketplaceDetailsLocators


class MarketplaceDetailsPage(BasePage):

    def verify_page_loaded(self, timeout=15):
        self.expect_visible(MarketplaceDetailsLocators.title_marketplace_details, timeout)
        self.step("Verify Marketplace Details Page Loaded")

    def verify_item_name(self, name):
        self.expect_visible(MarketplaceDetailsLocators.label_marketplace_item_name % name)
        self.step(f"Verify Marketplace Item Name: {name}")

    def tap_back(self):
        self.tap(MarketplaceDetailsLocators.button_arrow_back)
        self.step("Tap Back")
