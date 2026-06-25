from datetime import datetime
from pages.base_page import BasePage
from locators.booking_confirmation_locators import BookingConfirmationLocators


class BookingConfirmationPage(BasePage):

    def verify_page_loaded(self, timeout=15):
        self.expect_visible(BookingConfirmationLocators.label_booking_confirmation, timeout)
        self.step("Verify Booking Confirmation Page Loaded")

    def tap_add_player(self):
        self.tap(BookingConfirmationLocators.button_add_a_player)
        self.step("Tap Add a Player")

    def tap_change_payment_method(self):
        self.tap(BookingConfirmationLocators.button_change_payment_method)
        self.step("Tap Change Payment Method")

    def tap_change_promo(self, player_name):
        self.tap(BookingConfirmationLocators.button_change_promo % player_name)
        self.step(f"Tap Change Promo: {player_name}")
    
    def verify_no_promo(self, player_name):
        return self.get_text(BookingConfirmationLocators.button_change_promo % player_name)

    def enter_notes(self, notes):
        self.type(BookingConfirmationLocators.input_notes_to_golf_course, notes)
        self.hide_keyboard()
        self.step(f"Enter Notes: {notes}")

    def tap_pay_now(self):
        self.tap(BookingConfirmationLocators.button_pay_now)
        self.step("Tap Pay Now")

    def tap_proceed_to_pay(self):
        if(self.is_visible(BookingConfirmationLocators.button_proceed_to_pay)):
            self.tap(BookingConfirmationLocators.button_proceed_to_pay)
            self.step("Tap Proceed to Pay")

    def get_total_payment(self):
        """Returns numeric string only e.g. 'Rp. 200,000' → '200,000'."""
        amount = self.get_amount(BookingConfirmationLocators.label_total_payment)
        self.step(f"Get Total Payment: {amount}")
        return amount

    def get_sub_total(self):
        """Returns numeric string only e.g. 'Rp. 200,000' → '200,000'."""
        return self.get_amount(BookingConfirmationLocators.label_sub_total)

    def verify_label_minimum_player(self, minimum_player):
        self.expect_visible(BookingConfirmationLocators.label_minimum_player % minimum_player)
        self.step(f"Verify Total Minimun Player: {minimum_player}")

    # ── Driving Range ──────────────────────────────────────────────────────────

    def tap_minus_rental_add_on(self, add_on_name: str):
        self.tap(BookingConfirmationLocators.button_minus_rentals_add_ons % add_on_name)
        self.step(f"Tap Minus Rental Add-On: {add_on_name}")

    def tap_add_rental_add_on(self, add_on_name: str = ""):
        if add_on_name != "":
            add_on_name_list = add_on_name.split(",")
            for item in add_on_name_list:
                items = item.split(":")
                name = items[0]
                count = int(items[1])
                for idx in range(count):
                    self.tap(BookingConfirmationLocators.button_add_rentals_add_ons % name)
                    self.step(f"Tap Add Rental Add-On: {name} ({idx + 1}/{count})")

    def tap_use_credit_driving_range(self):
        self.tap(BookingConfirmationLocators.button_using_credit_driving_range)
        self.step("Tap Use Credit (Driving Range)")

    def tap_change_promo_driving(self):
        self.tap(BookingConfirmationLocators.button_change_promo_driving)
        self.step("Tap Change Promo (Driving Range)")

    def tap_use_swing_credits(self):
        self.tap(BookingConfirmationLocators.button_swing_credits_toggle)
        self.step("Tap Use Swing Credits")

    def verify_add_player_button_not_visible(self):
        assert not self.is_visible(BookingConfirmationLocators.button_add_a_player, timeout=5), \
            "Add a player button should not be visible after reaching max players"
        self.step("Verify Add Player Button Not Visible (max players reached)")


    def verify_booking_details_confirmation_tee_time(self, golf_course_name, date, session, time_slot):
        date = datetime.strptime(date, "%d %B %Y").strftime("%d %B %Y")
        self.expect_visible(BookingConfirmationLocators.venue_name % golf_course_name)
        self.expect_visible(BookingConfirmationLocators.booking_date % date)
        self.expect_visible(BookingConfirmationLocators.booking_session % session)
        self.expect_visible(BookingConfirmationLocators.booking_preferred_time % time_slot)
        self.step(f"Verify Booking details :\n Venue Name : {golf_course_name}\n Booking Date: {date}\n Booking Session: {session}\n Booking Preferred Time: {time_slot}")
        
    def verify_player_name(self, player_name, type_player):
        match type_player:
            case "swing_pass_member":
                self.expect_visible(BookingConfirmationLocators.player_name_swing_pass % player_name)
            case "regular_member":
                self.expect_visible(BookingConfirmationLocators.player_name_regular % player_name)
            case "manually_added":
                self.expect_visible(BookingConfirmationLocators.player_manual_added % player_name)
            case _:
                print("nothing comes")
        self.step(f"Verify Player {player_name} is Visible")
    
    def get_promo_name(self, player_name):
        promo_name = self.get_text(BookingConfirmationLocators.player_promo_name % player_name)
        return promo_name

    def verify_promo_name(self, player_name, expected_promo):
        actual = self.get_promo_name(player_name)
        assert actual == expected_promo, f"Expected promo '{expected_promo}' for '{player_name}', got '{actual}'"
        self.step(f"Verify Promo for {player_name}: {expected_promo}")