from pages.base_page import BasePage
from locators.driving_range_details_locators import DrivingRangeDetailsLocators


class DrivingRangeDetailsPage(BasePage):

    def verify_page_loaded(self, timeout=15):
        self.expect_visible(DrivingRangeDetailsLocators.title_driving_range_details, timeout)
        self.step("Verify Driving Range Details Page Loaded")

    def verify_driving_range_name(self, name):
        self.expect_visible(DrivingRangeDetailsLocators.label_driving_range_name % name)
        self.step(f"Verify Driving Range Name: {name}")

    def tap_back(self):
        self.tap(DrivingRangeDetailsLocators.button_arrow_back)
        self.step("Tap Back")

    def tap_open_calendar(self, golf_course_name):
        self.tap(DrivingRangeDetailsLocators.button_open_calender % golf_course_name)
        self.step(f"Open Calendar: {golf_course_name}")
    
    def tap_date_in_calender(self, date):
        self.tap(DrivingRangeDetailsLocators.button_date_calender % date)
        self.step(f"Select Date: {date}")

    def select_bay(self, bay_name):
        self.tap(DrivingRangeDetailsLocators.list_bay_driving_range % bay_name)
        self.step(f"Select Bay: {bay_name}")

    def select_duration(self, duration):
        durations = duration.split(",")
        for duration in durations:
            self.tap(DrivingRangeDetailsLocators.list_time_duration % duration)
            self.step(f"Select Duration: {duration}")

    def tap_plus_bays(self):
        self.tap(DrivingRangeDetailsLocators.button_plus_number_bays)
        self.step("Tap + Bays")

    def tap_minus_bays(self):
        self.tap(DrivingRangeDetailsLocators.button_minus_number_bays)
        self.step("Tap - Bays")

    def tap_confirm_bays(self):
        self.tap(DrivingRangeDetailsLocators.button_confirm_bays)
        self.step("Confirm Bays")

    def tap_book_driving_range(self):
        self.tap(DrivingRangeDetailsLocators.button_book_driving_range)
        self.step("Tap Book Driving Range")

    def get_number_of_bays(self):
        return self.get_text(DrivingRangeDetailsLocators.text_number_of_bays)
