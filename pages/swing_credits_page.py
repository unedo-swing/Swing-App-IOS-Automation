from pages.base_page import BasePage
from locators.swingcredits_locators import SwingcreditsLocators


class SwingCreditsPage(BasePage):

    # ── Verify ─────────────────────────────────────────────────────────────────

    def verify_page_loaded(self, timeout=15):
        self.expect_visible(SwingcreditsLocators.swing_credits_header, timeout)
        self.step("Verify Swing Credits Page Loaded")

    def verify_credits_balance(self):
        self.expect_visible(SwingcreditsLocators.credits_balance)
        self.step("Verify Credits Balance Visible")

    def verify_make_first_booking_text(self):
        self.expect_visible(SwingcreditsLocators.make_first_booking_text)
        self.step("Verify Make First Booking Text Visible")

    def verify_redeem_section(self):
        self.scroll_to(SwingcreditsLocators.redeem_swing_credits_text)
        self.expect_visible(SwingcreditsLocators.redeem_swing_credits_text)
        self.step("Verify Redeem Section Visible")

    # ── Actions ────────────────────────────────────────────────────────────────

    def tap_back(self):
        self.tap(SwingcreditsLocators.button_arrow_back)
        self.step("Tap Back")

    def tap_always_use_swing_credits_toggle(self):
        self.tap(SwingcreditsLocators.always_use_swing_credits_toggle)
        self.step("Tap Always Use Swing Credits Toggle")

    def tap_see_all_cashbacks(self):
        self.tap(SwingcreditsLocators.see_all_cashbacks_button)
        self.step("Tap See All Cashbacks")

    def tap_learn_more(self):
        self.tap(SwingcreditsLocators.learn_more_button)
        self.step("Tap Learn More")

    def tap_see_history(self):
        self.tap(SwingcreditsLocators.see_history_button)
        self.step("Tap See History")

    def tap_redeem_item(self, item_name: str):
        self.scroll_to(SwingcreditsLocators.redeem_item % item_name)
        self.tap(SwingcreditsLocators.redeem_item % item_name)
        self.step(f"Tap Redeem Item: {item_name}")
