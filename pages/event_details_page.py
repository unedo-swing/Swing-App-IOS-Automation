from pages.base_page import BasePage
from locators.event_details_locators import EventDetailsLocators


class EventDetailsPage(BasePage):

    def verify_page_loaded(self, timeout=15):
        self.expect_visible(EventDetailsLocators.title_event_details, timeout)
        self.step("Verify Event Details Page Loaded")

    def verify_event_name(self, name):
        self.expect_visible(EventDetailsLocators.label_event_name % name)
        self.step(f"Verify Event Name: {name}")

    def tap_back(self):
        self.tap(EventDetailsLocators.button_arrow_back)
        self.step("Tap Back")

    def tap_share(self):
        self.tap(EventDetailsLocators.button_share_events)
        self.step("Tap Share Event")
