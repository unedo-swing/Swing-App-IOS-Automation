from pages.base_page import BasePage
from locators.confirmed_booking_locators import ConfirmedBookingLocators


class ConfirmedBookingPage(BasePage):

    def verify_page_loaded(self, timeout=15):
        self.expect_visible(ConfirmedBookingLocators.title_booking_confirmed, timeout)
        self.step("Verify Booking Confirmed Page Loaded")

    def get_booking_code(self):
        code = self.get_text(ConfirmedBookingLocators.label_booking_code)
        code = code.split(" ")
        self.step(f"Get Booking Code: {code[1]}")
        return code[1]

    def verify_booking_code(self, code):
        self.expect_visible(ConfirmedBookingLocators.label_booking_code % code)
        self.step(f"Verify Booking Code: {code}")

    def verify_golf_course_name(self, name):
        self.expect_visible(ConfirmedBookingLocators.label_golf_course_name % name)
        self.step(f"Verify Golf Course Name on Confirmed Page: {name}")

    def tap_see_booking_details(self):
        self.tap_by_aid(ConfirmedBookingLocators.button_see_booking_details)
        self.step("Tap See Booking Details")

    def tap_finish(self):
        self.tap(ConfirmedBookingLocators.button_finish)
        self.step("Tap Finish")

    def tap_not_now(self):
        if self.is_visible(ConfirmedBookingLocators.button_not_now):
            self.tap(ConfirmedBookingLocators.button_not_now)
            self.step("Tap Not Now")

    def verify_date(self, date):
        self.expect_visible(ConfirmedBookingLocators.label_date % date)
        self.step(f"Verify Booking Date: {date}")

    def verify_total_payment(self, amount):
        self.expect_visible(ConfirmedBookingLocators.label_total_payment % amount)
        self.step(f"Verify Total Payment: {amount}")
        
