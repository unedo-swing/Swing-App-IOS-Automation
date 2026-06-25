from pages.base_page import BasePage
from locators.booking_details_locators import BookingDetailsLocators


class BookingDetailsPage(BasePage):

    # ── Page load ──────────────────────────────────────────────────────────────

    def verify_page_loaded(self, timeout=15):
        self.expect_visible(BookingDetailsLocators.booking_details_header, timeout)
        self.step("Verify Booking Details Page Loaded")

    # ── Header ─────────────────────────────────────────────────────────────────

    def tap_share(self):
        self.tap(BookingDetailsLocators.share_button)
        self.step("Tap Share")

    # ── Booking Summary ────────────────────────────────────────────────────────

    def verify_booking_status_upcoming(self):
        self.expect_visible(BookingDetailsLocators.booking_status_upcoming)
        self.step("Verify Booking Status: UPCOMING")

    def verify_booking_number(self, booking_number):
        self.expect_visible(BookingDetailsLocators.booking_number % booking_number)
        self.step(f"Verify Booking Number: {booking_number}")

    # ── Booking Info ───────────────────────────────────────────────────────────

    def verify_date(self, date):
        self.expect_visible(BookingDetailsLocators.date_value % date)
        self.step(f"Verify Date: {date}")

    def verify_session(self, session):
        self.expect_visible(BookingDetailsLocators.session_value % session)
        self.step(f"Verify Session: {session}")

    def verify_preferred_time(self, time_slot):
        self.expect_visible(BookingDetailsLocators.preferred_time_value % time_slot)
        self.step(f"Verify Preferred Time: {time_slot}")

    def verify_no_of_players(self, count):
        self.expect_visible(BookingDetailsLocators.no_of_players_value % count)
        self.step(f"Verify No. of Players: {count}")

    def verify_booking_info(self, date, session, time_slot, no_of_players):
        self.verify_date(date)
        self.verify_session(session)
        self.verify_preferred_time(time_slot)
        self.verify_no_of_players(no_of_players)
        self.step(f"Verify Booking Info:\n Date: {date}\n Session: {session}\n Time: {time_slot}\n Players: {no_of_players}")

    # ── Breakdown ──────────────────────────────────────────────────────────────

    def tap_see_complete_breakdown(self):
        self.tap(BookingDetailsLocators.see_complete_breakdown_button)
        self.step("Tap See Complete Breakdown")

    # ── Payment Summary ────────────────────────────────────────────────────────

    def verify_payment_summary(self):
        self.expect_visible(BookingDetailsLocators.payment_summary_text)
        self.expect_visible(BookingDetailsLocators.subtotal)
        self.expect_visible(BookingDetailsLocators.processing_fee_detail)
        self.expect_visible(BookingDetailsLocators.total_payment_detail)
        self.step("Verify Payment Summary Section")

    # ── Swing Credits ──────────────────────────────────────────────────────────

    def verify_swing_credits_earned(self, credits_value):
        self.expect_visible(BookingDetailsLocators.swing_credits_earned_text)
        self.expect_visible(BookingDetailsLocators.swing_credits_earned_value % credits_value)
        self.step(f"Verify Swing Credits Earned: {credits_value}")

    def verify_swing_credits_notice(self):
        self.expect_visible(BookingDetailsLocators.swing_credits_notice)
        self.step("Verify Swing Credits Notice")

    # ── Receipt & History ──────────────────────────────────────────────────────

    def tap_see_receipt(self):
        self.tap(BookingDetailsLocators.see_receipt_button)
        self.step("Tap See Receipt")

    def verify_booking_confirmed_history(self):
        self.expect_visible(BookingDetailsLocators.history_text)
        self.expect_visible(BookingDetailsLocators.booking_confirmed_history)
        self.step("Verify Booking Confirmed in History")
