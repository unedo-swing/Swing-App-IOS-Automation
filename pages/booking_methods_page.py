from pages.base_page import BasePage
from locators.booking_methods_locators import BookingMethodsLocators


class BookingMethodsPage(BasePage):

    def select_standard_booking(self):
        self.tap(BookingMethodsLocators.button_standard_booking_method)
        self.step("Select Standard Booking")

    def select_group_booking(self):
        self.tap(BookingMethodsLocators.button_group_booking_method)
        self.step("Select Group Booking")

    def tap_learn_more(self):
        self.tap(BookingMethodsLocators.button_learn_more_booking_method)
        self.step("Tap Learn More - Booking Method")

    def tap_close(self):
        self.tap(BookingMethodsLocators.button_close_sheet_booking_method)
        self.step("Tap Close - Booking Method")

    def verify_options_displayed(self):
        self.expect_visible(BookingMethodsLocators.button_standard_booking_method)
        self.expect_visible(BookingMethodsLocators.button_group_booking_method)
        self.step("Verify Booking Type Options Displayed (Standard & Group)")
