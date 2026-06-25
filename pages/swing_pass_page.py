from pages.base_page import BasePage
from locators.swingpass_locators import SwingpassLocators


class SwingPassPage(BasePage):

    # ── Verify: Landing Page ───────────────────────────────────────────────────

    def verify_page_loaded(self, timeout=15):
        self.expect_visible(SwingpassLocators.swing_pass_title, timeout)
        self.step("Verify Swing Pass Page Loaded")

    def verify_main_content(self):
        self.expect_visible(SwingpassLocators.the_one_true_text)
        self.expect_visible(SwingpassLocators.subscribe_text)
        self.expect_visible(SwingpassLocators.exclusive_promos_text)
        self.step("Verify Main Content Visible")

    def verify_faq_section(self):
        self.scroll_to(SwingpassLocators.faq_title)
        self.expect_visible(SwingpassLocators.faq_title)
        self.step("Verify FAQ Section Visible")

    def verify_footer(self):
        self.scroll_to(SwingpassLocators.have_questions_text)
        self.expect_visible(SwingpassLocators.have_questions_text)
        self.expect_visible(SwingpassLocators.contact_us_link)
        self.step("Verify Footer Visible")

    # ── Actions: Landing Page ──────────────────────────────────────────────────

    def tap_country_button(self):
        self.tap(SwingpassLocators.country_button)
        self.step("Tap Country Button")

    def tap_see_all_exclusive_promos(self):
        self.tap(SwingpassLocators.see_all_exclusive_promos_button)
        self.step("Tap See All Exclusive Promos")

    def tap_see_all_cashbacks(self):
        self.tap(SwingpassLocators.see_all_cashbacks_button)
        self.step("Tap See All Cashbacks")

    def tap_contact_us(self):
        self.scroll_to(SwingpassLocators.contact_us_link)
        self.tap(SwingpassLocators.contact_us_link)
        self.step("Tap Contact Us")

    def tap_join_swing_pass(self):
        self.tap(SwingpassLocators.join_swing_pass_button)
        self.step("Tap Join Swing Pass")

    # ── Verify: Payment Dialog ─────────────────────────────────────────────────

    def verify_payment_dialog_loaded(self):
        self.expect_visible(SwingpassLocators.how_would_you_like_to_pay_text)
        self.step("Verify Payment Dialog Loaded")

    # ── Actions: Payment Dialog ────────────────────────────────────────────────

    def tap_digitally_on_the_app(self):
        self.tap(SwingpassLocators.digitally_on_the_app_option)
        self.step("Tap Digitally on the App")

    def tap_manually_transfer(self):
        self.tap(SwingpassLocators.manually_transfer_option)
        self.step("Tap Manually Transfer to Us")

    def tap_close_payment_dialog(self):
        self.tap(SwingpassLocators.button_close_dialog_payment_swing_pass)
        self.step("Tap Close Payment Dialog")

    # ── Verify: Join Swing Pass Page ───────────────────────────────────────────

    def verify_join_page_loaded(self, timeout=15):
        self.expect_visible(SwingpassLocators.join_swing_pass_header, timeout)
        self.expect_visible(SwingpassLocators.select_billing_text)
        self.step("Verify Join Swing Pass Page Loaded")

    def verify_billing_method_section(self):
        self.scroll_to(SwingpassLocators.billing_method_text)
        self.expect_visible(SwingpassLocators.billing_method_text)
        self.step("Verify Billing Method Section Visible")

    def verify_terms_section(self):
        self.scroll_to(SwingpassLocators.i_have_read_text)
        self.expect_visible(SwingpassLocators.i_have_read_text)
        self.step("Verify Terms Section Visible")

    # ── Actions: Join Swing Pass Page ──────────────────────────────────────────

    def tap_back(self):
        self.tap(SwingpassLocators.back_button)
        self.step("Tap Back")

    def tap_most_popular_billing(self):
        self.tap(SwingpassLocators.billing_1_month_most_popular)
        self.step("Tap Most Popular Billing (1 Month)")

    def tap_billing_option(self, option_name: str):
        self.tap(SwingpassLocators.billing_option_radio_button % option_name)
        self.step(f"Tap Billing Option: {option_name}")

    def tap_add_promo_code(self):
        self.scroll_to(SwingpassLocators.add_promo_code_button)
        self.tap(SwingpassLocators.add_promo_code_button)
        self.step("Tap Add Promo Code")

    def tap_select_billing_method(self):
        self.scroll_to(SwingpassLocators.select_billing_method_button)
        self.tap(SwingpassLocators.select_billing_method_button)
        self.step("Tap Select Billing Method")

    def tap_terms_toggle(self):
        self.scroll_to(SwingpassLocators.terms_toggle)
        self.tap(SwingpassLocators.terms_toggle)
        self.step("Tap Terms & Conditions Toggle")

    def tap_terms_and_conditions_link(self):
        self.scroll_to(SwingpassLocators.terms_and_conditions_link)
        self.tap(SwingpassLocators.terms_and_conditions_link)
        self.step("Tap Terms & Conditions Link")

    def tap_slide_to_confirm(self):
        self.scroll_to(SwingpassLocators.slide_to_confirm)
        self.tap(SwingpassLocators.slide_to_confirm)
        self.step("Tap Slide to Confirm")

    # ── Actions: Promo Code Bottom Sheet ──────────────────────────────────────

    def verify_promo_code_sheet_loaded(self):
        self.expect_visible(SwingpassLocators.promo_code_title_text)
        self.step("Verify Promo Code Sheet Loaded")

    def enter_promo_code(self, code: str):
        self.type(SwingpassLocators.promo_code_text_field, code)
        self.step(f"Enter Promo Code: {code}")

    def tap_submit_promo_code(self):
        self.tap(SwingpassLocators.add_promo_code_submit_button)
        self.step("Tap Submit Promo Code")

    def tap_close_promo_code_sheet(self):
        self.tap(SwingpassLocators.promo_code_close_button)
        self.step("Tap Close Promo Code Sheet")

    def apply_promo_code(self, code: str):
        self.tap_add_promo_code()
        self.verify_promo_code_sheet_loaded()
        self.enter_promo_code(code)
        self.tap_submit_promo_code()
