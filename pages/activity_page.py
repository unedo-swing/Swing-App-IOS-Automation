from pages.base_page import BasePage
from locators.activity_locators import ActivityLocators
from datetime import datetime


class ActivityPage(BasePage):

    def verify_page_loaded(self, timeout=15):
        self.expect_visible(ActivityLocators.title_activity, timeout)
        self.step("Verify Activity Page Loaded")

    def tap_driving_range_tab(self):
        self.tap(ActivityLocators.tab_driving_range)
        self.step("Tap Driving Range Tab")

    def tap_tee_time_tab(self):
        self.tap(ActivityLocators.tab_tee_time)
        self.step("Tap Tee Time Tab")

    def tap_virtual_golf_tab(self):
        self.tap(ActivityLocators.tab_virtual_golf)
        self.step("Tap Virtual Golf Tab")

    def tap_event_tab(self):
        self.tap(ActivityLocators.tab_event)
        self.step("Tap Event Tab")

    def verify_booking_card(self, venue, date, time, status):
        date = datetime.strptime(date, "%d %B %Y")
        date = date.strftime("%-d %b %Y")
        self.expect_visible(ActivityLocators.list_card_activity % (venue, date, time, status))
        self.step(f"Verify Booking Card: {venue} | {date} | {time} | {status}")

    def verify_booking_by_code(self, code):
        self.tap_tee_time_tab()
        self.expect_visible(ActivityLocators.list_booking_by_code % code)
        self.step(f"Verify Booking Exists with Code: {code}")
    
    def tap_booking_card(self, venue, date, time, status):
        date = datetime.strptime(date, "%d %B %Y")
        date = date.strftime("%-d %b %Y")
        self.tap(ActivityLocators.list_card_activity % (venue, date, time, status))
        self.step(f"Tap Booking Card: {venue} | {date} | {time} | {status}")
