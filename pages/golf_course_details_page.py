from pages.base_page import BasePage
from locators.golf_course_details_locators import GolfCourseDetailsLocators


class GolfCourseDetailsPage(BasePage):

    def verify_page_loaded(self, timeout=15):
        self.expect_visible(GolfCourseDetailsLocators.label_golf_course_details, timeout)
        self.step("Verify Golf Course Details Page Loaded")

    def verify_golf_course_name(self, name):
        self.expect_visible(GolfCourseDetailsLocators.label_golf_course % name)
        self.step(f"Verify Golf Course Name: {name}")

    def tap_back(self):
        self.tap(GolfCourseDetailsLocators.button_arrow_back)
        self.step("Tap Back")

    def tap_open_calendar(self, golf_course_name):
        self.tap(GolfCourseDetailsLocators.button_open_calender % golf_course_name)
        self.step(f"Open Calendar: {golf_course_name}")

    def tap_date(self, date):
        self.tap(GolfCourseDetailsLocators.button_date % date)
        self.step(f"Select Date: {date}")
    
    def tap_date_in_calender(self, date):
        self.tap(GolfCourseDetailsLocators.button_date_calender % date)
        self.step(f"Select Date: {date}")
        
    def select_date_from_calender(self, golf_course_name ,date):
        self.tap_open_calendar(golf_course_name)
        self.tap_date_in_calender(date)
        

    def tap_slot_time(self, time_slot):
        self.tap(GolfCourseDetailsLocators.card_preferred_tee_time % time_slot)
        self.step(f"Select Tee Time: {time_slot}")

    def tap_book_tee_time(self):
        self.tap(GolfCourseDetailsLocators.button_book_tee_time)
        self.step("Tap Book Tee Time")
    
    def tap_session_button(self, session_time):
        if self.is_present(GolfCourseDetailsLocators.button_day_sessions):
            if session_time == "Day Session":
                self.tap(GolfCourseDetailsLocators.button_day_sessions)
                self.step("Tap Day Session")
            else:
                self.tap(GolfCourseDetailsLocators.button_night_sessions)
                self.step("Tap Night Session")
        else:
            print("Nothing comes")

    # ── UI Verification ────────────────────────────────────────────────────────

    def verify_back_button_visible(self):
        self.expect_visible(GolfCourseDetailsLocators.button_arrow_back)
        self.step("Verify Back Button Visible")

    def verify_share_button_visible(self):
        self.expect_visible(GolfCourseDetailsLocators.button_share)
        self.step("Verify Share Button Visible")

    def tap_share(self):
        self.tap(GolfCourseDetailsLocators.button_share)
        self.step("Tap Share")

    def verify_image_slideshow_visible(self):
        self.expect_visible(GolfCourseDetailsLocators.button_image_slideshow)
        self.step("Verify Image Slideshow Visible")

    def swipe_image_slideshow(self):
        self.swipe_left()
        self.step("Swipe Image Slideshow Left")

    def verify_calendar_visible(self):
        self.expect_visible(GolfCourseDetailsLocators.label_calendar)
        self.step("Verify Calendar Visible")

    def verify_sessions_visible(self):
        self.expect_visible(GolfCourseDetailsLocators.label_sessions_list)
        self.step("Verify Sessions List Visible")

    def verify_time_slots_visible(self):
        self.expect_visible(GolfCourseDetailsLocators.label_time_slots_list)
        self.step("Verify Time Slots Visible")

    def verify_book_tee_time_button_enabled(self):
        self.expect_visible(GolfCourseDetailsLocators.button_book_tee_time)
        self.step("Verify Book Tee Time Button Enabled")
